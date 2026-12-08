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
    keys = sorted(set(tabs[A]) | set(tabs[B]))
    diff = [k_ for k_ in keys if (tabs[A].get(k_) or {}).get("verdict") != (tabs[B].get(k_) or {}).get("verdict")]
    cnt = collections.Counter(((tabs[A].get(k_) or {}).get("verdict"), (tabs[B].get(k_) or {}).get("verdict")) for k_ in keys)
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
    L += ["\n## 判定が変わったセル\n", f"| 物体 (置き方) | 部位 | 型 | {A} | {B} | {A}: 保持率 (生成 / 探索) | {B}: 保持率 (生成 / 探索) |", "|---|---|---|---|---|---|---|"]
    for k_ in diff:
        ra, rb = tabs[A].get(k_) or {}, tabs[B].get(k_) or {}
        ja = (ra or rb)["type_ja"]
        L.append(f"| {k_[0]} ({k_[1]}) | {k_[2]} | {ja} | {V[ra.get('verdict')]} | {V[rb.get('verdict')]} | "
                 f"{ra.get('hold_generated', '-')} / {ra.get('hold_search', '-')} | {rb.get('hold_generated', '-')} / {rb.get('hold_search', '-')} |")
    open(os.path.join(a.dir, f"compare_{A}_{B}.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L[:22]))


if __name__ == "__main__":
    main()
