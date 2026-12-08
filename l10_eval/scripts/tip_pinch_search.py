# SPDX-License-Identifier: Apache-2.0
"""Tip pinch of a small part lying on the table (thumb tip + index tip touching the table).

Unlike the pad pinch (assembly_grasps.py), the contact is at the very ends of the two distal
links.  Steps:
  1. sample thumb/index joints (coupled joints follow); keep settings where the two tip
     points are 6-35 mm apart;
  2. for each, find the direction in which both tips are closest to the outline of the
     whole hand ("tip recess": how far the hand reaches beyond the tips in that direction);
     keep the settings with the smallest recess;
  3. per object and grasp point, use the settings whose tip gap is 2-8 mm wider than the part
     there (short closing travel: the tips move on arcs and leave the table while closing);
  4. put that direction straight down, the tips 1 mm above the table on either side of the
     part, pinch line across the part's axis, and simulate with only thumb and index closing.

    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/tip_pinch_search.py --hand v6 --out <dir> [--video]
"""
import argparse
import collections
import json
import os
import sys

import numpy as np
import trimesh

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import describe, geomfilter, hand as H, ik, objects, scene, taxonomy, trial  # noqa: E402
from grasp_search import flex_hi, rot_align  # noqa: E402


def tip_local(hand, finger):
    """Tip point of the distal link in the link frame: end of the link, on the palmar half."""
    l = hand.links[f"{finger}_distal"]
    v = np.asarray(trimesh.load(os.path.join(H.GRIPPER_DIR, l["mesh"]), force="mesh").vertices)
    top = v[v[:, 2] > np.quantile(v[:, 2], 0.93)]
    return np.array([np.quantile(top[:, 0], 0.75), np.median(top[:, 1]), top[:, 2].max() - 0.001])


