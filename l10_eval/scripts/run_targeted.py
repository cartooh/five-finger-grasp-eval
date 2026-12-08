# SPDX-License-Identifier: Apache-2.0
"""Analysis 3: for grips that are missing, separate "not generated" from "not possible".

For every target in configs/targeted_grasps.yaml:
  1. count how often the grip appears among the generated candidates of each planner
     (pose-based: approach class and aimed part), how many of those are collision-free,
     and how many succeed with the requested fingers;
  2. place the fingers directly (inverse kinematics, static collision, lift simulation)
     to see whether the hand mechanism can do it at all.

    python l10_eval/scripts/run_targeted.py --run l10_eval/results/<run> --planners diffusion moe_topandside
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from place_fingers import solve_and_test  # noqa: E402
from summarize import main_part  # noqa: E402

THUMB_AWAY = {"thumb_cmc_yaw": 0.0, "thumb_cmc_roll": 0.0, "thumb_cmc_pitch": 0.0}


def finger_match(fc: str, wanted) -> bool:
    if not wanted:
        return True
    return any((w == "hook" and fc.startswith("no-thumb hook")) or (w != "hook" and w in fc) for w in wanted)


def count_candidates(run, tag, planner, obj, q):
    n = dict(generated=0, pose_match=0, collision_free=0, success=0, success_with_fingers=0)
    files = glob.glob(os.path.join(run, "trials", f"{obj}_seed*_full_{planner}__{tag}_*.json"))
    for f in files:
        for t in json.load(open(f))["trials"]:
            n["generated"] += 1
            if "approach" in q and t["approach"] not in q["approach"]:
                continue
            aimed = t["aimed_part"] in q["parts"]
            touched = t.get("success") and main_part(t) in q["parts"]
            if not (aimed or touched):
                continue
            n["pose_match"] += 1
            if t["outcome"] not in ("table_collision", "object_collision"):
                n["collision_free"] += 1
            if t["success"]:
                n["success"] += 1
                if touched and finger_match(t["finger_class"], q.get("fingers")):
                    n["success_with_fingers"] += 1
    return n if files else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="all")
    ap.add_argument("--planners", nargs="+", default=["diffusion"])
    ap.add_argument("--config", default=os.path.join(HERE, "..", "configs", "targeted_grasps.yaml"))
    ap.add_argument("--videos", action="store_true")
    ap.add_argument("--only", default=None)
    a = ap.parse_args()
    cfg = yaml.safe_load(open(a.config))["targets"]
    out_dir = os.path.join(a.run, "targeted")
    os.makedirs(out_dir, exist_ok=True)
    md = ["# Analysis 3: targeted check of missing grips\n",
          "`generated`: candidates of all seeds (full point cloud). `pose match`: approach class and aimed part match the grip. "
          "`success, fingers`: lifted with the requested finger group on the requested part.\n"]
    results = {}
    for name, t in cfg.items():
        if a.only and a.only not in name:
            continue
        md += [f"\n## {t['title']}\n", "Generated candidates:\n", "| planner | generated | pose match | collision-free | success | success, fingers |", "|---|---|---|---|---|---|"]
        results[name] = {"candidates": {}, "placement": {}}
        for p in a.planners:
            n = count_candidates(a.run, a.tag, p, t["object"], t["query"])
            results[name]["candidates"][p] = n
            md.append(f"| {p} | " + (" | ".join(str(v) for v in n.values()) if n else "not evaluated | | | |") + " |")
        md += ["\nDirect finger placement (IK + static check + lift):\n",
               "| placement | IK (solutions / starts) | pad error mm | normal error deg | static penetration, pre-opened hand (table / object) mm | approach used | "
               "lift outcome | fingers in contact | tilt deg | shake ok | verdict |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        for vname, v in t["variants"].items():
            spec = {"object": t["object"], "contacts": v["contacts"]}
            if v.get("rest"):
                spec["rest"] = THUMB_AWAY if v["rest"] == "THUMB_AWAY" else v["rest"]
            for k in ("hook", "curl_others", "min_flex"):
                if v.get(k):
                    spec[k] = v[k]
            vid = os.path.join(out_dir, f"{name}__{vname.replace(' ', '_').replace(',', '').replace('+', '-')}.mp4") if a.videos else None
            r = solve_and_test(spec, vid)
            results[name]["placement"][vname] = r
            s = r.get("sim", {})
            pen = r.get("pen_preopened_mm", {})
            md.append(f"| {vname} | {'ok' if r['ik_ok'] else 'fail'} ({r['ik_solutions']}/{r['ik_starts']}) | {max(r['ik_pos_err_mm'].values())} | {max(r['ik_normal_err_deg'].values())} | "
                      f"{pen.get('table', '-')} / {pen.get('object', '-')} | {r.get('approach_choice', '-')} | {s.get('outcome', '-')} | "
                      f"{'+'.join(s.get('fingers_in_contact', [])) or '-'} | {s.get('tilt_deg', '-')} | {s.get('shake_ok', '-')} | {r['verdict']} |")
            print(md[-1], flush=True)
    json.dump(results, open(os.path.join(out_dir, "targeted.json"), "w"), indent=0, default=str)
    with open(os.path.join(out_dir, "targeted.md"), "w") as f:
        f.write("\n".join(md) + "\n")


if __name__ == "__main__":
    main()
