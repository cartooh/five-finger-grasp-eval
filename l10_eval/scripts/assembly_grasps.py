# SPDX-License-Identifier: Apache-2.0
"""Analysis 5: targeted grasps for assembly parts.

A. Screw pinch with thumb and index only.  The meeting point of the two fingertip pads
   (from the closed pose of the gripper config) is aligned with a point on the screw;
   the pinch line is kept horizontal and perpendicular to the screw axis, and the
   remaining freedom (rotation about the pinch line = approach elevation, flip, position
   along the screw, pose of the unused fingers) is searched.  Every pose that passes the
   static collision check is simulated with only thumb and index closing.

B. Screwdriver power grasp (palm and all fingers) and its resistance to a torque about
   the screwdriver axis.  The screwdriver stands on the end of its handle; the hand
   approaches horizontally with the fingers wrapped around the handle.  After lift and
   shake a torque about the screwdriver axis is ramped up until the tool turns by 15 deg.
   The same test is run for a thumb-index pinch as a reference.

    python l10_eval/scripts/assembly_grasps.py --out l10_eval/results/<run>/assembly [--videos]
"""
from __future__ import annotations

import argparse
import collections
import itertools
import json
import os
import sys

import numpy as np
from scipy.spatial.transform import Rotation

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import describe, hand as H, ik, objects, scene, trial  # noqa: E402

CURL = {"middle_mcp_pitch": 1.3, "ring_mcp_pitch": 1.3, "pinky_mcp_pitch": 1.3}


def frame_from(u_from, u_to, phi):
    """Rotation that maps u_from to u_to, followed by a rotation phi about u_to."""
    v = np.cross(u_from, u_to)
    c = float(u_from @ u_to)
    if np.linalg.norm(v) < 1e-9:
        R0 = np.eye(3) if c > 0 else Rotation.from_rotvec(np.pi * np.array([0, 0, 1.0])).as_matrix()
    else:
        R0 = Rotation.from_rotvec(v / np.linalg.norm(v) * np.arccos(np.clip(c, -1, 1))).as_matrix()
    return Rotation.from_rotvec(phi * u_to).as_matrix() @ R0


def pinch_search(obj_id, hand, kin, sp, out_dir, videos, positions, n_phi=24, heights=(0.5, 1.0)):
    obj = objects.load_prepared(obj_id)
    pos, quat = scene.settle_object(obj, sp)
    Ro = describe._quat_to_mat(quat)
    close = hand.config["close"]
    fk = kin.fk(np.eye(4), dict(hand.config["open"], **close))
    pt, pi_ = fk["thumb"][0], fk["index"][0]
    mid, u = 0.5 * (pt + pi_), (pi_ - pt) / np.linalg.norm(pi_ - pt)
    sim = trial.GraspSim(obj, hand, sp)
    flex = ("thumb_cmc_pitch", "index_mcp_pitch")
    rows = []
    top = float(obj["points"][:, 2].max())
    for (label, x), hfrac, sign, k, rest in itertools.product(positions, heights, (1, -1), range(n_phi), ("open", "curled")):
        target = Ro @ np.array([x, 0.0, hfrac * top]) + pos
        u_w = Ro @ np.array([0.0, sign, 0.0])
        T = np.eye(4)
        T[:3, :3] = frame_from(u, u_w, 2 * np.pi * k / n_phi)
        T[:3, 3] = target - T[:3, :3] @ mid
        open_cfg = dict(hand.config["open"])
        open_cfg.update({"thumb_cmc_pitch": close["thumb_cmc_pitch"] - 0.12, "index_mcp_pitch": close["index_mcp_pitch"] - 0.30})
        if rest == "curled":
            open_cfg.update(CURL)
        pen = sim.static_penetration(T, open_cfg, pos, quat)
        raised = 0.0
        if pen["table"] > 0.002:  # fingertips would be in the table: raise the hand until they just graze it
            raised = pen["table"] - 0.002
            T[2, 3] += raised
            pen = sim.static_penetration(T, open_cfg, pos, quat)
        row = {"object": obj_id, "position": label, "raised_mm": round(raised * 1000, 1),
               "pinch_line_height_mm": round(float((T[:3, :3] @ mid + T[:3, 3])[2]) * 1000, 1), "height_frac": hfrac, "flip": sign, "phi_deg": 360 * k / n_phi, "rest": rest,
               "approach": describe.approach_class(float(T[2, 2])), "approach_z": round(float(T[2, 2]), 3),
               "static_pen_table_mm": round(pen["table"] * 1000, 1), "static_pen_object_mm": round(pen["object"] * 1000, 1)}
        tp = trial.TrialParams(open_cfg=open_cfg, flex_joints=flex, pregrasp_dist=0.06)
        if pen["table"] > tp.table_pen_tol or pen["object"] > tp.object_pen_tol:
            row["outcome"] = "table_collision" if pen["table"] > tp.table_pen_tol else "object_collision"
        else:
            r = sim.run(T, pos, quat, tp)
            row.update({"outcome": r["outcome"], "fingers": r.get("fingers_in_contact"), "parts": r.get("contact_parts"),
                        "shake_ok": r.get("shake_ok"), "tilt_deg": r.get("lift_tilt_deg"), "detail": r.get("detail", "")})
            row["T_grasp"] = np.round(T, 5).tolist()
            row["open_cfg"] = open_cfg
        rows.append(row)
    succ = [r for r in rows if r["outcome"] == "success"]
    if videos and succ:
        from l10eval import render

        r0 = succ[0]
        rec = render.Recorder(sim.m, lookat=(float(pos[0]), float(pos[1]), 0.06), distance=0.45, azimuth=120, elevation=-20)
        tp = trial.TrialParams(open_cfg=r0["open_cfg"], flex_joints=flex, pregrasp_dist=0.06)
        rr = sim.run(np.array(r0["T_grasp"]), pos, quat, tp, rec)
        rec.save(os.path.join(out_dir, f"pinch_{obj_id}_{rr['outcome']}.mp4"), caption_fn=lambda ph: f"{obj_id} thumb+index pinch -> {rr['outcome']} | {ph}")
        rec.close()
    return rows


