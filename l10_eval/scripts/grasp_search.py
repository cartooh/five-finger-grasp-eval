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


def _count(ctx, key):
    """Diagnosis only: count why the sampler gave up (ctx["stats"] is absent in normal runs)."""
    if ctx.get("stats") is not None:
        ctx["stats"][key] += 1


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
        _count(ctx, "no opposite surface")
        return None
    w = float(t[m].max() if (typ == "rim_outside" or rng.random() < 0.5) else t[m].min())
    ok = [e for e in L if w + 0.010 <= e["ap"] <= w + 0.045]
    if not ok:
        _count(ctx, "no pre-shape for width")
        return None
    e = ok[int(rng.integers(len(ok)))]
    T[:3, :3] = rot_align(e["u"], -n if rng.random() < 0.5 else n, phi)
    T[:3, 3] = (p - n * w / 2) - T[:3, :3] @ e["mid"]
    if typ == "power":  # move along the approach axis so that the object sits against the palm, not at the fingertips
        T[:3, 3] += T[:3, 2] * float(rng.uniform(0.02, 0.09))
    fs = FINGERSETS[kind]
    q = others_cfg(rng, hand, dict(e["cfg"]), fs)
    return T, q, ("thumb_cmc_pitch",) + tuple(f + "_mcp_pitch" for f in fs), False


# ---- round 2: table-aware sampling (option --round2) -----------------------------------------
# The first round turns the hand uniformly about the opposition axis and, for `power`, pushes it
# 20-90 mm along the approach axis whatever the object: for parts close to the table nearly every
# pose then has the palm or a finger in the table.  Round 2 keeps the pre-shape libraries, the
# type definitions, the static-check thresholds and the trial, and changes only where poses are drawn:
R2 = dict(
    p_horizontal=0.85,  # probability of taking the surface point among those with a near-horizontal normal (|n_z| < 0.4)
    aperture_margin=(0.004, 0.045),  # pre-shape aperture - part width [m] (round 1: 0.010 .. 0.045)
    side_min_height=0.035,  # a level approach is tried only for surface points at least this high above the table
    p_side=0.4,  # ... with this probability
    down_sigma_deg=20.0, down_max_deg=45.0,  # approach from above: tilt from the vertical ~ N(0, sigma), clipped
    p_oblique=0.35, oblique_deg=(15.0, 75.0),  # otherwise from above: elevation of the approach below the horizontal, uniform
    side_deg=(-10.0, 20.0),  # level approach: elevation below the horizontal, uniform
    power_push_max=0.09,  # power: largest travel along the approach axis [m] (round 1: uniform 0.02 .. 0.09)
    power_table_pen=(0.0, 0.004),  # power from above: the hand goes down until its lowest point is this deep in the table (limit 0.005)
    power_push_frac=(0.3, 1.0),  # power: fraction of the possible travel (from above: the full travel in half of the samples)
    power_backoff=0.6, power_backoff_steps=3,  # power: shorten the travel while the pre-shaped hand is > 3 mm in the object
    power_refine_steps=2,  # ... then bisect between the last free and the last blocked travel
    power_candidates=6, power_palm_gap=0.010,  # power: draw up to 6 candidates per sample, stop at the first with the palm within 10 mm of the object, else keep the closest
    table_lift_from=0.004, table_lift_to=(0.001, 0.004), table_lift_max=0.012,  # any type: raise a hand that is in the table
)


def _hand_table_gap(sim):
    """Signed distance [m] between the hand and the table in the current kinematic state (negative: in the table)."""
    import mujoco

    best = 0.2
    for g, k in sim.geom_kind.items():
        if k not in ("object", "table"):
            best = min(best, mujoco.mj_geomDistance(sim.m, sim.d, g, sim.table_geom, 0.2, None))
    return float(best)


def _palm_object_gap(sim):
    """Signed distance [m] between the palm link and the object in the current kinematic state (at most 0.05)."""
    import mujoco

    palm = [g for g, k in sim.geom_kind.items() if k == "palm"]
    objs = [g for g, k in sim.geom_kind.items() if k == "object"]
    return float(min([mujoco.mj_geomDistance(sim.m, sim.d, a, b, 0.05, None) for a in palm for b in objs] + [0.05]))


