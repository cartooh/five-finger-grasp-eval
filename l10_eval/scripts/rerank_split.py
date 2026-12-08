# SPDX-License-Identifier: Apache-2.0
"""Ranking rule with a weight chosen on one part of the data and reported on another.

Rule: geometric screening, then score = confidence + w * max(0, -approach_z) (bonus for
approaching from above).  The data are split by object (alternating in the order of
configs/objects.yaml) and by seed: w is chosen on the tuning objects with the tuning seed
and reported on the other objects with the other seeds.  Selection criterion, fixed
before looking at the report split: highest top-1 success; ties -> more grasp types.
A grasp type here is (part held, approach class, fingers holding after the lift).

    python l10_eval/scripts/rerank_split.py --run <run> --out <run>/rerank_split.md
"""
import argparse
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "src"))
from l10eval import objects, taxonomy  # noqa: E402
from rerank_offline import order  # noqa: E402

WEIGHTS = [0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0]


def metrics(scenes, rule):
    top1 = n = s10 = n10 = s100 = n100 = 0
    types = set()
    for obj, cond, trials, keep in scenes:
        o = order(rule, trials, keep)[:100]
        t = [trials[i] for i in o]
        n += 1
        top1 += int(bool(t) and t[0]["success"])
        s10 += sum(x["success"] for x in t[:10]); n10 += len(t[:10])
        s100 += sum(x["success"] for x in t); n100 += len(t)
        for x in t:
            if x["success"]:
                hf, hp = taxonomy.holding(x)
                types.add((obj, cond, taxonomy.part_label(hp), x["approach"], taxonomy.base_type(hf)))
    lo, hi = taxonomy.wilson(top1, n)
    return dict(top1=top1, n=n, top1_ci=f"{100 * lo:.0f}-{100 * hi:.0f}", top10=s10 / max(n10, 1), top100=s100 / max(n100, 1), types=len(types))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="all")
    ap.add_argument("--planner", default="diffusion")
    ap.add_argument("--tune-seed", type=int, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ids = list(objects.load_config())
    tune_objs = set(ids[0::2])
    tune, test = [], []
    for f in sorted(glob.glob(os.path.join(a.run, "trials", f"*_{a.planner}__{a.tag}_*.json"))):
        d = json.load(open(f))
        stem = os.path.basename(f).split("__")[0]
        g = np.load(os.path.join(a.run, "grasps", stem.replace(f"_{a.planner}", f"_{a.planner}-filter") + ".npz"))
        sc = (d["object"], d["condition"], d["trials"], [int(i) for i in g["original_rank"] if i < len(d["trials"])])
        if d["object"] in tune_objs and d["seed"] == a.tune_seed:
            tune.append(sc)
        elif d["object"] not in tune_objs and d["seed"] != a.tune_seed:
            test.append(sc)
    L = ["# Ranking weight chosen on a tuning split, reported on a held-out split\n",
         f"Tuning: objects {', '.join(sorted(tune_objs, key=ids.index))}; seed {a.tune_seed}; {len(tune)} scenes.",
         f"Report: the other objects; the other seeds; {len(test)} scenes.\n", "## Tuning split\n",
         "| w | top-1 | top-10 | top-100 | grasp types |", "|---|---|---|---|---|"]
    best = None
    for w in WEIGHTS:
        m = metrics(tune, f"screen+top{w}")
        L.append(f"| {w} | {m['top1']}/{m['n']} | {100 * m['top10']:.0f}% | {100 * m['top100']:.0f}% | {m['types']} |")
        if best is None or (m["top1"], m["types"]) > (best[1]["top1"], best[1]["types"]):
            best = (w, m)
    w = best[0]
    L += [f"\nChosen: w = {w}.\n", "## Held-out split\n", "| rule | top-1 [95% CI] | top-10 | top-100 | grasp types |", "|---|---|---|---|---|"]
    for name, rule in (("confidence only", "confidence"), ("screening -> confidence", "screen"), (f"screening -> confidence + {w} x downward", f"screen+top{w}"),
                       ("screening -> confidence + 1.0 x downward (not chosen; for reference)", "screen+top1.0")):
        m = metrics(test, rule)
        L.append(f"| {name} | {m['top1']}/{m['n']} = {100 * m['top1'] / m['n']:.0f}% [{m['top1_ci']}] | {100 * m['top10']:.0f}% | {100 * m['top100']:.0f}% | {m['types']} |")
    open(a.out, "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
