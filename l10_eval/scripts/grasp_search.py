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


def _init(hand_label, r3=None):
    if r3:  # round 3 only: sampler constants changed on the command line (--r3-set)
        R3.update(r3)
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


# ---- round 3: palm-first sampling for `power` (option --round3) ---------------------------------
# Rounds 1 and 2 build `power` from a fingertip opposition and then move the hand towards the object;
# on lying / low objects the fingertips reach the table while the palm is still 3-4 cm away.  Round 3
# starts from the palm: the palm face is put on a surface point of the part (from above = "press",
# from the side / obliquely = "side"), the fingers start flexed by a random amount, the hand is moved
# along the palm normal until the palm hull is within a few mm of the object, and the pose is kept
# only if a kinematic closing sweep (object fixed) brings the thumb and >= 3 fingers onto the object
# before they reach the table.  Type definitions, static-check thresholds and the trial are unchanged.
R3 = dict(
    modes=("press", "side"),  # press: surface normal within 45 deg of straight up; side: the rest (not facing down)
    press_nz=0.7, side_nz_min=-0.2,  # limits of the surface normal's z for the two modes
    p_press=0.5,  # probability of "press" when the part has points for both modes
    normal_jitter_deg=10.0,  # palm normal = -(surface normal), tilted by ~ N(0, sigma)
    p_across=0.8, across_jitter_deg=15.0,  # fingers laid across the object's long axis (else: any turn about the palm normal)
    axis_ratio=1.5,  # the object has a "long axis" if its largest principal extent is this many times the second
    palm_offset_finger=(0.020, 0.070), palm_offset_lateral=(-0.020, 0.020),  # contact point on the palm face relative to the palm centre [m] (finger direction: towards the knuckles)
    flex=(0.0, 0.85), flex_steps=18,  # four-finger pre-shape flexion as a fraction of the range, on a grid ((0, 0) = open fingers)
    thumb_pitch=(0.0, 0.5), thumb_shapes=300,  # thumb pre-shape flexion as a fraction of the range; this many random thumb shapes (roll and yaw over their range)
    gap=(-0.001, 0.003),  # palm hull - object distance aimed at [m] (negative: pressed in; static-check limit is 3 mm)
    gap_iters=4, gap_tol=0.0015,  # moves along the palm normal to reach it, and the accepted error
    table_pen_max=0.004, object_pen_max=0.003,  # pre-shaped hand: deeper than this in the table / object -> candidate dropped
    close_test=True, close_steps=16, close_table_pen=0.003,  # kinematic closing sweep; a finger deeper than this in the table is blocked
    min_fingers=3,  # the sweep must bring the thumb and at least this many fingers onto the object
    wrap_dot=-1.0, wrap_dot_thumb=-1.0,  # optional: their first contacts must face away from the palm at least this much (see _kinematic_close; -1 = no condition, the default)
    candidates=8,  # candidates drawn per sample; the first that passes is the sample
)
FOUR = ("index", "middle", "ring", "pinky")


def _hand_axes():
    """Palm normal, finger direction (wrist -> knuckles, in the palm plane) and lateral axis in the grasp frame."""
    if "axes" not in _S:
        m = _S["palm_n"] / np.linalg.norm(_S["palm_n"])
        kin, hand = _S["kin"], _S["hand"]
        fk = kin.fk(np.eye(4), hand.config["open"])
        f = fk["middle"][0] - _S["palm_p"]
        f = f - (f @ m) * m
        f /= np.linalg.norm(f)
        _S["axes"] = (m, f, np.cross(m, f))
    return _S["axes"]


