# SPDX-License-Identifier: Apache-2.0
"""Robustness of the stored example poses of grasp_search.py against small hand-pose errors.

For every record of search_<hand>.json that has an example pose, the pose is replayed with the
same trial as in grasp_search.render (same pre-shape, flex joints, hook flag, approach direction
and pre-grasp distance of 0.06 m):

  * once unperturbed, i.e. with the stored pose (which is rounded to 5 decimals), and
  * once for each of 8 fixed perturbations of the hand pose T:
      - translation by +1 mm and -1 mm along the world x, y and z axis (6 replays),
      - rotation by +1 deg and -1 deg about the world z axis through the grasp position,
        i.e. through the origin of the hand pose T[:3, 3]; the position stays, only the
        orientation turns (2 replays).

Only the hand pose is perturbed; the object placement, the pre-shape and the approach direction
(a world vector) are left as stored.  Nothing is random.

A replay is "ok" if the trial reports success and shake_ok and tilt_ok.  Plain success is
recorded as well.  The grasp type of a replay is not re-classified: a perturbed replay that
holds the object with another grasp type still counts.

Output in --out:
  robustness_<hand>.json  list of {object, placement, part, type, nominal_ok, nominal_success,
                          n_ok, n_success} with n_ok and n_success counted over the 8 perturbations
  robustness_<hand>.md    summary by grasp type and the list of fragile cells (n_ok <= 2)

    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/robustness_examples.py --hand v6 \
        --search <dir>/search_v6.json --out <dir> --workers 3
"""
from __future__ import annotations

import argparse
import collections
import json
import multiprocessing as mp
import os
import sys

import numpy as np
from scipy.spatial.transform import Rotation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grasp_search as gs  # noqa: E402
from l10eval import trial  # noqa: E402  (grasp_search puts ../src on sys.path)

D_TRANS = 0.001  # m
D_ROT = 1.0  # deg
FRAGILE_MAX_OK = 2  # a cell with n_ok <= this (of 8) is called fragile
PERTURBATIONS = [(f"{s}{a}", "trans", i, sg) for i, a in enumerate("xyz") for s, sg in (("+", 1.0), ("-", -1.0))] + \
                [("+rz", "rot", 2, 1.0), ("-rz", "rot", 2, -1.0)]


def perturbed(T, kind, axis, sign):
    T = np.array(T, dtype=float)
    if kind == "trans":
        T[axis, 3] += sign * D_TRANS
    else:
        v = np.zeros(3)
        v[axis] = np.deg2rad(sign * D_ROT)
        T[:3, :3] = Rotation.from_rotvec(v).as_matrix() @ T[:3, :3]  # position (the pivot) unchanged
    return T


def replay(c, e, T):
    tp = trial.TrialParams(open_cfg=e["open_cfg"], flex_joints=tuple(e["flex"]), hook=e["hook"], approach_dir=tuple(e["approach"]), pregrasp_dist=0.06)
    r = c["sim"].run(T, c["pos"], c["quat"], tp)
    suc = bool(r.get("success"))
    return suc and bool(r.get("shake_ok")) and bool(r.get("tilt_ok")), suc


def run_group(recs):
    """All records of one (object, placement): the context is built once."""
    out = []
    for r in recs:
        c = gs.context(r["object"], r["placement"])
        e = r["example_pose"]
        T0 = np.array(e["T"], dtype=float)
        ok0, suc0 = replay(c, e, T0)
        res = [replay(c, e, perturbed(T0, kind, axis, sign)) for _, kind, axis, sign in PERTURBATIONS]
        out.append(dict(object=r["object"], placement=r["placement"], part=r["part"], type=r["type"], nominal_ok=ok0, nominal_success=suc0,
                        n_ok=sum(o for o, _ in res), n_success=sum(s for _, s in res)))
    return out


def fmt_median(v):
    m = float(np.median(v))
    return str(int(m)) if m == int(m) else f"{m:.1f}"


