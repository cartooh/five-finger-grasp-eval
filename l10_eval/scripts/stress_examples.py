# SPDX-License-Identifier: Apache-2.0
"""Stress replay of the stored example poses: object mass, hand-object friction, hand self-collision.

Every record with an example pose in search_<hand>.json and round2/search_<hand>.json is replayed
with the same trial as robustness_examples.py (same pre-shape, flex joints, hook flag, approach
direction, pre-grasp distance 0.06 m) under these conditions, one factor changed at a time:

  nominal        the scene as used by the search
  mass_x2        object mass and inertia x 2
  mass_x0.5      object mass and inertia x 0.5
  fric_x0.5      sliding friction of all hand geoms and all object geoms x 0.5 (0.6 -> 0.3).  MuJoCo
                 takes the larger coefficient of the two geoms of a contact, so hand-object contacts
                 get 0.3 while object-table and hand-table contacts keep the table's 0.6.
                 Torsional friction is left as it is.
  fric_tors_x0.5 as fric_x0.5, and the torsional coefficient of the same geoms x 0.5 as well
  selfcol        contacts between hand links enabled (see below)
  selfcol_b      as selfcol, with the pair hand_base_link ~ thumb_metacarpals excluded as well for every hand
                 (the hull of the palm overlaps the base of the thumb in the open pose of one hand model and
                 in many pre-shapes of the other; with this the two hands are treated alike)

No file of the package is changed.  Mass and friction are changed in a copy of the compiled model.
For self-collision the scene XML is compiled through mujoco.MjSpec: every hand geom gets the hand
bit added to its conaffinity (contype 1, conaffinity 6 -> 7), so hand geoms collide with each other.
MuJoCo's parent-child filter stays on, so links joined by one joint never collide (hand_base_link
is welded to the hand root and is treated as the parent of the first link of every finger).  Pairs
of non-adjacent links whose convex hulls already overlap in the open hand are found at start-up and
get a <contact><exclude> entry; only those pairs are excluded.

Without extra simulation, the hand joint angles at the end of the hold phase of the nominal replay
are put into a hand-only model with all non-adjacent pairs enabled, and the penetration depth of
every pair is read from the contacts (max of -dist).  Pairs that overlap in the open hand do not
count.  Two depths are kept: over all remaining pairs (selfpen_mm) and over the pairs that do not
involve the palm hand_base_link (selfpen_fingers_mm).  The 2 mm flag uses the second one, because
the hull of the palm is a coarse stand-in for the palm.

"strict" = success and shake_ok and tilt_ok (tilt < 30 deg), the same as "ok" in robustness_examples.py.

Output in --out:
  stress_<hand>.json   {"meta": {...}, "rows": [...]}
  stress_<hand>.csv    one line per example
  stress.md            summary of all stress_*.json found in --out (Japanese)

    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/stress_examples.py --hand v6 --workers 2
    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/stress_examples.py --hand v6 --stills 3
    python l10_eval/scripts/stress_examples.py --md-only

--search-dir <dir> reads the search files from another folder than --out, and --rounds 1 2 3 adds
the examples of round3/search_<hand>.json.  Without them nothing changes.
"""
from __future__ import annotations

import argparse
import collections
import copy
import csv
import json
import multiprocessing as mp
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_OUT = os.path.join(HERE, "..", "results", "2026-12-09_coverage")
FIG_DIR = os.path.join(HERE, "..", "docs", "figs")
CONDITIONS = ["nominal", "mass_x2", "mass_x0.5", "fric_x0.5", "fric_tors_x0.5", "selfcol", "selfcol_b"]
EXTRA_EXCLUDE = ("hand_base_link", "thumb_metacarpals")  # selfcol_b: this pair is excluded as well, for every hand
COND_JA = {"nominal": "標準", "mass_x2": "質量 2 倍", "mass_x0.5": "質量 半分", "fric_x0.5": "摩擦 半分",
           "fric_tors_x0.5": "摩擦とねじり摩擦 半分", "selfcol": "指どうしの衝突あり", "selfcol_b": "衝突あり(b)"}
PEN_FLAG_MM = 2.0
_X = {}


def _lazy():
    """Heavy imports (not needed for --md-only)."""
    global mujoco, gs, trial, scene, H
    import mujoco  # noqa: F401

    sys.path.insert(0, HERE)
    import grasp_search as gs  # noqa: F401
    from l10eval import hand as H, scene, trial  # noqa: F401


# ----------------------------------------------------------------- self-collision models
def spec_compile(xml, obj, hand, excludes=()):
    """Compile the scene XML with contacts between hand geoms enabled; body pairs in ``excludes`` are excluded."""
    assets = dict(H.hand_mesh_files(hand)) if hand is not None else {}
    if obj is not None:
        assets.update({"obj/" + n: d for n, d in obj["files"].items()})
    spec = mujoco.MjSpec.from_string(xml, assets=assets)
    for g in spec.geoms:
        if g.name.startswith("g_"):
            g.conaffinity = int(g.conaffinity) | H.BIT_HAND
    for a, b in excludes:
        spec.add_exclude(bodyname1=a, bodyname2=b)
    return spec.compile()


def hand_pairs(m, d):
    """{(link a, link b): penetration depth in mm} of the hand-hand contacts in ``d``."""
    out = {}
    for i in range(d.ncon):
        c = d.contact[i]
        a, b = m.geom(int(c.geom[0])).name, m.geom(int(c.geom[1])).name
        if a.startswith("g_") and b.startswith("g_"):
            k = tuple(sorted((a[2:], b[2:])))
            out[k] = max(out.get(k, 0.0), -float(c.dist) * 1000)
    return out