def _r3_library():
    """Pre-shapes of round 3, each with the hull points of its links in the grasp frame (to test them against the table
    without a collision call): the four fingers at R3["flex_steps"] flexions over the range R3["flex"], the thumb at
    R3["thumb_shapes"] random roll / yaw / flexion settings, and the palm link.  The test is slightly optimistic (extreme points
    along 300 directions); the exact collision check follows in _palm_candidate."""
    if "r3_lib" not in _S:
        hand = _S["hand"]
        rng = np.random.default_rng(0)
        k = np.arange(300) + 0.5  # 300 directions spread over the sphere; a link set is represented by its extreme points along them
        z_, a_ = 1 - 2 * k / 300, np.pi * (1 + 5 ** 0.5) * k
        D = np.column_stack([np.sqrt(1 - z_ ** 2) * np.cos(a_), np.sqrt(1 - z_ ** 2) * np.sin(a_), z_])
        from scipy.spatial import ConvexHull

        def hull(V):
            V = V[ConvexHull(V).vertices]
            return V[np.unique((V @ D.T).argmax(0))]

        fingers, thumb = [], []
        for th in np.linspace(R3["flex"][0], R3["flex"][1], R3["flex_steps"]):
            q = {fg + "_mcp_pitch": float(th * flex_hi(hand, fg + "_mcp_pitch")) for fg in FOUR}
            V = _link_vertices(dict(hand.config["open"], **q))
            fingers.append((q, hull(np.vstack([V[fg] for fg in FOUR]))))
        for _ in range(R3["thumb_shapes"]):
            q = {j: float(rng.uniform(hand.limits[j][0], flex_hi(hand, j))) for j in ("thumb_cmc_roll", "thumb_cmc_yaw")}
            q["thumb_cmc_pitch"] = float(rng.uniform(*R3["thumb_pitch"])) * flex_hi(hand, "thumb_cmc_pitch")
            thumb.append((q, hull(_link_vertices(dict(hand.config["open"], **q))["thumb"])))
        lib_ = dict(fingers=[e[0] for e in fingers], thumb=[e[0] for e in thumb], palm=hull(_link_vertices(hand.config["open"])["palm"]))
        for k, ent in (("fingers", fingers), ("thumb", thumb)):  # all points of all entries in one array, with the start index of each entry
            lib_[k + "_pts"] = np.vstack([e[1] for e in ent])
            lib_[k + "_start"] = np.cumsum([0] + [len(e[1]) for e in ent[:-1]])
        _S["r3_lib"] = lib_
    return _S["r3_lib"]


def _long_axis(ctx):
    """World direction of the object's long axis, or straight up if it has none (cached in ctx)."""
    if "axis" not in ctx:
        P = ctx["Pw"] - ctx["Pw"].mean(0)
        w, v = np.linalg.eigh(P.T @ P / len(P))
        ctx["axis"] = v[:, 2] if np.sqrt(w[2] / max(w[1], 1e-12)) >= R3["axis_ratio"] else np.array([0.0, 0.0, 1.0])
    return ctx["axis"]


def _tilted(rng, v, sigma_deg):
    """Unit vector v turned by ~ N(0, sigma) about a random axis perpendicular to it."""
    a = np.cross(v, rng.normal(size=3))
    if np.linalg.norm(a) < 1e-9 or sigma_deg <= 0:
        return v
    return Rotation.from_rotvec(a / np.linalg.norm(a) * np.radians(rng.normal(0, sigma_deg))).as_matrix() @ v


def _place_kinematic(sim, T, q, pos, quat):
    """Put hand and object at the given poses and update the geometry only (no collision detection; for distance queries)."""
    import mujoco

    m, d = sim.m, sim.d
    m.jnt_range[:] = sim._jnt_range0
    m.body_pos[sim.mount_id] = T[:3, 3]
    m.body_quat[sim.root_id] = trial.mat_to_quat(T[:3, :3])
    mujoco.mj_resetData(m, d)
    d.qpos[sim.obj_qadr:sim.obj_qadr + 3] = pos
    d.qpos[sim.obj_qadr + 3:sim.obj_qadr + 7] = quat
    for k, v in sim.hand.full_joint_cfg(q).items():
        d.qpos[sim.jq[k]] = v
    mujoco.mj_kinematics(m, d)


def _contacts_kinematic(sim, T, q, pos, quat):
    """Contacts of the kinematically placed scene: [(kind a, kind b, dist, normal from a to b)].  Collision detection only;
    the same contacts as GraspSim.static_penetration finds, without the dynamics computed there."""
    import mujoco

    _place_kinematic(sim, T, q, pos, quat)
    mujoco.mj_collision(sim.m, sim.d)
    out = []
    for i in range(sim.d.ncon):
        c = sim.d.contact[i]
        ka, kb = sim.geom_kind.get(int(c.geom[0])), sim.geom_kind.get(int(c.geom[1]))
        if ka is not None and kb is not None:
            out.append((ka, kb, float(c.dist), np.array(c.frame[:3])))
    return out


