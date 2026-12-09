# SPDX-License-Identifier: Apache-2.0
"""Videos of how generated candidates fail after reaching the object, one per (object, category).

Categories (all from candidates that passed the static collision check):
  no_contact     the hand closes without holding the object
  not_lifted     fingers touch, the object stays on the table
  slipped        lifted, then slips out during the lift
  shake_fail     lifted, falls during the shake
  tilt_fail      held through the shake, but tilted 30 deg or more
For each object and category the highest-ranked such candidate is rendered (seeds and
conditions in file order).  Also writes one concatenated video per category and a manifest
with the recorded and re-rendered category of every video.

    MUJOCO_GL=egl python l10_eval/scripts/render_failure_cases.py --run <run> --tag all --out <run>/videos_unstable
"""
import argparse
import glob
import json
import os
import sys

import imageio.v3 as iio
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import hand as H, objects, render, scene, trial  # noqa: E402

CATS = ["no_contact", "not_lifted", "slipped", "shake_fail", "tilt_fail"]


def category(t):
    o = t["outcome"]
    if o == "no_contact":
        return o
    if o == "dropped":
        return "slipped" if "slip" in (t.get("detail") or "") else "not_lifted"
    if o == "success":
        if not t.get("shake_ok"):
            return "shake_fail"
        if not t.get("tilt_ok"):
            return "tilt_fail"
        return "stable"
    return o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="all")
    ap.add_argument("--planner", default="diffusion")
    ap.add_argument("--objects", nargs="*", default=None)
    ap.add_argument("--cats", nargs="*", default=CATS)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    hand = H.load_hand()
    cfg = objects.load_config()
    done, manifest, clips = set(), [], {c: [] for c in a.cats}
    for tf in sorted(glob.glob(os.path.join(a.run, "trials", f"*_{a.planner}__{a.tag}_*.json"))):
        d = json.load(open(tf))
        oid = d["object"]
        if a.objects and oid not in a.objects:
            continue
        picks = {}
        for t in d["trials"]:
            c = category(t)
            if c in a.cats and (oid, c) not in done and c not in picks:
                picks[c] = t
        if not picks:
            continue
        stem = os.path.basename(tf).split("__")[0]
        g = np.load(os.path.join(a.run, "grasps", stem + ".npz"))
        p = d["params"]
        hp = H.HandParams(**{k: (tuple(v) if isinstance(v, list) else v) for k, v in p["sim"]["hand"].items()})
        sp = scene.SimParams(**{**{k: v for k, v in p["sim"].items() if k != "hand"}, "hand": hp})
        tpd = dict(p["trial"])
        tpd["flex_joints"] = tuple(tpd["flex_joints"])
        tp = trial.TrialParams(**tpd)
        obj = objects.load_prepared(oid, cfg)
        sim = trial.GraspSim(obj, hand, sp)
        pos, quat = g["obj_pose"][:3], g["obj_pose"][3:]
        size = float(np.ptp(obj["points"], axis=0).max())
        for c, t in picks.items():
            done.add((oid, c))
            rec = render.Recorder(sim.m, lookat=(float(pos[0]), float(pos[1]), 0.07), distance=0.42 + 1.2 * size, azimuth=135, elevation=-18)
            r = sim.run(g["grasps"][t["rank"]], pos, quat, tp, rec)
            rc = category(r)
            name = f"{c}__{stem}_rank{t['rank']:03d}.mp4"
            cap = f"{oid} | {c} | rank {t['rank']} | tilt {r.get('tilt_deg')} deg"
            frames = list(rec.frames)
            rec.save(os.path.join(a.out, c, name), caption_fn=lambda ph, cap=cap: f"{cap} | {ph}")
            rec.close()
            clips[c].append(os.path.join(a.out, c, name))
            manifest.append({"video": f"{c}/{name}", "object": oid, "trial_file": os.path.basename(tf), "rank": t["rank"], "recorded": c, "rendered": rc,
                             "tilt_deg": r.get("tilt_deg")})
            print(f"{name}: recorded={c} rendered={rc}", flush=True)
            del frames
    for c, files in clips.items():
        if files:
            fr = np.concatenate([iio.imread(f) for f in files])
            iio.imwrite(os.path.join(a.out, f"all_{c}.mp4"), fr, fps=30)
    json.dump(manifest, open(os.path.join(a.out, "manifest.json"), "w"), indent=1)
    print(sum(m["recorded"] == m["rendered"] for m in manifest), "/", len(manifest), "videos reproduce the recorded category")


if __name__ == "__main__":
    main()