def set_hand_q(m, d, hand, q):
    for k, v in q.items():
        d.qpos[m.joint(k).qposadr[0]] = v


def init_selfcol():
    """Hand-only model with all non-adjacent pairs enabled, and the pairs that overlap in the open hand."""
    hand, sp = gs._S["hand"], gs._S["sp"]
    xml = scene.build_xml(None, hand, sp)
    K = spec_compile(xml, None, hand)
    Kd = mujoco.MjData(K)
    set_hand_q(K, Kd, hand, hand.full_joint_cfg(hand.config["open"]))
    mujoco.mj_forward(K, Kd)
    open_pairs = hand_pairs(K, Kd)
    _X.update(K=K, Kd=Kd, open_pairs=open_pairs, excludes=sorted(open_pairs), hand_xml=xml)


def self_pen(q):
    """Penetration of all non-adjacent hand link pairs at the joint angles ``q`` (dict joint -> rad)."""
    K, Kd = _X["K"], _X["Kd"]
    mujoco.mj_resetData(K, Kd)
    set_hand_q(K, Kd, gs._S["hand"], q)
    mujoco.mj_forward(K, Kd)
    return hand_pairs(K, Kd)


def pen_summary(pairs, pre=""):
    """Depths in mm over the pairs that do not overlap in the open hand: all pairs, and pairs without the palm."""
    new = {k: v for k, v in pairs.items() if k not in _X["open_pairs"]}
    fing = {k: v for k, v in new.items() if "hand_base_link" not in k}
    w, wf = (max(x, key=x.get) if x else None for x in (new, fing))
    txt = "; ".join(f"{a}~{b}={v:.1f}" for (a, b), v in sorted(new.items(), key=lambda kv: -kv[1]) if v > 0.1)
    return {pre + "selfpen_mm": round(new[w], 2) if w else 0.0, pre + "selfpen_pair": "~".join(w) if w else "",
            pre + "selfpen_fingers_mm": round(fing[wf], 2) if wf else 0.0, pre + "selfpen_fingers_pair": "~".join(wf) if wf else "", pre + "selfpen_all": txt}


def rest_check(seconds=1.0):
    """Open hand, no object: 1 s with and without self-collision.  Returns the facts for the report."""
    hand = gs._S["hand"]
    q = hand.full_joint_cfg(hand.config["open"])
    res = {"open_pose_overlaps_mm": {"~".join(k): round(v, 2) for k, v in sorted(_X["open_pairs"].items())}}
    traj = {}
    for name, m in (("off", scene.compile_model(_X["hand_xml"], None, hand)), ("on", spec_compile(_X["hand_xml"], None, hand, _X["excludes"]))):
        d = mujoco.MjData(m)
        set_hand_q(m, d, hand, q)
        for j in hand.actuated:
            d.ctrl[m.actuator("a_" + j).id] = hand.config["open"][j]
        ncon, fmax, f6 = 0, 0.0, np.zeros(6)
        for _ in range(int(seconds / m.opt.timestep)):
            mujoco.mj_step(m, d)
            for i in range(d.ncon):
                mujoco.mj_contactForce(m, d, i, f6)
                fmax = max(fmax, abs(float(f6[0])))
            ncon = max(ncon, d.ncon)
        traj[name] = d.qpos.copy()
        res[f"rest_{name}_max_contacts"] = int(ncon)
        res[f"rest_{name}_max_contact_force_N"] = round(fmax, 6)
        res[f"rest_{name}_max_joint_drift_rad"] = round(float(max(abs(d.qpos[m.joint(k).qposadr[0]] - v) for k, v in q.items())), 6)
    res["rest_on_vs_off_max_qpos_diff"] = float(np.abs(traj["on"] - traj["off"]).max())
    return res


# ----------------------------------------------------------------- variants of one compiled scene
def variant(sim, mass=1.0, slide=1.0, tors=1.0):
    s = copy.copy(sim)
    s.m = copy.deepcopy(sim.m)
    s.d = mujoco.MjData(s.m)
    s.cfrc = np.zeros(6)
    if mass != 1.0:
        s.m.body_mass[s.obj_body] *= mass
        s.m.body_inertia[s.obj_body] *= mass
        mujoco.mj_setConst(s.m, s.d)
    for g, kind in s.geom_kind.items():
        if kind != "table":
            s.m.geom_friction[g, 0] *= slide
            s.m.geom_friction[g, 1] *= tors
    return s


def excludes_b():
    return sorted(set(_X["excludes"]) | {tuple(sorted(EXTRA_EXCLUDE))})


def selfcol_sim(c, excludes=None):
    orig = trial.compile_model
    ex = _X["excludes"] if excludes is None else excludes
    trial.compile_model = lambda xml, obj, hand: spec_compile(xml, obj, hand, ex)
    try:
        return trial.GraspSim(c["obj"], gs._S["hand"], gs._S["sp"])
    finally:
        trial.compile_model = orig


class HoldState:
    """Recorder stand-in: keeps the last qpos of the close and hold phases."""

    def __init__(self):
        self.last = {}

    def capture(self, m, d, phase, force=False):
        if phase in ("close", "hold"):
            self.last[phase] = d.qpos.copy()

    def state(self):
        for ph in ("hold", "close"):
            if ph in self.last:
                return ph, self.last[ph]
        return None, None


