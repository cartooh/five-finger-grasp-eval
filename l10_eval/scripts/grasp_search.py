# SPDX-License-Identifier: Apache-2.0
"""Phase 3: fill coverage cells by searching hand poses directly (no generator, no contact-point IK).

For a cell (object, placement, part, grasp type) hand poses are sampled at random:
position, orientation and finger joints (pre-shape).  Each type has its own constraint
on the pre-shape and on how the hand is placed relative to a random surface point of
the part (see SAMPLERS below).  Poses whose pre-shaped hand penetrates the table (> 5 mm)
or the object (> 3 mm), or that have no collision-free straight approach, are discarded
without simulation.  The rest is simulated with the same trial as everything else.

Budget per cell (fixed in advance): at most N_SAMPLE sampled poses, of which the first
N_SIM that pass the static checks are simulated.  A cell with no type-conform success
within the budget is "unconfirmed", never "impossible".

A success counts for the cell only if the lifted grasp is of the requested type on the
requested part (taxonomy.classify on the fingers that hold after the lift).  Successes
of another type are recorded as by-products for the cell they belong to.

    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/grasp_search.py --hand v6 --out <dir> [--objects ...]
    ... --render <dir>/search_v6.json     # one image (and video) per cell with a success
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

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import describe, geomfilter, hand as H, ik, objects, scene, taxonomy, trial  # noqa: E402

N_SAMPLE, N_SIM = 20000, 60
SEARCH_TYPES = ["power", "multi_tip", "tripod", "pinch_ti", "pinch_tm", "lateral", "rim_outside", "hook1", "hook2", "through_thumb", "through_thumb_top"]
FINGERSETS = {"pinch_ti": ["index"], "pinch_tm": ["middle"], "tripod": ["index", "middle"], "multi_tip": ["index", "middle", "ring", "pinky"],
              "lateral": ["index"], "rim_outside": None}
HANDLE = ("hook1", "hook2", "through_thumb", "through_thumb_top")
_S = {}


def flex_hi(hand, j):
    return min([hand.limits[j][1]] + [hand.limits[m][1] / k for m, (p, k, _) in hand.mimic.items() if p == j and k > 0])


def rot_align(a, b, phi):
    """Rotation taking unit vector a to b, then turning by phi about b."""
    v = np.cross(a, b)
    c = float(np.clip(a @ b, -1, 1))
    if np.linalg.norm(v) < 1e-9:
        ax = np.cross(a, [1.0, 0, 0])
        ax = ax if np.linalg.norm(ax) > 1e-6 else np.cross(a, [0, 1.0, 0])
        R0 = np.eye(3) if c > 0 else Rotation.from_rotvec(np.pi * ax / np.linalg.norm(ax)).as_matrix()
    else:
        R0 = Rotation.from_rotvec(v / np.linalg.norm(v) * np.arccos(c)).as_matrix()
    return Rotation.from_rotvec(phi * np.asarray(b)).as_matrix() @ R0


def preshapes(hand, kin, kind, n=40000, seed=0):
    """Opposition pre-shapes: thumb pad facing the pad(s) of the finger set (within 50 deg).
    kind 'lateral': thumb pad facing the thumb-side flank of the index middle phalanx."""
    rng = np.random.default_rng(seed)
    fs = FINGERSETS[kind]
    tj = ik.FINGER_JOINTS["thumb"]
    out = collections.defaultdict(list)
    cl, op = hand.config["close"], hand.config["open"]
    cands = []
    for s in np.linspace(0, 1, 25):  # the opening path of the gripper config is always in the library
        cands.append({j: op[j] + s * (cl[j] - op[j]) if (j in tj or any(j.startswith(f) for f in fs)) else op[j] for j in op})
    for _ in range(n):
        q = dict(op)
        for j in tj:
            q[j] = float(rng.uniform(hand.limits[j][0], flex_hi(hand, j)))
        th = float(rng.uniform(0, flex_hi(hand, "index_mcp_pitch")))
        for f in fs:
            q[f + "_mcp_pitch"] = th
        cands.append(q)
    for q in cands:
        fk = kin.fk(np.eye(4), q)
        pt, nt = fk["thumb"]
        if kind == "lateral":
            pm, nm = fk["index_mid"]
            sid = kin.site["index_mid"]
            yax = kin.d.site_xmat[sid].reshape(3, 3)[:, 1].copy()
            side = yax if (pt - pm) @ yax > 0 else -yax  # flank that faces the thumb
            pf, nf = pm - 0.006 * nm + 0.008 * side, side
        else:
            pf = np.mean([fk[f][0] for f in fs], axis=0)
            nf = np.mean([fk[f][1] for f in fs], axis=0)
            nf /= np.linalg.norm(nf)
        d = pf - pt
        ap = float(np.linalg.norm(d))
        if ap < 1e-4:
            continue
        u = d / ap
        if nt @ u > 0.64 and nf @ -u > 0.64:
            b = int(ap / 0.01)
            if len(out[b]) < 30:
                out[b].append({"cfg": q, "mid": 0.5 * (pt + pf), "u": u, "ap": ap})
    return [e for b in sorted(out) for e in out[b]]


def _init(hand_label):
    hand = H.load_hand()
    _S.update(hand=hand, kin=ik.HandKinematics(hand), sp=scene.SimParams(), cfg=objects.load_config(), sims={}, lib={}, label=hand_label)
    g = geomfilter.OpenHandGeometry(hand, n_dirs=48)
    m = describe.palm_normal_in_grasp_frame(hand)
    # palm centre: 60 % of the way from the wrist to the middle of the knuckle line, on the palmar surface
    import mujoco

    kin = _S["kin"]
    kin.fk(np.eye(4), hand.config["open"])
    bid = lambda n: mujoco.mj_name2id(kin.m, mujoco.mjtObj.mjOBJ_BODY, n)  # noqa: E731
    B = kin.d.xpos[bid("hand_base_link")].copy()
    K = np.mean([kin.d.xpos[bid(f + "_proximal")] for f in ("index", "middle", "ring", "pinky")], axis=0)
    c0 = B + 0.6 * (K - B)
    v = g.vertices[g.link_names.index("hand_base_link")]
    lat = np.linalg.norm((v - c0) - np.outer((v - c0) @ m, m), axis=1)
    near = v[lat < 0.02] if (lat < 0.02).any() else v
    _S.update(palm_n=m, palm_p=c0 + m * float(((near - c0) @ m).max()))


def lib(kind):
    if kind not in _S["lib"]:
        _S["lib"][kind] = preshapes(_S["hand"], _S["kin"], kind)
    return _S["lib"][kind]


def others_cfg(rng, hand, q, used):
    for f in ("index", "middle", "ring", "pinky"):
        if f not in used:
            q[f + "_mcp_pitch"] = float(rng.choice([0.0, min(1.3, flex_hi(hand, f + "_mcp_pitch"))]))
    return q


def sample(rng, typ, ctx):
    """One random hand pose for the type: (T, pre-shape cfg, flex joints, hook flag) or None."""
    hand, kin = _S["hand"], _S["kin"]
    Pw, Nw, idx, hole = ctx["Pw"], ctx["Nw"], ctx["idx"], ctx["hole"]
    i = int(rng.choice(idx))
    p, n = Pw[i], Nw[i]
    phi = float(rng.uniform(0, 2 * np.pi))
    T = np.eye(4)
    if typ in HANDLE:
        thr = typ.startswith("through")
        fs = ["index"] if typ == "hook1" or (thr and rng.random() < 0.5) else ["index", "middle"]
        q = dict(hand.config["open"])
        lo = 0.3 if thr else 0.7
        th = float(rng.uniform(lo, 0.95 * flex_hi(hand, "index_mcp_pitch")))
        for f in fs:
            q[f + "_mcp_pitch"] = th
        if not thr:  # thumb out of the way
            q.update({j: float(np.clip(0.0, *hand.limits[j])) for j in ik.FINGER_JOINTS["thumb"]})
        q = others_cfg(rng, hand, q, fs)
        fk = kin.fk(np.eye(4), q)
        keys = [f + ("_mid" if rng.random() < 0.7 else "") for f in fs]
        sp_ = np.mean([fk[k][0] for k in keys], axis=0)
        sn = np.mean([fk[k][1] for k in keys], axis=0)
        sn /= np.linalg.norm(sn)
        under = ctx["under"]
        if hole is not None and (thr or rng.random() < 0.5 or not len(under)):
            T[:3, :3] = Rotation.random(random_state=int(rng.integers(1 << 31))).as_matrix()
            target = ctx["pos"] + ctx["Ro"] @ np.array([rng.uniform(*hole[a]) for a in "xyz"])
        elif len(under):
            i = int(rng.choice(under))
            T[:3, :3] = rot_align(sn, -Nw[i], phi)  # pad faces the underside of the part
            target = Pw[i] + 0.002 * Nw[i]
        else:
            return None
        T[:3, 3] = target - T[:3, :3] @ sp_
        if thr:
            return T, q, ("thumb_cmc_pitch",) + tuple(f + "_mcp_pitch" for f in fs), False
        return T, q, (), True
    # opposition grasps
    kind = "multi_tip" if typ == "power" else typ  # power: four-finger opposition, hand pushed deep (below)
    if typ == "rim_outside":
        kind = str(rng.choice(["pinch_ti", "pinch_tm", "tripod"]))
    L = lib(kind)
    d = Pw - p
    t = d @ -n
    m = (np.linalg.norm(d - np.outer(t, -n), axis=1) < 0.004) & (t > 0.003)
    if not m.any():
        return None
    w = float(t[m].max() if (typ == "rim_outside" or rng.random() < 0.5) else t[m].min())
    ok = [e for e in L if w + 0.010 <= e["ap"] <= w + 0.045]
    if not ok:
        return None
    e = ok[int(rng.integers(len(ok)))]
    T[:3, :3] = rot_align(e["u"], -n if rng.random() < 0.5 else n, phi)
    T[:3, 3] = (p - n * w / 2) - T[:3, :3] @ e["mid"]
    if typ == "power":  # move along the approach axis so that the object sits against the palm, not at the fingertips
        T[:3, 3] += T[:3, 2] * float(rng.uniform(0.02, 0.09))
    fs = FINGERSETS[kind]
    q = others_cfg(rng, hand, dict(e["cfg"]), fs)
    return T, q, ("thumb_cmc_pitch",) + tuple(f + "_mcp_pitch" for f in fs), False


def context(oid, placement):
    key = (oid, placement)
    if key not in _S["sims"]:
        obj = objects.load_prepared(oid, _S["cfg"])
        pos, quat, stable, _ = scene.settle_placement(obj, _S["sp"], oid, placement)
        Ro = describe._quat_to_mat(quat)
        _S["sims"][key] = dict(obj=obj, pos=pos, quat=quat, Ro=Ro, stable=stable, sim=trial.GraspSim(obj, _S["hand"], _S["sp"]),
                               Pw=obj["points"] @ Ro.T + pos, Nw=obj["normals"] @ Ro.T)
    return _S["sims"][key]


def choose_approach(sim, T, q, pos, quat, extra, dist):
    best = (np.inf, None)
    for v in [T[:3, 2], np.array([0, 0, -1.0]), T[:3, :3] @ -_S["palm_n"] * -1] + extra:
        v = v / np.linalg.norm(v)
        worst = 0.0
        for s in (0.25, 0.5, 0.75):
            pen = sim.static_penetration(T, q, pos, quat, offset=-(1 - s) * dist * v)
            worst = max(worst, pen["table"], pen["object"])
            if worst > 0.003:
                break
        if worst < best[0]:
            best = (worst, v)
        if worst <= 0.003:
            break
    return best


def run_cell(job):
    oid, placement, part, typ, seed = job
    c = context(oid, placement)
    obj, sim, pos, quat, Ro = c["obj"], c["sim"], c["pos"], c["quat"], c["Ro"]
    ocfg = _S["cfg"][oid]
    rec = dict(object=oid, placement=placement, part=part, type=typ, source="pose search", n_tried=0, n_static_ok=0, n_sim=0,
               n_lift=0, n_success=0, n_shake=0, n_tilt_ok=0, n_strict=0, example="", example_pose=None, outcomes={})
    by = collections.Counter()
    if not c["stable"]:
        rec["note"] = "placement not stable"
        return rec, {}
    names = list(obj["label_names"])
    if part not in names:
        return rec, {}
    lab = names.index(part)
    idx = np.nonzero(obj["labels"] == lab)[0]
    ctx = dict(Pw=c["Pw"], Nw=c["Nw"], idx=idx, pos=pos, Ro=Ro, under=idx[c["Nw"][idx][:, 2] < -0.3],
               hole=ocfg.get("handle_hole") if part == "handle" else None)
    rng = np.random.default_rng(seed)
    dist = 0.06
    while rec["n_tried"] < N_SAMPLE and rec["n_sim"] < N_SIM:
        rec["n_tried"] += 1
        s = sample(rng, typ, ctx)
        if s is None:
            continue
        T, q, flex, hook = s
        pen = sim.static_penetration(T, q, pos, quat)
        if pen["table"] > 0.005 or pen["object"] > 0.003:
            continue
        extra = []
        if typ in HANDLE:
            _S["kin"].fk(T, q)
            ax = T[:3, :3] @ _S["kin"].d.site_xmat[_S["kin"].site["index"]].reshape(3, 3)[:, 2]
            extra = [ax, -ax]
        worst, v = choose_approach(sim, T, q, pos, quat, extra, dist)
        if worst > 0.003:
            continue
        rec["n_static_ok"] += 1
        tp = trial.TrialParams(open_cfg=q, flex_joints=flex, hook=hook, approach_dir=tuple(float(x) for x in v), pregrasp_dist=dist)
        r = sim.run(T, pos, quat, tp)
        rec["n_sim"] += 1
        rec["outcomes"][r["outcome"] + (":" + r["detail"] if r.get("detail") else "")] = rec["outcomes"].get(r["outcome"] + (":" + r["detail"] if r.get("detail") else ""), 0) + 1
        if not r.get("success"):
            continue
        rec["n_lift"] += 1
        hf, hp = taxonomy.holding(r)
        real = taxonomy.classify(hf, hp, r.get("joint_pos_at_grasp"), _S["kin"], ocfg, T, pos, Ro)
        rpart = taxonomy.part_label(hp)
        if real == typ and part in rpart.split("+"):
            rec["n_success"] += 1
            rec["n_shake"] += int(bool(r.get("shake_ok")))
            rec["n_tilt_ok"] += int(bool(r.get("tilt_ok")))
            strict = bool(r.get("shake_ok")) and bool(r.get("tilt_ok"))  # held through the shake with the object tilted < 30 deg
            rec["n_strict"] += int(strict)
            if rec["example_pose"] is None or (strict and not rec["example_pose"].get("strict")) or (r.get("shake_ok") and not rec["example_pose"]["shake_ok"] and not rec["example_pose"].get("strict")):
                rec["example_pose"] = dict(T=np.round(T, 5).tolist(), open_cfg=q, flex=list(flex), hook=hook, approach=[float(x) for x in v],
                                           shake_ok=bool(r.get("shake_ok")), strict=strict, approach_class=describe.approach_class(float(T[2, 2])))
        else:
            for fld, ok in (("n_success", True), ("n_shake", r.get("shake_ok")), ("n_tilt_ok", r.get("tilt_ok")), ("n_strict", r.get("shake_ok") and r.get("tilt_ok"))):
                by[(rpart or part, real, fld)] += int(bool(ok))
    return rec, dict(by)


def cells(cfg, objs, placements):
    out = []
    for oid in objs:
        o = cfg[oid]
        parts = [o["default_part"]] + [p["label"] for p in o.get("parts", [])]
        for pl in placements[oid]:
            for part in parts:
                for t in SEARCH_TYPES:
                    if t in HANDLE and not (part == "handle" and o.get("handle_hole")):
                        continue
                    if t == "rim_outside" and not (o.get("rim_diameter") and part in ("rim", "wall", "body")):
                        continue
                    out.append((oid, pl, part, t))
    return out


def render(path, hand_label, out_dir):
    from l10eval import render as rd
    import imageio.v3 as iio

    _init(hand_label)
    os.makedirs(out_dir, exist_ok=True)
    recs = [r for r in json.load(open(path)) if r.get("example_pose")]
    man = []
    for r in recs:
        c = context(r["object"], r["placement"])
        e = r["example_pose"]
        name = f"{hand_label}__{r['object']}__{r['placement']}__{r['part']}__{r['type']}"
        rec = rd.Recorder(c["sim"].m, lookat=(float(c["pos"][0]), float(c["pos"][1]), 0.08), distance=0.6, azimuth=135, elevation=-20)
        tp = trial.TrialParams(open_cfg=e["open_cfg"], flex_joints=tuple(e["flex"]), hook=e["hook"], approach_dir=tuple(e["approach"]), pregrasp_dist=0.06)
        res = c["sim"].run(np.array(e["T"]), c["pos"], c["quat"], tp, rec)
        k = [i for i, ph in enumerate(rec.phases) if ph.startswith("hold")] or [len(rec.frames) - 1]
        iio.imwrite(os.path.join(out_dir, name + ".jpg"), rec.frames[k[0]], quality=80)
        rec.save(os.path.join(out_dir, name + ".mp4"), caption_fn=lambda ph: f"{r['object']} ({r['placement']}) {r['part']} {r['type']} -> {res['outcome']} | {ph}")
        rec.close()
        man.append({"cell": name, "recorded": "success", "rendered": res["outcome"]})
    json.dump(man, open(os.path.join(out_dir, f"manifest_{hand_label}.json"), "w"), indent=1)
    print(sum(m["rendered"] == "success" for m in man), "/", len(man), "examples reproduce a success")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--objects", nargs="*", default=None)
    ap.add_argument("--types", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--render", default=None, help="search_<hand>.json: write one image and video per cell example")
    a = ap.parse_args()
    if a.render:
        return render(a.render, a.hand, a.out or os.path.join(os.path.dirname(a.render), "examples"))
    cfg = objects.load_config()
    pl = scene.load_placements()
    jobs = [c + (a.seed * 100003 + i,) for i, c in enumerate(cells(cfg, a.objects or list(pl), pl)) if not a.types or c[3] in a.types]
    os.makedirs(a.out, exist_ok=True)
    recs, by = [], {}
    with mp.Pool(a.workers, initializer=_init, initargs=(a.hand,)) as pool:
        for k, (rec, b) in enumerate(pool.imap_unordered(run_cell, jobs, chunksize=1)):
            recs.append(rec)
            for (part, typ, fld), n in b.items():
                by.setdefault((rec["object"], rec["placement"], part, typ), collections.Counter())[fld] += n
            print(f"[{k + 1}/{len(jobs)}] {rec['object']}@{rec['placement']} {rec['part']} {rec['type']}: tried {rec['n_tried']} static-ok {rec['n_static_ok']} "
                  f"sim {rec['n_sim']} lift {rec['n_lift']} conform {rec['n_success']}", flush=True)
    for (o, p, part, typ), n in by.items():
        recs.append(dict(object=o, placement=p, part=part, type=typ, source="pose search (by-product of other cells)", n_tried=0, n_static_ok=0,
                         n_sim=0, n_lift=n["n_success"], n_success=n["n_success"], n_shake=n["n_shake"], n_tilt_ok=n["n_tilt_ok"], n_strict=n["n_strict"], example="", example_pose=None))
    recs.sort(key=lambda r: (r["object"], r["placement"], r["part"], r["type"], r["source"]))
    json.dump(recs, open(os.path.join(a.out, f"search_{a.hand}.json"), "w"), indent=0)
    json.dump({"N_SAMPLE": N_SAMPLE, "N_SIM": N_SIM, "seed": a.seed, "gripper": H.GRIPPER_NAME, "cells": len(jobs)}, open(os.path.join(a.out, f"search_{a.hand}_params.json"), "w"))


if __name__ == "__main__":
    main()
