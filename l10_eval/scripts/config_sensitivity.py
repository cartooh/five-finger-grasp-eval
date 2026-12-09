# SPDX-License-Identifier: Apache-2.0
"""Tables for the open-pose sensitivity study (same scenes, several gripper configs).

Reads the trial files of several runs, restricted to the given objects and seeds, and prints
Markdown tables (per object and overall): collision-free fraction of all generated candidates,
top-1 / top-10 / top-100 success for the confidence ranking and for the geometrically screened
ranking, with counts.

    python l10_eval/scripts/config_sensitivity.py \
        --runs "V6=l10_eval/results/2026-12-09_base" "L20lite=l10_eval/results/2026-12-09_l20lite" ... \
        --objects mug flat_cup bottle can teapot nist_bolt_m16 --seeds 0

A run may be spread over several folders (e.g. seed 0 in one, seeds 1-2 in another): join them with "+",
``"L20lite roll 0.5=<run a>+<run b>"``.

Optional sections (all use the run labels given in --runs):

  --side "row label:V6 label:L20lite label" ...   the two hands side by side, one row per open-pose setting
  --compare "variant label:baseline label" ...    scene-level comparison.  The unit is the scene
        (object, seed, cloud condition).  Per scene: lift rate of the screened top-100 (or of all generated
        candidates), then the paired difference variant - baseline.  Reported: mean difference with a
        percentile bootstrap interval over scenes (10000 resamples, fixed random seed), the same with whole
        objects resampled (scenes of one object are not independent), and an exact two-sided sign test.
  --seed-spread "label" ...                       per (object, condition): the rate for every seed, and how far
        seeds differ from each other (scene-level seed spread) for comparison with the differences above
  --per-scene                                     with --compare: also print the per-scene table
"""
import argparse
import glob
import itertools
import json
import math
import os
import random

COLLISION = ("table_collision", "object_collision")


def load(run, planner, objects, seeds, tag="all"):
    """{(object, seed, condition): trial list in rank order}"""
    out = {}
    for folder in run.split("+"):
        for f in sorted(glob.glob(os.path.join(folder, "trials", f"*_{planner}__{tag}_*.json"))):
            d = json.load(open(f))
            if d["planner"] != planner or d["object"] not in objects or d["seed"] not in seeds:
                continue
            key = (d["object"], d["seed"], d["condition"])
            if key in out:
                raise SystemExit(f"scene {key} ({planner}) appears twice in {run}")
            out[key] = d["trials"]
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


METRICS = {  # name: (which candidate list, how many from the top, what counts)
    "scr100": ("scr", 100, lambda t: bool(t["success"])),
    "scr100strict": ("scr", 100, strict),
    "gen": ("raw", None, lambda t: bool(t["success"])),
}
METRIC_TEXT = {"scr100": "screened top-100 lift", "scr100strict": "screened top-100 strict", "gen": "lift / generated"}


def scene_counts(data, name, metric, keys):
    """{scene: (successes, tried)} for the scenes of ``keys`` that this run has (tried may be 0)."""
    which, k, ok = METRICS[metric]
    sets = data[name][0 if which == "raw" else 1]
    return {key: (sum(ok(t) for t in sets[key][:k]), len(sets[key][:k])) for key in keys if key in sets}


def bootstrap(groups, n_boot=10000, seed=0):
    """Percentile 95% interval of the mean of all values when the groups (lists of values) are resampled."""
    rng = random.Random(seed)
    means = []
    for _ in range(n_boot):
        pick = [v for g in rng.choices(groups, k=len(groups)) for v in g]
        means.append(sum(pick) / len(pick))
    means.sort()
    return means[int(0.025 * n_boot)], means[int(0.975 * n_boot) - 1]


def sign_test(diffs):
    """(positive, negative, ties, exact two-sided binomial p with ties dropped)"""
    pos, neg = sum(d > 0 for d in diffs), sum(d < 0 for d in diffs)
    n = pos + neg
    p = 1.0 if n == 0 else min(1.0, 2 * sum(math.comb(n, i) for i in range(min(pos, neg) + 1)) / 2 ** n)
    return pos, neg, len(diffs) - n, p


