# SPDX-License-Identifier: Apache-2.0
"""Offline comparison of ranking rules, using trials that were already simulated.

Needs a run where every generated candidate was simulated (run_eval.py --top-k 400) and
make_filtered_grasps.py was run (its `original_rank` gives the screened subset).  No new
simulation: each rule only reorders the screened candidates and the recorded outcomes are
read back.

Rules
  confidence          discriminator confidence, no screening (baseline)
  screen              geometric screening, then confidence
  screen+top<w>       screening, then confidence + w * max(0, -approach_z)   (bonus for approaching from above)
  screen+roundrobin   screening, then take turns between approach classes top / oblique / side, each by confidence

    python l10_eval/scripts/rerank_offline.py --run <run> [--objects mug bottle ...] --out <run>/rerank.md
"""
import argparse
import collections
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from summarize import finger_group, main_part, rate  # noqa: E402


def order(rule, trials, keep):
    idx = list(range(len(trials))) if rule == "confidence" else list(keep)
    if rule in ("confidence", "screen"):
        return idx
    if rule.startswith("screen+top"):
        w = float(rule[len("screen+top"):])
        return sorted(idx, key=lambda i: -(trials[i]["confidence"] + w * max(0.0, -trials[i]["approach_z"])))
    if rule == "screen+roundrobin":
        q = {c: [i for i in idx if trials[i]["approach"] == c] for c in ("top", "oblique", "side")}
        out = []
        while any(q.values()):
            for c in ("top", "oblique", "side"):
                if q[c]:
                    out.append(q[c].pop(0))
        return out + [i for i in idx if trials[i]["approach"] == "below"]
    raise ValueError(rule)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="all")
    ap.add_argument("--planner", default="diffusion")
    ap.add_argument("--objects", nargs="*", default=None)
    ap.add_argument("--rules", nargs="*", default=["confidence", "screen", "screen+top0.1", "screen+top0.3", "screen+top1.0", "screen+roundrobin"])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    scenes = []
    for f in sorted(glob.glob(os.path.join(a.run, "trials", f"*_{a.planner}__{a.tag}_*.json"))):
        d = json.load(open(f))
        if a.objects and d["object"] not in a.objects:
            continue
        stem = os.path.basename(f).split("__")[0]
        g = np.load(os.path.join(a.run, "grasps", stem.replace(f"_{a.planner}", f"_{a.planner}-filter") + ".npz"))
        for t in d["trials"]:
            t["main_part"] = main_part(t)
        scenes.append((d["object"], d["condition"], d["trials"], [int(i) for i in g["original_rank"] if i < len(d["trials"])]))
    objs = list(dict.fromkeys(s[0] for s in scenes))
    L = [f"# Ranking rules compared offline ({a.planner}, tag `{a.tag}`)\n",
         f"Objects: {', '.join(objs)}. {len(scenes)} scenes (seeds x clouds). Outcomes are read from the trials of all generated candidates; nothing is re-simulated.\n",
         "| rule | top-1 | top-10 | top-100 | candidates in top-100 per scene | grasp types (sum over object x cloud) | top-approach share of top-100 | top-approach successes in top-100 |",
         "|---|---|---|---|---|---|---|---|"]
    per_obj = collections.defaultdict(dict)
    for rule in a.rules:
        c = collections.Counter()
        types = collections.defaultdict(set)
        po = collections.defaultdict(collections.Counter)
        for obj, cond, trials, keep in scenes:
            o = order(rule, trials, keep)
            t100 = [trials[i] for i in o[:100]]
            c["scenes"] += 1
            c["top1"] += int(bool(t100) and t100[0]["success"])
            c["s10"] += sum(t["success"] for t in t100[:10]); c["n10"] += len(t100[:10])
            c["s100"] += sum(t["success"] for t in t100); c["n100"] += len(t100)
            c["top_n"] += sum(t["approach"] == "top" for t in t100)
            c["top_s"] += sum(t["approach"] == "top" and t["success"] for t in t100)
            for t in t100:
                if t["success"]:
                    types[(obj, cond)].add((t["main_part"], t["approach"], finger_group(t["finger_class"])))
            p = po[obj]
            p["scenes"] += 1; p["top1"] += int(bool(t100) and t100[0]["success"])
            p["s10"] += sum(t["success"] for t in t100[:10]); p["n10"] += len(t100[:10])
            p["s100"] += sum(t["success"] for t in t100); p["n100"] += len(t100)
            p["top_n"] += sum(t["approach"] == "top" for t in t100); p["top_s"] += sum(t["approach"] == "top" and t["success"] for t in t100)
        L.append(f"| {rule} | {c['top1']}/{c['scenes']} ({rate(c['top1'], c['scenes'])}) | {rate(c['s10'], c['n10'])} | {rate(c['s100'], c['n100'])} | "
                 f"{c['n100'] / c['scenes']:.0f} | {sum(len(v) for v in types.values())} | {rate(c['top_n'], c['n100'])} | {c['top_s']} |")
        for o_, p in po.items():
            per_obj[o_][rule] = p
    L += ["\n## Per object (seeds and clouds pooled): top-1, top-10, top-100, top-approach candidates / successes in the top-100\n",
          "| object | " + " | ".join(a.rules) + " |", "|---|" + "---|" * len(a.rules)]
    for o_ in objs:
        L.append(f"| {o_} | " + " | ".join(
            f"{p['top1']}/{p['scenes']}, {rate(p['s10'], p['n10'])}, {rate(p['s100'], p['n100'])}, {p['top_n']}/{p['top_s']}" for p in (per_obj[o_][r] for r in a.rules)) + " |")
    open(a.out, "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