def _penetration_kinematic(sim, T, q, pos, quat):
    """As GraspSim.static_penetration (deepest hand-table and hand-object penetration [m]), from collision detection only."""
    pen = {"table": 0.0, "object": 0.0}
    for ka, kb, dist, _ in _contacts_kinematic(sim, T, q, pos, quat):
        kinds = {ka, kb}
        if "object" in kinds and "table" in kinds:
            continue
        for k in ("table", "object"):
            if k in kinds and (kinds - {k}):
                pen[k] = max(pen[k], -dist)
    return pen


def _kinematic_close(sim, T, q, flex, pos, quat):
    """Close the flex joints towards their limits with the object fixed (no dynamics).
    Returns {finger: (what, dot)}: what the finger meets first ("object" | "table" | "none") and, for the object,
    dot = (outward surface normal at that contact) . (direction the palm faces).  dot > 0: the finger has come round
    the object and pushes it towards the palm; dot < 0: it pushes the object away from the palm."""
    hand = _S["hand"]
    mw = T[:3, :3] @ _hand_axes()[0]
    first = {}
    for k in range(1, R3["close_steps"] + 1):
        s = k / R3["close_steps"]
        qs = dict(q)
        for j in flex:
            qs[j] = q[j] + s * (hand.limits[j][1] - q[j])
        hit = {}
        for ka, kb, dist, nrm in _contacts_kinematic(sim, T, qs, pos, quat):
            if ka == kb:
                continue
            fg = kb if ka in ("object", "table") else ka
            if "object" in (ka, kb) and "table" not in (ka, kb):
                nrm = nrm * (1.0 if ka == "object" else -1.0)  # outward normal of the object surface
                if hit.get(fg, ("", 0))[0] != "table" and (fg not in hit or dist < hit[fg][2]):
                    hit[fg] = ("object", float(nrm @ mw), dist)  # deepest contact of this finger at this step
            elif "table" in (ka, kb) and "object" not in (ka, kb) and -dist > R3["close_table_pen"]:
                hit[fg] = ("table", 0.0, 0.0)  # the table blocks the finger even if it also touches the object
        for fg, v in hit.items():
            if fg != "palm":
                first.setdefault(fg, v[:2])
        if len(first) == 5:
            break
    return {fg: first.get(fg, ("none", 0.0)) for fg in H.FINGERS}


