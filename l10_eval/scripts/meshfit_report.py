# SPDX-License-Identifier: Apache-2.0
"""Compare the existing runs (objects.yaml) with their re-simulation under another objects file.

Run once per hand with the hand selected by L10EVAL_GRIPPER.  Nothing in the existing result
folders is changed; coverage tables are built in --scratch.

  1. trial by trial: are the physical fields of the re-simulated record identical to the stored
     one (everything except the part-label fields)?  Type and part of every closed trial with
     the old and the new objects file (taxonomy.classify / part_label, as coverage.py does).
     Also: type with the new handle_hole / rim_diameter but the old part labels ("values only"),
     and a reference for the handle opening that does not use the box: the centre line of a
     holding non-thumb finger (proximal, middle, distal link origins, fingertip site; joint
     angles at the end of closing) crosses the mid-plane of the handle inside the opening
     measured from the mesh (check_type_rules.handle_opening).
  2. coverage.py for the affected objects with both files, diff by cell.
  3. pose search records and example replays, if present in --new-search.

    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/meshfit_report.py --hand v6 --old <run> <run> --new <run> \
        --new-config l10_eval/configs/objects_meshfit.yaml --new-search <dir> --scratch <dir> --out <dir>
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import os
import subprocess
import sys

import mujoco
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
L10 = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from l10eval import describe, hand as H, ik, objects, taxonomy  # noqa: E402
import check_type_rules as C  # noqa: E402
from collect_evidence import DEFAULT_PLACEMENT  # noqa: E402

LABEL_FIELDS = {"contact_parts", "holding_parts", "aimed_part", "aim_dist_mm"}
CLOSED = ("success", "dropped", "no_contact")
COV = os.path.join(L10, "results", "2026-12-09_coverage")
HANDLE_TYPES = ("through_thumb", "through_thumb_top")


def chain_through(kin, T, joints, f, hole, obj_pos, obj_R):
    """Does the centre line of finger f cross the handle mid-plane inside the opening?"""
    fk = kin.fk(T, joints)
    R, t = np.asarray(T)[:3, :3], np.asarray(T)[:3, 3]
    pts = []
    for link in ("_proximal", "_middle", "_distal"):
        b = mujoco.mj_name2id(kin.m, mujoco.mjtObj.mjOBJ_BODY, f + link)
        if b >= 0:
            pts.append(R @ kin.d.xpos[b] + t)
    pts.append(fk[f][0])
    pts = [obj_R.T @ (p - obj_pos) for p in pts]
    for a, b in zip(pts[:-1], pts[1:]):
        da, db = a[1] - hole["y_mid"], b[1] - hole["y_mid"]
        if da * db < 0:
            q = a + (b - a) * (da / (da - db))
            if C.in_opening(hole, q[0], q[2]):
                return True
    return False


def table(counter, head):
    L = ["| " + " | ".join(head) + " |", "|" + "---|" * (len(head) - 1) + "---:|"]
    for k, n in sorted(counter.items(), key=lambda kv: (kv[0][:-2], -kv[1])):
        L.append("| " + " | ".join(str(x) for x in k) + f" | {n} |")
    return L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True)
    ap.add_argument("--old", nargs="+", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--new-config", required=True)
    ap.add_argument("--new-search", default=None, help="folder with search_<hand>.json, round2/search_<hand>.json, replay_<hand>_*.json")
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tag", default="all")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    kin = ik.HandKinematics(H.load_hand())
    old_cfg, new_cfg = objects.load_config(objects.CONFIG), objects.load_config(a.new_config)
    holes = {}
    rows, phys, missing = [], [], collections.Counter()
    files = sorted(glob.glob(os.path.join(a.new, "trials", f"*__{a.tag}_*.json")))
    n_files = n_trials = 0
    new_params, stripped = set(), [0]
    sc_new = os.path.join(a.scratch, f"new_{a.hand}")
    for fn in files:
        stem = os.path.basename(fn).split("__")[0]
        fo = [g for r in a.old for g in glob.glob(os.path.join(r, "trials", f"{stem}__{a.tag}_*.json"))]
        if len(fo) != 1:
            print("no unique old file for", stem, fo)
            continue
        dn, do = json.load(open(fn)), json.load(open(fo[0]))
        orun = os.path.dirname(os.path.dirname(fo[0]))
        full_id = dn["object"]
        oid = full_id.split("@")[0]
        placement = full_id.split("@")[1] if "@" in full_id else DEFAULT_PLACEMENT.get(oid, "default")
        g = np.load(os.path.join(orun, "grasps", stem + ".npz"))
        sc = np.load(os.path.join(orun, "scenes", f"{full_id}_seed{do['seed']}.npz"))
        oR = describe._quat_to_mat(sc["obj_quat"])
        if oid not in holes:
            holes[oid] = C.handle_opening(objects.load_prepared(oid, old_cfg)) if old_cfg[oid].get("handle_hole") else None
        assert len(dn["trials"]) == len(do["trials"]), stem
        n_files += 1
        for k in ("sim", "trial"):
            for q in set(dn["params"][k]) | set(do["params"][k]):
                if q not in do["params"][k]:
                    new_params.add(f"{k}.{q}={dn['params'][k][q]}")
                elif dn["params"][k].get(q) != do["params"][k][q]:
                    print("PARAMETERS DIFFER", stem, k, q)
        # records written before ``holding_parts`` existed: classify the re-simulated record the same way (parts at the end of closing)
        if not any("holding_parts" in t for t in do["trials"]):
            for t in dn["trials"]:
                if t.pop("holding_parts", None) is not None:
                    stripped[0] += 1
        os.makedirs(os.path.join(sc_new, "trials"), exist_ok=True)
        json.dump(dn, open(os.path.join(sc_new, "trials", os.path.basename(fn)), "w"))
        for i, (tn, to) in enumerate(zip(dn["trials"], do["trials"])):
            n_trials += 1
            for k in set(tn) ^ set(to):
                missing[k] += 1
            d = [k for k in set(tn) & set(to) if tn[k] != to[k] and k not in LABEL_FIELDS]
            if d:
                phys.append(dict(file=stem, rank=i, old_outcome=to["outcome"], new_outcome=tn["outcome"], fields=sorted(d)))
            if to["outcome"] not in CLOSED:
                continue
            T = g["grasps"][i]
            res = {}
            for nm, t, cfg in (("old", to, old_cfg), ("new", tn, new_cfg), ("val", to, new_cfg)):
                hf, hp = taxonomy.holding(t)
                res[nm + "_type"] = taxonomy.classify(hf, hp, t.get("joint_pos_at_grasp"), kin, cfg[oid], T, sc["obj_pos"], oR)
                res[nm + "_part"] = taxonomy.part_label(hp) or t["aimed_part"]
            hf, _ = taxonomy.holding(to)
            through = ""
            if holes[oid] is not None and to.get("joint_pos_at_grasp"):
                through = "+".join(f for f in C.FINGERS[1:] if f in hf and chain_through(kin, T, to["joint_pos_at_grasp"], f, holes[oid], sc["obj_pos"], oR))
            rows.append(dict(hand=a.hand, object=oid, placement=placement, planner=do["planner"], file=stem, rank=i, outcome=to["outcome"],
                             success=int(bool(to["success"])), strict=int(bool(to.get("shake_ok")) and bool(to.get("tilt_ok")) and bool(to["success"])),
                             holding="+".join(hf), old_type=res["old_type"], new_type=res["new_type"], values_only_type=res["val_type"],
                             old_part=res["old_part"], new_part=res["new_part"], old_aimed=to["aimed_part"], new_aimed=tn["aimed_part"],
                             centre_line_through=through))
    with open(os.path.join(a.out, f"trials_{a.hand}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    L = [f"## {a.hand}: 生成候補の再シミュレーション\n",
         f"比べたファイル {n_files}、試行 {n_trials}。ラベル以外の項目が 1 つでも違う試行: **{len(phys)}**。"
         f" 片方にしか無い項目: {dict(missing) or 'なし'}。元の実行より後にコードに加わった試行パラメータ (既定値): {sorted(new_params) or 'なし'}。"
         f" 元の記録に `holding_parts` が無いファイルでは、再実行の記録からも `holding_parts` を外して同じ方法 (閉じ終わりの接触部位) で部位を求めた ({stripped[0]} 試行)。閉じるところまで進んだ試行: {len(rows)}、うち成功 {sum(r['success'] for r in rows)}。\n"]
    if phys:
        L += ["| ファイル | 順位 | 元の結果 | 再実行の結果 | 違う項目 |", "|---|---:|---|---|---|"]
        L += [f"| {p['file']} | {p['rank']} | {p['old_outcome']} | {p['new_outcome']} | {', '.join(p['fields'])} |" for p in phys[:40]]
    for title, sel in (("成功した試行のみ", lambda r: r["success"]), ("閉じるところまで進んだ全試行", lambda r: True)):
        for what in ("type", "part"):
            cnt = collections.Counter()
            for r in rows:
                if sel(r):
                    cnt[(r["object"], r["old_" + what], r["new_" + what], "同じ" if r["old_" + what] == r["new_" + what] else "**変化**")] += 1
            ch = sum(n for k, n in cnt.items() if k[3] != "同じ")
            L += [f"\n### {'型' if what == 'type' else '部位'}の移り変わり ({title}): 変化 {ch} / {sum(cnt.values())}\n"]
            L += table({k: n for k, n in cnt.items() if k[3] != "同じ"}, ["物体", "元", "新", "", "件数"])
            same = collections.Counter()
            for k, n in cnt.items():
                if k[3] == "同じ":
                    same[k[0]] += n
            L += ["", "変わらなかった件数: " + "、".join(f"{o} {n}" for o, n in same.items())]
    # attribution of type changes and the centre-line reference
    att = collections.Counter()
    for r in rows:
        if r["old_type"] != r["new_type"]:
            att[(r["object"], "穴の箱・縁の直径の値だけで同じ変化になる" if r["values_only_type"] == r["new_type"] else "部位ラベルの変化が関わる")] += 1
    L += ["\n### 型の変化の内訳 (閉じた全試行)\n"] + table(att, ["物体", "内訳", "件数"])
    ref = collections.Counter()
    for r in rows:
        if old_cfg[r["object"]].get("handle_hole") and "thumb" in r["holding"].split("+"):
            o, n = r["old_type"] in HANDLE_TYPES, r["new_type"] in HANDLE_TYPES
            if o or n or r["centre_line_through"]:
                ref[(r["object"], "成功" if r["success"] else "失敗", "穴の型" if o else "-", "穴の型" if n else "-", "通る" if r["centre_line_through"] else "通らない")] += 1
    L += ["\n### 取っ手の穴: 箱による判定と、指の中心線による参照 (親指が保持に加わる試行)\n"] + table(ref, ["物体", "結果", "元の設定", "新しい設定", "保持指の中心線が開口を通るか", "件数"])

    # ---- coverage both ways ----------------------------------------------------------
    objs = sorted({r["object"] for r in rows})
    env = dict(os.environ, PYTHONPATH=os.path.join(L10, "src"))
    sc_old = os.path.join(a.scratch, f"old_{a.hand}")
    for k, run in enumerate(a.old):
        for sub in ("trials", "grasps", "scenes"):
            os.makedirs(os.path.join(sc_old, f"run{k}", sub), exist_ok=True)
            for f in glob.glob(os.path.join(run, sub, "*")):
                b = os.path.basename(f)
                if b.split("_seed")[0].split("@")[0] in objs and (sub != "trials" or f"__{a.tag}_" in b):
                    dst = os.path.join(sc_old, f"run{k}", sub, b)
                    if not os.path.exists(dst):
                        os.symlink(os.path.abspath(f), dst)
    old_runs = [os.path.join(sc_old, f"run{k}") for k in range(len(a.old))]
    old_runs = [r for r in old_runs if glob.glob(os.path.join(r, "trials", "*.json"))]

    def evidence(paths, name, keep):
        out = []
        for p in paths:
            if os.path.exists(p):
                q = os.path.join(a.scratch, f"{name}_{a.hand}_{len(out)}.json")
                json.dump([r for r in json.load(open(p)) if r["object"] in keep], open(q, "w"))
                out.append(q)
        return out

    searched = []
    if a.new_search and os.path.exists(os.path.join(a.new_search, f"search_{a.hand}_params.json")):
        p1 = json.load(open(os.path.join(a.new_search, f"search_{a.hand}_params.json")))
        p2f = os.path.join(a.new_search, "round2", f"search_{a.hand}_params.json")
        if p1.get("cells_done") == p1.get("cells") and os.path.exists(p2f):
            p2 = json.load(open(p2f))
            if p2.get("cells_done") == p2.get("cells"):
                searched = sorted(set(p1["objects"]) & set(p2["objects"]))
    imp = os.path.join(L10, "configs", f"impossible_{a.hand}.yaml")
    cov = {}
    for mode, keep in (("generated", objs), ("with_search", searched)):
        if not keep:
            continue
        for which in ("old", "new"):
            out = os.path.join(a.scratch, f"cov_{mode}_{which}_{a.hand}")
            if which == "old":
                ev = evidence([os.path.join(COV, f"search_{a.hand}.json"), os.path.join(COV, "round2", f"search_{a.hand}.json")], "ev_old", keep) if mode == "with_search" else []
                e2 = {k: v for k, v in env.items() if k != "L10EVAL_OBJECTS"}
                runs = old_runs
            else:
                ev = evidence([os.path.join(a.new_search, f"search_{a.hand}.json"), os.path.join(a.new_search, "round2", f"search_{a.hand}.json")], "ev_new", keep) if mode == "with_search" else []
                e2 = dict(env, L10EVAL_OBJECTS=a.new_config)
                for sub in ("grasps", "scenes"):
                    if not os.path.exists(os.path.join(sc_new, sub)):
                        os.symlink(os.path.abspath(os.path.join(a.new, sub)), os.path.join(sc_new, sub))
                runs = [sc_new]
            subprocess.run([sys.executable, os.path.join(HERE, "coverage.py"), "--run", *runs, "--hand", a.hand, "--tag", a.tag, "--out", out, "--impossible", imp]
                           + (["--evidence", *ev] if ev else []), check=True, env=e2, stdout=subprocess.DEVNULL)
            cov[(mode, which)] = {(r["object"], r["placement"], r["part"], r["type"]): r for r in csv.DictReader(open(os.path.join(out, f"coverage_{a.hand}.csv"))) if r["object"] in keep}
        o, n = cov[(mode, "old")], cov[(mode, "new")]
        diff = []
        for key in sorted(set(o) | set(n)):
            vo, vn = o.get(key, {}).get("verdict", "(セルなし)"), n.get(key, {}).get("verdict", "(セルなし)")
            if vo != vn:
                f = lambda r: f"{r.get('hold_generated', '-')}; 探索 {r.get('hold_search', '-')} (+{r.get('byproduct_successes', '0')})"  # noqa: E731
                diff.append((key, vo, vn, f(o.get(key, {})), f(n.get(key, {}))))
        vc = collections.Counter((vo, vn) for _, vo, vn, _, _ in diff)
        ttl = "生成候補のみ" if mode == "generated" else "生成候補 + 姿勢探索 (1・2 回目)"
        L += [f"\n### 網羅表のセルの判定が変わるもの ({ttl}; 対象 {', '.join(keep)})\n",
              f"セル数: 元 {len(o)}、新 {len(n)}。判定が変わるセル {len(diff)}: " + "、".join(f"{k[0]} → {k[1]} {v}" for k, v in sorted(vc.items())) + "\n",
              "| 物体 (置き方) | 部位 | 型 | 元の判定 | 新しい判定 | 元: 生成候補の保持率; 探索 | 新: 生成候補の保持率; 探索 |", "|---|---|---|---|---|---|---|"]
        L += [f"| {k[0]} ({k[1]}) | {k[2]} | {k[3]} | {vo} | {vn} | {so} | {sn} |" for k, vo, vn, so, sn in diff]
        with open(os.path.join(a.out, f"coverage_diff_{mode}_{a.hand}.csv"), "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["hand", "object", "placement", "part", "type", "old_verdict", "new_verdict", "old_hold", "new_hold"])
            w.writerows([(a.hand, *k, vo, vn, so, sn) for k, vo, vn, so, sn in diff])

    # ---- search and replay -----------------------------------------------------------
    if a.new_search:
        for rnd, sub in ((1, ""), (2, "round2")):
            pn, po = os.path.join(a.new_search, sub, f"search_{a.hand}.json"), os.path.join(COV, sub, f"search_{a.hand}.json")
            if not os.path.exists(pn):
                continue
            new = {(r["object"], r["placement"], r["part"], r["type"]): r for r in json.load(open(pn)) if "by-product" not in r["source"]}
            old = {(r["object"], r["placement"], r["part"], r["type"]): r for r in json.load(open(po)) if "by-product" not in r["source"]}
            both = sorted(set(new) & set(old))
            same = sum(all(new[k][f] == old[k][f] for f in ("n_tried", "n_sim", "n_lift", "n_success", "n_strict")) for k in both)
            L += [f"\n### 姿勢探索 {rnd} 回目: 元と新で直接探索したセルの比較\n",
                  f"新しい設定で探索したセル {len(new)}、元にもあるセル {len(both)}、うち試行数・成功数がすべて同じ {same}。"
                  f" 元だけにあるセル (対象物体): {sum(1 for k in old if k not in new and k[0] in {x[0] for x in new})}、新だけにあるセル: {len(set(new) - set(old))}。\n",
                  "| 物体 (置き方) | 部位 | 型 | 元: 試行/シミュ/持ち上げ/該当/厳密 | 新: 試行/シミュ/持ち上げ/該当/厳密 |", "|---|---|---|---|---|"]
            f = lambda r: "/".join(str(r[x]) for x in ("n_tried", "n_sim", "n_lift", "n_success", "n_strict"))  # noqa: E731
            for k in both:
                if (old[k]["n_success"] > 0) != (new[k]["n_success"] > 0) or (old[k]["n_strict"] > 0) != (new[k]["n_strict"] > 0):
                    L.append(f"| {k[0]} ({k[1]}) | {k[2]} | {k[3]} | {f(old[k])} | {f(new[k])} |")
            for k in sorted(set(new) - set(old)):
                L.append(f"| {k[0]} ({k[1]}) | {k[2]} | {k[3]} | (元の探索対象でない) | {f(new[k])} |")
        ro = os.path.join(a.new_search, f"replay_{a.hand}_objects.json")
        rn = os.path.join(a.new_search, f"replay_{a.hand}_{os.path.splitext(os.path.basename(a.new_config))[0]}.json")
        if os.path.exists(ro) and os.path.exists(rn):
            A, B = json.load(open(ro)), json.load(open(rn))
            strict_csv = {}
            p = os.path.join(COV, f"type_rule_check_{a.hand}.csv")
            if os.path.exists(p):
                for r in csv.DictReader(open(p)):
                    strict_csv[(r["source"], r["object"], r["placement"], r["part"], r["type"])] = r
            ndiff = sum(any(x[k] != y[k] for k in x if k not in ("replay_type", "replay_part", "contact_parts", "holding_parts")) for x, y in zip(A, B))
            L += [f"\n### 保存された例示姿勢の再生 ({len(A)} 例)\n",
                  f"元の設定での再生と新しい設定での再生で、ラベル以外の項目が違う例: **{ndiff}**。元の設定での再生が保存時と同じ型・部位で持ち上がった例: "
                  f"{sum(x['success'] and x['replay_type'] == x['type'] and x['part'] in x['replay_part'].split('+') for x in A)}。"
                  f" 新しい設定で同じセル (型・部位) のままの例: {sum(y['success'] and y['replay_type'] == y['type'] and y['part'] in y['replay_part'].split('+') for y in B)}。\n",
                  "| 探索 | 物体 (置き方) | セルの部位 | セルの型 | 元の設定での再生: 結果, 型, 部位 | 新しい設定での再生: 型, 部位 | 厳密な穴の判定 (type_rule_check) |", "|---|---|---|---|---|---|---|"]
            for x, y in zip(A, B):
                if x["replay_type"] != y["replay_type"] or x["replay_part"] != y["replay_part"]:
                    s = strict_csv.get((x["source"], x["object"], x["placement"], x["part"], x["type"]), {})
                    sv = (s.get("verdict", "") + (" 通る指: " + s["hole_holding_through"] if s.get("hole_holding_through") else "")) if s.get("rule") == "hole" else ""
                    L.append(f"| {x['source']} | {x['object']} ({x['placement']}) | {x['part']} | {x['type']} | {x['outcome']}, {x['replay_type']}, {x['replay_part']} | {y['replay_type']}, {y['replay_part']} | {sv} |")
    open(os.path.join(a.out, f"tables_{a.hand}.md"), "w").write("\n".join(L) + "\n")
    json.dump(dict(hand=a.hand, files=n_files, trials=n_trials, closed=len(rows), physical_differences=phys, fields_in_one_only=dict(missing)),
              open(os.path.join(a.out, f"identity_{a.hand}.json"), "w"), indent=1)
    print(f"{a.hand}: files {n_files} trials {n_trials} physical differences {len(phys)}")


if __name__ == "__main__":
    main()
