# SPDX-License-Identifier: Apache-2.0
"""Coverage table: which grasp (object x placement x part x type) is generated, ranked, feasible.

Evidence used
  * generated candidates of a run in which all candidates were simulated (diffusion, tag `all`)
    and, if present, the other planner (only its simulated top-k);
  * `<planner>-filter` grasp files for the rule "geometric screening, then confidence";
  * evidence records (collect_evidence.py, grasp_search.py): direct pose searches;
  * configs/impossible_<hand>.yaml: cells shown impossible by a computation.

Verdicts (never mixed):  feasible / unconfirmed (n poses tried, 0 held) / impossible (reason).

    python l10_eval/scripts/coverage.py --run <run> --hand v6 --out l10_eval/results/<date>_coverage \
        [--evidence a.json b.json] [--placements-run <run2> ...]

--exclude-objects A B --exclude-in <run> <file> ...: objects A and B are skipped in the named run
folders, evidence files and stress file (used when their records come from other sources).
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import os
import sys

import numpy as np
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from l10eval import describe, hand as H, ik, objects, taxonomy  # noqa: E402
from collect_evidence import DEFAULT_PLACEMENT  # noqa: E402

HANDLE_TYPES = {"hook1", "hook2", "hook3p", "through_thumb", "through_thumb_top"}
CLOSED = ("success", "dropped", "no_contact")


def pct(k, n):
    return f"{100 * k / n:.0f}%" if n else "-"


def ci(k, n):
    if not n:
        return "-"
    lo, hi = taxonomy.wilson(k, n)
    return f"{k}/{n} = {100 * k / n:.0f}% [{100 * lo:.0f}-{100 * hi:.0f}]"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True, help="run folders (default placements first)")
    ap.add_argument("--tag", default="all")
    ap.add_argument("--hand", required=True, help="label used in file names, e.g. v6 or l20lite")
    ap.add_argument("--planners", nargs="*", default=["diffusion", "moe_topandside"])
    ap.add_argument("--evidence", nargs="*", default=[])
    ap.add_argument("--impossible", default=None)
    ap.add_argument("--stress", default=None, help="stress_<hand>.csv from stress_examples.py (replay of the stored examples)")
    ap.add_argument("--exclude-objects", nargs="*", default=[], help="objects that are skipped when reading the sources named in --exclude-in")
    ap.add_argument("--exclude-in", nargs="*", default=[], help="run folders / record files in which --exclude-objects are skipped (they come from another source)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    H.require_label(a.hand)
    os.makedirs(a.out, exist_ok=True)
    skip = lambda src, oid: oid in a.exclude_objects and os.path.abspath(src) in {os.path.abspath(p) for p in a.exclude_in}  # noqa: E731
    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    ocfg = objects.load_config()

    cell = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))  # key -> planner -> counters
    seen = collections.defaultdict(lambda: {"approach": collections.Counter(), "wrist": collections.Counter()})
    example = {}
    gen = collections.defaultdict(collections.Counter)  # (obj, placement, aimed part, approach, planner) -> counters
    n_gen = collections.Counter()  # (obj, placement, planner) -> candidates
    for run in a.run:
        for planner in a.planners:
            for f in sorted(glob.glob(os.path.join(run, "trials", f"*_{planner}__{a.tag}_*.json"))):
                d = json.load(open(f))
                full_id = d["object"]  # "<object>" or "<object>@<placement>"
                oid = full_id.split("@")[0]
                if skip(run, oid):
                    continue
                stem = os.path.basename(f).split("__")[0]
                g = np.load(os.path.join(run, "grasps", stem + ".npz"))
                sc = np.load(os.path.join(run, "scenes", f"{full_id}_seed{d['seed']}.npz"))
                placement = full_id.split("@")[1] if "@" in full_id else DEFAULT_PLACEMENT.get(oid, "default")
                oR = describe._quat_to_mat(sc["obj_quat"])
                ff = os.path.join(run, "grasps", stem.replace(f"_{planner}", f"_{planner}-filter") + ".npz")
                keep = [int(i) for i in np.load(ff)["original_rank"]] if os.path.exists(ff) else None
                srank = {r: k for k, r in enumerate(keep)} if keep is not None else {}
                n_gen[(oid, placement, planner)] += len(d["trials"])
                for i, t in enumerate(d["trials"]):
                    gk = (oid, placement, t["aimed_part"], t["approach"], planner)
                    gen[gk]["n"] += 1
                    gen[gk]["free"] += t["outcome"] not in ("table_collision", "object_collision")
                    gen[gk]["success"] += t["success"]
                    gen[gk]["conf100"] += i < 100
                    gen[gk]["screen100"] += srank.get(i, 10**9) < 100
                    if t["outcome"] not in CLOSED:
                        continue
                    hf, hp = taxonomy.holding(t)
                    typ = taxonomy.classify(hf, hp, t.get("joint_pos_at_grasp"), kin, ocfg[oid], g["grasps"][i], sc["obj_pos"], oR)
                    part = taxonomy.part_label(hp) or t["aimed_part"]
                    key = (oid, placement, part, typ)
                    c = cell[key][planner]
                    c["closed"] += 1
                    for nm, lim in (("1", 1), ("10", 10), ("100", 100)):
                        c["conf" + nm] += i < lim
                        c["screen" + nm] += srank.get(i, 10**9) < lim
                    if t["success"]:
                        c["success"] += 1
                        c["shake"] += bool(t.get("shake_ok"))
                        c["tilt"] += bool(t.get("tilt_ok"))
                        c["strict"] += bool(t.get("shake_ok")) and bool(t.get("tilt_ok"))
                        c["part_ok"] += t["aimed_part"] in part.split("+")
                        for nm, lim in (("1", 1), ("10", 10), ("100", 100)):
                            c["s_conf" + nm] += i < lim
                            c["s_screen" + nm] += srank.get(i, 10**9) < lim
                        seen[key]["approach"][t["approach"]] += 1
                        seen[key]["wrist"][f"palm {t['palm']}/thumb {t['thumb_side']}"] += 1
                        example.setdefault(key, f"{os.path.relpath(f, os.path.dirname(a.out))} rank {i}")
    evid = collections.defaultdict(list)
    for f in a.evidence:
        for r in json.load(open(f)):
            if skip(f, r["object"]):
                continue
            evid[(r["object"], r["placement"], r["part"], r["type"])].append(r)
    imp = {}
    if a.impossible and os.path.exists(a.impossible):
        for r in yaml.safe_load(open(a.impossible)) or []:
            imp[(r["object"], r["placement"], r["part"], r["type"])] = r

    # stress replay of the stored examples: per cell and condition, does any nominal-strict example stay strict
    stress = {}
    if a.stress and os.path.exists(a.stress):
        conds = (("mass_x2", "質量×2"), ("fric_x0.5", "摩擦×0.5"), ("selfcol_b", "指の衝突"))
        for r in csv.DictReader(open(a.stress)):
            if r["nominal_strict"] != "True" or skip(a.stress, r["object"]):
                continue
            c = stress.setdefault((r["object"], r["placement"], r["part"], r["type"]), {k: False for k, _ in conds})
            for k, _ in conds:
                c[k] = c[k] or r.get(k + "_strict", r.get("selfcol_strict")) == "True"
        stress = {k: " ".join(f"{ja}:{'○' if c[kk] else '×'}" for kk, ja in conds) for k, c in stress.items()}

    # ---- row universe -------------------------------------------------------------
    rows = set(cell) | set(evid) | set(imp)
    for (oid, placement, _), _n in list(n_gen.items()):
        o = ocfg[oid]
        parts = [o["default_part"]] + [p["label"] for p in o.get("parts", [])]
        for p in parts:
            for t in taxonomy.TYPES[:-1]:
                if t in HANDLE_TYPES and not (p == "handle" and o.get("handle_hole")):
                    continue
                if t == "rim_outside" and not (o.get("rim_diameter") and p in ("rim", "wall", "body")):
                    continue
                rows.add((oid, placement, p, t))
    order = list(ocfg)
    rows = sorted(rows, key=lambda k: (order.index(k[0]) if k[0] in order else 99, k[1], k[2], taxonomy.TYPES.index(k[3]) if k[3] in taxonomy.TYPES else 99))

    out_rows = []
    for key in rows:
        oid, placement, part, typ = key
        d_ = cell[key].get("diffusion", collections.Counter()) if key in cell else collections.Counter()
        m_ = cell[key].get("moe_topandside", collections.Counter()) if key in cell else collections.Counter()
        ev = evid.get(key, [])
        direct = [r for r in ev if "by-product" not in r["source"]]  # poses aimed at this cell: these give a rate
        e_try, e_sim, e_suc = (sum(r[k] for r in direct) for k in ("n_tried", "n_sim", "n_success"))
        byp = sum(r["n_success"] for r in ev if "by-product" in r["source"])  # successes of this type found while aiming at another cell
        e_strict = sum(r.get("n_strict", 0) for r in ev)
        ng = n_gen.get((oid, placement, "diffusion"), 0)
        gen_suc = d_["success"] + m_["success"]
        if key in imp:
            verdict, cause = "impossible", "mechanism"
        elif gen_suc or e_suc or byp:
            # "feasible": lifted, survived the shake and stayed within 30 deg; "lift_only": lifted but never both
            verdict = "feasible" if (d_["strict"] + m_["strict"] + e_strict) else "lift_only"
            cause = "" if (d_["s_conf100"] or m_["s_conf100"]) else ("ranking" if gen_suc else "generation")
        else:
            verdict, cause = "unconfirmed", "search budget"
        tried = d_["closed"] + m_["closed"] + e_sim
        out_rows.append({
            "hand": a.hand, "object": oid, "placement": placement, "part": part, "type": typ, "type_ja": taxonomy.TYPE_JA.get(typ, typ),
            "verdict": verdict, "missing_cause": cause,
            "reason": imp[key]["reason"] if key in imp else "",
            "gen_diffusion_closed": d_["closed"], "gen_diffusion_share": pct(d_["closed"], ng), "gen_diffusion_total": ng,
            "gen_moe_closed": m_["closed"],
            "rank_conf_top1/10/100": f"{d_['conf1']}/{d_['conf10']}/{d_['conf100']}",
            "rank_screen_top1/10/100": f"{d_['screen1']}/{d_['screen10']}/{d_['screen100']}",
            "success_in_conf_top1/10/100": f"{d_['s_conf1']}/{d_['s_conf10']}/{d_['s_conf100']}",
            "success_in_screen_top1/10/100": f"{d_['s_screen1']}/{d_['s_screen10']}/{d_['s_screen100']}",
            "hold_generated": ci(gen_suc, d_["closed"] + m_["closed"]),
            "shake_ok": pct(d_["shake"] + m_["shake"], gen_suc), "tilt_ok": pct(d_["tilt"] + m_["tilt"], gen_suc),
            "aimed_part_ok": pct(d_["part_ok"] + m_["part_ok"], gen_suc),
            "search_poses_tried": e_try, "search_simulated": e_sim, "hold_search": ci(e_suc, e_sim),
            "search_shake_and_tilt_ok": e_strict, "byproduct_successes": byp,
            "search_sources": "; ".join(sorted({r["source"] for r in ev})),
            "poses_closed_total": tried,
            "approaches_ok": " ".join(f"{k}:{v}" for k, v in seen[key]["approach"].most_common()) if key in seen else "",
            "wrist_ok": " ".join(f"{k}:{v}" for k, v in seen[key]["wrist"].most_common(3)) if key in seen else "",
            "example_under_stress": stress.get(key, ""),
            "example": (f"[画像](examples/{a.hand}__{oid}__{placement}__{part}__{typ}.jpg) " if any(r.get("example_pose") for r in ev) else "")
            + (example.get(key) or next((r["example"] for r in ev if r.get("example")), "")),
        })
    with open(os.path.join(a.out, f"coverage_{a.hand}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out_rows[0]))
        w.writeheader()
        w.writerows(out_rows)
    grows = []
    for (oid, placement, part, appr, planner), c in sorted(gen.items()):
        ng = n_gen[(oid, placement, planner)]
        grows.append({"hand": a.hand, "object": oid, "placement": placement, "aimed_part": part, "approach": appr, "planner": planner,
                      "generated": c["n"], "share": pct(c["n"], ng), "collision_free": c["free"], "in_conf_top100": c["conf100"],
                      "in_screen_top100": c["screen100"], "hold": ci(c["success"], c["n"])})
    with open(os.path.join(a.out, f"generation_{a.hand}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(grows[0]))
        w.writeheader()
        w.writerows(grows)

    V = {"feasible": "成立", "lift_only": "持ち上げのみ", "unconfirmed": "未確認", "impossible": "不可能"}
    C = {"": "", "ranking": "順位", "generation": "生成", "mechanism": "手の機構", "search budget": "探索不足"}
    L = [f"# 網羅表 / Coverage table: hand `{a.hand}`\n",
         "判定: **成立** = 持ち上げ・揺すり・傾き 30° 未満をすべて満たし、狙った型と部位で保持した例が 1 本以上 (生成候補または探索)。**持ち上げのみ** = 持ち上がるが、揺すりで落ちるか 30° 以上傾く例しかない。**未確認** = 試した姿勢で成功 0 (試行数を併記)。**不可能** = 計算で示せたもの (理由を併記)。",
         "最後の列の「質量×2 / 摩擦×0.5 / 指の衝突」は、探索の代表例を条件を 1 つ変えて再生した結果 (○ = 厳しい条件のまま成立、× = 外れる)。代表例のあるセルだけで、記号が無いセルは確かめていない。判定には使っていない。",
         "成功率は「閉じるところまで進んだ姿勢」に対する割合で、[ ] は Wilson の 95% 信頼区間。順位の 3 つ組は 上位1/10/100 本に入った成功数 (全シーン合計)。",
         "把持の型は閉じた後の接触から判定するので、机や物体に衝突した候補は型の数に入らない (接近方向ごとの生成数は `generation_%s.csv`)。\n" % a.hand]
    cnt = collections.Counter(r["verdict"] for r in out_rows)
    L.append(f"セル数 {len(out_rows)}: 成立 {cnt['feasible']}、持ち上げのみ {cnt['lift_only']}、未確認 {cnt['unconfirmed']}、不可能 {cnt['impossible']}。"
             f" 成立・持ち上げのみのうち上位100(確信度)に成功が入らないもの: 順位が原因 {sum(r['missing_cause'] == 'ranking' for r in out_rows)}、生成が原因 {sum(r['missing_cause'] == 'generation' for r in out_rows)}。\n")
    cur = None
    for r in out_rows:
        if (r["object"], r["placement"]) != cur:
            cur = (r["object"], r["placement"])
            L += [f"\n## {r['object']} ({r['placement']})\n",
                  "| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |", "|---|---|---|---|---|---|---|---|---|---|---|"]
        L.append(f"| {r['part']} | {r['type_ja']} | **{V[r['verdict']]}** | {C[r['missing_cause']]} | {r['gen_diffusion_closed']} ({r['gen_diffusion_share']}) | {r['hold_generated']} | "
                 f"{r['shake_ok']}/{r['tilt_ok']}/{r['aimed_part_ok']} | {r['success_in_conf_top1/10/100']} → {r['success_in_screen_top1/10/100']} | "
                 f"{r['search_poses_tried']}/{r['search_simulated']}/{r['hold_search']} (+{r['byproduct_successes']}; {r['search_shake_and_tilt_ok']}) | {r['approaches_ok']} {('; ' + r['wrist_ok']) if r['wrist_ok'] else ''} | {r['reason'] or r['example']}{(' / ' + r['example_under_stress']) if r['example_under_stress'] else ''} |")
    miss = [r for r in out_rows if r["verdict"] != "feasible" or r["missing_cause"]]
    lo = [r for r in out_rows if r["verdict"] == "lift_only"]
    L += ["\n## 持ち上げのみ (揺すりで落ちる、または 30° 以上傾く)\n", "| 物体 (置き方) | 部位 | 型 | 生成候補の保持率 | 探索の保持率 |", "|---|---|---|---|---|"]
    L += [f"| {r['object']} ({r['placement']}) | {r['part']} | {r['type_ja']} | {r['hold_generated']} | {r['hold_search']} (+{r['byproduct_successes']}) |" for r in lo]
    L += ["\n## 足りない持ち方の一覧 (原因別)\n", "| 原因 | 物体 (置き方) | 部位 | 型 | 根拠 |", "|---|---|---|---|---|"]
    for cause in ("mechanism", "ranking", "generation", "search budget"):
        for r in miss:
            if r["missing_cause"] == cause:
                basis = r["reason"] if cause == "mechanism" else (
                    f"生成候補で成功 {r['hold_generated']}、上位100(確信度)に 0" if cause == "ranking" else (
                        f"生成候補の成功 0 (閉じた候補 {r['gen_diffusion_closed'] + r['gen_moe_closed']})、探索で {r['hold_search']}" if cause == "generation" else
                        f"閉じるまで進んだ姿勢 {r['poses_closed_total']} (探索の試行 {r['search_poses_tried']})、成功 0"))
                L.append(f"| {C[cause]} | {r['object']} ({r['placement']}) | {r['part']} | {r['type_ja']} | {basis} |")
    open(os.path.join(a.out, f"coverage_{a.hand}.md"), "w").write("\n".join(L) + "\n")
    print(L[4])


if __name__ == "__main__":
    main()
