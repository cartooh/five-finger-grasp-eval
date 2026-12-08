# SPDX-License-Identifier: Apache-2.0
"""Aggregate trial files into tables (Markdown + CSV).

    python l10_eval/scripts/summarize.py --run l10_eval/results/<run> --tag base [--planner diffusion]

Writes <run>/summary_<tag>_<planner>.md and .csv, and <run>/variation_<tag>_<planner>.csv.

Definitions (all rates are over the listed candidates, pooled over seeds):
  top-1 / top-10 / top-100 : lift success among the 1 / 10 / 100 most confident candidates
  shake / tilt / part      : among lift successes, fraction that also survive the shake,
                             keep tilt < 30 deg, and touch mostly the part they aimed at
  grasp types              : number of distinct (contact part, approach, finger class)
                             combinations among the successes = variety of what works
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import os

OUTCOMES = ["success", "table_collision", "object_collision", "no_contact", "dropped", "sim_error"]
APPROACHES = ["top", "oblique", "side", "below"]
FINGER_GROUPS = ["pinch (thumb+1)", "3-finger", "4-5 finger", "no-thumb hook", "other"]


def finger_group(fc: str) -> str:
    if fc.startswith("thumb+"):
        return "pinch (thumb+1)"
    if fc.startswith("3-finger"):
        return "3-finger"
    if fc.startswith("4-finger") or fc.startswith("5-finger"):
        return "4-5 finger"
    if fc.startswith("no-thumb hook"):
        return "no-thumb hook"
    return "other"


def main_part(t):
    """Part carrying most of the finger contact force (fingers only, palm excluded)."""
    acc = collections.Counter()
    for finger, parts in (t.get("contact_parts") or {}).items():
        if finger == "palm":
            continue
        for p, f in parts.items():
            acc[p] += f
    return acc.most_common(1)[0][0] if acc else None


def load(run, tag, planner, top_k=100):
    out = collections.defaultdict(list)  # (object, condition) -> list of trial lists (one per seed)
    for f in sorted(glob.glob(os.path.join(run, "trials", f"*_{planner}__{tag}_*.json"))):
        d = json.load(open(f))
        if d["planner"] != planner or d["tag"] != tag:
            continue
        trials = d["trials"][:top_k]
        for t in trials:
            t["seed"] = d["seed"]
            t["main_part"] = main_part(t)
        out[(d["object"], d["condition"])].append(trials)
    return out


def rate(n, d):
    return f"{100.0 * n / d:.0f}%" if d else "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="base")
    ap.add_argument("--planner", default="diffusion")
    ap.add_argument("--top-k", type=int, default=100, help="use only the k most confident candidates of each file")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    data = load(a.run, a.tag, a.planner, a.top_k)
    if not data:
        raise SystemExit("no trial files found")
    objs = list(dict.fromkeys(k[0] for k in data))
    conds = list(dict.fromkeys(k[1] for k in data))
    rows, var_rows = [], []
    for o in objs:
        for c in conds:
            seeds = data.get((o, c))
            if not seeds:
                continue
            allt = [t for s in seeds for t in s]
            succ = [t for t in allt if t["success"]]
            oc = collections.Counter(t["outcome"] for t in allt)
            types = {(t["main_part"], t["approach"], finger_group(t["finger_class"])) for t in succ}
            rows.append({
                "object": o, "condition": c, "seeds": len(seeds), "n": len(allt),
                "top1": f"{sum(s[0]['success'] for s in seeds)}/{len(seeds)}",
                "top10": rate(sum(t["success"] for s in seeds for t in s[:10]), sum(len(s[:10]) for s in seeds)),
                "top100": rate(len(succ), len(allt)),
                "n_per_seed": round(len(allt) / len(seeds), 1),
                "shake_ok": rate(sum(bool(t.get("shake_ok")) for t in succ), len(succ)),
                "tilt_ok": rate(sum(bool(t.get("tilt_ok")) for t in succ), len(succ)),
                "part_match": rate(sum(t["main_part"] == t["aimed_part"] for t in succ), len(succ)),
                "grasp_types": len(types),
                **{k: rate(oc.get(k, 0), len(allt)) for k in OUTCOMES[1:5]},
                "n_success": len(succ),
            })
            # variation table: per aimed part x approach: generated / success; finger groups of successes
            parts = sorted({t["aimed_part"] for t in allt} | {t["main_part"] for t in succ if t["main_part"]})
            for p in parts:
                for ap_ in APPROACHES:
                    gen = [t for t in allt if t["aimed_part"] == p and t["approach"] == ap_]
                    ok = [t for t in succ if t["main_part"] == p and t["approach"] == ap_]
                    fg = collections.Counter(finger_group(t["finger_class"]) for t in ok)
                    palm = collections.Counter(t["palm"] for t in ok)
                    clos = collections.Counter(t["closing_axis"] for t in ok)
                    var_rows.append({
                        "object": o, "condition": c, "part": p, "approach": ap_,
                        "generated": len(gen), "feasible": sum(t["outcome"] not in ("table_collision", "object_collision") for t in gen),
                        "success": len(ok), **{g: fg.get(g, 0) for g in FINGER_GROUPS},
                        "palm": " ".join(f"{k}:{v}" for k, v in palm.most_common()),
                        "closing_axis": " ".join(f"{k}:{v}" for k, v in clos.most_common()),
                    })

    stem = os.path.join(a.run, f"summary_{a.tag}_{a.planner}")
    cols = list(rows[0])
    with open(stem + ".csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    vcols = list(var_rows[0])
    with open(os.path.join(a.run, f"variation_{a.tag}_{a.planner}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=vcols)
        w.writeheader()
        w.writerows(var_rows)

    def md_table(rs, cs):
        s = "| " + " | ".join(cs) + " |\n|" + "|".join("---" for _ in cs) + "|\n"
        for r in rs:
            s += "| " + " | ".join(str(r[c]) for c in cs) + " |\n"
        return s

    with open(stem + ".md", "w") as f:
        f.write(f"# Summary: tag `{a.tag}`, planner `{a.planner}`\n\n")
        f.write("Rates pool the seeds. top-1 is given as successes/seeds.\n\n## Success\n\n")
        f.write(md_table(rows, ["object", "condition", "seeds", "top1", "top10", "top100", "grasp_types", "shake_ok", "tilt_ok", "part_match"]))
        f.write("\n## Failure breakdown (share of the top-100 candidates)\n\n")
        f.write(md_table(rows, ["object", "condition", "top100", "table_collision", "object_collision", "no_contact", "dropped"]))
        f.write("\n## Grasp variation (per aimed part and approach direction)\n\n")
        f.write("`generated` counts candidates by the part they aim at; `success` counts successes by the part "
                "the fingers actually hold. Finger-group columns split the successes.\n\n")
        f.write(md_table(var_rows, vcols))
        f.write("\n## Missing grasp types\n\n")
        f.write("Combinations (object, part, approach) with no success under any condition.\n\n")
        agg = collections.defaultdict(lambda: [0, 0, 0])
        for r in var_rows:
            k = (r["object"], r["part"], r["approach"])
            agg[k][0] += r["generated"]
            agg[k][1] += r["feasible"]
            agg[k][2] += r["success"]
        f.write("| object | part | approach | generated | collision-free | reason |\n|---|---|---|---|---|---|\n")
        for (o, p, ap_), (g, fe, s_) in agg.items():
            if s_ == 0 and ap_ != "below":
                reason = "never generated" if g == 0 else ("generated, all collide" if fe == 0 else "generated, none holds")
                f.write(f"| {o} | {p} | {ap_} | {g} | {fe} | {reason} |\n")
    if not a.quiet:
        print(open(stem + ".md").read()[:6000])


if __name__ == "__main__":
    main()