def _palm_candidate(rng, ctx):
    """One round-3 candidate: (T, cfg, flex joints, hook flag) or None.  See R3 and sample_round3."""
    hand = _S["hand"]
    sim, pos, quat = ctx["sim"], ctx["pos"], ctx["quat"]
    Pw, Nw, idx = ctx["Pw"], ctx["Nw"], ctx["idx"]
    if "r3_idx" not in ctx:
        nz = Nw[idx][:, 2]
        ctx["r3_idx"] = {"press": idx[nz >= R3["press_nz"]], "side": idx[(nz < R3["press_nz"]) & (nz >= R3["side_nz_min"])]}
    avail = [mo for mo in R3["modes"] if len(ctx["r3_idx"][mo])]
    if not avail:
        _count(ctx, "no surface point for the modes")
        return None
    mode = avail[0] if len(avail) == 1 else ("press" if rng.random() < R3["p_press"] else "side")
    i = int(rng.choice(ctx["r3_idx"][mode]))
    p, n = Pw[i], Nw[i]
    m, f, lat = _hand_axes()
    mw = _tilted(rng, -n, R3["normal_jitter_deg"])
    mw /= np.linalg.norm(mw)
    fw = np.cross(_long_axis(ctx), mw)
    if np.linalg.norm(fw) > 0.3 and rng.random() < R3["p_across"]:
        fw = fw / np.linalg.norm(fw) * (1 if rng.random() < 0.5 else -1)
        fw = Rotation.from_rotvec(mw * np.radians(rng.normal(0, R3["across_jitter_deg"]))).as_matrix() @ fw
    else:
        fw = np.cross(mw, rng.normal(size=3))
        fw /= np.linalg.norm(fw)
    T = np.eye(4)
    T[:3, :3] = np.column_stack([mw, fw, np.cross(mw, fw)]) @ np.column_stack([m, f, lat]).T
    c = _S["palm_p"] + f * float(rng.uniform(*R3["palm_offset_finger"])) + lat * float(rng.uniform(*R3["palm_offset_lateral"]))
    T[:3, 3] = p - T[:3, :3] @ c  # palm point on the surface point; the distance of the palm hull is set below
    L = _r3_library()
    lim = -R3["table_pen_max"]
    if (L["palm"] @ T[2, :3]).min() + T[2, 3] < lim - 0.006:  # far in the table: the moves along the palm normal will not free it
        _count(ctx, "palm link in the table")
        return None
    # move along the palm normal until the palm hull is at the aimed distance from the object (the fingers play no part in this)
    q = dict(hand.config["open"])
    target = float(rng.uniform(*R3["gap"]))
    for it in range(R3["gap_iters"] + 1):
        _place_kinematic(sim, T, q, pos, quat)
        gap = _palm_object_gap(sim)
        if abs(gap - target) <= R3["gap_tol"]:
            break
        if it == R3["gap_iters"]:
            _count(ctx, "palm does not reach the object")
            return None
        T[:3, 3] += mw * (gap - target)
    # pre-shape: drawn among the library entries (see _r3_library) whose links stay out of the table at this pose
    rz, tz = T[2, :3], T[2, 3]
    if (L["palm"] @ rz).min() + tz < lim:
        _count(ctx, "palm link in the table")
        return None
    height = lambda P: P[:, 0] * rz[0] + P[:, 1] * rz[1] + P[:, 2] * rz[2]  # noqa: E731  (written out: a large matrix product would start BLAS threads)
    okf = np.nonzero(np.minimum.reduceat(height(L["fingers_pts"]), L["fingers_start"]) + tz >= lim)[0]
    okt = np.nonzero(np.minimum.reduceat(height(L["thumb_pts"]), L["thumb_start"]) + tz >= lim)[0]
    if not len(okf) or not len(okt):
        _count(ctx, "no pre-shape keeps the fingers out of the table" if not len(okf) else "no pre-shape keeps the thumb out of the table")
        return None
    q.update(L["fingers"][int(okf[int(rng.integers(len(okf)))])])
    q.update(L["thumb"][int(okt[int(rng.integers(len(okt)))])])
    pen = _penetration_kinematic(sim, T, q, pos, quat)
    if pen["table"] > R3["table_pen_max"] + 0.001:
        _count(ctx, "hand in the table")
        return None
    if pen["object"] > R3["object_pen_max"]:
        _count(ctx, "fingers or thumb in the object")
        return None
    flex = ("thumb_cmc_pitch",) + tuple(fg + "_mcp_pitch" for fg in FOUR)
    if R3["close_test"]:
        first = _kinematic_close(sim, T, q, flex, pos, quat)
        if first["thumb"][0] != "object":
            _count(ctx, "closing sweep: thumb misses the object")
            return None
        if sum(first[fg][0] == "object" for fg in FOUR) < R3["min_fingers"]:
            _count(ctx, "closing sweep: fewer than 3 fingers reach the object")
            return None
        if first["thumb"][1] < R3["wrap_dot_thumb"] or sum(first[fg][0] == "object" and first[fg][1] >= R3["wrap_dot"] for fg in FOUR) < R3["min_fingers"]:
            _count(ctx, "closing sweep: thumb or fingers do not come round the object")
            return None
    return T, q, flex, False


