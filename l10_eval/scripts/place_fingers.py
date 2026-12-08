# SPDX-License-Identifier: Apache-2.0
"""Analysis 4 tool: "put this finger on this point" -> is the grasp reachable, and does it lift?

Input (JSON file or --json string), points in the object's canonical frame (the frame of
``visual.obj``, metres):

    {"object": "mug",
     "contacts": [{"finger": "thumb", "point": [x, y, z]},
                  {"finger": "index", "point": [x, y, z], "normal": [nx, ny, nz]}],
     "rest": {"thumb_cmc_yaw": 0.0},          # optional pose of the fingers that are not placed
     "approach": "auto"}                       # or a world direction [dx, dy, dz]

``normal`` (outward surface normal) defaults to the normal of the nearest surface sample.
Steps: (1) inverse kinematics (hand pose + actuated joints, mimic joints coupled),
(2) static collision check against table and object, (3) simulated closing and lift with
only the placed fingers closing.

    python l10_eval/scripts/place_fingers.py --spec spec.json [--video out.mp4] [--out result.json]
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import describe, hand as H, ik, objects, scene, trial  # noqa: E402

PREOPEN = {"thumb_cmc_pitch": 0.12, "index_mcp_pitch": 0.3, "middle_mcp_pitch": 0.3, "ring_mcp_pitch": 0.3, "pinky_mcp_pitch": 0.3}


def solve_and_test(spec: dict, video: str | None = None, sp: scene.SimParams | None = None,
                   tp_overrides: dict | None = None, n_starts: int = 48) -> dict:
    hand = H.load_hand()
    obj = objects.load_prepared(spec["object"])
    sp = sp or scene.SimParams()
    yaw = float(spec.get("object_yaw", 0.0))
    pos, quat = scene.settle_object(obj, sp, yaw=yaw)
    Ro = describe._quat_to_mat(quat)
    tree = cKDTree(obj["points"])
    contacts = []
    for c in spec["contacts"]:
        p = np.array(c["point"], dtype=float)
        dist, idx = tree.query(p)
        n = np.array(c["normal"], dtype=float) if "normal" in c else obj["normals"][idx].astype(float)
        contacts.append({"finger": c["finger"], "phalanx": c.get("phalanx", "distal"), "point": Ro @ p + pos, "normal": Ro @ n,
                         "part": obj["label_names"][int(obj["labels"][idx])], "dist_to_surface_mm": round(float(dist) * 1000, 2)})
    kin = ik.HandKinematics(hand)
    rest = dict(spec.get("rest") or {})
    if spec.get("curl_others"):  # fold the fingers that are not placed out of the way
        for f in ("index", "middle", "ring", "pinky"):
            if f not in [c["finger"] for c in contacts]:
                rest[f + "_mcp_pitch"] = 1.3
    sols = kin.solve(contacts, rest=rest, n_starts=n_starts, seed=int(spec.get("seed", 0)), return_all=True,
                     joint_lo={c["finger"] + "_mcp_pitch": float(spec["min_flex"]) for c in spec["contacts"]} if spec.get("min_flex") else None)
    used = [c["finger"] for c in contacts]
    flex = tuple(j for j in trial.FLEX_JOINTS if any(j.startswith(f) for f in used))
    hook = bool(spec.get("hook"))
    if hook:  # keep the solved finger posture (joints do not back-drive) and just lift
        flex = ()
    sim = trial.GraspSim(obj, hand, sp) if sols[0].success else None

    def open_cfg_of(r):
        oc = dict(r.joints)
        for j in flex:
            oc[j] = max(hand.limits[j][0], r.joints[j] - PREOPEN[j])
        return oc

    # among the kinematic solutions take the one with the least static penetration
    # (hand at the solution vs table, pre-opened hand vs object)
    best = None
    for r in sols:
        if not r.success:
            continue
        pg = sim.static_penetration(r.T, r.joints, pos, quat)
        po = sim.static_penetration(r.T, open_cfg_of(r), pos, quat)
        score = max(pg["table"], po["table"]) + po["object"]
        if best is None or score < best[0]:
            best = (score, r, pg, po)
    res = best[1] if best else sols[0]
    out = {
        "object": spec["object"], "contacts": [{"finger": c["finger"], "part": c["part"], "dist_to_surface_mm": c["dist_to_surface_mm"]} for c in contacts],
        "ik_ok": bool(res.success), "ik_solutions": int(sum(r.success for r in sols)), "ik_starts": n_starts,
        "ik_pos_err_mm": res.pos_err_mm, "ik_normal_err_deg": res.normal_err_deg,
        "joints": res.joints, "T_grasp": np.round(res.T, 5).tolist(),
    }
    out.update(describe.describe(res.T, hand, obj, pos, quat, tree))
    if not res.success:
        out["verdict"] = "unreachable: no hand pose puts the pads on the requested points within 4 mm / 50 deg"
        return out
    open_cfg = open_cfg_of(res)
    pen_grasp, pen_open = best[2], best[3]
    out["pen_at_solution_mm"] = {k: round(v * 1000, 2) for k, v in pen_grasp.items()}
    out["pen_preopened_mm"] = {k: round(v * 1000, 2) for k, v in pen_open.items()}

    # approach direction: first candidate whose straight path (pre-opened hand) stays collision-free
    approach = spec.get("approach", "auto")
    dist = float(spec.get("pregrasp_dist", 0.08))
    if approach == "auto":
        fk = kin.fk(res.T, res.joints)
        mean_n = -np.mean([c["normal"] for c in contacts], axis=0)
        cands = {"grasp +Z": res.T[:3, 2], "against contact normals": mean_n, "world down": np.array([0, 0, -1.0]),
                 "palm normal": res.T[:3, :3] @ describe.palm_normal_in_grasp_frame(hand)}
        for f in used:  # along the finger: needed to thread a finger through a handle
            link = mujoco_axis(kin, res.T, res.joints, f)
            cands[f"along {f} finger"] = link
            cands[f"against {f} finger"] = -link
        chosen, worst_best = None, np.inf
        for name, v in cands.items():
            if np.linalg.norm(v) < 1e-6:
                continue
            v = v / np.linalg.norm(v)
            worst = 0.0
            for s_ in np.linspace(0.0, 1.0, 9):
                p_ = sim.static_penetration(res.T, open_cfg, pos, quat, offset=-(1 - s_) * dist * v)
                worst = max(worst, p_["table"], p_["object"])
            if worst < worst_best:
                chosen, worst_best, best_v = name, worst, v
        out["approach_choice"] = chosen
        out["approach_path_max_pen_mm"] = round(worst_best * 1000, 2)
        approach_v = best_v
    else:
        approach_v = np.array(approach, dtype=float)
        out["approach_choice"] = "given"
    tp = trial.TrialParams(open_cfg=open_cfg, flex_joints=flex, approach_dir=tuple(float(x) for x in approach_v),
                           pregrasp_dist=dist, hook=hook, **(tp_overrides or {}))
    rec = None
    if video:
        from l10eval import render

        rec = render.Recorder(sim.m, lookat=(float(pos[0]), float(pos[1]), 0.10), distance=0.7, azimuth=float(spec.get("camera_azimuth", 135)), elevation=-20)
    r = sim.run(res.T, pos, quat, tp, rec)
    if rec:
        if len(rec.frames) == 1:
            rec.frames, rec.phases = rec.frames * rec.fps, rec.phases * rec.fps
        rec.save(video, caption_fn=lambda ph: f"{spec['object']} {'+'.join(used)} -> {r['outcome']} | {ph}")
        rec.close()
    out["sim"] = r
    out["finger_class"] = describe.finger_class(r.get("fingers_in_contact", []))
    out["verdict"] = {"success": "reachable and lifts", "table_collision": "reachable, but the hand is in the table",
                      "object_collision": "reachable, but the hand intersects the object",
                      "no_contact": "reachable, but the fingers lose the object while closing",
                      "dropped": "reachable, but the object is not held during the lift"}.get(r["outcome"], r["outcome"])
    return out


def mujoco_axis(kin, T, joints, finger):
    """World direction of the distal link's long axis (+Z of the link) for ``finger``."""
    kin.fk(T, joints)
    sid = kin.site[finger]
    return np.asarray(T)[:3, :3] @ kin.d.site_xmat[sid].reshape(3, 3)[:, 2]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", default=None)
    ap.add_argument("--json", default=None)
    ap.add_argument("--video", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    spec = json.load(open(a.spec)) if a.spec else json.loads(a.json)
    out = solve_and_test(spec, a.video)
    txt = json.dumps(out, indent=1)
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        open(a.out, "w").write(txt)
    print(txt)


if __name__ == "__main__":
    main()
