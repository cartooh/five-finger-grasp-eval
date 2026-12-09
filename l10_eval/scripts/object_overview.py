#!/usr/bin/env python
"""One row per object and placement: candidates, lifts, stable grasps, failure kinds,
approach directions, wrist classes and held parts.

Counts every generated candidate (no ranking). "stable" = lifted, survived the shake and
stayed within 30 deg.  Approach, wrist and part are counted over the stable grasps only.

    python scripts/object_overview.py --run <run> [<run2> ...] --hand v6 --out <dir>
"""
import argparse
import collections
import csv
import glob
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
sys.path.insert(0, os.path.dirname(__file__))
from l10eval import hand as H, objects, taxonomy  # noqa: E402
from collect_evidence import DEFAULT_PLACEMENT  # noqa: E402

FAIL = [("table_collision", "机と衝突"), ("object_collision", "物体と衝突"), ("blocked", "接近中に衝突"),
        ("no_contact", "接触なし"), ("not_lifted", "持ち上がらない"), ("dropped", "落とす")]
APPR = {"top": "上", "oblique": "斜め上", "side": "横", "below": "下"}
PALM = {"down": "下", "sideways": "横", "up": "上"}


def top(c, names=None, n=4):
    return " ".join(f"{(names or {}).get(k, k)}:{v}" for k, v in c.most_common(n))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--hand", required=True)
    ap.add_argument("--planners", nargs="+", default=["diffusion", "moe_topandside"])
    ap.add_argument("--tag", default="all")
    ap.add_argument("--search", nargs="*", default=[])
    ap.add_argument("--exclude-objects", nargs="*", default=[], help="objects that are skipped when reading the sources named in --exclude-in")
    ap.add_argument("--exclude-in", nargs="*", default=[], help="run folders / record files in which --exclude-objects are skipped (they come from another source)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    H.require_label(a.hand)
    skip = lambda src, oid: oid in a.exclude_objects and os.path.abspath(src) in {os.path.abspath(p) for p in a.exclude_in}  # noqa: E731
    ocfg = objects.load_config()
    N = collections.defaultdict(collections.Counter)
    A, W, P = (collections.defaultdict(collections.Counter) for _ in range(3))
    for run in a.run:
        for planner in a.planners:
            for f in sorted(glob.glob(os.path.join(run, "trials", f"*_{planner}__{a.tag}_*.json"))):
                d = json.load(open(f))
                oid = d["object"].split("@")[0]
                if skip(run, oid):
                    continue
                pl = d["object"].split("@")[1] if "@" in d["object"] else DEFAULT_PLACEMENT.get(oid, "default")
                k = (oid, pl)
                for t in d["trials"]:
                    N[k]["n"] += 1
                    if not t["success"]:
                        N[k][t["outcome"]] += 1
                        continue
                    N[k]["lift"] += 1
                    ok_s, ok_t = bool(t.get("shake_ok")), bool(t.get("tilt_ok"))
                    if not ok_s:
                        N[k]["shake_fail"] += 1
                    elif not ok_t:
                        N[k]["tilt_fail"] += 1
                    else:
                        N[k]["stable"] += 1
                        A[k][t["approach"]] += 1
                        W[k][f"掌{PALM.get(t['palm'], t['palm'])}/親指{t['thumb_side']}"] += 1
                        P[k][taxonomy.part_label(taxonomy.holding(t)[1]) or t["aimed_part"]] += 1
    S = collections.defaultdict(collections.Counter)
    for sf in a.search:
        for r in json.load(open(sf)):
            if "by-product" in r["source"] or skip(sf, r["object"]):
                continue
            k = (r["object"], r["placement"])
            S[k]["sim"] += r["n_sim"]
            S[k]["lift"] += r["n_success"]
            S[k]["stable"] += r.get("n_strict", 0)
    order = list(ocfg)
    keys = sorted(set(N) | set(S), key=lambda k: (order.index(k[0]) if k[0] in order else 99, k[1]))
    known = {x for x, _ in FAIL}
    rows = []
    for k in keys:
        c = N[k]
        other = sum(v for o, v in c.items() if o not in known and o not in ("n", "lift", "stable", "shake_fail", "tilt_fail"))
        rows.append({"hand": a.hand, "object": k[0], "placement": k[1], "candidates": c["n"], "lifted": c["lift"], "stable": c["stable"],
                     **{o: c[o] for o, _ in FAIL}, "other_failure": other, "lifted_then_shake_fail": c["shake_fail"],
                     "lifted_then_tilt_fail": c["tilt_fail"], "approach_of_stable": top(A[k], APPR), "wrist_of_stable": top(W[k], n=3),
                     "part_of_stable": top(P[k]), "search_simulated": S[k]["sim"], "search_lifted": S[k]["lift"], "search_stable": S[k]["stable"]})
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"object_overview_{a.hand}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    L = [f"# 物体ごとのまとめ: hand `{a.hand}`\n",
         "生成候補は順位に関係なく全候補を数えた (拡散 + GraspMoE)。**把持成功** = 持ち上がった。**安定把持** = 持ち上げ・揺すり・傾き 30° 未満をすべて満たした。",
         "失敗は候補 1 本につき 1 種類。「揺すりで落ちる」「傾く」は、持ち上がった後の失敗。方向・手の向き・部位は安定把持だけを数えた (多い順)。",
         "探索の列は、生成器を使わない姿勢探索 (全回の合計、狙ったセルの分だけ) の シミュレーション数 / 持ち上げ / 安定。\n",
         "| 物体 (置き方) | 候補 | 把持成功 | 安定把持 | 机と衝突 | 物体と衝突 | 接触なし | 持ち上がらない | 落とす | その他 | 揺すりで落ちる | 傾く | 方向 (安定) | 手の向き (安定) | 部位 (安定) | 探索: 数 / 成功 / 安定 |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['object']} ({r['placement']}) | {r['candidates']} | {r['lifted']} | {r['stable']} | {r['table_collision']} | {r['object_collision']} | "
                 f"{r['no_contact']} | {r['not_lifted']} | {r['dropped']} | {r['blocked'] + r['other_failure']} | {r['lifted_then_shake_fail']} | {r['lifted_then_tilt_fail']} | "
                 f"{r['approach_of_stable']} | {r['wrist_of_stable']} | {r['part_of_stable']} | {r['search_simulated']} / {r['search_lifted']} / {r['search_stable']} |")
    open(os.path.join(a.out, f"object_overview_{a.hand}.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