def sample_round3(rng, typ, ctx):
    """Round-3 pose (power only; other types fall back to round 2): same return value as sample().

      * the palm face (a random point of it between the palm centre and the knuckles) is put on a surface point of the part,
        palm normal against the surface normal: from above ("press") or from the side / obliquely ("side");
      * the fingers lie across the object's long axis in most samples;
      * the four fingers start flexed by a random amount, the thumb at a random roll / yaw / flexion, both drawn
        among the pre-shapes that stay out of the table at this pose;
      * the hand is moved along the palm normal until the palm hull is within -1 .. 3 mm of the object;
      * the pose is dropped if the pre-shaped hand is in the table (> 4 mm) or the object (> 3 mm), or if a
        kinematic closing sweep with the object fixed does not bring the thumb and >= 3 fingers onto the object
        before the table stops them.
    Up to R3["candidates"] candidates are drawn per sample (one sample of the budget = at most one returned pose)."""
    if typ != "power":
        return sample_round2(rng, typ, ctx)
    for _ in range(R3["candidates"]):
        c = _palm_candidate(rng, ctx)
        if c is not None:
            return c
    return None


def _link_vertices(q):
    """{hand geom kind: mesh vertices in the grasp frame} for the actuated-joint configuration q."""
    kin = _S["kin"]
    kin.fk(np.eye(4), q)
    import mujoco

    out = {}
    for g in range(kin.m.ngeom):
        name = mujoco.mj_id2name(kin.m, mujoco.mjtObj.mjOBJ_GEOM, g) or ""
        mid = kin.m.geom_dataid[g]
        if not name.startswith("g_") or mid < 0:
            continue
        v = kin.m.mesh_vert[kin.m.mesh_vertadr[mid]:kin.m.mesh_vertadr[mid] + kin.m.mesh_vertnum[mid]]
        w = v @ kin.d.geom_xmat[g].reshape(3, 3).T + kin.d.geom_xpos[g]
        k = _S["hand"].finger_of(name[2:]) or "palm"
        out[k] = np.vstack([out[k], w]) if k in out else w
    return out


def hand_geometry():
    """Numbers of the hand used in the geometric pre-check of round 3 (all in mm, from the link meshes):

    three_finger_gap  smallest lateral clearance between the two outer fingers of three neighbouring fingers,
                      over all flexions and side-swing (roll) settings.  An object whose largest dimension is
                      smaller cannot touch three fingers at once, whatever the pose.
    curl_depth        list of (pre-shape flexion fraction, depth): how far in front of the palm face the four
                      fingers come while closing from that pre-shape to the joint limit.
    palm_half_width / palm_to_wrist   lateral half-width of the palm link and distance palm centre -> wrist end,
                      both measured from the palm centre along the palm face."""
    hand = _S["hand"]
    m, f, lat = _hand_axes()
    rng_l = {fg: [np.inf, -np.inf] for fg in FOUR}
    grid = np.linspace(0, 1, 21)
    depth = np.zeros(len(grid))
    rolls = [j for j in hand.actuated if j.endswith("_mcp_roll")]
    for r in (0, 1):
        for a, s in enumerate(grid):
            q = dict(hand.config["open"])
            for j in rolls:
                q[j] = hand.limits[j][r]
            for fg in FOUR:
                q[fg + "_mcp_pitch"] = s * hand.limits[fg + "_mcp_pitch"][1]
            V = _link_vertices(q)
            for fg in FOUR:
                l = (V[fg] - _S["palm_p"]) @ lat
                rng_l[fg] = [min(rng_l[fg][0], l.min()), max(rng_l[fg][1], l.max())]
                if r == 0:
                    depth[a] = max(depth[a], float(((V[fg] - _S["palm_p"]) @ m).max()))
    order = sorted(FOUR, key=lambda fg: rng_l[fg][0])
    gaps = [rng_l[order[k + 2]][0] - rng_l[order[k]][1] for k in range(len(order) - 2)]
    V = _link_vertices(hand.config["open"])["palm"] - _S["palm_p"]
    curl = [(round(float(grid[a]), 2), round(float(depth[a:].max()) * 1000, 1)) for a in range(0, len(grid), 2)]
    return dict(three_finger_gap=round(float(min(gaps)) * 1000, 1), curl_depth=curl,
                palm_half_width=round(float(np.abs(V @ lat).max()) * 1000, 1), palm_to_wrist=round(float(-(V @ f).min()) * 1000, 1),
                palm_to_knuckle=round(float((V @ f).max()) * 1000, 1))