def write_md(path, hand, rows):
    n = len(PERTURBATIONS)
    L = [f"# 例示姿勢の頑健性({hand})", "",
         f"把持探索で各セル(物体・置き方・部位・把持型)に 1 つ保存した例示姿勢を、そのまま 1 回と、手の姿勢に固定の摂動を加えて {n} 回再生した。"
         f"摂動は世界座標 x・y・z 方向の ±{D_TRANS * 1000:g} mm の並進(6 通り)と、把持位置(手の姿勢の原点)を通る世界 z 軸まわりの ±{D_ROT:g} 度の回転(2 通り)。"
         "物体の置き方・指の初期形・接近方向は保存値のまま。再生が「ok」とは、持ち上げ成功(success)かつ揺すっても保持(shake_ok)かつ物体の傾きが基準内(tilt_ok)であること。"
         f"「n_ok」は {n} 通りの摂動のうち ok だった数、「壊れやすい」は n_ok が {FRAGILE_MAX_OK} 以下のセル。"
         "摂動後の把持型は再判定していない(別の型で保持しても ok に数える)。「摂動なし」は保存値(小数 5 桁に丸めた姿勢)での再生。", "",
         "## 把持型ごとの集計", "",
         f"| 把持型 | セル数 | 摂動なしで ok | 摂動なしで success | n_ok の中央値(/{n}) | 壊れやすい(n_ok <= {FRAGILE_MAX_OK}) |", "|---|---:|---:|---:|---:|---:|"]
    by = collections.defaultdict(list)
    for r in rows:
        by[r["type"]].append(r)
    order = [t for t in gs.SEARCH_TYPES if t in by] + sorted(t for t in by if t not in gs.SEARCH_TYPES)
    for t, g in [(t, by[t]) for t in order] + [("計", rows)]:
        if not g:
            continue
        L.append(f"| {t} | {len(g)} | {sum(r['nominal_ok'] for r in g)} | {sum(r['nominal_success'] for r in g)} | {fmt_median([r['n_ok'] for r in g])} | "
                 f"{sum(r['n_ok'] <= FRAGILE_MAX_OK for r in g)} |")
    frag = sorted((r for r in rows if r["n_ok"] <= FRAGILE_MAX_OK), key=lambda r: (r["type"], r["object"], r["placement"], r["part"]))
    L += ["", f"## 壊れやすいセル({len(frag)} 件)", ""]
    if frag:
        L += [f"| 物体 | 置き方 | 部位 | 把持型 | 摂動なし ok | 摂動なし success | n_ok(/{n}) | n_success(/{n}) |", "|---|---|---|---|:-:|:-:|---:|---:|"]
        yn = lambda b: "はい" if b else "いいえ"  # noqa: E731
        L += [f"| {r['object']} | {r['placement']} | {r['part']} | {r['type']} | {yn(r['nominal_ok'])} | {yn(r['nominal_success'])} | {r['n_ok']} | {r['n_success']} |" for r in frag]
    else:
        L.append("なし。")
    with open(path, "w") as f:
        f.write("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hand", required=True, help="hand label used in the file names (the gripper itself is selected by L10EVAL_GRIPPER)")
    ap.add_argument("--search", required=True, help="search_<hand>.json written by grasp_search.py")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--suffix", default="", help="appended to the output names: robustness_<hand><suffix>.json / .md (e.g. for another search round)")
    a = ap.parse_args()
    with open(a.search) as f:
        recs = [r for r in json.load(f) if r.get("example_pose")]
    groups = collections.defaultdict(list)
    for r in recs:
        groups[(r["object"], r["placement"])].append(r)
    jobs = sorted(groups.values(), key=len, reverse=True)  # big groups first
    os.makedirs(a.out, exist_ok=True)
    rows, done = [], 0
    with mp.Pool(a.workers, initializer=gs._init, initargs=(a.hand,)) as pool:
        for out in pool.imap_unordered(run_group, jobs, chunksize=1):
            rows += out
            done += len(out)
            print(f"[{done}/{len(recs)}] {out[0]['object']}@{out[0]['placement']}: " + " ".join(f"{r['part']}/{r['type']}={r['n_ok']}" for r in out), flush=True)
    rows.sort(key=lambda r: (r["object"], r["placement"], r["part"], r["type"]))
    with open(os.path.join(a.out, f"robustness_{a.hand}{a.suffix}.json"), "w") as f:
        json.dump(rows, f, indent=0)
    write_md(os.path.join(a.out, f"robustness_{a.hand}{a.suffix}.md"), a.hand, rows)
    print(f"{len(rows)} cells, nominal ok {sum(r['nominal_ok'] for r in rows)}, fragile {sum(r['n_ok'] <= FRAGILE_MAX_OK for r in rows)}")


if __name__ == "__main__":
    main()