def _lift_out_of_table(rng, T, q, ctx):
    """Raise the hand (world z) if it is more than 4 mm in the table; at most 12 mm, so the pads stay near their target."""
    pen = ctx["sim"].static_penetration(T, q, ctx["pos"], ctx["quat"])["table"]
    if pen > R2["table_lift_from"]:
        dz = pen - float(rng.uniform(*R2["table_lift_to"]))
        if dz > R2["table_lift_max"]:
            _count(ctx, "deeper in the table than the lift allows")
            return None
        T[2, 3] += dz
    return T


def sample_round2(rng, typ, ctx):
    """Round-2 pose for the type: same return value as sample().  ctx additionally holds sim and quat.

    Opposition types (power, multi_tip, tripod, pinch_*, lateral, rim_outside):
      * the surface point is taken where the surface normal is near-horizontal, so the thumb-finger
        line is level and neither of them has to be under the part;
      * the turn about that line is not uniform: the approach axis points down (tilt ~ N(0, 20 deg)),
        obliquely down (15-75 deg below the horizontal) or, for points >= 35 mm above the table,
        about level.  With the line level and the approach not pointing up, the palm never faces up,
        i.e. the back of the hand is away from the table;
      * power: the travel along the approach axis follows from the geometry instead of 20-90 mm:
        from above the hand goes down until its lowest point reaches the table (so the part is as
        deep between thumb and fingers as the table allows), otherwise up to 90 mm; in both cases
        the travel is shortened until the pre-shaped hand is clear of the object; of up to six
        such candidates the sample is the first whose palm is within 10 mm of the object, else the
        one with the palm closest (one sample of the budget = one returned pose);
      * pre-shape aperture from part width + 4 mm (round 1: + 10 mm).
    All types (also the handle types, otherwise sampled as in round 1): a hand that ends more than
    4 mm in the table is raised to 1-4 mm, by at most 12 mm."""
    if typ in HANDLE:
        s = sample(rng, typ, ctx)
        if s is None or _lift_out_of_table(rng, s[0], s[1], ctx) is None:
            return None
        return s
    best = None
    for _ in range(R2["power_candidates"] if typ == "power" else 1):
        c = _opposition_round2(rng, typ, ctx)
        if c is None:
            continue
        c = (c[0], c[1] if c[1] >= -0.003 else 1.0)  # a palm inside the object fails the static check anyway: rank it last
        if best is None or c[1] < best[1]:
            best = c
        if best[1] <= R2["power_palm_gap"]:
            break
    return None if best is None else best[0]