def geometry_cell(job):
    """Geometric pre-check of one `power` cell (no simulation): sizes of the object and the part against the hand numbers.
    excluded = a reason why palm + thumb + three fingers cannot touch the object at once, or "" (= not excluded, which is
    not a statement that the grasp exists)."""
    oid, placement, part = job[:3]
    c = context(oid, placement)
    hg = _S.setdefault("hand_geometry", hand_geometry())
    out = dict(object=oid, placement=placement, part=part, type="power", stable=bool(c["stable"]), excluded="")
    names = list(c["obj"]["label_names"])
    if not c["stable"]:
        out["excluded"] = "placement not stable"
        return out
    if part not in names:
        out["excluded"] = "not a single labelled part (cannot be aimed at)"
        return out
    P = c["Pw"]
    Q = P[c["obj"]["labels"] == names.index(part)]

    def longest(X):  # largest extent along a principal direction
        Y = X - X.mean(0)
        _, v = np.linalg.eigh(Y.T @ Y / len(Y))
        return float(np.ptp(Y @ v, axis=0).max())

    from scipy.spatial import ConvexHull
    from scipy.spatial.distance import pdist

    hv = P[ConvexHull(P).vertices]
    lo, diag = longest(P), float(pdist(hv[np.linspace(0, len(hv) - 1, min(len(hv), 3000)).astype(int)]).max())  # diag: largest distance between two surface points
    out.update(object_top_mm=round(float(P[:, 2].max()) * 1000, 1), part_top_mm=round(float(Q[:, 2].max()) * 1000, 1),
               part_bottom_mm=round(float(Q[:, 2].min()) * 1000, 1), object_longest_mm=round(lo * 1000, 1), object_diameter_mm=round(diag * 1000, 1),
               part_longest_mm=round(longest(Q) * 1000, 1), three_finger_gap_mm=hg["three_finger_gap"],
               open_curl_depth_mm=hg["curl_depth"][0][1])
    # fingers closing from the open pre-shape under a palm resting on the part's top reach the table before they are fully curled
    out["fingers_reach_table_from_open"] = bool(out["part_top_mm"] < hg["curl_depth"][0][1])
    if diag * 1000 < hg["three_finger_gap"]:
        out["excluded"] = (f"object too small for three fingers: largest distance between two surface points {out['object_diameter_mm']} mm, "
                           f"clearance between the outer two of three neighbouring fingers >= {hg['three_finger_gap']} mm")
    return out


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


def run_cell_round3(job):
    return run_cell(job, sampler=sample_round3, source="pose search, round 3")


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
    fn = sample_round3 if r2 == 3 else (sample_round2 if r2 else sample)
    if r2 == 3:
        out["round3"] = True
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


def r3_overrides(a):
    out = {}
    for kv in a.r3_set or []:
        k, v = kv.split("=", 1)
        if k not in R3:
            raise SystemExit(f"--r3-set: unknown key {k}")
        v = json.loads(v)
        out[k] = tuple(v) if isinstance(v, list) else v
    return out


def round3_cells(a):
    """Power cells for round 3: given with --cells, or the power rows of the coverage table whose verdict is not 'feasible'."""
    if a.cells:
        return [tuple(c.split(":"))[:3] + ("power",) for c in a.cells]
    import csv

    with open(a.coverage, newline="") as f:
        rows = [r for r in csv.DictReader(f) if r["type"] == "power" and r["verdict"] != "feasible"]
    return [(r["object"], r["placement"], r["part"], "power") for r in rows if not a.objects or r["object"] in a.objects]