def replay(sim, c, e, rec=None):
    tp = trial.TrialParams(open_cfg=e["open_cfg"], flex_joints=tuple(e["flex"]), hook=e["hook"], approach_dir=tuple(e["approach"]), pregrasp_dist=0.06)
    r = sim.run(np.array(e["T"], dtype=float), c["pos"], c["quat"], tp, rec)
    suc = bool(r.get("success"))
    return dict(outcome=r.get("outcome"), detail=r.get("detail", ""), success=suc, shake_ok=bool(r.get("shake_ok")), tilt_ok=bool(r.get("tilt_ok")),
                tilt_deg=r.get("tilt_deg"), strict=suc and bool(r.get("shake_ok")) and bool(r.get("tilt_ok")))


def hand_q(sim, qpos):
    return {k: float(qpos[a]) for k, a in sim.jq.items()}


def run_group(recs):
    """All examples of one (object, placement): the scene variants are built once."""
    c = gs.context(recs[0]["object"], recs[0]["placement"])
    hand = gs._S["hand"]
    sims = {"nominal": c["sim"], "mass_x2": variant(c["sim"], mass=2.0), "mass_x0.5": variant(c["sim"], mass=0.5),
            "fric_x0.5": variant(c["sim"], slide=0.5), "fric_tors_x0.5": variant(c["sim"], slide=0.5, tors=0.5), "selfcol": selfcol_sim(c)}
    same_b = excludes_b() == _X["excludes"]  # then selfcol_b is the same model as selfcol and is not run again
    if not same_b:
        sims["selfcol_b"] = selfcol_sim(c, excludes_b())
    out = []
    for r in recs:
        e = r["example_pose"]
        row = dict(object=r["object"], placement=r["placement"], part=r["part"], type=r["type"], round=r["_round"], stored_strict=bool(e.get("strict")))
        open_cfg = dict(hand.config["open"])
        open_cfg.update(e["open_cfg"])
        row.update(pen_summary(self_pen(hand.full_joint_cfg(open_cfg)), "preshape_"))
        for cond in CONDITIONS:
            if cond == "selfcol_b" and same_b:
                row[cond] = dict(row["selfcol"])
                continue
            hs = HoldState()
            row[cond] = replay(sims[cond], c, e, hs)
            ph, q = hs.state()
            if cond in ("nominal", "selfcol") and q is not None:
                pre = "" if cond == "nominal" else "selfcol_"
                row.update(pen_summary(self_pen(hand_q(sims[cond], q)), pre))
                row[pre + "selfpen_phase"] = ph
        row.setdefault("selfpen_mm", None)
        row.setdefault("selfpen_fingers_mm", None)
        out.append(row)
    return out


def _init(label):
    _lazy()
    gs._init(label)
    init_selfcol()


ROUND_DIRS = {1: "", 2: "round2", 3: "round3"}


def load_examples(out_dir, label, rounds=(1, 2)):
    recs = []
    for rnd, sub in ((n, ROUND_DIRS[n]) for n in rounds):
        p = os.path.join(out_dir, sub, f"search_{label}.json")
        if os.path.exists(p):
            with open(p) as f:
                for r in json.load(f):
                    if r.get("example_pose"):
                        r["_round"] = rnd
                        recs.append(r)
    return recs


def key(r):
    return (r["object"], r["placement"], r["part"], r["type"], r["round"])


# ----------------------------------------------------------------- checks done once in the main process
def model_checks(recs):
    """Facts about the compiled scene and about the way the variants are made."""
    c = gs.context(recs[0]["object"], recs[0]["placement"])
    sim, m = c["sim"], c["sim"].m
    hg = [g for g, k in sim.geom_kind.items() if k not in ("object", "table")]
    og = [g for g, k in sim.geom_kind.items() if k == "object"]
    info = dict(mujoco=mujoco.__version__, gripper=H.GRIPPER_NAME, cone="elliptic" if m.opt.cone == mujoco.mjtCone.mjCONE_ELLIPTIC else "pyramidal",
                impratio=float(m.opt.impratio), noslip_iterations=int(m.opt.noslip_iterations),
                hand_friction=sorted({tuple(float(x) for x in m.geom_friction[g]) for g in hg}), object_friction=sorted({tuple(float(x) for x in m.geom_friction[g]) for g in og}),
                table_friction=[float(x) for x in m.geom_friction[sim.table_geom]], condim=sorted({int(m.geom_condim[g]) for g in hg + og + [sim.table_geom]}),
                geom_priority=sorted({int(m.geom_priority[g]) for g in hg + og + [sim.table_geom]}),
                hand_contype=sorted({int(m.geom_contype[g]) for g in hg}), hand_conaffinity=sorted({int(m.geom_conaffinity[g]) for g in hg}))
    # mass variant == recompiling with SimParams.mass_scale
    sp2 = copy.copy(gs._S["sp"])
    sp2.mass_scale = 2.0
    m2 = scene.compile_model(scene.build_xml(c["obj"], gs._S["hand"], sp2), c["obj"], gs._S["hand"])
    v = variant(sim, mass=2.0)
    info["mass_variant_equals_recompile"] = bool(np.allclose(m2.body_mass, v.m.body_mass, rtol=1e-9) and np.allclose(m2.body_inertia, v.m.body_inertia, rtol=1e-9)
                                                 and np.allclose(m2.dof_invweight0, v.m.dof_invweight0, rtol=1e-7) and np.allclose(m2.body_subtreemass, v.m.body_subtreemass, rtol=1e-9))
    s = selfcol_sim(c)
    info["selfcol_hand_conaffinity"] = sorted({int(s.m.geom_conaffinity[g]) for g in hg})
    info["selfcol_excludes"] = ["~".join(p) for p in _X["excludes"]]
    info["selfcol_nexclude"] = int(s.m.nexclude)
    info["selfcol_b_excludes"] = ["~".join(p) for p in excludes_b()]
    info["selfcol_b_same_as_selfcol"] = excludes_b() == _X["excludes"]
    same = all(np.array_equal(getattr(m, a), getattr(s.m, a)) for a in ("body_mass", "body_inertia", "geom_friction", "mesh_vert", "jnt_range", "actuator_gainprm", "geom_contype"))
    info["selfcol_model_otherwise_equal"] = bool(same)
    info.update(rest_check())
    return info