def _opposition_round2(rng, typ, ctx):
    """One round-2 candidate for an opposition type: ((T, cfg, flex joints, hook flag), palm-object gap [m]; 0 unless power) or None."""
    hand = _S["hand"]
    sim, pos, quat = ctx["sim"], ctx["pos"], ctx["quat"]
    Pw, Nw, idx = ctx["Pw"], ctx["Nw"], ctx["idx"]
    hz = ctx.get("idx_h")
    if hz is None:
        hz = ctx["idx_h"] = idx[np.abs(Nw[idx][:, 2]) < 0.4]
    i = int(rng.choice(hz if (len(hz) and rng.random() < R2["p_horizontal"]) else idx))
    p, n = Pw[i], Nw[i]
    kind = "multi_tip" if typ == "power" else typ
    if typ == "rim_outside":
        kind = str(rng.choice(["pinch_ti", "pinch_tm", "tripod"]))
    L = lib(kind)
    d = Pw - p
    t = d @ -n
    m = (np.linalg.norm(d - np.outer(t, -n), axis=1) < 0.004) & (t > 0.003)
    if not m.any():
        _count(ctx, "no opposite surface")
        return None
    w = float(t[m].max() if (typ == "rim_outside" or rng.random() < 0.5) else t[m].min())
    ok = [e for e in L if w + R2["aperture_margin"][0] <= e["ap"] <= w + R2["aperture_margin"][1]]
    if not ok:
        _count(ctx, "no pre-shape for width")
        return None
    e = ok[int(rng.integers(len(ok)))]
    b = -n if rng.random() < 0.5 else n
    up = np.array([0.0, 0.0, 1.0])
    h = np.cross(b, up)
    T = np.eye(4)
    from_above = True
    if np.linalg.norm(h) < 0.3:  # thumb-finger line steep: no preferred turn
        phi = float(rng.uniform(0, 2 * np.pi))
        from_above = False
    else:
        h = h / np.linalg.norm(h) * (1 if rng.random() < 0.5 else -1)
        if p[2] >= R2["side_min_height"] and rng.random() < R2["p_side"]:
            el = np.radians(rng.uniform(*R2["side_deg"]))
            from_above = False
        elif rng.random() < R2["p_oblique"]:
            el = np.radians(rng.uniform(*R2["oblique_deg"]))
        else:
            el = np.radians(90.0 - min(abs(rng.normal(0, R2["down_sigma_deg"])), R2["down_max_deg"]))
        tgt = np.cos(el) * h - np.sin(el) * up
        z0 = rot_align(e["u"], b, 0.0)[:, 2]
        z0p, tp_ = z0 - (z0 @ b) * b, tgt - (tgt @ b) * b
        phi = float(np.arctan2(b @ np.cross(z0p, tp_), z0p @ tp_)) if min(np.linalg.norm(z0p), np.linalg.norm(tp_)) > 1e-6 else float(rng.uniform(0, 2 * np.pi))
    T[:3, :3] = rot_align(e["u"], b, phi)
    T[:3, 3] = (p - n * w / 2) - T[:3, :3] @ e["mid"]
    fs = FINGERSETS[kind]
    q = others_cfg(rng, hand, dict(e["cfg"]), fs)
    if typ == "power":
        z = T[:3, 2].copy()
        sim.static_penetration(T, q, pos, quat)
        if from_above and z[2] < -0.3:
            hi = min(R2["power_push_max"], (_hand_table_gap(sim) + float(rng.uniform(*R2["power_table_pen"]))) / -z[2])
            s = hi if (hi <= 0 or rng.random() < 0.5) else hi * float(rng.uniform(*R2["power_push_frac"]))
        else:
            s = R2["power_push_max"] * float(rng.uniform(*R2["power_push_frac"]))
        if s > 0:
            def free(s_):
                T2 = T.copy()
                T2[:3, 3] += z * s_
                return sim.static_penetration(T2, q, pos, quat)["object"] <= 0.003

            blocked = None
            for _ in range(R2["power_backoff_steps"]):
                if free(s):
                    break
                blocked, s = s, s * R2["power_backoff"]
            if blocked is not None:  # refine between the last free and the last blocked travel
                lo_, hi_ = (s, blocked) if free(s) else (0.0, s)
                for _ in range(R2["power_refine_steps"]):
                    mid_ = 0.5 * (lo_ + hi_)
                    lo_, hi_ = (mid_, hi_) if free(mid_) else (lo_, mid_)
                s = lo_
        T[:3, 3] += z * s
    if _lift_out_of_table(rng, T, q, ctx) is None:
        return None
    gap = 0.0
    if typ == "power":
        sim.static_penetration(T, q, pos, quat)
        gap = _palm_object_gap(sim)
    return (T, q, ("thumb_cmc_pitch",) + tuple(f + "_mcp_pitch" for f in fs), False), gap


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


def run_cell_round2(job):
    return run_cell(job, sampler=sample_round2, source="pose search, round 2")


def run_cell(job, sampler=None, source="pose search"):
    sample = sampler or globals()["sample"]  # noqa: F811  (round 1 unless a sampler is given)
    oid, placement, part, typ, seed = job
    c = context(oid, placement)
    obj, sim, pos, quat, Ro = c["obj"], c["sim"], c["pos"], c["quat"], c["Ro"]
    ocfg = _S["cfg"][oid]
    rec = dict(object=oid, placement=placement, part=part, type=typ, source=source, n_tried=0, n_static_ok=0, n_sim=0,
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
               hole=ocfg.get("handle_hole") if part == "handle" else None, sim=sim, quat=quat)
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