def tips(kin, pads, tl, q):
    fk = kin.fk(np.eye(4), q)
    out = {}
    for f in ("thumb", "index"):
        R = kin.d.site_xmat[kin.site[f]].reshape(3, 3)
        out[f] = fk[f][0] + R @ (tl[f] - pads[f][1])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--objects", nargs="*", default=["stemfie_screw_short", "stemfie_screw_long", "stemfie_nut", "stemfie_washer", "nist_nut_m16", "nist_peg_round"])
    ap.add_argument("--samples", type=int, default=150000)
    ap.add_argument("--keep", type=int, default=20)
    ap.add_argument("--evaluate", type=int, default=1200)
    ap.add_argument("--video", action="store_true")
    ap.add_argument("--press", type=float, default=0.0, help="non-standard: wrist follows the table with this force [N] while closing")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    pads = H.fingertip_pads(hand)
    tl = {f: tip_local(hand, f) for f in ("thumb", "index")}
    rng = np.random.default_rng(0)
    js = ik.FINGER_JOINTS["thumb"] + ik.FINGER_JOINTS["index"]
    dirs = geomfilter._fibonacci(600)
    cands = []
    for _ in range(a.samples):
        q = dict(hand.config["open"])
        for j in js:
            q[j] = float(rng.uniform(hand.limits[j][0], flex_hi(hand, j)))
        for f in ("middle", "ring", "pinky"):
            q[f + "_mcp_pitch"] = min(1.3, flex_hi(hand, f + "_mcp_pitch"))  # unused fingers folded
        t = tips(kin, pads, tl, q)
        d = float(np.linalg.norm(t["index"] - t["thumb"]))
        if 0.006 <= d <= 0.035:
            cands.append((q, t, d))
    rows = []
    for q, t, d in cands[: a.evaluate]:
        g = geomfilter.OpenHandGeometry(hand, q, n_dirs=48)
        sup = (g.all_vertices @ dirs.T).max(axis=0)
        rec = np.maximum(sup - t["thumb"] @ dirs.T, sup - t["index"] @ dirs.T)
        u = (t["index"] - t["thumb"]) / d
        rec[np.abs(dirs @ u) > 0.35] = np.inf  # "down" must be roughly perpendicular to the pinch line
        k = int(np.argmin(rec))
        rows.append((float(rec[k]), q, t, dirs[k], d))
    rows.sort(key=lambda r: r[0])
    summary = {"hand": a.hand, "gripper": H.GRIPPER_NAME, "samples": a.samples, "press_force_N": a.press, "tips_6_35mm_apart": len(cands), "evaluated": len(rows),
               "tip_recess_mm_min": round(rows[0][0] * 1000, 1) if rows else None,
               "tip_recess_mm_10th_best": round(rows[min(9, len(rows) - 1)][0] * 1000, 1) if rows else None, "objects": {}}
    sp = scene.SimParams()
    cfg = objects.load_config()
    for oid in a.objects:
        obj = objects.load_prepared(oid, cfg)
        pos, quat, _, placement = scene.settle_placement(obj, sp, oid)
        Ro = describe._quat_to_mat(quat)
        sim = trial.GraspSim(obj, hand, sp)
        P = obj["points"]
        c = collections.Counter()
        best = None
        xs = np.quantile(P[:, 0], [0.25, 0.5, 0.75]) if np.ptp(P[:, 0]) > 0.02 else [float(np.median(P[:, 0]))]
        for x in xs:
            width = float(np.ptp(P[np.abs(P[:, 0] - x) < 0.002][:, 1]))
            sel = [r for r in rows if width + 0.002 <= r[4] <= width + 0.008][: a.keep]
            c["settings_gap_matched"] += len(sel)
            for rec, q, t, down, d in sel:
                u = (t["index"] - t["thumb"]) / d
                mid = 0.5 * (t["thumb"] + t["index"])
                for sgn in (1, -1):
                    for lift_mm in (0.5, 1.5):
                        # rotation: down -> world -z, then pinch line -> across the part (object y axis in the world)
                        R = rot_align(down, np.array([0, 0, -1.0]), 0.0)
                        uw = R @ u
                        yw = sgn * (Ro @ np.array([0, 1.0, 0]))
                        ang = np.arctan2(uw[0] * yw[1] - uw[1] * yw[0], uw[:2] @ yw[:2])
                        R = trimesh.transformations.rotation_matrix(float(ang), [0, 0, 1])[:3, :3] @ R
                        T = np.eye(4)
                        T[:3, :3] = R
                        target = pos + Ro @ np.array([x, 0, 0])
                        target[2] = lift_mm / 1000 + 0.0  # tips this far above the table
                        T[:3, 3] = target - R @ mid
                        c["poses"] += 1
                        pen = sim.static_penetration(T, q, pos, quat)
                        if pen["table"] > 0.005 or pen["object"] > 0.003:
                            c["static_collision"] += 1
                            continue
                        tp = trial.TrialParams(open_cfg=q, flex_joints=("thumb_cmc_pitch", "index_mcp_pitch"), approach_dir=(0, 0, -1.0), pregrasp_dist=0.05, press_force=a.press)
                        r = sim.run(T, pos, quat, tp)
                        c["simulated"] += 1
                        c[r["outcome"]] += 1
                        if r.get("success"):
                            hf, _ = taxonomy.holding(r)
                            ok2 = set(hf) - {"palm"} <= {"thumb", "index"}
                            c["success_thumb_index_only"] += ok2
                            c["shake_ok"] += bool(r.get("shake_ok")) and ok2
                            if ok2 and (best is None or (r.get("shake_ok") and not best[3])):
                                best = (T.copy(), q, rec, bool(r.get("shake_ok")))
        summary["objects"][oid] = dict(c, placement=placement, height_mm=round(float(P[:, 2].max()) * 1000, 1))
        print(oid, dict(c), flush=True)
        if best is not None:
            summary["objects"][oid]["example"] = {"T": np.round(best[0], 5).tolist(), "open_cfg": best[1], "tip_recess_mm": round(best[2] * 1000, 1)}
            if a.video:
                from l10eval import render

                rec_ = render.Recorder(sim.m, lookat=(float(pos[0]), float(pos[1]), 0.04), distance=0.38, azimuth=115, elevation=-12)
                tp = trial.TrialParams(open_cfg=best[1], flex_joints=("thumb_cmc_pitch", "index_mcp_pitch"), approach_dir=(0, 0, -1.0), pregrasp_dist=0.05, press_force=a.press)
                rr = sim.run(best[0], pos, quat, tp, rec_)
                rec_.save(os.path.join(a.out, f"tip_pinch_{a.hand}{'_press' if a.press else ''}_{oid}_{rr['outcome']}.mp4"), caption_fn=lambda ph: f"{oid} tip pinch (thumb+index) -> {rr['outcome']} | {ph}")
                rec_.close()
    json.dump(summary, open(os.path.join(a.out, f"tip_pinch_{a.hand}{'_press' if a.press else ''}.json"), "w"), indent=1)
    print({k: v for k, v in summary.items() if k != "objects"})


if __name__ == "__main__":
    main()