# ----------------------------------------------------------------- report
def yn(b):
    return "はい" if b else "いいえ"


def cell(r):
    return f"{r['object']} / {r['placement']} / {r['part']} / {r['type']}" + (f" ({r['round']} 回目)" if r["round"] >= 2 else "")


def write_csv(path, rows):
    cols = ["object", "placement", "part", "type", "round", "stored_strict"]
    for c in CONDITIONS:
        cols += [f"{c}_outcome", f"{c}_success", f"{c}_shake_ok", f"{c}_tilt_ok", f"{c}_tilt_deg", f"{c}_strict"]
    tail = ["preshape_selfpen_mm", "preshape_selfpen_pair", "preshape_selfpen_fingers_mm", "selfpen_mm", "selfpen_pair", "selfpen_fingers_mm", "selfpen_fingers_pair", "selfpen_phase",
            "selfpen_all", "selfcol_selfpen_mm", "selfcol_selfpen_pair", "selfcol_selfpen_fingers_mm"]
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols + tail)
        for r in rows:
            line = [r[k] for k in cols[:6]]
            for c in CONDITIONS:
                line += [r[c][k] for k in ("outcome", "success", "shake_ok", "tilt_ok", "tilt_deg", "strict")]
            w.writerow(line + [r.get(k, "") for k in tail])


TYPE_ORDER = ["power", "multi_tip", "tripod", "pinch_ti", "pinch_tm", "lateral", "rim_outside", "hook1", "hook2", "through_thumb", "through_thumb_top"]


