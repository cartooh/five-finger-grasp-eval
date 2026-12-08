# SPDX-License-Identifier: Apache-2.0
"""Side-by-side comparison of planners / improvement variants with the same metrics.

    python l10_eval/scripts/compare_variants.py --run <run> --tag all \
        --planners diffusion diffusion-filter diffusion-retreat-filter --out <run>/compare_filter.md
"""
import argparse
import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from summarize import finger_group, load, rate  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="all")
    ap.add_argument("--tags", nargs="*", default=None, help="compare tags instead of planners (one planner)")
    ap.add_argument("--planners", nargs="+", default=["diffusion"])
    ap.add_argument("--top-k", type=int, default=100)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="Comparison")
    a = ap.parse_args()
    variants = [(a.tag, p) for p in a.planners] if not a.tags else [(t, a.planners[0]) for t in a.tags]
    names = [v[1] if not a.tags else v[0] for v in variants]
    data = [load(a.run, t, p, a.top_k) for t, p in variants]
    keys = list(dict.fromkeys(k for d in data for k in d))
    lines = [f"# {a.title}\n", f"top-{a.top_k} candidates per scene, seeds pooled. Cells: " + " / ".join(names) + ".\n",
             "| object | condition | candidates per scene | top-1 (successes/seeds) | top-10 | top-100 | grasp types | table collision | dropped |",
             "|---|---|---|---|---|---|---|---|---|"]
    tot = [collections.Counter() for _ in variants]
    for k in keys:
        cells = collections.defaultdict(list)
        for i, d in enumerate(data):
            seeds = d.get(k)
            if not seeds:
                for c in ("n", "top1", "top10", "top100", "types", "table", "dropped"):
                    cells[c].append("-")
                continue
            allt = [t for s in seeds for t in s]
            succ = [t for t in allt if t["success"]]
            oc = collections.Counter(t["outcome"] for t in allt)
            cells["n"].append(f"{len(allt) / len(seeds):.0f}")
            cells["top1"].append(f"{sum(bool(s) and s[0]['success'] for s in seeds)}/{len(seeds)}")
            t10 = [t for s in seeds for t in s[:10]]
            cells["top10"].append(rate(sum(t["success"] for t in t10), len(t10)))
            cells["top100"].append(rate(len(succ), len(allt)))
            cells["types"].append(str(len({(t["main_part"], t["approach"], finger_group(t["finger_class"])) for t in succ})))
            cells["table"].append(rate(oc.get("table_collision", 0), len(allt)))
            cells["dropped"].append(rate(oc.get("dropped", 0), len(allt)))
            tot[i]["top1"] += sum(bool(s) and s[0]["success"] for s in seeds)
            tot[i]["scenes"] += len(seeds)
            tot[i]["t10"] += sum(t["success"] for t in t10)
            tot[i]["n10"] += len(t10)
            tot[i]["succ"] += len(succ)
            tot[i]["n"] += len(allt)
            tot[i]["objects_with_success"] += int(len(succ) > 0)
        lines.append(f"| {k[0]} | {k[1]} | " + " | ".join(" / ".join(cells[c]) for c in ("n", "top1", "top10", "top100", "types", "table", "dropped")) + " |")
    lines.append("\n## Totals over all objects and conditions\n")
    lines.append("| variant | top-1 | top-10 | top-100 | simulated candidates | object-conditions with >= 1 success |")
    lines.append("|---|---|---|---|---|---|")
    for n, t in zip(names, tot):
        lines.append(f"| {n} | {t['top1']}/{t['scenes']} ({rate(t['top1'], t['scenes'])}) | {rate(t['t10'], t['n10'])} | "
                     f"{rate(t['succ'], t['n'])} | {t['n']} | {t['objects_with_success']}/{len(keys)} |")
    with open(a.out, "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines[-len(names) - 3:]))


if __name__ == "__main__":
    main()
