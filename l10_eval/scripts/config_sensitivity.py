# SPDX-License-Identifier: Apache-2.0
"""Tables for the open-pose sensitivity study (same scenes, several gripper configs).

Reads the trial files of several runs, restricted to the given objects and seeds, and prints
Markdown tables (per object and overall): collision-free fraction of all generated candidates,
top-1 / top-10 / top-100 success for the confidence ranking and for the geometrically screened
ranking, with counts.

    python l10_eval/scripts/config_sensitivity.py \
        --runs "V6=l10_eval/results/2026-12-09_base" "L20lite=l10_eval/results/2026-12-09_l20lite" ... \
        --objects mug flat_cup bottle can teapot nist_bolt_m16 --seeds 0
"""
import argparse
import glob
import json
import os

COLLISION = ("table_collision", "object_collision")


def load(run, planner, objects, seeds, tag="all"):
    """{(object, seed, condition): trial list in rank order}"""
    out = {}
    for f in sorted(glob.glob(os.path.join(run, "trials", f"*_{planner}__{tag}_*.json"))):
        d = json.load(open(f))
        if d["planner"] != planner or d["object"] not in objects or d["seed"] not in seeds:
            continue
        out[(d["object"], d["seed"], d["condition"])] = d["trials"]
    return out


def wilson(k, n, z=1.96):
    if n == 0:
        return 0.0, 1.0
    p = k / n
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / (1 + z * z / n)
    return max(0.0, c - h), min(1.0, c + h)


def frac(k, n, ci=False):
    if not n:
        return "0/0 (-)"
    out = f"{k}/{n} ({100.0 * k / n:.0f}%)"
    if ci:
        lo, hi = wilson(k, n)
        out += f" [{100 * lo:.0f}-{100 * hi:.0f}]"
    return out


def strict(t):
    return bool(t["success"]) and bool(t.get("shake_ok")) and bool(t.get("tilt_ok"))


def row(name, raw, scr, keys):
    raw = [raw[k] for k in keys if k in raw]
    scr = [scr[k] for k in keys if k in scr]
    if not raw:
        return f"| {name} |" + " - |" * 11
    allc = [t for s in raw for t in s]
    cells = [frac(sum(t["outcome"] not in COLLISION for t in allc), len(allc), True),
             frac(sum(t["success"] for t in allc), len(allc), True)]
    for sets in (raw, scr):
        if sets is scr:
            cells.append("+".join(str(len(s)) for s in scr) if len(scr) <= 2 else f"{sum(len(s) for s in scr)} / {len(scr)} scenes")
        for k in (1, 10, 100):
            top = [t for s in sets for t in s[:k]]
            cells.append(frac(sum(t["success"] for t in top), len(top), True))
        top = [t for s in sets for t in s[:100]]
        cells.append(frac(sum(strict(t) for t in top), len(top), True))
    return f"| {name} | " + " | ".join(cells) + " |"


HEAD = ("| config | collision-free / generated | lift / generated | conf top-1 | conf top-10 | conf top-100 lift | conf top-100 strict "
        "| screened, simulated | scr top-1 | scr top-10 | scr top-100 lift | scr top-100 strict |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|---|")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True, help="label=run folder")
    ap.add_argument("--objects", nargs="+", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[0])
    ap.add_argument("--conditions", nargs="+", default=["full", "single"])
    ap.add_argument("--by-condition", action="store_true", help="also print one table per point-cloud condition")
    a = ap.parse_args()
    runs = [r.split("=", 1) for r in a.runs]
    data = {n: (load(p, "diffusion", a.objects, a.seeds), load(p, "diffusion-filter", a.objects, a.seeds)) for n, p in runs}
    scenes = [(o, s, c) for o in a.objects for s in a.seeds for c in a.conditions]
    for o in a.objects:
        keys = [k for k in scenes if k[0] == o]
        print(f"\n### {o} ({len(keys)} scenes)\n\n{HEAD}")
        for n, _ in runs:
            print(row(n, *data[n], keys))
    print(f"\n### all objects ({len(scenes)} scenes)\n\n{HEAD}")
    for n, _ in runs:
        print(row(n, *data[n], scenes))
    if a.by_condition:
        for c in a.conditions:
            keys = [k for k in scenes if k[2] == c]
            print(f"\n### all objects, {c} cloud ({len(keys)} scenes)\n\n{HEAD}")
            for n, _ in runs:
                print(row(n, *data[n], keys))


if __name__ == "__main__":
    main()