def paired(data, variant, baseline, metric, keys):
    """Per-scene paired differences (percentage points); scenes where either run tried nothing are left out."""
    cv, cb = scene_counts(data, variant, metric, keys), scene_counts(data, baseline, metric, keys)
    rows, skipped = [], 0
    for key in keys:
        if key not in cv or key not in cb:
            continue
        if cv[key][1] == 0 or cb[key][1] == 0:
            skipped += 1
            continue
        rb, rv = 100.0 * cb[key][0] / cb[key][1], 100.0 * cv[key][0] / cv[key][1]
        rows.append((key, cb[key], cv[key], rv - rb))
    return rows, skipped


def compare_line(data, variant, baseline, metric, keys):
    rows, skipped = paired(data, variant, baseline, metric, keys)
    if not rows:
        return f"| {variant} - {baseline} | {METRIC_TEXT[metric]} | 0 |" + " - |" * 7
    d = [r[3] for r in rows]
    lo, hi = bootstrap([[x] for x in d])
    by_obj = {}
    for r in rows:
        by_obj.setdefault(r[0][0], []).append(r[3])
    olo, ohi = bootstrap(list(by_obj.values()))
    pos, neg, tie, p = sign_test(d)
    mb = sum(100.0 * r[1][0] / r[1][1] for r in rows) / len(rows)
    mv = sum(100.0 * r[2][0] / r[2][1] for r in rows) / len(rows)
    return (f"| {variant} - {baseline} | {METRIC_TEXT[metric]} | {len(rows)}{f' ({skipped} left out)' if skipped else ''} "
            f"| {mb:.1f} | {mv:.1f} | {sum(d) / len(d):+.1f} | [{lo:+.1f}, {hi:+.1f}] | [{olo:+.1f}, {ohi:+.1f}] ({len(by_obj)} objects) "
            f"| {neg} down / {pos} up / {tie} tie | {f'{p:.4f}' if p >= 0.0001 else '< 0.0001'} |")


COMPARE_HEAD = ("| comparison | metric | scenes | baseline, mean of scene rates [%] | variant, mean of scene rates [%] "
                "| mean paired difference [points] | 95% bootstrap over scenes | 95% bootstrap over objects | sign of the difference | sign test p (two-sided) |\n"
                "|---|---|---|---|---|---|---|---|---|---|")


def seed_spread(data, name, metric, objects, seeds, conditions):
    """Table of per-seed scene rates and a one-line summary of between-seed differences (same object and condition)."""
    keys = [(o, s, c) for o in objects for s in seeds for c in conditions]
    cnt = scene_counts(data, name, metric, keys)
    lines = [f"| object | condition | " + " | ".join(f"seed {s}" for s in seeds) + " | max - min [points] |",
             "|---|---|" + "---|" * (len(seeds) + 1)]
    gaps, ranges = [], []
    for o in objects:
        for c in conditions:
            rate = {s: 100.0 * cnt[(o, s, c)][0] / cnt[(o, s, c)][1] for s in seeds if (o, s, c) in cnt and cnt[(o, s, c)][1]}
            cells = [f"{cnt[(o, s, c)][0]}/{cnt[(o, s, c)][1]} ({rate[s]:.0f}%)" if s in rate else "-" for s in seeds]
            gaps += [abs(rate[x] - rate[y]) for x, y in itertools.combinations(sorted(rate), 2)]
            rng = max(rate.values()) - min(rate.values()) if len(rate) > 1 else None
            if rng is not None:
                ranges.append(rng)
            lines.append(f"| {o} | {c} | " + " | ".join(cells) + f" | {'-' if rng is None else f'{rng:.0f}'} |")
    summary = "no scene has two seeds"
    if gaps:
        gaps.sort()
        summary = (f"{name}, {METRIC_TEXT[metric]}: |difference| between two seeds of the same object and condition, "
                   f"{len(gaps)} pairs: mean {sum(gaps) / len(gaps):.1f}, median {gaps[len(gaps) // 2]:.1f}, max {gaps[-1]:.1f} points; "
                   f"max - min over seeds, {len(ranges)} cells: mean {sum(ranges) / len(ranges):.1f}, max {max(ranges):.1f} points")
    return lines, summary