def screwdriver_test(hand, kin, sp, out_dir, videos):
    obj = objects.load_prepared("screwdriver")
    hl = 0.100
    # stand it on the handle end: object +x (shaft) -> world +z
    q_up = Rotation.from_euler("y", -90, degrees=True).as_quat()[[3, 0, 1, 2]]
    pos, quat = scene.settle_object(obj, sp, quat=q_up, z=hl / 2 - 0.015 + 0.001)
    Ro = describe._quat_to_mat(quat)
    axis_w = Ro @ np.array([1.0, 0, 0])
    centre = Ro @ np.array([0.0, 0, 0.015]) + pos  # middle of the handle
    sim = trial.GraspSim(obj, hand, sp)
    sv = hand.config["sweep_volume"]
    rows = []
    modes = {"power (all fingers)": (trial.FLEX_JOINTS, None), "pinch (thumb+index)": (("thumb_cmc_pitch", "index_mcp_pitch"), CURL)}
    for mode, (flex, rest) in modes.items():
        for depth, dh, ysign, az in itertools.product((0.10, 0.12, 0.14, 0.167), (-0.01, 0.01, 0.03), (1, -1), (0, 90, 180, 270)):
            a = np.array([np.cos(np.radians(az)), np.sin(np.radians(az)), 0.0])  # approach (horizontal)
            y = ysign * axis_w
            R = np.stack([np.cross(y, -a) * -1, y, -a], axis=1)  # columns x, y, z(approach = -a towards the axis)
            R[:, 0] = np.cross(R[:, 1], R[:, 2])
            T = np.eye(4)
            T[:3, :3] = R
            T[:3, 3] = centre + np.array([0, 0, dh]) - R @ np.array([sv["offset"][0], 0.0, depth])
            open_cfg = dict(hand.config["open"], **(rest or {}))
            if rest:  # pinch: start from the pre-opened pinch pose
                c = hand.config["close"]
                open_cfg.update({"thumb_cmc_pitch": 0.0, "index_mcp_pitch": 0.0})
            pen = sim.static_penetration(T, open_cfg, pos, quat)
            tp = trial.TrialParams(open_cfg=open_cfg, flex_joints=tuple(flex), pregrasp_dist=0.08, torque_axis=(1.0, 0, 0), torque_max=1.0)
            row = {"mode": mode, "depth_m": depth, "dz_m": dh, "y_sign": ysign, "azimuth_deg": az,
                   "static_pen_table_mm": round(pen["table"] * 1000, 1), "static_pen_object_mm": round(pen["object"] * 1000, 1)}
            if pen["table"] > tp.table_pen_tol or pen["object"] > tp.object_pen_tol:
                row["outcome"] = "table_collision" if pen["table"] > tp.table_pen_tol else "object_collision"
            else:
                r = sim.run(T, pos, quat, tp)
                row.update({"outcome": r["outcome"], "fingers": r.get("fingers_in_contact"), "shake_ok": r.get("shake_ok"),
                            "finger_forces_N": r.get("finger_forces_at_grasp"), "twist_held_max_Nm": r.get("twist_held_max_Nm"),
                            "twist_slip_torque_Nm": r.get("twist_slip_torque_Nm"), "detail": r.get("detail", "")})
                row["T_grasp"] = np.round(T, 5).tolist()
                row["open_cfg"] = open_cfg
                row["flex"] = list(flex)
            rows.append(row)
    if videos:
        from l10eval import render

        for mode in modes:
            ok = [r for r in rows if r["mode"] == mode and r["outcome"] == "success" and r.get("twist_held_max_Nm") is not None]
            if not ok:
                continue
            r0 = max(ok, key=lambda r: r["twist_held_max_Nm"])
            rec = render.Recorder(sim.m, lookat=(float(pos[0]), float(pos[1]), 0.12), distance=0.7, azimuth=r0["azimuth_deg"] + 120, elevation=-15)
            tp = trial.TrialParams(open_cfg=r0["open_cfg"], flex_joints=tuple(r0["flex"]), pregrasp_dist=0.08, torque_axis=(1.0, 0, 0))
            rr = sim.run(np.array(r0["T_grasp"]), pos, quat, tp, rec)
            name = mode.split(" ")[0]
            rec.save(os.path.join(out_dir, f"screwdriver_{name}_{rr['outcome']}.mp4"), caption_fn=lambda ph: f"screwdriver {mode} | {ph}")
            rec.close()
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--videos", action="store_true")
    ap.add_argument("--skip", nargs="*", default=[])
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    sp = scene.SimParams()
    md = ["# Analysis 5: assembly parts\n"]
    if "pinch" not in a.skip:
        md += ["## A. Thumb + index pinch search\n",
               "| object | height mm | poses tried | static table collision | static object collision | simulated | success | no_contact | dropped | "
               "successes by approach | by unused-finger pose | shake ok | lowest pinch-line height reached, collision-free poses mm |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        targets = {
            "stemfie_screw_short": [("head", -0.0025), ("shaft-mid", 0.009)],
            "stemfie_screw_long": [("head", -0.0025), ("shaft-1/4", 0.010), ("shaft-mid", 0.021), ("shaft-3/4", 0.032)],
            "nist_bolt_m16": [("axis", 0.0)],
        }
        allrows = []
        for oid, positions in targets.items():
            heights = (0.5, 1.0) if oid.startswith("stemfie") else (0.25, 0.7)
            rows = pinch_search(oid, hand, kin, sp, a.out, a.videos, positions, heights=heights)
            allrows += rows
            c = collections.Counter(r["outcome"] for r in rows)
            succ = [r for r in rows if r["outcome"] == "success"]
            free = [r["pinch_line_height_mm"] for r in rows if r["outcome"] not in ("table_collision", "object_collision")]
            md.append(f"| {oid} | {1000 * float(objects.load_prepared(oid)['points'][:, 2].max()):.0f} | {len(rows)} | {c['table_collision']} | {c['object_collision']} | "
                      f"{len(rows) - c['table_collision'] - c['object_collision']} | {c['success']} | {c['no_contact']} | {c['dropped']} | "
                      f"{dict(collections.Counter(r['approach'] for r in succ))} | {dict(collections.Counter(r['rest'] for r in succ))} | "
                      f"{sum(bool(r.get('shake_ok')) for r in succ)} | {min(free) if free else '-'} |")
            print(md[-1], flush=True)
        json.dump(allrows, open(os.path.join(a.out, "pinch_search.json"), "w"), indent=0)
    if "screwdriver" not in a.skip:
        rows = screwdriver_test(hand, kin, sp, a.out, a.videos)
        json.dump(rows, open(os.path.join(a.out, "screwdriver_twist.json"), "w"), indent=0)
        md += ["\n## B. Screwdriver standing on its handle: grasp and twist resistance\n",
               "Torque about the screwdriver axis ramps 0 -> 1.0 N*m in 4 s; slip = rotation > 15 deg or loss of the tool.\n",
               "| mode | poses tried | static collision | simulated | success | shake ok | twist held: median / max N*m | reached 1.0 N*m without slip |",
               "|---|---|---|---|---|---|---|---|"]
        for mode in dict.fromkeys(r["mode"] for r in rows):
            R = [r for r in rows if r["mode"] == mode]
            c = collections.Counter(r["outcome"] for r in R)
            tw = [r["twist_held_max_Nm"] for r in R if r.get("twist_held_max_Nm") is not None]
            md.append(f"| {mode} | {len(R)} | {c['table_collision'] + c['object_collision']} | {len(R) - c['table_collision'] - c['object_collision']} | "
                      f"{c['success']} | {sum(bool(r.get('shake_ok')) for r in R)} | "
                      f"{(f'{np.median(tw):.2f} / {max(tw):.2f}') if tw else '-'} | {sum(r.get('twist_slip_torque_Nm') is None for r in R if r.get('twist_held_max_Nm') is not None)} |")
            print(md[-1], flush=True)
    with open(os.path.join(a.out, "assembly.md"), "a" if a.skip else "w") as f:
        f.write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
