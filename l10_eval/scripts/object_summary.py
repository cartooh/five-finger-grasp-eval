# SPDX-License-Identifier: Apache-2.0
"""Per object and placement: how many different ways of holding it were confirmed.

Counts only grasps that lifted the object, survived the shake and kept it within 30 deg
("strict").  From the generated candidates (all of them, not only the top-ranked):
  types       distinct grasp types (taxonomy.py)
  part x type distinct (part held, type)
  approaches  distinct approach classes (top / oblique / side / below)
  wrist       distinct (palm direction, thumb side)
  patterns    distinct (part held, type, approach, palm direction, thumb side)
The pose search (grasp_search.py) adds types; it records no wrist class, so it only
contributes to the type columns.

    python l10_eval/scripts/object_summary.py --run <run> [<run2>] --hand v6 --search <search_v6.json> --out <dir>
"""
import argparse
import collections
import csv
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l10eval import describe, hand as H, ik, objects, taxonomy  # noqa: E402
from collect_evidence import DEFAULT_PLACEMENT  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--hand", required=True)
    ap.add_argument("--planners", nargs="+", default=["diffusion", "moe_topandside"])
    ap.add_argument("--tag", default="all")
    ap.add_argument("--search", nargs="*", default=[], help="pose search result files (rounds are pooled)")
    ap.add_argument("--exclude-objects", nargs="*", default=[], help="objects that are skipped when reading the sources named in --exclude-in")
    ap.add_argument("--exclude-in", nargs="*", default=[], help="run folders / record files in which --exclude-objects are skipped (they come from another source)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    H.require_label(a.hand)
    skip = lambda src, oid: oid in a.exclude_objects and os.path.abspath(src) in {os.path.abspath(p) for p in a.exclude_in}  # noqa: E731
    kin = ik.HandKinematics(H.load_hand())
    ocfg = objects.load_config()
    S = collections.defaultdict(lambda: collections.defaultdict(set))
    N = collections.defaultdict(collections.Counter)
    bytype = collections.defaultdict(collections.Counter)
    for run in a.run:
        for planner in a.planners:
            for f in sorted(glob.glob(os.path.join(run, "trials", f"*_{planner}__{a.tag}_*.json"))):
                d = json.load(open(f))
                full = d["object"]
                oid = full.split("@")[0]
                if skip(run, oid):
                    continue
                pl = full.split("@")[1] if "@" in full else DEFAULT_PLACEMENT.get(oid, "default")
                stem = os.path.basename(f).split("__")[0]
                g = np.load(os.path.join(run, "grasps", stem + ".npz"))
                sc = np.load(os.path.join(run, "scenes", f"{full}_seed{d['seed']}.npz"))
                oR = describe._quat_to_mat(sc["obj_quat"])
                k = (oid, pl)
                for i, t in enumerate(d["trials"]):
                    N[k]["candidates"] += 1
                    N[k]["lifted"] += bool(t["success"])
                    if not (t["success"] and t.get("shake_ok") and t.get("tilt_ok")):
                        continue
                    N[k]["strict"] += 1
                    hf, hp = taxonomy.holding(t)
                    typ = taxonomy.classify(hf, hp, t.get("joint_pos_at_grasp"), kin, ocfg[oid], g["grasps"][i], sc["obj_pos"], oR)
                    part = taxonomy.part_label(hp) or t["aimed_part"]
                    wrist = (t["palm"], t["thumb_side"])
                    S[k]["types"].add(typ)
                    S[k]["part_type"].add((part, typ))
                    S[k]["approach"].add(t["approach"])
                    S[k]["wrist"].add(wrist)
                    S[k]["pattern"].add((part, typ, t["approach"], *wrist))
                    bytype[k][typ] += 1
                    N[k]["appr_" + t["approach"]] += 1
    for sf in a.search:
        for r in json.load(open(sf)):
            if skip(sf, r["object"]):
                continue
            k = (r["object"], r["placement"])
            if r["n_success"] > 0:
                strict = r.get("n_strict", min(r["n_shake"], r["n_tilt_ok"]) if r["n_sim"] else None)
                (S[k]["search_types"] if strict else S[k]["search_liftonly"]).add(r["type"])
    order = list(ocfg)
    rows = []
    for k in sorted(set(S) | set(N), key=lambda k: (order.index(k[0]), k[1])):
        s, n = S[k], N[k]
        extra = s["search_types"] - s["types"]
        lo = s["search_liftonly"] - s["types"] - s["search_types"]
        rows.append({
            "hand": a.hand, "object": k[0], "placement": k[1], "candidates": n["candidates"], "lifted": n["lifted"], "strict": n["strict"],
            "types": len(s["types"]), "part_x_type": len(s["part_type"]), "approaches": len(s["approach"]), "wrist": len(s["wrist"]), "patterns": len(s["pattern"]),
            "approach_counts": " ".join(f"{x}:{n['appr_' + x]}" for x in ("top", "oblique", "side", "below") if n["appr_" + x]),
            "type_counts": " ".join(f"{taxonomy.TYPE_JA.get(t, t)}:{c}" for t, c in bytype[k].most_common()),
            "types_added_by_search": " ".join(sorted(taxonomy.TYPE_JA.get(t, t) for t in extra)),
            "lift_only_or_unrecorded_in_search": " ".join(sorted(taxonomy.TYPE_JA.get(t, t) for t in lo)),
            "types_total": len(s["types"] | s["search_types"]),
        })
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"object_summary_{a.hand}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    L = [f"# 物体ごとの持ち方の数: hand `{a.hand}`\n",
         "数えるのは、持ち上げ・揺すり・傾き 30° 未満をすべて満たした把持だけ。生成候補は順位に関係なく全候補を対象にした。",
         "型 = 把持の型の数、部位×型 = (持った部位, 型) の数、接近 = 接近方向 (上/斜め上/横/下) の数、手首 = (掌の向き, 親指の位置) の数、",
         "パターン = (部位, 型, 接近, 掌の向き, 親指の位置) の組の数。探索は手首の分類を記録していないので、型の列にだけ足している。\n",
         "| 物体 (置き方) | 候補 | 成立した把持 | 型 | 部位×型 | 接近 | 手首 | パターン | 接近の内訳 | 探索で増えた型 | 型の合計 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['object']} ({r['placement']}) | {r['candidates']} | {r['strict']} | {r['types']} | {r['part_x_type']} | {r['approaches']} | {r['wrist']} | {r['patterns']} | "
                 f"{r['approach_counts']} | {r['types_added_by_search']} | {r['types_total']} |")
    L += ["\n## 型の内訳 (生成候補で成立した本数)\n", "| 物体 (置き方) | 型: 本数 | 探索で持ち上げのみ、または揺すり・傾きの記録なし |", "|---|---|---|"]
    L += [f"| {r['object']} ({r['placement']}) | {r['type_counts']} | {r['lift_only_or_unrecorded_in_search']} |" for r in rows]
    open(os.path.join(a.out, f"object_summary_{a.hand}.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L[5:]))


if __name__ == "__main__":
    main()