def cell_ctx(c, ocfg, part):
    """Sampling context of one cell (same content as in run_cell) or None if the part does not exist."""
    names = list(c["obj"]["label_names"])
    if part not in names:
        return None
    idx = np.nonzero(c["obj"]["labels"] == names.index(part))[0]
    return dict(Pw=c["Pw"], Nw=c["Nw"], idx=idx, pos=c["pos"], Ro=c["Ro"], under=idx[c["Nw"][idx][:, 2] < -0.3],
                hole=ocfg.get("handle_hole") if part == "handle" else None)


def diagnose_cell(job):
    """Why do sampled poses fail the static checks?  No simulation.  job = (object, placement, part, type, seed, n, round2).
    Every sample ends in exactly one class: sampler gave up / table / object / table+object / approach path / passes."""
    oid, placement, part, typ, seed, n, r2 = job
    c = context(oid, placement)
    sim, pos, quat = c["sim"], c["pos"], c["quat"]
    out = dict(object=oid, placement=placement, part=part, type=typ, round2=bool(r2), n=n, stable=bool(c["stable"]))
    ctx = cell_ctx(c, _S["cfg"][oid], part)
    if not c["stable"] or ctx is None:
        return out
    ctx.update(stats=collections.Counter(), sim=sim, quat=quat)
    P = c["Pw"][ctx["idx"]]
    out["part_top_mm"] = round(float(P[:, 2].max()) * 1000, 1)
    out["part_extent_mm"] = [round(float(v) * 1000, 1) for v in P.max(0) - P.min(0)]
    rng = np.random.default_rng(seed)
    cnt, who, pal = collections.Counter(), collections.Counter(), collections.Counter()
    fn = sample_round2 if r2 else sample
    for _ in range(n):
        s = fn(rng, typ, ctx)
        if s is None:
            cnt["sampler gave up"] += 1
            continue
        T, q, flex, hook = s
        pen = sim.static_penetration(T, q, pos, quat)
        tb, ob = pen["table"] > 0.005, pen["object"] > 0.003
        if tb or ob:
            cnt["table+object" if tb and ob else ("table" if tb else "object")] += 1
            if tb:  # which hand link is deepest in the table, and how is the palm turned
                deep = collections.defaultdict(float)
                for ka, kb, dist, _, _ in sim.contacts():
                    if "table" in (ka, kb) and "object" not in (ka, kb):
                        k = kb if ka == "table" else ka
                        deep[k] = max(deep[k], -dist)
                who[max(deep, key=deep.get)] += 1
                pz = float((T[:3, :3] @ _S["palm_n"])[2])
                pal["down" if pz < -0.5 else ("up" if pz > 0.5 else "sideways")] += 1
            continue
        extra = []
        if typ in HANDLE:
            _S["kin"].fk(T, q)
            ax = T[:3, :3] @ _S["kin"].d.site_xmat[_S["kin"].site["index"]].reshape(3, 3)[:, 2]
            extra = [ax, -ax]
        worst, _v = choose_approach(sim, T, q, pos, quat, extra, 0.06)
        cnt["approach path" if worst > 0.003 else "passes"] += 1
    out.update(counts=dict(cnt), sampler=dict(ctx["stats"]), table_deepest_link=dict(who), table_palm_facing=dict(pal))
    return out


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


def round2_cells(first, types=None, objs=None):
    """Cells for round 2: direct first-round records with no strict success (stable placements only),
    ordered power first, then cells in which nothing was simulated, then the rest."""
    todo = [r for r in first if "by-product" not in r["source"] and r["n_strict"] == 0 and r.get("note") != "placement not stable"
            and (not types or r["type"] in types) and (not objs or r["object"] in objs)]
    todo.sort(key=lambda r: (r["type"] != "power", r["n_sim"] > 0, r["type"] in HANDLE, r["object"], r["placement"], r["part"], r["type"]))
    return [(r["object"], r["placement"], r["part"], r["type"]) for r in todo]