def write_md(out_dir):
    data = {}
    for label in ("v6", "l20lite"):
        p = os.path.join(out_dir, f"stress_{label}.json")
        if os.path.exists(p):
            with open(p) as f:
                data[label] = json.load(f)
    for fn in sorted(os.listdir(out_dir)):
        if fn.startswith("stress_") and fn.endswith(".json") and fn[7:-5] not in data and not fn.endswith("_test.json"):
            with open(os.path.join(out_dir, fn)) as f:
                data[fn[7:-5]] = json.load(f)
    if not data:
        return
    L = ["# 代表例の負荷テスト(質量・摩擦・指どうしの衝突)", "",
         "把持探索で保存した代表例の姿勢(1 回目と 2 回目の探索の全部)を、条件を 1 つずつ変えて再生した結果。"
         "このファイルは `scripts/stress_examples.py` が `stress_<版>.json` から作る。", "",
         "## やったこと", "",
         "- 再生の手順は `robustness_examples.py` と同じ(保存した手の姿勢・指の初期形・曲げる関節・接近方向、手前 6 cm から接近)。",
         "- 「成立」は、持ち上げ成功、かつ揺すっても保持、かつ物体の傾きが 30 度未満。",
         "- 条件(1 つずつ変える。ほかは標準のまま):",
         "  - 標準: 探索のときと同じ場面。",
         "  - 質量 2 倍 / 半分: 物体の質量と慣性を 2 倍 / 0.5 倍。",
         "  - 摩擦 半分: 手のすべての部品と物体のすべり摩擦係数を 0.6 から 0.3 に。MuJoCo は接触する 2 つのうち大きいほうの係数を使うので、"
         "手と物体の間は 0.3 になり、机との間(物体と机、手と机)は机の 0.6 のまま。ねじり摩擦は変えない。",
         "  - 摩擦とねじり摩擦 半分: 上に加えて、同じ部品のねじり摩擦係数も半分(0.02 → 0.01)。",
         "  - 指どうしの衝突あり: 手の部品どうしの接触を有効にする(下の「指どうしの衝突の入れ方」)。開いた手ですでに重なっている組だけを除外する。",
         "  - 衝突あり(b): 上と同じだが、手のひらと親指の付け根側の部品(`hand_base_link` と `thumb_metacarpals`)の組も、どちらの手でも除外する。"
         "この組は V6 では開いた手で重なっているので最初から除外されるが、L20lite では開いた手では重ならず、多くの初期形で重なる。2 つの手を同じ扱いにして比べるための条件。"
         "V6 では「指どうしの衝突あり」と同じモデルになるので、再生し直さず同じ結果を入れている。",
         f"- 追加(再生し直さない): 標準条件の再生で、持ち上げて静止した最後の時点の関節角を取り出し、隣り合わない部品の凸包どうしが"
         f"どれだけ重なっているか(めり込みの深さ)を測った。開いた手ですでに重なっている組は数えない。"
         f"深さは 2 通り出した: 手のひらを含まない組だけ(指どうし)と、手のひらを含む組も入れたもの。{PEN_FLAG_MM:g} mm 超の印は「指どうし」のほうで付けた"
         "(手のひらの凸包は実際の手のひらより大きく、付け根まわりを覆ってしまうため)。", ""]
    for label, D in data.items():
        M = D["meta"]
        L += [f"## 確かめた設定({label}、手のモデル `{M['gripper']}`)", "",
              f"- 摩擦係数(すべり, ねじり, 転がり): 手 {M['hand_friction']}、物体 {M['object_friction']}、机 {M['table_friction']}。",
              f"- 接触の次元 condim = {M['condim']}。4 なので、すべりとねじり摩擦は効いていて、転がり摩擦(0.0001)は使われていない。",
              f"- 摩擦錐は {M['cone']}(楕円錐)、impratio = {M['impratio']:g}、noslip_iterations = {M['noslip_iterations']}。優先度 priority = {M['geom_priority']}(全部同じなので大きいほうの係数が使われる)。",
              f"- 標準では手の部品は contype = {M['hand_contype']}、conaffinity = {M['hand_conaffinity']}(物体と机にだけ当たる)。",
              f"- 質量の変え方の確認: コンパイル済みモデルの物体の質量と慣性を掛け算したものは、`SimParams.mass_scale = 2` でコンパイルし直したモデルと一致: {yn(M['mass_variant_equals_recompile'])}。",
              "", f"### 指どうしの衝突の入れ方({label})", "",
              f"- 既存のソースは変えていない。場面の XML を `mujoco.MjSpec` で読み、手の部品の conaffinity に手のビット(1)を足した(→ {M['selfcol_hand_conaffinity']})。これで手の部品どうしが当たるようになる。"
              f"それ以外(質量・摩擦・メッシュ・関節の範囲・アクチュエータ)は標準のモデルと同じ: {yn(M['selfcol_model_otherwise_equal'])}。",
              "- 関節 1 つでつながった隣どうし(親と子)は、MuJoCo の既定の親子フィルタで当たらないまま。手のひら(`hand_base_link`)は手の根元に固定されているので、各指の最初の部品の親として扱われる。",
              "- 開いた手の姿勢(設定ファイルの `open`)で、隣り合わない部品の凸包がすでに重なっている組(深さ mm):"]
        L += [f"  - `{k}`: {v} mm" for k, v in M["open_pose_overlaps_mm"].items()] or ["  - なし"]
        L += [f"- 上の {M['selfcol_nexclude']} 組だけを `<contact><exclude>` で除外した。ほかの隣り合わない組はすべて有効。「衝突あり(b)」で除外した組は {len(M['selfcol_b_excludes'])} 組"
              + ("(同じ)。" if M["selfcol_b_same_as_selfcol"] else "(`hand_base_link~thumb_metacarpals` を追加)。"),
              f"- 開いた手を物体なしで 1 秒動かした確認(除外後): 接触の数の最大 {M['rest_on_max_contacts']}、接触力の最大 {M['rest_on_max_contact_force_N']} N、"
              f"関節角のずれの最大 {M['rest_on_max_joint_drift_rad']} rad(衝突なしのモデルでは {M['rest_off_max_joint_drift_rad']} rad)。"
              f"衝突あり・なしの 2 つのモデルの 1 秒後の状態の差の最大は {M['rest_on_vs_off_max_qpos_diff']:.2e}。", ""]
    for label, D in data.items():
        rows, M = D["rows"], D["meta"]
        by = collections.defaultdict(list)
        for r in rows:
            by[r["type"]].append(r)
        order = [t for t in TYPE_ORDER if t in by] + sorted(t for t in by if t not in TYPE_ORDER)
        n3 = sum(r["round"] == 3 for r in rows)
        if M.get("search_dir"):
            L += [f"## 入力({label})", "", f"代表例は `{M['search_dir']}` の探索の記録(" + "・".join(f"{n} 回目" for n in M["rounds"]) + ")から読んだ。", ""]
        L += [f"## 結果({label})", "",
              f"再生した代表例は {len(rows)} 本(1 回目 {sum(r['round'] == 1 for r in rows)}、2 回目 {sum(r['round'] == 2 for r in rows)}" + (f"、3 回目 {n3}" if n3 else "") + ")。", "",
              f"標準条件の照合: `robustness_{label}.json` の「摂動なし」と比べた 1 回目の {M['nominal_vs_robustness']['compared']} 本のうち、"
              f"成立の判定が違うもの {M['nominal_vs_robustness']['strict_mismatch']} 本、持ち上げ成功の判定が違うもの {M['nominal_vs_robustness']['success_mismatch']} 本。"
              f"探索のときに記録された成立の判定(`example_pose.strict`)と違うもの {M['nominal_vs_stored']['mismatch']} 本(全 {len(rows)} 本中)。", "",
              "### 把持型ごとの成立数(分母は再生した代表例の数)", "",
              "| 把持型 | 例数 | " + " | ".join(COND_JA[c] for c in CONDITIONS) + " |", "|---|---:|" + "---:|" * len(CONDITIONS)]
        for t, g in [(t, by[t]) for t in order] + [("計", rows)]:
            L.append(f"| {t} | {len(g)} | " + " | ".join(f"{sum(r[c]['strict'] for r in g)}/{len(g)}" for c in CONDITIONS) + " |")
        L += ["", "### 標準で成立した代表例のうち、各条件でも成立した数(分母は標準で成立した数)", "",
              "| 把持型 | 標準で成立 | " + " | ".join(COND_JA[c] for c in CONDITIONS[1:]) + " |", "|---|---:|" + "---:|" * (len(CONDITIONS) - 1)]
        for t, g in [(t, by[t]) for t in order] + [("計", rows)]:
            s = [r for r in g if r["nominal"]["strict"]]
            L.append(f"| {t} | {len(s)} | " + " | ".join(f"{sum(r[c]['strict'] for r in s)}/{len(s)}" for c in CONDITIONS[1:]) + " |")
        L += ["", "### 標準では成立せず、条件を変えると成立した数(参考)", "",
              "、".join(f"{COND_JA[c]} {sum(r[c]['strict'] and not r['nominal']['strict'] for r in rows)}" for c in CONDITIONS[1:]) + f"(標準で成立しない代表例は {sum(not r['nominal']['strict'] for r in rows)} 本)。", ""]
        srt = lambda r: (TYPE_ORDER.index(r["type"]) if r["type"] in TYPE_ORDER else 99, key(r))  # noqa: E731
        for c in CONDITIONS[1:]:
            bad = sorted((r for r in rows if r["nominal"]["strict"] and not r[c]["strict"]), key=srt)
            L += [f"### 標準で成立し、「{COND_JA[c]}」で成立しなくなったセル({len(bad)} 件)", ""]
            ref = {"fric_tors_x0.5": "fric_x0.5", "selfcol_b": "selfcol"}.get(c)
            if ref and M.get("selfcol_b_same_as_selfcol") and c == "selfcol_b":
                L += ["「指どうしの衝突あり」と同じ(同じモデル)。", ""]
                continue
            if ref:
                both = sum(not r[ref]["strict"] for r in bad)
                back = sorted((r for r in rows if r["nominal"]["strict"] and r[c]["strict"] and not r[ref]["strict"]), key=srt)
                bad = [r for r in bad if r[ref]["strict"]]
                L += [f"このうち {both} 件は「{COND_JA[ref]}」でも成立しなかったセル(上の表にある)。下の表は残りの {len(bad)} 件。"
                      f"逆に「{COND_JA[ref]}」で成立せず、この条件では成立したのは {len(back)} 件" + (": " + "、".join(cell(r) for r in back) if back else "") + "。", ""]
            sc = c.startswith("selfcol")
            if bad:
                L += ["| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |" + (" 初期形の重なり 指どうし / 手のひら込み(mm) | 標準の静止時 指どうし / 手のひら込み(mm) |" if sc else ""),
                      "|---|---|:-:|:-:|---:|" + ("---:|---:|" if sc else "")]
                for r in bad:
                    x = r[c]
                    L.append(f"| {cell(r)} | {x['outcome']}{' (' + x['detail'] + ')' if x['detail'] else ''} | {yn(x['success'])} | {yn(x['shake_ok'])} | {'' if x['tilt_deg'] is None else x['tilt_deg']} |"
                             + (f" {r['preshape_selfpen_fingers_mm']} / {r['preshape_selfpen_mm']} | {r['selfpen_fingers_mm']} / {r['selfpen_mm']} |" if sc else ""))
            else:
                L.append("なし。")
            L.append("")
        pen = sorted((r for r in rows if (r.get("selfpen_fingers_mm") or 0) > PEN_FLAG_MM), key=lambda r: -r["selfpen_fingers_mm"])
        npen = sum(r.get("selfpen_fingers_mm") is not None for r in rows)
        ps = [r for r in pen if r["nominal"]["strict"]]
        L += [f"### 標準の再生で、指どうしが {PEN_FLAG_MM:g} mm を超えてめり込んでいた代表例({len(pen)} 件 / 測った {npen} 本)", "",
              "深さは、手のひらを含まない、隣り合わない部品の組の最大値(凸包どうし)。測った時点は持ち上げ後の静止の最後。", "",
              f"- {len(pen)} 件のうち標準で成立していたのは {len(ps)} 件。その {len(ps)} 件のうち、指どうしの衝突ありでも成立したのは {sum(r['selfcol']['strict'] for r in ps)} 件、"
              f"衝突あり(b)でも成立したのは {sum(r['selfcol_b']['strict'] for r in ps)} 件。",
              f"- 標準で成立しなかった {len(pen) - len(ps)} 件のうち、衝突ありで成立したのは {sum(r['selfcol']['strict'] for r in pen if not r['nominal']['strict'])} 件。", ""]
        if pen:
            L += ["| 物体 / 置き方 / 部位 / 把持型 | 深さ(mm) | 最も深い組 | 初期形での深さ(mm) | 標準で成立 | 衝突ありで成立 | 衝突あり(b)で成立 | 衝突ありの結果 |", "|---|---:|---|---:|:-:|:-:|:-:|---|"]
            L += [f"| {cell(r)} | {r['selfpen_fingers_mm']} | {r['selfpen_fingers_pair']} | {r['preshape_selfpen_fingers_mm']} | {yn(r['nominal']['strict'])} | {yn(r['selfcol']['strict'])} | "
                  f"{yn(r['selfcol_b']['strict'])} | {r['selfcol']['outcome']} |" for r in pen]
            L.append("")
            cnt = collections.Counter(r["type"] for r in pen)
            L += ["把持型の内訳: " + "、".join(f"{k} {v} 件(例数 {len(by[k])})" for k, v in cnt.most_common()) + "。", ""]
        palm = [r for r in rows if (r.get("selfpen_mm") or 0) > PEN_FLAG_MM and (r.get("selfpen_fingers_mm") or 0) <= PEN_FLAG_MM]
        allp = [r for r in rows if (r.get("selfpen_mm") or 0) > PEN_FLAG_MM]
        pp = [r for r in palm if r["nominal"]["strict"]]
        L += ["### 手のひらの凸包との重なり", "",
              f"手のひらを含む組も入れると、{PEN_FLAG_MM:g} mm 超は {len(allp)} 件になる。増える {len(palm)} 件は手のひらの凸包との重なりだけが {PEN_FLAG_MM:g} mm を超える例で、"
              "組の内訳は " + ("、".join(f"`{k}` {v} 件" for k, v in collections.Counter(r["selfpen_pair"] for r in palm).most_common()) or "なし") + "。"
              f"このうち標準で成立は {len(pp)} 件、その中で衝突ありでも成立 {sum(r['selfcol']['strict'] for r in pp)} 件、衝突あり(b)でも成立 {sum(r['selfcol_b']['strict'] for r in pp)} 件。", ""]
        pre = [r for r in rows if r["preshape_selfpen_mm"] > PEN_FLAG_MM]
        pref = [r for r in rows if r["preshape_selfpen_fingers_mm"] > PEN_FLAG_MM]
        sc = [r.get("selfcol_selfpen_mm") for r in rows if r.get("selfcol_selfpen_mm") is not None]
        L += [f"閉じる前の初期形の時点で {PEN_FLAG_MM:g} mm を超えて重なっている代表例は、指どうしで {len(pref)} 件、手のひら込みで {len(pre)} 件。"
              + (f"指どうしの衝突ありの再生で、静止の最後に残った重なりは最大 {max(sc):.2f} mm、{PEN_FLAG_MM:g} mm 超は {sum(v > PEN_FLAG_MM for v in sc)} 件。" if sc else ""), ""]
        figs = M.get("stills") or []
        if figs:
            L += [f"### めり込みの大きい例の静止画({label})", "", "赤とオレンジが最も深くめり込んでいる 2 つの部品。物体は半透明。3 方向から見た図。", ""]
            L += [f"- `docs/figs/{f['file']}`: {f['cell']}、`{f['pair']}`、{f['mm']} mm。標準で成立: {yn(f['nominal_strict'])}、衝突ありで成立: {yn(f['selfcol_strict'])}" for f in figs]
            L.append("")
    notes = os.path.join(out_dir, "stress_notes.md")
    if os.path.exists(notes):
        with open(notes) as f:
            L += [f.read().rstrip(), ""]
    with open(os.path.join(out_dir, "stress.md"), "w") as f:
        f.write("\n".join(L) + "\n")