def main_round3(a):
    ov = r3_overrides(a)
    R3.update(ov)
    cells_ = round3_cells(a)
    os.makedirs(a.out, exist_ok=True)
    with mp.Pool(a.workers, initializer=_init, initargs=(a.hand, ov)) as pool:
        geo = pool.map(geometry_cell, cells_, chunksize=1)
        hg = pool.apply(hand_geometry)
        json.dump({"hand": hg, "cells": geo}, open(os.path.join(a.out, f"geometry_{a.hand}{a.tag}.json"), "w"), indent=1)
        for g in geo:
            print("geometry", g["object"], g["placement"], g["part"], "EXCLUDED: " + g["excluded"] if g["excluded"] else "ok", flush=True)
        if a.geometry_only:
            return
        excl = {(g["object"], g["placement"], g["part"]): g["excluded"] for g in geo if g["excluded"]}
        todo = [c for c in cells_ if c[:3] not in excl]
        jobs = [c + (a.seed * 100003 + 70000 + cells_.index(c),) for c in todo]  # the seed of a cell does not depend on which other cells are excluded
        recs, by = [], {}

        def dump():
            out = list(recs)
            for (o, p, part, typ), n in by.items():
                out.append(dict(object=o, placement=p, part=part, type=typ, source="pose search, round 3 (by-product of other cells)", n_tried=0, n_static_ok=0,
                                n_sim=0, n_lift=n["n_success"], n_success=n["n_success"], n_shake=n["n_shake"], n_tilt_ok=n["n_tilt_ok"], n_strict=n["n_strict"], example="", example_pose=None))
            out.sort(key=lambda r: (r["object"], r["placement"], r["part"], r["type"], r["source"]))
            tmp = os.path.join(a.out, f"search_{a.hand}{a.tag}.json.tmp")
            json.dump(out, open(tmp, "w"), indent=0)
            os.replace(tmp, os.path.join(a.out, f"search_{a.hand}{a.tag}.json"))
            done = {(r["object"], r["placement"], r["part"], r["type"]) for r in recs}
            json.dump({"N_SAMPLE": N_SAMPLE, "N_SIM": N_SIM, "seed": a.seed, "gripper": H.GRIPPER_NAME, "sampler": "round 3", "sampler_params": R3,
                       "selection": "given with --cells" if a.cells else "power cells of the coverage table whose verdict is not 'feasible'",
                       "cells_selected": len(cells_), "cells_excluded_by_geometry": {":".join(k): v for k, v in excl.items()},
                       "cells_searched": len(jobs), "cells_done": len(recs), "cells_not_run": [":".join(c) for c in todo if c not in done]},
                      open(os.path.join(a.out, f"search_{a.hand}{a.tag}_params.json"), "w"), indent=1)

        for k, (rec, b) in enumerate(pool.imap(run_cell_round3, jobs, chunksize=1)):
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
    ap.add_argument("--round3", action="store_true", help="use the round-3 sampler for power (see sample_round3); needs --coverage or --cells")
    ap.add_argument("--coverage", default=None, help="round 3: coverage_<hand>.csv; its power cells whose verdict is not 'feasible' are searched")
    ap.add_argument("--cells", nargs="*", default=None, metavar="OBJECT:PLACEMENT:PART", help="round 3: search these power cells instead of the --coverage selection")
    ap.add_argument("--r3-set", nargs="*", default=None, metavar="KEY=JSON", help="round 3: change sampler constants of R3, e.g. modes='[\"press\"]' flex='[0,0]'")
    ap.add_argument("--geometry-only", action="store_true", help="round 3: write the geometric pre-check (geometry_<hand>.json) and stop")
    ap.add_argument("--tag", default="", help="round 3: suffix of the output file names (search_<hand><tag>.json)")
    a = ap.parse_args()
    if a.diagnose is not None:
        jobs = [tuple(c.split(":")) + (a.seed, a.diagnose_n, 3 if a.round3 else a.round2) for c in a.diagnose]
        with mp.Pool(min(a.workers, len(jobs)), initializer=_init, initargs=(a.hand, r3_overrides(a))) as pool:
            res = pool.map(diagnose_cell, jobs, chunksize=1)
        if a.out:
            os.makedirs(a.out, exist_ok=True)
            json.dump(res, open(os.path.join(a.out, f"diagnose_{a.hand}{'_round3' if a.round3 else ('_round2' if a.round2 else '')}.json"), "w"), indent=1)
        for r in res:
            print(json.dumps(r, ensure_ascii=False))
        return
    if a.render:
        return render(a.render, a.hand, a.out or os.path.join(os.path.dirname(a.render), "examples"))
    if a.round3:
        return main_round3(a)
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
