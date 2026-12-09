# SPDX-License-Identifier: Apache-2.0
"""Compare two coverage tables (two hand versions): cells whose verdict differs, and a
table of the kinematic quantities that can explain differences.

    python l10_eval/scripts/compare_coverage.py --dir l10_eval/results/<date>_coverage --a v6:linkerhand_l10 --b l20lite:linkerhand_l20lite
"""
import argparse
import collections
import csv
import os
import subprocess
import sys

KIN = r'''
import sys, json, numpy as np
sys.path.insert(0, "l10_eval/src"); sys.path.insert(0, "l10_eval/scripts")
from l10eval import hand as H, ik
from grasp_search import flex_hi
h = H.load_hand(); k = ik.HandKinematics(h)
op = h.config["open"]; fk = k.fk(np.eye(4), op)
out = {"open thumb-index pad distance [mm]": round(float(np.linalg.norm(fk["thumb"][0] - fk["index"][0])) * 1000, 1),
       "index-pinky pad span [mm]": round(float(np.linalg.norm(fk["index"][0] - fk["pinky"][0])) * 1000, 1),
       "thumb roll range [rad]": list(h.limits["thumb_cmc_roll"]), "thumb yaw range [rad]": list(h.limits["thumb_cmc_yaw"]),
       "usable thumb flexion (CMC pitch) [rad]": round(flex_hi(h, "thumb_cmc_pitch"), 3),
       "usable finger flexion (MCP pitch) [rad]": round(flex_hi(h, "index_mcp_pitch"), 3),
       "PIP / DIP coupling (x MCP)": [h.mimic["index_pip"][1], h.mimic["index_dip"][1]],
       "thumb MCP / IP coupling (x CMC pitch)": [h.mimic["thumb_mcp"][1], h.mimic["thumb_ip"][1]]}
m = flex_hi(h, "index_mcp_pitch")
out["total finger curl at full flexion (MCP+PIP+DIP) [deg]"] = round(float(np.degrees(m * (1 + h.mimic["index_pip"][1] + h.mimic["index_dip"][1]))), 0)
t = flex_hi(h, "thumb_cmc_pitch")
out["total thumb curl at full flexion [deg]"] = round(float(np.degrees(t * (1 + h.mimic["thumb_mcp"][1] + h.mimic["thumb_ip"][1]))), 0)
ap = {}
for f in ("index", "middle"):
    ap[f] = round(k.max_aperture(f, n=20000, cone_deg=30)[0] * 1000, 0)
out["largest opposed thumb-index / thumb-middle aperture (pads within 30 deg) [mm]"] = [ap["index"], ap["middle"]]
print(json.dumps(out))
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--a", required=True, help="label:gripper")
    ap.add_argument("--b", required=True)
    a = ap.parse_args()
    import json

    labs, kin, tabs = [], {}, {}
    for spec in (a.a, a.b):
        lab, grip = spec.split(":")
        labs.append(lab)
        r = subprocess.run([sys.executable, "-c", KIN], capture_output=True, text=True, env=dict(os.environ, L10EVAL_GRIPPER=grip))
        kin[lab] = json.loads(r.stdout.strip().splitlines()[-1])
        tabs[lab] = {(r_["object"], r_["placement"], r_["part"], r_["type"]): r_ for r_ in csv.DictReader(open(os.path.join(a.dir, f"coverage_{lab}.csv")))}
    A, B = labs
    V = {"feasible": "成立", "lift_only": "持ち上げのみ", "unconfirmed": "未確認", "impossible": "不可能", None: "(行なし)"}
    L = [f"# 版の比較: `{A}` と `{B}`\n", "## 運動学の違い (URDF と設定から計算)\n", f"| 量 | {A} | {B} |", "|---|---|---|"]
    for k_ in kin[A]:
        L.append(f"| {k_} | {kin[A][k_]} | {kin[B][k_]} |")
    # Cells on a combination of parts ("body+handle") exist only where such a grasp was observed, so one hand
    # may lack the row.  Compare single-part cells present for both hands; count the others separately.
    allk = set(tabs[A]) | set(tabs[B])
    only_one = [k_ for k_ in allk if (k_ in tabs[A]) != (k_ in tabs[B])]
    keys = sorted(k_ for k_ in allk if k_ in tabs[A] and k_ in tabs[B] and "+" not in k_[2])
    diff = [k_ for k_ in keys if tabs[A][k_]["verdict"] != tabs[B][k_]["verdict"]]
    cnt = collections.Counter(((tabs[A].get(k_) or {}).get("verdict"), (tabs[B].get(k_) or {}).get("verdict")) for k_ in keys)
    L += [f"\n比較の対象は、両方の版に行がある単一部位のセル {len(keys)} 個。片方にしか行が無いセル {len(only_one)} 個と、"
          "複数部位にまたがるセルは比較から外した (その組み合わせを狙った試行が無いだけで、失敗したわけではないため)。"]
    L += ["\n## 判定の集計\n", f"| {A} → {B} | セル数 |", "|---|---|"]
    for (va, vb), n in sorted(cnt.items(), key=lambda x: -x[1]):
        L.append(f"| {V[va]} → {V[vb]} | {n} |")
    bt = collections.defaultdict(collections.Counter)
    for k_ in diff:
        bt[k_[3]][((tabs[A].get(k_) or {}).get("verdict"), (tabs[B].get(k_) or {}).get("verdict"))] += 1
    L += ["\n## 型ごとの変化 (判定が変わったセルのみ)\n", f"| 型 | {A} だけ成立 | {B} だけ成立 |", "|---|---|---|"]
    for t, c in sorted(bt.items()):
        ja = next((r_["type_ja"] for tb in tabs.values() for kk, r_ in tb.items() if kk[3] == t), t)
        L.append(f"| {ja} | {sum(n for (va, vb), n in c.items() if va == 'feasible' and vb != 'feasible')} | {sum(n for (va, vb), n in c.items() if vb == 'feasible' and va != 'feasible')} |")
    import re

    def frac(txt):  # "k/n = p% [lo-hi]" -> (k, n, lo, hi) or None
        m_ = re.match(r"(\d+)/(\d+) = \d+% \[(\d+)-(\d+)\]", txt or "")
        return tuple(int(x) for x in m_.groups()) if m_ else None

    def kind(ra, rb):
        """What the numbers allow to say about a difference; no mechanism is inferred here."""
        out = []
        for name, col in (("探索", "hold_search"), ("生成候補", "hold_generated")):
            fa, fb = frac(ra.get(col)), frac(rb.get(col))
            if fa and fb:
                if fa[3] < fb[2] or fb[3] < fa[2]:
                    out.append(f"{name}の保持率に差 (95% 区間が重ならない)")
                else:
                    out.append(f"{name}の保持率は 95% 区間が重なる")
            elif (fa is None) != (fb is None):
                side = B if fa else A
                sims = (rb if fa else ra).get("search_simulated", "0")
                tried = (rb if fa else ra).get("search_poses_tried", "0")
                if name == "探索":
                    out.append(f"{side} は衝突のない姿勢が作れない (試行 {tried}、シミュレーション {sims})" if sims in ("0", 0) else f"{side} は{name}の試行なし")
                else:
                    out.append(f"{side} は閉じるまで進んだ生成候補が無い")
        return "; ".join(out) or "数値からは言えない"

    reasons = collections.Counter()
    L += ["\n## 判定が変わったセル\n", "「差の種類」は表の数値だけから機械的に付けたもので、機構上の原因 (関節範囲や連動比) までは特定していない。"
          "95% 区間が重なる場合は、試行数が少ないための偶然の差と区別できない。\n",
          f"| 物体 (置き方) | 部位 | 型 | {A} | {B} | {A}: 保持率 (生成 / 探索) | {B}: 保持率 (生成 / 探索) | 差の種類 |", "|---|---|---|---|---|---|---|---|"]
    for k_ in diff:
        ra, rb = tabs[A][k_], tabs[B][k_]
        kd = kind(ra, rb)
        for part_ in kd.split("; "):
            reasons[re.sub(r" \(試行.*\)", "", part_).replace(A, "片方").replace(B, "片方")] += 1
        L.append(f"| {k_[0]} ({k_[1]}) | {k_[2]} | {ra['type_ja']} | {V[ra['verdict']]} | {V[rb['verdict']]} | "
                 f"{ra['hold_generated']} / {ra['hold_search']} | {rb['hold_generated']} / {rb['hold_search']} | {kd} |")
    L += ["\n## 差の種類の集計 (1 セルに複数付くことがある)\n", "| 差の種類 | セル数 |", "|---|---|"] + [f"| {k_} | {n} |" for k_, n in reasons.most_common()]
    open(os.path.join(a.dir, f"compare_{A}_{B}.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L[:22]))


if __name__ == "__main__":
    main()
