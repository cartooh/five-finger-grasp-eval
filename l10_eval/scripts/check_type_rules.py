# SPDX-License-Identifier: Apache-2.0
"""Do the stored example grasps satisfy the definition their type name suggests?

``l10eval.taxonomy.classify`` assigns a grasp type from the set of fingers that hold the
object and a few kinematic tests; the rules are looser than the type names (see
docs/GRASP_TYPES.ja.md).  This script does not change any rule or verdict.  It replays the
stored example poses once (same trial parameters as robustness_examples.replay /
grasp_search.render: stored pre-shape, flex joints, hook flag, approach direction,
pre-grasp distance 0.06 m), reads the hand-object contacts at the last step of the hold
phase (the state from which the trial takes ``fingers_holding``) and applies a stricter,
geometric test per type:

  rim_outside   thumb contacts and other-finger contacts on opposite sides of the rim axis
                (angle between the force-weighted mean radial directions > OPPOSITE_DEG) and
                on the outer surface (>= OUTER_SHARE of the normal force of each group on
                contacts with radius >= OUTER_RATIO x outer radius at that height and a
                hand->object normal whose inward radial component is >= INWARD_MIN).
                Recorded as well, not part of the verdict: fingers with a vertex inside the cup.
  pinch_ti / pinch_tm / tripod
                distal-only: the normal force on all hand links other than the five distal
                links (palm, metacarpal, proximal, middle phalanx) is <= NONDISTAL_N in total.
  lateral       in the frame of the index link that carries most index force (flexion axis
                +Y, finger along +Z, palmar side +X): the index contact normal is within
                LATERAL_DEG of the radial (thumb-side) lateral axis, and the thumb pushes
                within LATERAL_DEG of the opposite direction.
  through_thumb / through_thumb_top / hook1 / hook2
                a holding non-thumb finger passes through the handle opening: a segment of
                its centre line (proximal, middle, distal link frames, fingertip) crosses
                the mid-plane of the handle inside the opening.  The opening is derived from
                the visual mesh: slices y = const of the canonical object (handle towards +X)
                are rasterised (even-odd rule) and the empty region that is enclosed by
                material and lies outside the body radius is the opening; the slices that
                have one give the handle slab, its middle the mid-plane.

Examples whose replay does not lift the object, or lifts it with another type, are listed
separately and get no verdict.

Output (--out, default l10_eval/results/2026-12-09_coverage):
  type_rule_check_<hand>.csv   one row per replayed example
  type_rule_check.md           Japanese summary of all type_rule_check_*.csv in --out; the
                               part below the line MANUAL_MARK is kept as it is
  <figs>/type_rule_fail_<hand>_<n>.jpg   stills of failing examples at the end of the hold (--figs N, default 6).
                               Dots: contact points; lines: from the mean contact point of a finger out
                               through the finger, against its push direction (thumb magenta, other
                               fingers yellow, palm cyan).  The green dots are the pad sites of the model.

    L10EVAL_GRIPPER=<gripper> MUJOCO_GL=egl python l10_eval/scripts/check_type_rules.py --hand v6 --workers 3
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import multiprocessing as mp
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
L10 = os.path.dirname(HERE)
GRIPPERS = {"v6": "linkerhand_l10", "l20lite": "linkerhand_l20lite"}
CHECK_TYPES = ["rim_outside", "pinch_ti", "pinch_tm", "tripod", "lateral", "through_thumb", "through_thumb_top", "hook1", "hook2"]
RULE_OF = {"rim_outside": "rim", "pinch_ti": "distal", "pinch_tm": "distal", "tripod": "distal", "lateral": "lateral",
           "through_thumb": "hole", "through_thumb_top": "hole", "hook1": "hole", "hook2": "hole"}
SOURCES = [("round1", "results/2026-12-09_coverage/search_{hand}.json"), ("round2", "results/2026-12-09_coverage/round2/search_{hand}.json"),
           ("brace", "results/2026-12-09_brace-{hand}/search_{hand}.json")]
MANUAL_MARK = "<!-- below this line: written by hand, kept by check_type_rules.py -->"

OPPOSITE_DEG = 120.0  # rim_outside: thumb vs other fingers, angle about the rim axis
OUTER_RATIO = 0.9  # contact radius / outer radius at the contact height
INWARD_MIN = 0.5  # inward radial component of the hand->object contact normal (60 deg cone)
OUTER_SHARE = 0.5  # share of a group's normal force that must be on outer-surface contacts
INSIDE_DEPTH = 0.003  # m below the rim top before a vertex counts as inside the cup
NONDISTAL_N = 0.05  # N, same size as the 0.05 N that taxonomy uses for "finger holds"
LATERAL_DEG = 45.0
HOLE_RES = 0.0005  # m, raster of the handle slices
HOLE_MIN_AREA = 1e-4  # m^2
FINGERS = ("thumb", "index", "middle", "ring", "pinky")
FIG_AZ = (20, 65, 110, 155, 200, 245, 290, 335)
FIG_EL = (15, -20, -50, -80)
FIG_DIST = 0.32
SPECIAL_VIEW_MIN = 0.1  # a rule-specific view is used if every contacting link shows >= this share of its best pixel count
LINE_LEN = 0.045  # m, length of the push-direction lines in the figures

gs = H = taxonomy = trial = mujoco = None
_GEO = {}


def _imports():
    global gs, H, taxonomy, trial, mujoco
    import mujoco as _mj

    sys.path.insert(0, HERE)
    import grasp_search as _gs  # puts ../src on the path
    from l10eval import hand as _H, taxonomy as _tax, trial as _trial

    gs, H, taxonomy, trial, mujoco = _gs, _H, _tax, _trial, _mj


# ------------------------------------------------------------------ object geometry
def _slice_empty_enclosed(mesh, y0, x_min):
    """Largest empty region of the slice y = y0 that material encloses and whose centre has x > x_min.

    Returns (mask[z, x], xs, zs) or None."""
    import trimesh
    from scipy import ndimage

    seg = trimesh.intersections.mesh_plane(mesh, [0, 1, 0], [0, y0, 0])
    if len(seg) == 0:
        return None
    seg = seg[:, :, [0, 2]]
    lo, hi = mesh.bounds[0, [0, 2]] - 0.004, mesh.bounds[1, [0, 2]] + 0.004
    xs, zs = np.arange(lo[0], hi[0], HOLE_RES) + HOLE_RES / 2, np.arange(lo[1], hi[1], HOLE_RES) + HOLE_RES / 2
    a, b = seg[:, 0], seg[:, 1]
    solid = np.zeros((len(zs), len(xs)), bool)
    for i, z in enumerate(zs):
        k = (a[:, 1] > z) != (b[:, 1] > z)
        xc = a[k, 0] + (z - a[k, 1]) / (b[k, 1] - a[k, 1]) * (b[k, 0] - a[k, 0])
        solid[i] = (np.sum(xc[None, :] > xs[:, None], axis=1) % 2) == 1
    lab, n = ndimage.label(~solid)
    border = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
    best = None
    for l in range(1, n + 1):
        if l in border:
            continue
        m = lab == l
        area = m.sum() * HOLE_RES ** 2
        if area < HOLE_MIN_AREA or xs[np.nonzero(m)[1]].mean() <= x_min:
            continue
        if best is None or area > best[0]:
            best = (area, m)
    return None if best is None else (best[1], xs, zs)


def handle_opening(obj):
    """Opening of the handle from the visual mesh: slab [y_lo, y_hi], mid-plane y_mid and the opening mask there."""
    import trimesh

    mesh = trimesh.load(os.path.join(obj["dir"], "visual.obj"), force="mesh")
    r_body = obj["meta"]["r_body"]
    ys = np.round(np.arange(-0.03, 0.0301, 0.001), 4)
    has = [(_slice_empty_enclosed(mesh, y, r_body) is not None) for y in ys]
    runs, start = [], None
    for i, h in enumerate(list(has) + [False]):
        if h and start is None:
            start = i
        if not h and start is not None:
            runs.append((start, i - 1))
            start = None
    if not runs:
        return None
    s, e = max(runs, key=lambda r: r[1] - r[0])
    y_lo, y_hi = float(ys[s]), float(ys[e])
    y_mid = round(0.5 * (y_lo + y_hi), 4)
    mask, xs, zs = _slice_empty_enclosed(mesh, y_mid, r_body)
    zz, xx = np.nonzero(mask)
    return dict(y_lo=y_lo, y_hi=y_hi, y_mid=y_mid, mask=mask, x0=float(xs[0]), z0=float(zs[0]), area=float(mask.sum() * HOLE_RES ** 2),
                bbox=[float(xs[xx].min()), float(xs[xx].max()), float(zs[zz].min()), float(zs[zz].max())])


def in_opening(hole, x, z):
    i, j = int(round((z - hole["z0"]) / HOLE_RES)), int(round((x - hole["x0"]) / HOLE_RES))
    return 0 <= i < hole["mask"].shape[0] and 0 <= j < hole["mask"].shape[1] and bool(hole["mask"][i, j])


def rim_profile(obj):
    """Rim axis (parallel to object z through a fitted centre) and outer / inner radius as a function of z."""
    P, N = np.asarray(obj["points"], float), np.asarray(obj["normals"], float)
    names = list(obj["label_names"])
    keep = np.ones(len(P), bool) if "handle" not in names else obj["labels"] != names.index("handle")
    z_top = float(P[:, 2].max())

    def radial(c):
        d = P[:, :2] - c
        r = np.linalg.norm(d, axis=1)
        return r, (N[:, :2] * d).sum(1) / np.maximum(r, 1e-9)

    c = np.zeros(2)
    for _ in range(2):  # circle fit (algebraic) to the outer surface of the upper quarter
        r, nr = radial(c)
        k = keep & (nr > 0.5) & (P[:, 2] > 0.75 * z_top)
        A = np.c_[2 * P[k, 0], 2 * P[k, 1], np.ones(k.sum())]
        sol = np.linalg.lstsq(A, (P[k, :2] ** 2).sum(1), rcond=None)[0]
        c = sol[:2]
    r, nr = radial(c)
    edges = np.arange(0.0, z_top + 0.003, 0.003)
    zc, ro, zi, ri = [], [], [], []
    for a, b in zip(edges[:-1], edges[1:]):
        k = keep & (P[:, 2] >= a) & (P[:, 2] < b)
        if (k & (nr > 0.5)).sum() >= 20:
            zc.append(0.5 * (a + b))
            ro.append(float(np.median(r[k & (nr > 0.5)])))
        if (k & (nr < -0.5)).sum() >= 20:
            zi.append(0.5 * (a + b))
            ri.append(float(np.median(r[k & (nr < -0.5)])))
    floor = P[(N[:, 2] > 0.7) & (r < 0.5 * ro[-1]) & (P[:, 2] < 0.9 * z_top)]
    z_floor = float(np.median(floor[:, 2])) if len(floor) else float(zi[0])
    return dict(c=c, z_top=z_top, zc=np.array(zc), ro=np.array(ro), zi=np.array(zi), ri=np.array(ri), z_floor=z_floor)


def geometry(oid, obj, ocfg):
    if oid not in _GEO:
        _GEO[oid] = dict(rim=rim_profile(obj) if ocfg.get("rim_diameter") else None, hole=handle_opening(obj) if ocfg.get("handle_hole") else None)
    return _GEO[oid]


# ------------------------------------------------------------------ state at the end of the hold
def link_class(link):
    if link.endswith("_distal"):
        return "distal"
    if not any(link.startswith(f) for f in FINGERS):
        return "palm"
    return "middle" if link.endswith("_middle") else "proximal"  # proximal: proximal phalanx and metacarpal links


def snapshot(sim):
    """Hand-object contacts (object frame), object pose and finger link frames of the current state."""
    m, d = sim.m, sim.d
    pos, quat = sim.obj_pose()
    R = np.zeros(9)
    mujoco.mju_quat2Mat(R, quat)
    R = R.reshape(3, 3)
    G, B = mujoco.mjtObj.mjOBJ_GEOM, mujoco.mjtObj.mjOBJ_BODY
    cons, f6 = [], np.zeros(6)
    for i in range(d.ncon):
        c = d.contact[i]
        g0, g1 = int(c.geom[0]), int(c.geom[1])
        k0, k1 = sim.geom_kind.get(g0), sim.geom_kind.get(g1)
        if "object" not in (k0, k1) or None in (k0, k1) or "table" in (k0, k1) or k0 == k1:
            continue
        mujoco.mj_contactForce(m, d, i, f6)
        if f6[0] <= 0:
            continue
        hand_first = k1 == "object"
        hg = g0 if hand_first else g1
        n = np.array(c.frame[:3]) * (1.0 if hand_first else -1.0)  # from the hand geom into the object
        cons.append(dict(link=mujoco.mj_id2name(m, G, hg)[2:], kind=k0 if hand_first else k1, fn=float(f6[0]), pw=np.array(c.pos), nw=n,
                         p=R.T @ (np.array(c.pos) - pos), n=R.T @ n, body=int(m.geom_bodyid[hg])))
    frames = {}
    for b in range(m.nbody):
        name = mujoco.mj_id2name(m, B, b) or ""
        if any(name.startswith(f) for f in FINGERS):
            frames[name] = (d.xpos[b].copy(), d.xmat[b].reshape(3, 3).copy())
    verts = {}  # finger link -> collision mesh vertices in the object frame
    for g, kind in sim.geom_kind.items():
        if kind in FINGERS and m.geom_dataid[g] >= 0:
            a, nv = m.mesh_vertadr[m.geom_dataid[g]], m.mesh_vertnum[m.geom_dataid[g]]
            vw = d.geom_xpos[g] + m.mesh_vert[a:a + nv] @ d.geom_xmat[g].reshape(3, 3).T
            verts[mujoco.mj_id2name(m, G, g)[2:]] = (vw - pos) @ R
    return dict(pos=pos, R=R, cons=cons, frames=frames, verts=verts)


class HoldEnd:
    """Recorder stand-in for GraspSim.run: calls ``fn`` once, at the last step of the hold phase."""

    def __init__(self, sim, tp, fn):
        self.n, self.k, self.fn, self.out = int(tp.hold_time / sim.m.opt.timestep), 0, fn, None

    def capture(self, m, d, phase, force=False):
        if phase == "hold":
            self.k += 1
            if self.k == self.n:
                self.out = self.fn()


def _wmean_dir(vs, ws):
    v = (np.asarray(vs) * np.asarray(ws)[:, None]).sum(0)
    n = np.linalg.norm(v)
    return v / n if n > 1e-9 else None


def _angle(a, b):
    return float(np.degrees(np.arccos(np.clip(np.dot(a, b), -1.0, 1.0))))


def measure_forces(s):
    by = collections.defaultdict(float)
    for c in s["cons"]:
        by[c["link"]] += c["fn"]
    cls = collections.defaultdict(float)
    for l, f in by.items():
        cls[link_class(l)] += f
    non = {l: f for l, f in by.items() if link_class(l) != "distal" and f > 0}
    return dict(f_distal_N=round(cls["distal"], 3), f_middle_N=round(cls["middle"], 3), f_proximal_N=round(cls["proximal"], 3), f_palm_N=round(cls["palm"], 3),
                nondistal_links=";".join(f"{l}={f:.2f}" for l, f in sorted(non.items())))


def measure_rim(s, rim):
    out = {}
    groups = {"thumb": [c for c in s["cons"] if c["kind"] == "thumb"], "others": [c for c in s["cons"] if c["kind"] in FINGERS[1:]]}
    dirs = {}
    for g, cs in groups.items():
        if not cs:
            continue
        rad, ok, rr, nin, w = [], [], [], [], []
        for c in cs:
            d2 = c["p"][:2] - rim["c"]
            r = float(np.linalg.norm(d2))
            u = d2 / max(r, 1e-9)
            ratio = r / float(np.interp(c["p"][2], rim["zc"], rim["ro"]))
            n_in = -float(np.dot(c["n"][:2], u))
            rad.append(u), rr.append(ratio), nin.append(n_in), w.append(c["fn"])
            ok.append(ratio >= OUTER_RATIO and n_in >= INWARD_MIN)
        w = np.array(w)
        dirs[g] = _wmean_dir(rad, w)
        out[f"rim_{g}_outer_share"] = round(float(w[np.array(ok)].sum() / w.sum()), 3)
        out[f"rim_{g}_r_ratio"] = round(float(np.dot(rr, w) / w.sum()), 3)
        out[f"rim_{g}_n_inward"] = round(float(np.dot(nin, w) / w.sum()), 3)
    if dirs.get("thumb") is not None and dirs.get("others") is not None:
        out["rim_opp_angle_deg"] = round(_angle(dirs["thumb"], dirs["others"]), 1)
        per = []
        for f in FINGERS[1:]:
            cs = [c for c in groups["others"] if c["kind"] == f]
            if cs:
                u = _wmean_dir([(c["p"][:2] - rim["c"]) / max(np.linalg.norm(c["p"][:2] - rim["c"]), 1e-9) for c in cs], [c["fn"] for c in cs])
                if u is not None:
                    per.append(_angle(dirs["thumb"], u))
        out["rim_min_finger_angle_deg"] = round(min(per), 1) if per else ""
    inside = set()
    for link, v in s["verts"].items():
        r = np.linalg.norm(v[:, :2] - rim["c"], axis=1)
        k = (v[:, 2] >= rim["z_floor"]) & (v[:, 2] <= rim["z_top"] - INSIDE_DEPTH) & (r <= np.interp(v[:, 2], rim["zi"], rim["ri"]))
        if k.any():
            inside.add(next(f for f in FINGERS if link.startswith(f)))
    out["rim_fingers_inside"] = "+".join(f for f in FINGERS if f in inside)
    reasons = []
    if "rim_opp_angle_deg" not in out:
        reasons.append("no_thumb_or_finger_contact")
    else:
        if out["rim_opp_angle_deg"] <= OPPOSITE_DEG:
            reasons.append("not_opposite")
        if out["rim_thumb_outer_share"] < OUTER_SHARE:
            reasons.append("thumb_not_on_outer_surface")
        if out["rim_others_outer_share"] < OUTER_SHARE:
            reasons.append("fingers_not_on_outer_surface")
    return out, reasons


def measure_lateral(s):
    out = {}
    idx = collections.defaultdict(float)
    for c in s["cons"]:
        if c["kind"] == "index":
            idx[c["link"]] += c["fn"]
    th = [c for c in s["cons"] if c["kind"] == "thumb"]
    if not idx or not th:
        return out, ["no_thumb_or_index_contact"]
    link = max(idx, key=idx.get)
    Rl = s["frames"][link][1]
    sgn = np.sign(float(Rl[:, 1] @ (s["frames"]["index_proximal"][0] - s["frames"]["middle_proximal"][0]))) or 1.0
    y_rad = sgn * Rl[:, 1]  # lateral axis of the index link, towards the side away from the middle finger (thumb side)
    cs = [c for c in s["cons"] if c["link"] == link]
    n_i = _wmean_dir([c["nw"] for c in cs], [c["fn"] for c in cs])
    n_t = _wmean_dir([c["nw"] for c in th], [c["fn"] for c in th])
    tl = collections.defaultdict(float)
    for c in th:
        tl[c["link"]] += c["fn"]
    out.update(lat_index_link=link, lat_thumb_link=max(tl, key=tl.get))
    reasons = []
    if n_i is None or n_t is None:
        return out, ["no_net_normal"]
    li = Rl.T @ n_i
    out.update(lat_index_n_palmar=round(float(li[0]), 3), lat_index_n_radial=round(float(sgn * li[1]), 3), lat_index_n_axial=round(float(li[2]), 3),
               lat_index_angle_deg=round(_angle(n_i, y_rad), 1), lat_thumb_angle_deg=round(_angle(n_t, -y_rad), 1),
               lat_thumb_vs_palmar_deg=round(_angle(n_t, -Rl[:, 0]), 1))
    if out["lat_index_angle_deg"] > LATERAL_DEG:
        reasons.append("index_contact_not_on_radial_side")
    if out["lat_thumb_angle_deg"] > LATERAL_DEG:
        reasons.append("thumb_not_pushing_on_radial_side")
    return out, reasons


def finger_chain(s, f):
    names = [f + "_metacarpals", f + "_proximal", f + "_middle", f + "_distal"] if f == "thumb" else [f + "_proximal", f + "_middle", f + "_distal"]
    pts = [s["frames"][n][0] for n in names if n in s["frames"]]
    v = s["verts"].get(f + "_distal")
    if v is not None:
        pd, Rd = s["frames"][f + "_distal"]
        loc = ((v @ s["R"].T + s["pos"]) - pd) @ Rd  # distal link frame, finger along +Z
        pts.append(pd + Rd[:, 2] * float(loc[:, 2].max()))
    return [s["R"].T @ (p - s["pos"]) for p in pts]


def measure_hole(s, hole, holding):
    through, inserted = [], []
    for f in FINGERS:
        ch = finger_chain(s, f)
        thr = ins = False
        for a, b in zip(ch[:-1], ch[1:]):
            da, db = a[1] - hole["y_mid"], b[1] - hole["y_mid"]
            if da * db < 0:
                q = a + (b - a) * (da / (da - db))
                thr |= in_opening(hole, q[0], q[2])
            for t in np.linspace(0, 1, max(2, int(np.linalg.norm(b - a) / 0.001) + 1)):
                q = a + t * (b - a)
                ins |= hole["y_lo"] <= q[1] <= hole["y_hi"] and in_opening(hole, q[0], q[2])
        if thr:
            through.append(f)
        if ins:
            inserted.append(f)
    hold = [f for f in holding if f in FINGERS[1:]]
    out = dict(hole_fingers_through="+".join(through), hole_fingers_inserted="+".join(inserted),
               hole_holding_through="+".join(f for f in hold if f in through))
    reasons = []
    if not out["hole_holding_through"]:
        if any(f in through for f in FINGERS[1:]):
            reasons.append("only_non_holding_finger_through")
        elif any(f in inserted for f in hold):
            reasons.append("holding_finger_in_opening_but_not_through")
        elif "thumb" in through or "thumb" in inserted:
            reasons.append("only_thumb_in_opening")
        else:
            reasons.append("no_finger_in_opening")
    return out, reasons


def measure(s, typ, geo, holding):
    out = measure_forces(s)
    rule = RULE_OF[typ]
    if rule == "distal":
        f_non = out["f_middle_N"] + out["f_proximal_N"] + out["f_palm_N"]
        reasons = []
        if f_non > NONDISTAL_N:
            reasons.append("palm_contact" if out["f_palm_N"] > NONDISTAL_N else "proximal_or_middle_link_contact")
        return out, reasons
    if rule == "rim":
        if geo["rim"] is None:
            return out, ["object_has_no_rim"]
        o, reasons = measure_rim(s, geo["rim"])
    elif rule == "lateral":
        o, reasons = measure_lateral(s)
    else:
        if geo["hole"] is None:
            return out, ["object_has_no_handle_opening"]
        o, reasons = measure_hole(s, geo["hole"], holding)
    out.update(o)
    return out, reasons


# ------------------------------------------------------------------ replay
def replay(r, fn_factory=None):
    """One replay of a stored example; returns (row, snapshot at the end of the hold or None)."""
    c = gs.context(r["object"], r["placement"])
    e = r["example_pose"]
    sim, ocfg = c["sim"], gs._S["cfg"][r["object"]]
    # same trial as robustness_examples.replay / grasp_search.render
    tp = trial.TrialParams(open_cfg=e["open_cfg"], flex_joints=tuple(e["flex"]), hook=e["hook"], approach_dir=tuple(e["approach"]), pregrasp_dist=0.06)
    T = np.array(e["T"], dtype=float)
    hook = HoldEnd(sim, tp, (lambda: snapshot(sim)) if fn_factory is None else fn_factory(sim))
    res = sim.run(T, c["pos"], c["quat"], tp, hook)
    row = dict(hand=gs._S["label"], source=r["_source"], object=r["object"], placement=r["placement"], part=r["part"], type=r["type"],
               stored_strict=int(bool(e.get("strict"))), replay_outcome=res["outcome"] + (":" + res["detail"] if res.get("detail") else ""),
               replay_strict=int(bool(res.get("success") and res.get("shake_ok") and res.get("tilt_ok"))), replay_type="", replay_part="", holding="",
               rule=RULE_OF[r["type"]], verdict="", fail_reason="", figure="")
    snap = hook.out if fn_factory is None else None
    if not res.get("success"):
        row["verdict"] = "not_lifted"
        return row, hook.out
    hf, hp = taxonomy.holding(res)
    row["replay_type"] = taxonomy.classify(hf, hp, res.get("joint_pos_at_grasp"), gs._S["kin"], ocfg, T, c["pos"], c["Ro"])
    row["replay_part"] = taxonomy.part_label(hp)
    row["holding"] = "+".join(hf)
    if snap is not None:
        m, reasons = measure(snap, r["type"], geometry(r["object"], c["obj"], ocfg), hf)
        row.update(m)
        row["fail_reason"] = ";".join(reasons)
        row["verdict"] = "other_type" if row["replay_type"] != r["type"] else ("fail" if reasons else "pass")
    return row, hook.out


def run_group(recs):
    return [replay(r)[0] for r in recs]


# ------------------------------------------------------------------ figures
def special_views(s, rule, geo):
    """Rule-specific camera candidates [(look-at point, viewing direction)], world frame."""
    R, pos = s["R"], s["pos"]
    if rule == "hole" and geo["hole"] is not None:  # face-on to the handle opening, from either side
        h = geo["hole"]
        c = pos + R @ np.array([0.5 * (h["bbox"][0] + h["bbox"][1]), h["y_mid"], 0.5 * (h["bbox"][2] + h["bbox"][3])])
        return [(c, R[:, 1]), (c, -R[:, 1])]
    if rule == "rim" and geo["rim"] is not None:  # into the cup, along the rim axis and 27 deg off it
        rim = geo["rim"]
        c = pos + R @ np.array([rim["c"][0], rim["c"][1], rim["z_top"]])
        return [(c, -R[:, 2])] + [(c, -R[:, 2] + 0.5 * (np.cos(a) * R[:, 0] + np.sin(a) * R[:, 1])) for a in np.arange(4) * np.pi / 2]
    if rule == "lateral":  # along the index link that carries the contact: its palmar and lateral sides are both seen edge-on
        f = collections.defaultdict(float)
        for c in s["cons"]:
            if c["kind"] == "index":
                f[c["link"]] += c["fn"]
        if f:
            link = max(f, key=f.get)
            cs = [c for c in s["cons"] if c["link"] == link]
            c = np.average([c["pw"] for c in cs], axis=0, weights=[c["fn"] for c in cs])
            z = s["frames"][link][1][:, 2]
            return [(c, -z), (c, z)]
    return []


def render_fail(r, row, path):
    """Replay once more and write a still of the end of the hold.

    View: a rule-specific one (see special_views) if the hand links in contact are reasonably visible in it,
    otherwise the one of FIG_AZ x FIG_EL in which they are least hidden."""
    from PIL import Image, ImageDraw

    geo = geometry(r["object"], gs.context(r["object"], r["placement"])["obj"], gs._S["cfg"][r["object"]])

    def factory(sim):
        def shoot():
            m, d = sim.m, sim.d
            s = snapshot(sim)
            ren = mujoco.Renderer(m, height=480, width=640)
            opt = mujoco.MjvOption()
            opt.geomgroup[3] = 0  # hide the collision hulls of the object, as l10eval.render does
            cam = mujoco.MjvCamera()
            cam.type = mujoco.mjtCamera.mjCAMERA_FREE
            pts = [c["pw"] for c in s["cons"]]
            look = 0.5 * (s["pos"] + np.mean(pts, axis=0)) if pts else s["pos"]
            cam.distance = FIG_DIST
            bodies = sorted({c["body"] for c in s["cons"]})
            special = []
            for c0, v in special_views(s, row["rule"], geo):
                v = v / np.linalg.norm(v)
                special.append((c0, float(np.degrees(np.arctan2(v[1], v[0]))), float(np.degrees(np.arcsin(v[2])))))
            views = special + [(look, az, el) for el in FIG_EL for az in FIG_AZ]
            counts = np.zeros((len(views), max(len(bodies), 1)))
            ren.enable_segmentation_rendering()
            for v, (c0, az, el) in enumerate(views):
                cam.lookat[:] = c0
                cam.azimuth, cam.elevation = az, el
                ren.update_scene(d, camera=cam, scene_option=opt)
                seg = ren.render()
                gid = seg[..., 0][seg[..., 1] == int(mujoco.mjtObj.mjOBJ_GEOM)]
                bid = m.geom_bodyid[gid[gid >= 0]]
                for k, b in enumerate(bodies):
                    counts[v, k] = np.count_nonzero(bid == b)
            ren.disable_segmentation_rendering()
            rel = counts / np.maximum(counts.max(axis=0, keepdims=True), 1.0)
            score = rel.min(axis=1) + 1e-3 * rel.mean(axis=1)
            best = int(np.argmax(score))
            if special and score[:len(special)].max() >= SPECIAL_VIEW_MIN:
                best = int(np.argmax(score[:len(special)]))
            cam.lookat[:] = views[best][0]
            cam.azimuth, cam.elevation = views[best][1:]
            ren.update_scene(d, camera=cam, scene_option=opt)
            scn = ren.scene
            colour = lambda k: (1, 0, 1, 1) if k == "thumb" else (0, 1, 1, 1) if k == "palm" else (1, 1, 0, 1)  # noqa: E731

            def add(kind):
                g = scn.geoms[scn.ngeom]
                mujoco.mjv_initGeom(g, mujoco.mjtGeom.mjGEOM_SPHERE, np.array([0.003, 0, 0]), np.zeros(3), np.eye(3).flatten(), np.array(colour(kind), dtype=np.float32))
                g.emission = 1.0
                scn.ngeom += 1
                return g

            for c in s["cons"]:  # contact markers: thumb magenta, other fingers yellow, palm cyan
                if scn.ngeom < scn.maxgeom - 8:
                    add(c["kind"]).pos[:] = c["pw"]
            for kind in sorted({c["kind"] for c in s["cons"]}):  # one line per finger: from the mean contact point out through the finger, against its push direction
                cs = [c for c in s["cons"] if c["kind"] == kind]
                w = [c["fn"] for c in cs]
                n = _wmean_dir([c["nw"] for c in cs], w)
                if n is not None and scn.ngeom < scn.maxgeom:
                    p = np.average([c["pw"] for c in cs], axis=0, weights=w)
                    mujoco.mjv_connector(add(kind), mujoco.mjtGeom.mjGEOM_CAPSULE, 0.0012, p, p - LINE_LEN * n)
            img = ren.render().copy()
            ren.close()
            return dict(img=img, view=(round(views[best][1]), round(views[best][2]), "rule-specific" if best < len(special) else "generic"))
        return shoot

    row2, shot = replay(r, factory)
    if shot is None:
        return None
    im = Image.fromarray(shot["img"])
    dr = ImageDraw.Draw(im)
    dr.rectangle([0, 0, im.width, 32], fill=(0, 0, 0))
    dr.text((4, 3), f"{row['hand']} {row['object']}/{row['placement']}/{row['part']} [{row['source']}] stored type: {row['type']}", fill=(255, 255, 255))
    dr.text((4, 18), f"strict test fails: {row['fail_reason']}   holding: {row['holding']}", fill=(255, 200, 120))
    for q in (85, 75, 60, 45):
        im.save(path, quality=q)
        if os.path.getsize(path) < 200_000:
            break
    return shot["view"]


def pick_figures(rows, n):
    fails = [r for r in rows if r["verdict"] == "fail"]
    order = ["rim_outside", "through_thumb", "through_thumb_top", "hook1", "hook2", "lateral", "pinch_ti", "pinch_tm", "tripod"]
    pref = ["mug", "teapot", "flat_cup", "bottle", "can"]
    by = {t: sorted((r for r in fails if r["type"] == t), key=lambda r: (pref.index(r["object"]) if r["object"] in pref else len(pref), r["object"], r["placement"], r["part"], r["source"])) for t in order}
    out, seen, rest = [], set(), []
    while any(by.values()):  # round-robin over the types; one per (type, reason, object) first, repeats afterwards
        for t in order:
            if by[t]:
                r = by[t].pop(0)
                k = (r["type"], r["fail_reason"], r["object"])
                (rest if k in seen else out).append(r)
                seen.add(k)
    return (out + rest)[:n]


# ------------------------------------------------------------------ summary
REASON_JA = {
    "not_opposite": f"親指と他の指が縁の軸をはさんで反対側にない(角度 <= {OPPOSITE_DEG:g} 度)",
    "thumb_not_on_outer_surface": "親指の接触が外面にない",
    "fingers_not_on_outer_surface": "他の指の接触が外面にない",
    "no_thumb_or_finger_contact": "hold の終わりに親指または他の指の接触がない",
    "palm_contact": "掌(hand_base_link)が接触",
    "proximal_or_middle_link_contact": "末節以外の指リンク(中節・基節・中手)が接触",
    "index_contact_not_on_radial_side": "人差し指の接触面が親指側の側面でない",
    "thumb_not_pushing_on_radial_side": "親指の押す向きが人差し指の側面に向いていない",
    "no_thumb_or_index_contact": "hold の終わりに親指または人差し指の接触がない",
    "no_net_normal": "接触法線の合成が 0",
    "only_non_holding_finger_through": "穴を通っているのは保持していない指だけ",
    "holding_finger_in_opening_but_not_through": "保持指は穴に差し込まれているが中央面を越えていない",
    "only_thumb_in_opening": "穴に入っているのは親指だけ",
    "no_finger_in_opening": "どの指も穴に入っていない(取っ手や縁に外から触れているだけ)",
    "object_has_no_rim": "物体に縁の定義がない",
    "object_has_no_handle_opening": "メッシュから穴が得られない",
}
RULE_JA = {"rim": "縁を外から反対側で挟む", "distal": "末節だけで接触", "lateral": "親指が人差し指の側面を押す", "hole": "保持指が取っ手の穴を通る"}


def _key_numbers(r):
    g = lambda k: r.get(k, "")  # noqa: E731
    if r["rule"] == "rim":
        return f"角度 {g('rim_opp_angle_deg')} 度、外面の力の割合 親指 {g('rim_thumb_outer_share')} / 他の指 {g('rim_others_outer_share')}、カップ内の指: {g('rim_fingers_inside') or 'なし'}"
    if r["rule"] == "distal":
        return f"力 [N] 末節 {g('f_distal_N')} / 中節 {g('f_middle_N')} / 基節・中手 {g('f_proximal_N')} / 掌 {g('f_palm_N')}"
    if r["rule"] == "lateral":
        return f"人差し指の接触法線と側面軸 {g('lat_index_angle_deg')} 度、親指の押す向きと側面軸 {g('lat_thumb_angle_deg')} 度({g('lat_index_link')})"
    return f"穴を通る指: {g('hole_fingers_through') or 'なし'}、穴の中に一部がある指: {g('hole_fingers_inserted') or 'なし'}、保持指: {g('holding')}"


def write_md(out_dir, figs_rel):
    files = sorted(glob.glob(os.path.join(out_dir, "type_rule_check_*.csv")))
    data = {}
    for f in files:
        with open(f, newline="") as fh:
            rows = list(csv.DictReader(fh))
        if rows:
            data[rows[0]["hand"]] = rows
    path = os.path.join(out_dir, "type_rule_check.md")
    manual = ""
    if os.path.exists(path):
        old = open(path).read()
        if MANUAL_MARK in old:
            manual = old.split(MANUAL_MARK, 1)[1]
    L = ["# 把持型の名前どおりの定義を、保存された例示姿勢が満たすかの計測", "",
         "`taxonomy.py` の判定規則や既存の成否は変更していない。探索が保存した例示姿勢(`example_pose`)を 1 回ずつ再生し、"
         "hold 相の最後のステップ(試行が `fingers_holding` を決める時点)での手と物体の接触(位置・法線・法線力・リンク)と指リンクの姿勢を読み、"
         "型の名前が示す定義(以下「厳密定義」)を幾何的に判定した。生成: `l10_eval/scripts/check_type_rules.py --hand <ラベル>`。行ごとの数値は `type_rule_check_<ラベル>.csv`。", "",
         "## 厳密定義としきい値", "",
         "| 対象の型 | 厳密定義(この計測での判定) |", "|---|---|",
         f"| `rim_outside` | 縁の軸(物体 z 軸に平行、上部 1/4 の外面に円を当てはめた中心を通る)まわりで、親指の接触の半径方向(法線力で重み付けした平均)と他の指のそれとの角度が {OPPOSITE_DEG:g} 度を超える。"
         f"かつ親指・他の指それぞれで、法線力の {OUTER_SHARE:g} 以上が「外面の接触」にある。外面の接触 = 接触点の半径が、その高さでの外半径(取っ手を除く外向き表面点の中央値)の {OUTER_RATIO:g} 倍以上、"
         f"かつ手から物体へ向かう接触法線の軸向き成分が {INWARD_MIN:g} 以上。カップの内側に入っている指(指リンクの衝突メッシュの頂点が、内壁の半径より内側かつ縁の上端より {INSIDE_DEPTH * 1000:g} mm 以上下にある)は記録のみで、合否には使わない |",
         f"| `pinch_ti` / `pinch_tm` / `tripod` | 5 本の末節リンク(`*_distal`)以外の手のリンク(掌 `hand_base_link`、中手、基節、中節)が受ける法線力の合計が {NONDISTAL_N:g} N 以下(末節のみ) |",
         f"| `lateral` | 人差し指のうち最も力を受けているリンクの座標(屈曲軸 +Y、指の長手 +Z、掌側 +X)で、人差し指の接触法線(指から物体へ)が親指側の側面軸(±Y のうち中指と反対の側)から {LATERAL_DEG:g} 度以内、"
         f"かつ親指の押す向き(親指から物体への法線)がその逆向きから {LATERAL_DEG:g} 度以内 |",
         "| `through_thumb` / `through_thumb_top` / `hook1` / `hook2` | 保持している親指以外の指の中心線(基節・中節・末節のリンク原点と指先を結ぶ折れ線)が、取っ手の中央面を穴の開口の内側で横切る。"
         f"穴は表示用メッシュから求めた: 物体座標(取っ手が +X)の y = 一定の断面を {HOLE_RES * 1000:g} mm 格子で塗り(偶奇規則)、材料に囲まれた空き領域のうち胴の半径より外にある最大のものを開口とする。"
         "開口が現れる y の範囲を取っ手の厚み、その中央を中央面とした。`objects.yaml` の `handle_hole` の箱は使っていない |", "",
         "再生で持ち上がらなかった例と、持ち上がったが再分類した型が保存時の型と違った例は、合否の対象から外して別に数えた。"
         "同じセル(物体・置き方・部位・型)に 1 回目と 2 回目の探索の両方の例がある場合は、別々の例として数えている。", ""]
    for hand, rows in sorted(data.items(), key=lambda kv: (list(GRIPPERS).index(kv[0]) if kv[0] in GRIPPERS else len(GRIPPERS), kv[0])):
        n_dup = sum(v > 1 for v in collections.Counter((r["object"], r["placement"], r["part"], r["type"]) for r in rows).values())
        L += [f"## {hand}", "", f"再生した例: {len(rows)} 件(うち同じセルに 2 つの例があるセル: {n_dup})。", "",
              "| 把持型 | 厳密定義 | 再生した例 | 持ち上がらず | 別の型で持ち上げ | 判定対象 | 満たす | 満たさない |", "|---|---|---:|---:|---:|---:|---:|---:|"]
        for t in CHECK_TYPES:
            g = [r for r in rows if r["type"] == t]
            if not g:
                continue
            cnt = collections.Counter(r["verdict"] for r in g)
            ev = cnt["pass"] + cnt["fail"]
            L.append(f"| `{t}` | {RULE_JA[RULE_OF[t]]} | {len(g)} | {cnt['not_lifted']} | {cnt['other_type']} | {ev} | {cnt['pass']} / {ev} | {cnt['fail']} / {ev} |")
        cnt = collections.Counter(r["verdict"] for r in rows)
        ev = cnt["pass"] + cnt["fail"]
        L.append(f"| 計 | | {len(rows)} | {cnt['not_lifted']} | {cnt['other_type']} | {ev} | {cnt['pass']} / {ev} | {cnt['fail']} / {ev} |")
        ev = [r for r in rows if r["verdict"] in ("pass", "fail")]
        fl = lambda r, k: float(r[k]) if r.get(k) not in ("", None) else float("nan")  # noqa: E731
        lat = [r for r in ev if r["rule"] == "lateral"]
        dis = [r for r in ev if r["rule"] == "distal"]
        L += ["", "しきい値を変えた場合(判定対象の例について、CSV の数値から数え直したもの):", ""]
        if lat:
            L.append("- `lateral`: 2 つの角度がどちらもしきい値以内の例は、" + "、".join(
                f"{t} 度で {sum(fl(r, 'lat_index_angle_deg') <= t and fl(r, 'lat_thumb_angle_deg') <= t for r in lat)} / {len(lat)}" for t in (30, 45, 60, 75)) + "。"
                f"人差し指側の条件だけなら 45 度で {sum(fl(r, 'lat_index_angle_deg') <= 45 for r in lat)} / {len(lat)}、親指側の条件だけなら 45 度で {sum(fl(r, 'lat_thumb_angle_deg') <= 45 for r in lat)} / {len(lat)}。")
        if dis:
            non = lambda r: fl(r, "f_middle_N") + fl(r, "f_proximal_N") + fl(r, "f_palm_N")  # noqa: E731
            L.append("- `pinch_ti` / `pinch_tm` / `tripod`: 末節以外の力の合計がしきい値以下の例は、" + "、".join(f"{t:g} N で {sum(non(r) <= t for r in dis)} / {len(dis)}" for t in (0.05, 0.5, 1.0, 2.0)) + "。"
                     f"掌(`hand_base_link`)が {NONDISTAL_N:g} N を超えて接触している例は {sum(fl(r, 'f_palm_N') > NONDISTAL_N for r in dis)} / {len(dis)}。")
        fails = [r for r in rows if r["verdict"] == "fail"]
        L += ["", f"### 厳密定義を満たさない例({len(fails)} 件)", ""]
        if fails:
            L += ["| 把持型 | 物体 | 置き方 | 部位 | 例の出所 | 理由 | 数値 | 図 |", "|---|---|---|---|---|---|---|---|"]
            for r in sorted(fails, key=lambda r: (CHECK_TYPES.index(r["type"]), r["object"], r["placement"], r["part"], r["source"])):
                why = "、".join(REASON_JA.get(x, x) for x in r["fail_reason"].split(";"))
                fig = f"[{r['figure']}]({figs_rel}/{r['figure']})" if r["figure"] else ""
                L.append(f"| `{r['type']}` | {r['object']} | {r['placement']} | {r['part']} | {r['source']} | {why} | {_key_numbers(r)} | {fig} |")
        else:
            L.append("なし。")
        for verdict, title in (("not_lifted", "再生で持ち上がらなかった例(合否の対象外)"), ("other_type", "持ち上がったが別の型に再分類された例(合否の対象外)")):
            g = [r for r in rows if r["verdict"] == verdict]
            L += ["", f"### {title}({len(g)} 件)", ""]
            if g:
                L += ["| 保存時の型 | 物体 | 置き方 | 部位 | 例の出所 | 再生結果 | 再生での型 |", "|---|---|---|---|---|---|---|"]
                L += [f"| `{r['type']}` | {r['object']} | {r['placement']} | {r['part']} | {r['source']} | {r['replay_outcome']} | {r['replay_type'] or '-'} |"
                      for r in sorted(g, key=lambda r: (CHECK_TYPES.index(r["type"]), r["object"], r["placement"], r["part"], r["source"]))]
            else:
                L.append("なし。")
        L.append("")
    with open(path, "w") as f:
        f.write("\n".join(L) + "\n" + MANUAL_MARK + (manual if manual else "\n"))
    return path


COLUMNS = ["hand", "source", "object", "placement", "part", "type", "stored_strict", "replay_outcome", "replay_strict", "replay_type", "replay_part", "holding",
           "rule", "verdict", "fail_reason", "f_distal_N", "f_middle_N", "f_proximal_N", "f_palm_N", "nondistal_links",
           "rim_opp_angle_deg", "rim_min_finger_angle_deg", "rim_thumb_outer_share", "rim_others_outer_share", "rim_thumb_r_ratio", "rim_others_r_ratio",
           "rim_thumb_n_inward", "rim_others_n_inward", "rim_fingers_inside",
           "lat_index_link", "lat_thumb_link", "lat_index_angle_deg", "lat_thumb_angle_deg", "lat_thumb_vs_palmar_deg", "lat_index_n_palmar", "lat_index_n_radial", "lat_index_n_axial",
           "hole_fingers_through", "hole_fingers_inserted", "hole_holding_through", "figure"]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hand", required=True, help="hand label of the search files (v6, l20lite); the gripper itself is selected by L10EVAL_GRIPPER")
    ap.add_argument("--out", default=os.path.join(L10, "results", "2026-12-09_coverage"))
    ap.add_argument("--figs-dir", default=os.path.join(L10, "docs", "figs"))
    ap.add_argument("--figs", type=int, default=6, help="number of failing examples to render")
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--limit", type=int, default=0, help="debug: only the first N examples")
    ap.add_argument("--md-only", action="store_true", help="only rebuild type_rule_check.md from the CSV files in --out")
    ap.add_argument("--sources", nargs="+", default=None, metavar="NAME=FILE",
                    help="search files to read instead of the built-in list, e.g. round1=<dir>/search_{hand}.json ({hand} is replaced by --hand)")
    a = ap.parse_args()
    figs_rel = os.path.relpath(a.figs_dir, a.out)
    if a.md_only:
        print("wrote", os.path.relpath(write_md(a.out, figs_rel)))
        return
    if a.hand in GRIPPERS:
        os.environ.setdefault("L10EVAL_GRIPPER", GRIPPERS[a.hand])
    os.environ.setdefault("MUJOCO_GL", "egl")
    _imports()
    if a.hand in GRIPPERS and H.GRIPPER_NAME != GRIPPERS[a.hand]:
        sys.exit(f"--hand {a.hand} expects L10EVAL_GRIPPER={GRIPPERS[a.hand]}, but the loaded gripper is {H.GRIPPER_NAME}")

    recs = []
    sources = SOURCES if a.sources is None else [(s.split("=", 1)[0], os.path.abspath(s.split("=", 1)[1])) for s in a.sources]
    for src, pat in sources:
        p = os.path.join(L10, pat.format(hand=a.hand))
        if not os.path.exists(p):
            print("missing:", os.path.relpath(p, L10))
            continue
        with open(p) as f:
            got = [dict(r, _source=src) for r in json.load(f) if r.get("example_pose") and r["type"] in CHECK_TYPES]
        print(f"{src}: {len(got)} examples of the checked types")
        recs += got
    if a.limit:
        recs = recs[:a.limit]
    groups = collections.defaultdict(list)
    for r in recs:
        groups[(r["object"], r["placement"])].append(r)
    jobs = sorted(groups.values(), key=len, reverse=True)
    rows, done = [], 0
    with mp.Pool(min(a.workers, 3), initializer=gs._init, initargs=(a.hand,)) as pool:
        for out in pool.imap_unordered(run_group, jobs, chunksize=1):
            rows += out
            done += len(out)
            print(f"[{done}/{len(recs)}] {out[0]['object']}@{out[0]['placement']}: " + " ".join(f"{r['part']}/{r['type']}={r['verdict']}" for r in out), flush=True)
    rows.sort(key=lambda r: (CHECK_TYPES.index(r["type"]), r["object"], r["placement"], r["part"], r["source"]))

    if a.figs > 0:
        gs._init(a.hand)
        os.makedirs(a.figs_dir, exist_ok=True)
        index = {(r["_source"], r["object"], r["placement"], r["part"], r["type"]): r for r in recs}
        for n, row in enumerate(pick_figures(rows, a.figs), 1):
            name = f"type_rule_fail_{a.hand}_{n}.jpg"
            view = render_fail(index[(row["source"], row["object"], row["placement"], row["part"], row["type"])], row, os.path.join(a.figs_dir, name))
            if view is not None:
                row["figure"] = name
                print(f"figure {name}: {row['object']}/{row['placement']}/{row['part']} {row['type']} ({row['fail_reason']}) view az {view[0]} el {view[1]} ({view[2]})", flush=True)

    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"type_rule_check_{a.hand}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLUMNS, restval="", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    cnt = collections.Counter(r["verdict"] for r in rows)
    print(f"{len(rows)} examples: " + ", ".join(f"{k} {v}" for k, v in sorted(cnt.items())))
    print("wrote", os.path.relpath(write_md(a.out, figs_rel)))


if __name__ == "__main__":
    main()