def side_cells(data, name, keys):
    raw, scr = ([d[k] for k in keys if k in d] for d in data[name])
    allc = [t for s in raw for t in s]
    top = [t for s in scr for t in s[:100]]
    one = [t for s in scr for t in s[:1]]
    return [f"{len(raw)}", frac(sum(t["outcome"] not in COLLISION for t in allc), len(allc), True),
            frac(sum(t["success"] for t in allc), len(allc), True), frac(sum(t["success"] for t in one), len(one), True),
            frac(sum(t["success"] for t in top), len(top), True), frac(sum(strict(t) for t in top), len(top), True)]


SIDE_NAMES = ["scenes", "collision-free / generated", "lift / generated", "scr top-1", "scr top-100 lift", "scr top-100 strict"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True, help="label=run folder")
    ap.add_argument("--objects", nargs="+", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[0])
    ap.add_argument("--conditions", nargs="+", default=["full", "single"])
    ap.add_argument("--by-condition", action="store_true", help="also print one table per point-cloud condition")
    ap.add_argument("--side", nargs="+", default=[], help='"row label:V6 run label:L20lite run label"')
    ap.add_argument("--compare", nargs="+", default=[], help='"variant run label:baseline run label" (scene-level paired comparison)')
    ap.add_argument("--metrics", nargs="+", default=["scr100", "gen"], choices=list(METRICS), help="metrics of the scene-level sections")
    ap.add_argument("--seed-spread", nargs="+", default=[], help="run labels for the between-seed table")
    ap.add_argument("--per-scene", action="store_true", help="with --compare: print the per-scene rates too")
    ap.add_argument("--no-tables", action="store_true", help="skip the per-object / overall tables")
    a = ap.parse_args()
    runs = [r.split("=", 1) for r in a.runs]
    data = {n: (load(p, "diffusion", a.objects, a.seeds), load(p, "diffusion-filter", a.objects, a.seeds)) for n, p in runs}
    scenes = [(o, s, c) for o in a.objects for s in a.seeds for c in a.conditions]
    if a.side:
        print(f"\n### side by side ({len(scenes)} scenes requested)\n")
        print("| open pose | " + " | ".join(f"V6 {n} | L20lite {n}" for n in SIDE_NAMES) + " |\n|---|" + "---|" * (2 * len(SIDE_NAMES)))
        for spec in a.side:
            label, v6, l20 = spec.split(":")
            cells = [c for pair in zip(side_cells(data, v6, scenes), side_cells(data, l20, scenes)) for c in pair]
            print(f"| {label} | " + " | ".join(cells) + " |")
    if a.compare:
        print(f"\n### scene-level paired comparison (unit: scene; {len(scenes)} scenes requested)\n\n{COMPARE_HEAD}")
        for spec in a.compare:
            variant, baseline = spec.split(":")
            for m in a.metrics:
                print(compare_line(data, variant, baseline, m, scenes))
        if a.per_scene:
            for m in a.metrics:
                names = list(dict.fromkeys(n for spec in a.compare for n in reversed(spec.split(":"))))
                print(f"\n### per scene: {METRIC_TEXT[m]}\n\n| object | seed | condition | " + " | ".join(names) + " |\n|---|---|---|" + "---|" * len(names))
                cnt = {n: scene_counts(data, n, m, scenes) for n in names}
                for key in scenes:
                    cells = [f"{cnt[n][key][0]}/{cnt[n][key][1]} ({100.0 * cnt[n][key][0] / cnt[n][key][1]:.0f}%)" if key in cnt[n] and cnt[n][key][1] else
                             ("0/0 (-)" if key in cnt[n] else "-") for n in names]
                    if any(c != "-" for c in cells):
                        print(f"| {key[0]} | {key[1]} | {key[2]} | " + " | ".join(cells) + " |")
    for name in a.seed_spread:
        for m in a.metrics:
            lines, summary = seed_spread(data, name, m, a.objects, a.seeds, a.conditions)
            print(f"\n### seed spread: {name}, {METRIC_TEXT[m]}\n\n" + "\n".join(lines) + f"\n\n{summary}")
    if a.no_tables:
        return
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