def main_round2(a):
    todo = round2_cells(json.load(open(a.first)), a.types, a.objects)
    jobs = [c + (a.seed * 100003 + 50000 + i,) for i, c in enumerate(todo)]
    os.makedirs(a.out, exist_ok=True)
    recs, by = [], {}

    def dump():
        out = list(recs)
        for (o, p, part, typ), n in by.items():
            out.append(dict(object=o, placement=p, part=part, type=typ, source="pose search, round 2 (by-product of other cells)", n_tried=0, n_static_ok=0,
                            n_sim=0, n_lift=n["n_success"], n_success=n["n_success"], n_shake=n["n_shake"], n_tilt_ok=n["n_tilt_ok"], n_strict=n["n_strict"], example="", example_pose=None))
        out.sort(key=lambda r: (r["object"], r["placement"], r["part"], r["type"], r["source"]))
        tmp = os.path.join(a.out, f"search_{a.hand}.json.tmp")
        json.dump(out, open(tmp, "w"), indent=0)
        os.replace(tmp, os.path.join(a.out, f"search_{a.hand}.json"))
        done = {(r["object"], r["placement"], r["part"], r["type"]) for r in recs}
        json.dump({"N_SAMPLE": N_SAMPLE, "N_SIM": N_SIM, "seed": a.seed, "gripper": H.GRIPPER_NAME, "sampler": "round 2", "sampler_params": R2,
                   "selection": "first-round direct cells with n_strict == 0, stable placement", "cells_selected": len(jobs), "cells_done": len(recs),
                   "cells_not_run": [":".join(c) for c in todo if c not in done]},
                  open(os.path.join(a.out, f"search_{a.hand}_params.json"), "w"), indent=1)

    # imap (ordered) keeps the priority order of round2_cells when the run is stopped early
    with mp.Pool(a.workers, initializer=_init, initargs=(a.hand,)) as pool:
        for k, (rec, b) in enumerate(pool.imap(run_cell_round2, jobs, chunksize=1)):
            recs.append(rec)
            for (part, typ, fld), n in b.items():
                by.setdefault((rec["object"], rec["placement"], part, typ), collections.Counter())[fld] += n
            print(f"[{k + 1}/{len(jobs)}] {rec['object']}@{rec['placement']} {rec['part']} {rec['type']}: tried {rec['n_tried']} static-ok {rec['n_static_ok']} "
                  f"sim {rec['n_sim']} lift {rec['n_lift']} conform {rec['n_success']} strict {rec['n_strict']}", flush=True)
            dump()
    dump()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--objects", nargs="*", default=None)
    ap.add_argument("--types", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=10)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--render", default=None, help="search_<hand>.json: write one image and video per cell example")
    ap.add_argument("--diagnose", nargs="*", default=None, metavar="OBJECT:PLACEMENT:PART:TYPE",
                    help="no simulation: print why sampled poses fail the static checks for these cells")
    ap.add_argument("--diagnose-n", type=int, default=2000)
    ap.add_argument("--round2", action="store_true", help="use the round-2 sampler (see sample_round2); needs --first")
    ap.add_argument("--first", default=None, help="round 2: search_<hand>.json of the first round; only its direct cells with n_strict == 0 are searched")
    a = ap.parse_args()
    if a.diagnose is not None:
        jobs = [tuple(c.split(":")) + (a.seed, a.diagnose_n, a.round2) for c in a.diagnose]
        with mp.Pool(min(a.workers, len(jobs)), initializer=_init, initargs=(a.hand,)) as pool:
            res = pool.map(diagnose_cell, jobs, chunksize=1)
        if a.out:
            os.makedirs(a.out, exist_ok=True)
            json.dump(res, open(os.path.join(a.out, f"diagnose_{a.hand}{'_round2' if a.round2 else ''}.json"), "w"), indent=1)
        for r in res:
            print(json.dumps(r, ensure_ascii=False))
        return
    if a.render:
        return render(a.render, a.hand, a.out or os.path.join(os.path.dirname(a.render), "examples"))
    if a.round2:
        return main_round2(a)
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