# ----------------------------------------------------------------- stills
def render_stills(out_dir, label, n, palm_case=False):
    os.environ.setdefault("MUJOCO_GL", "egl")
    from PIL import Image, ImageDraw

    _init(label)
    p = os.path.join(out_dir, f"stress_{label}.json")
    with open(p) as f:
        D = json.load(f)
    recs = {(r["object"], r["placement"], r["part"], r["type"], r["_round"]): r for r in load_examples(out_dir, label)}
    worst = [(r, "selfpen_fingers") for r in sorted((r for r in D["rows"] if (r.get("selfpen_fingers_mm") or 0) > PEN_FLAG_MM), key=lambda r: -r["selfpen_fingers_mm"])[:n]]
    palm = sorted((r for r in D["rows"] if "hand_base_link" in (r.get("selfpen_pair") or "") and r["selfpen_mm"] > PEN_FLAG_MM), key=lambda r: -r["selfpen_mm"])
    if palm and palm_case:  # the last picture shows the deepest overlap with the hull of the palm instead
        worst = worst[: n - 1] + [(palm[0], "selfpen")]
    os.makedirs(FIG_DIR, exist_ok=True)
    figs = []
    for i, (row, kk) in enumerate(worst, 1):
        r = recs[key(row)]
        c = gs.context(r["object"], r["placement"])
        sim = c["sim"]
        m, d = sim.m, sim.d
        hs = HoldState()
        replay(sim, c, r["example_pose"], hs)
        _, q = hs.state()
        d.qpos[:] = q
        d.qvel[:] = 0
        mujoco.mj_forward(m, d)
        rgba0 = m.geom_rgba.copy()
        a, b = row[kk + "_pair"].split("~")
        mm = row[kk + "_mm"]
        ga, gb = m.geom("g_" + a).id, m.geom("g_" + b).id
        m.geom_rgba[ga] = [0.9, 0.1, 0.1, 1]
        m.geom_rgba[gb] = [1.0, 0.6, 0.0, 1]
        m.geom_rgba[m.geom("obj_visual").id][3] = 0.35
        look = 0.5 * (d.geom_xpos[ga] + d.geom_xpos[gb])
        ren = mujoco.Renderer(m, height=380, width=380)
        opt = mujoco.MjvOption()
        opt.geomgroup[3] = 0
        ims = []
        for az in (20, 140, 260):
            cam = mujoco.MjvCamera()
            cam.type = mujoco.mjtCamera.mjCAMERA_FREE
            cam.lookat[:] = look
            cam.distance, cam.azimuth, cam.elevation = 0.24, az, -25
            ren.update_scene(d, camera=cam, scene_option=opt)
            ims.append(ren.render().copy())
        ren.close()
        m.geom_rgba[:] = rgba0
        im = Image.fromarray(np.concatenate(ims, axis=1))
        dr = ImageDraw.Draw(im)
        dr.rectangle([0, 0, im.width, 16], fill=(0, 0, 0))
        dr.text((4, 2), f"{label} {r['object']} ({r['placement']}) {r['part']} {r['type']} | {a} (red) ~ {b} (orange) {mm} mm | end of hold, nominal", fill=(255, 255, 255))
        fn = f"stress_{label}_{i}.jpg"
        im.save(os.path.join(FIG_DIR, fn), quality=80)
        figs.append(dict(file=fn, cell=cell(row), pair=row[kk + "_pair"], mm=mm, nominal_strict=row["nominal"]["strict"], selfcol_strict=row["selfcol"]["strict"]))
        print(fn, os.path.getsize(os.path.join(FIG_DIR, fn)), "bytes", figs[-1])
    D["meta"]["stills"] = figs
    with open(p, "w") as f:
        json.dump(D, f, indent=0)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hand", help="hand label used in the file names (the gripper itself is selected by L10EVAL_GRIPPER)")
    ap.add_argument("--out", default=DEFAULT_OUT, help="directory with search_<hand>.json and round2/search_<hand>.json; the output goes here too")
    ap.add_argument("--search-dir", default=None, help="directory with search_<hand>.json, round2/ and round3/ (default: --out)")
    ap.add_argument("--rounds", type=int, nargs="+", default=[1, 2], choices=sorted(ROUND_DIRS), help="search rounds whose examples are replayed")
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--limit", type=int, default=0, help="only the first N examples (for a quick test; the output is then written with the suffix _test)")
    ap.add_argument("--stills", type=int, default=0, help="render the N worst self-penetration cases of an existing stress_<hand>.json")
    ap.add_argument("--stills-palm", action="store_true", help="with --stills: the last picture shows the deepest overlap with the palm hull")
    ap.add_argument("--md-only", action="store_true")
    a = ap.parse_args()
    if a.md_only:
        return write_md(a.out)
    assert a.hand, "--hand is required"
    if a.stills:
        render_stills(a.out, a.hand, a.stills, a.stills_palm)
        return write_md(a.out)
    os.makedirs(a.out, exist_ok=True)
    recs = load_examples(a.search_dir or a.out, a.hand, a.rounds)
    if a.limit:
        recs = recs[:: max(1, len(recs) // a.limit)][: a.limit]
    _init(a.hand)
    meta = model_checks(recs)
    print(json.dumps(meta, indent=1), flush=True)
    groups = collections.defaultdict(list)
    for r in recs:
        groups[(r["object"], r["placement"])].append(r)
    jobs = sorted(groups.values(), key=len, reverse=True)
    rows = []
    with mp.Pool(a.workers, initializer=_init, initargs=(a.hand,)) as pool:
        for out in pool.imap_unordered(run_group, jobs, chunksize=1):
            rows += out
            print(f"[{len(rows)}/{len(recs)}] {out[0]['object']}@{out[0]['placement']}: " + " ".join(
                f"{r['part']}/{r['type']}=" + "".join("1" if r[c]["strict"] else "0" for c in CONDITIONS) for r in out), flush=True)
    rows.sort(key=key)
    # nominal against robustness_<hand>.json (round 1 only) and against the stored flag
    cmp = dict(compared=0, strict_mismatch=0, success_mismatch=0, mismatches=[])
    rp = os.path.join(a.out, f"robustness_{a.hand}.json")
    if os.path.exists(rp):
        with open(rp) as f:
            rob = {(r["object"], r["placement"], r["part"], r["type"]): r for r in json.load(f)}
        for r in rows:
            o = rob.get(key(r)[:4]) if r["round"] == 1 else None
            if o is None:
                continue
            cmp["compared"] += 1
            ds, dl = o["nominal_ok"] != r["nominal"]["strict"], o["nominal_success"] != r["nominal"]["success"]
            cmp["strict_mismatch"] += ds
            cmp["success_mismatch"] += dl
            if ds or dl:
                cmp["mismatches"].append(cell(r))
    bad = [cell(r) for r in rows if r["stored_strict"] != r["nominal"]["strict"]]
    meta.update(hand=a.hand, conditions=CONDITIONS, n_examples=len(rows), nominal_vs_robustness=cmp, nominal_vs_stored=dict(mismatch=len(bad), cells=bad))
    if a.search_dir or a.rounds != [1, 2]:
        meta.update(search_dir=os.path.relpath(a.search_dir or a.out, os.path.join(HERE, "..")), rounds=a.rounds)
    sfx = "_test" if a.limit else ""
    with open(os.path.join(a.out, f"stress_{a.hand}{sfx}.json"), "w") as f:
        json.dump(dict(meta=meta, rows=rows), f, indent=0)
    write_csv(os.path.join(a.out, f"stress_{a.hand}{sfx}.csv"), rows)
    if not a.limit:
        write_md(a.out)
    print(f"{len(rows)} examples; strict: " + ", ".join(f"{c} {sum(r[c]['strict'] for r in rows)}" for c in CONDITIONS)
          + f"; finger self-penetration > {PEN_FLAG_MM:g} mm: {sum((r.get('selfpen_fingers_mm') or 0) > PEN_FLAG_MM for r in rows)}; nominal check {cmp['strict_mismatch']}/{cmp['compared']} differ")


if __name__ == "__main__":
    main()
