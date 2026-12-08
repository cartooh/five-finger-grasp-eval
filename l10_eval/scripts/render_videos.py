# SPDX-License-Identifier: Apache-2.0
"""Re-run selected trials with a camera and write one video per (object, outcome).

Videos are not committed (only a few samples under l10_eval/docs/sample_videos/);
this script regenerates them from the committed grasp files and trial results.

    MUJOCO_GL=egl python l10_eval/scripts/render_videos.py --run l10_eval/results/<run> --tag base \
        [--condition full] [--seed 0] [--planner diffusion] [--objects can mug] [--per-outcome 1]

Output: <run>/videos/<object>/<stem>__<tag>_rank<r>_<outcome>.mp4 and <run>/videos/manifest_<tag>.json
The manifest stores, for every video, the outcome recorded in the trial file and the outcome
obtained while rendering; ``check_videos.py`` compares them.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import hand as H, objects, render, scene, trial  # noqa: E402

OUTCOMES = ["success", "table_collision", "object_collision", "no_contact", "dropped"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="base")
    ap.add_argument("--condition", default="full")
    ap.add_argument("--planner", default="diffusion")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--objects", nargs="*", default=None)
    ap.add_argument("--per-outcome", type=int, default=1)
    ap.add_argument("--grasps-dir", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    out_root = a.out or os.path.join(a.run, "videos")
    hand = H.load_hand()
    cfg = objects.load_config()
    manifest = []
    for tf in sorted(glob.glob(os.path.join(a.run, "trials", f"*_seed{a.seed}_{a.condition}_{a.planner}__{a.tag}_*.json"))):
        d = json.load(open(tf))
        oid = d["object"]
        if a.objects and oid not in a.objects:
            continue
        stem = os.path.basename(tf).split("__")[0]
        g = np.load(os.path.join(a.grasps_dir or os.path.join(a.run, "grasps"), stem + ".npz"))
        p = d["params"]
        hp = H.HandParams(**{k: (tuple(v) if isinstance(v, list) else v) for k, v in p["sim"]["hand"].items()})
        sp = scene.SimParams(**{**{k: v for k, v in p["sim"].items() if k != "hand"}, "hand": hp})
        tpd = dict(p["trial"])
        tpd["flex_joints"] = tuple(tpd["flex_joints"])
        tp = trial.TrialParams(**tpd)
        sim = trial.GraspSim(objects.load_prepared(oid, cfg), hand, sp)
        pos, quat = g["obj_pose"][:3], g["obj_pose"][3:]
        for oc in OUTCOMES:
            picks = [t for t in d["trials"] if t["outcome"] == oc][: a.per_outcome]
            for t in picks:
                rec = render.Recorder(sim.m, lookat=(float(pos[0]), float(pos[1]), 0.10), distance=0.8, azimuth=135, elevation=-20)
                r = sim.run(g["grasps"][t["rank"]], pos, quat, tp, rec)
                if len(rec.frames) == 1:  # collision cases: hold the still frame for one second
                    rec.frames, rec.phases = rec.frames * rec.fps, rec.phases * rec.fps
                name = f"{stem}__{a.tag}_rank{t['rank']:03d}_{oc}.mp4"
                path = os.path.join(out_root, oid, name)
                cap = (f"{oid} rank {t['rank']} conf {t['confidence']:.3f} -> {r['outcome']}"
                       f" (table pen {r['pen_table_mm']} mm, object pen {r['pen_object_mm']} mm)")
                rec.save(path, caption_fn=lambda ph, cap=cap: f"{cap} | {ph}")
                rec.close()
                manifest.append({
                    "video": os.path.relpath(path, out_root), "trial_file": os.path.basename(tf), "object": oid,
                    "rank": t["rank"], "recorded_outcome": t["outcome"], "rendered_outcome": r["outcome"],
                    "recorded_lift_dz_mm": t.get("lift_dz_mm"), "rendered_lift_dz_mm": r.get("lift_dz_mm"),
                    "recorded_shake_ok": t.get("shake_ok"), "rendered_shake_ok": r.get("shake_ok"),
                })
                print(f"{name}: recorded={t['outcome']} rendered={r['outcome']}", flush=True)
    os.makedirs(out_root, exist_ok=True)
    with open(os.path.join(out_root, f"manifest_{a.tag}.json"), "w") as f:
        json.dump(manifest, f, indent=1)


if __name__ == "__main__":
    main()
