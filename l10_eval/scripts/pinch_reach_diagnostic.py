# SPDX-License-Identifier: Apache-2.0
"""Can the thumb-index tip pinch reach down to a thin part lying on the table?  (geometry + small sim check)

Question: when thumb and index tips are brought together, how close to the table can the
point where they meet get before some other part of the hand touches the table?

Stages (``--stage``):

``geom``  no object, no table.
  * "touching" family: thumb roll/yaw/pitch and index roll are sampled over their ranges and the
    index pitch is solved so that the two distal collision geoms are ``gap`` apart
    (gap = 0.1 mm for "tips meet", or the width of a part).  Coupled joints follow the URDF.
  * for every such pose and every "down" direction d (dense set on the sphere, then refined
    locally) the height of the meeting point above the lowest hand point is
    ``h(d) = max_v (v . d) - p . d`` (v: vertices of the convex hulls MuJoCo uses for collision).
    ``h_min`` = minimum over poses and directions = lowest table-free height of the meeting point.
    For gap > 0 the two closest points are used and h is the height of the higher one.
  * the other three fingers are tried folded as in tip_pinch_search.py, extended and fully curled.
  * closing sweep: thumb_cmc_pitch and index_mcp_pitch move on the straight line towards their
    upper limits (what trial.py commands); the hand's lowest point over the sweep is reported.
  * the settings tip_pinch_search.py itself used are rebuilt (same random numbers, same "down")
    and measured with the same definitions.
``sim``   tip_pinch_search-style trials restricted to the best poses/directions found above.
``fig``   one figure of the best closed pinch with the table plane.

    python l10_eval/scripts/pinch_reach_diagnostic.py --hand v6
    python l10_eval/scripts/pinch_reach_diagnostic.py --hand l20lite
"""
import argparse
import collections
import functools
import json
import os
import sys

import numpy as np

LABELS = {"v6": "linkerhand_l10", "l20lite": "linkerhand_l20lite"}
_pre = argparse.ArgumentParser(add_help=False)
_pre.add_argument("--hand")
_known, _ = _pre.parse_known_args()
if _known.hand in LABELS:  # the hand model is chosen when l10eval.hand is imported
    os.environ.setdefault("L10EVAL_GRIPPER", LABELS[_known.hand])
os.environ.setdefault("MUJOCO_GL", "egl")

import mujoco  # noqa: E402
import trimesh  # noqa: E402
from scipy.spatial import ConvexHull  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from l10eval import describe, geomfilter, hand as H, ik, objects, scene, taxonomy, trial  # noqa: E402
from grasp_search import flex_hi, rot_align  # noqa: E402
from tip_pinch_search import tip_local, tips  # noqa: E402

THIN = ["stemfie_screw_short", "stemfie_screw_long", "stemfie_nut", "stemfie_washer", "stemfie_brace"]
REFERENCE = ["nist_nut_m16", "nist_peg_round"]  # parts the tip pinch does lift
OTHER_FINGERS = ("script_folded", "extended", "curled")
CONSTRAINTS = {"any_direction": None, "pinch_line_within_20deg_of_horizontal": 0.35, "pinch_line_within_6deg_of_horizontal": 0.10}
MAIN_C = "pinch_line_within_20deg_of_horizontal"  # the limit tip_pinch_search.py uses (|d.u| <= 0.35)
TOUCH = 1e-4  # m; geom distance that counts as "tips meet"
PITCH = ("thumb_cmc_pitch", "index_mcp_pitch")
FREE = ("thumb_cmc_roll", "thumb_cmc_yaw", "thumb_cmc_pitch", "index_mcp_roll")
DOWN = np.array([0, 0, -1.0])


def cap_dirs(d0, radius, n):
    """n unit vectors within ``radius`` [rad] of d0 (d0 itself first)."""
    i = np.arange(n) + 0.5
    ct = 1 - i / n * (1 - np.cos(radius))
    st = np.sqrt(1 - ct**2)
    th = np.pi * (1 + 5**0.5) * i
    loc = np.stack([st * np.cos(th), st * np.sin(th), ct], axis=1)
    return np.vstack([d0, loc @ rot_align(np.array([0, 0, 1.0]), np.asarray(d0, dtype=float), 0.0).T])


class HandGeom:
    """Forward kinematics of the hand alone and the convex hulls MuJoCo collides with."""

    def __init__(self, hand):
        self.hand = hand
        self.kin = ik.HandKinematics(hand)
        self.m, self.d = self.kin.m, self.kin.d
        m = self.m
        sup_dirs = geomfilter._fibonacci(1500)
        self.gid, self.full, self.red = {}, {}, {}
        for g in range(m.ngeom):
            name = mujoco.mj_id2name(m, mujoco.mjtObj.mjOBJ_GEOM, g) or ""
            if not name.startswith("g_"):
                continue
            mid = m.geom_dataid[g]
            v = m.mesh_vert[m.mesh_vertadr[mid] : m.mesh_vertadr[mid] + m.mesh_vertnum[mid]].astype(float)
            hv = v[ConvexHull(v).vertices]
            self.gid[name], self.full[name] = g, hv
            self.red[name] = hv[np.unique(np.argmax(hv @ sup_dirs.T, axis=0))]
        self.moving = [n for n in self.gid if n[2:].startswith(("thumb", "index"))]
        self.static = [n for n in self.gid if n not in self.moving]
        self.g_thumb, self.g_index = self.gid["g_thumb_distal"], self.gid["g_index_distal"]
        self.hi = {j: flex_hi(hand, j) for j in hand.actuated}
        self._static_cache = {}

    def other_cfg(self, setting):
        v = {"script_folded": lambda j: min(1.3, self.hi[j]), "extended": lambda j: 0.0, "curled": lambda j: self.hi[j]}[setting]
        return {f + "_mcp_pitch": float(v(f + "_mcp_pitch")) for f in ("middle", "ring", "pinky")}

    def base_q(self, setting="script_folded"):
        return dict(self.hand.config["open"], **self.other_cfg(setting))

    def set(self, q):
        self.d.qpos[:] = 0
        for k, v in self.hand.full_joint_cfg(q).items():
            self.d.qpos[self.kin.jq[k]] = v
        mujoco.mj_kinematics(self.m, self.d)

    def world(self, names, red=False):
        src = self.red if red else self.full
        return [src[n] @ self.d.geom_xmat[self.gid[n]].reshape(3, 3).T + self.d.geom_xpos[self.gid[n]] for n in names]

    def static_world(self, setting):
        if setting not in self._static_cache:
            self.set(self.base_q(setting))
            self._static_cache[setting] = self.world(self.static)
        return self._static_cache[setting]

    def gap(self, q):
        """Signed distance between the thumb and index distal hulls and the closest points (thumb, index)."""
        self.set(q)
        ft = np.zeros(6)
        dist = mujoco.mj_geomDistance(self.m, self.d, self.g_thumb, self.g_index, 0.3, ft)
        return float(dist), ft[:3].copy(), ft[3:].copy()

    def solve_index_pitch(self, q, target, n_scan=28):
        """Index pitch at which the distal gap first falls to ``target`` while the index flexes; None if never."""
        hi = self.hi["index_mcp_pitch"]
        q = dict(q)

        def f(ip):
            q["index_mcp_pitch"] = float(ip)
            return self.gap(q)[0] - target

        xs = np.linspace(0, hi, n_scan)
        fs = [f(x) for x in xs]
        for a, b, fa, fb in zip(xs[:-1], xs[1:], fs[:-1], fs[1:]):
            if fa > 0 >= fb:
                for _ in range(18):
                    c = 0.5 * (a + b)
                    if f(c) > 0:
                        a = c
                    else:
                        b = c
                q["index_mcp_pitch"] = float(a)
                return q
        return None

    def closing_line(self, q, lam):
        """Pose on the straight line through q towards the upper limits of the two closing joints
        (lam < 0: further open, lam = 1: at the limits).  This is the path trial.py commands."""
        out = dict(q)
        for j in PITCH:
            out[j] = float(np.clip(q[j] + lam * (self.hand.limits[j][1] - q[j]), self.hand.limits[j][0], self.hand.limits[j][1]))
        return out

    def open_steps(self, q, open_gap, n=13):
        """Poses from the one where the tips are ``open_gap`` apart (or as open as the line allows) to q."""
        lam_max = min(q[j] / max(self.hand.limits[j][1] - q[j], 1e-9) for j in PITCH)
        lam_open = lam_max
        for lam in np.linspace(0, lam_max, 40)[1:]:
            if self.gap(self.closing_line(q, -lam))[0] >= open_gap:
                lam_open = lam
                break
        return [self.closing_line(q, -lam) for lam in np.linspace(lam_open, 0, n)]


class Protrusion:
    """h(d) = (lowest hand point along d over a set of poses) - (reference points), in metres."""

    def __init__(self, hg, setting, poses, refs, red=False):
        self.names = list(hg.static) + list(hg.moving) * len(poses)
        self.verts = list(hg.static_world(setting))
        for q in poses:
            hg.set(q)
            self.verts += hg.world(hg.moving, red)
        self.pose_of = [-1] * len(hg.static) + [k for k in range(len(poses)) for _ in hg.moving]
        self.refs = np.atleast_2d(refs)

    def h(self, D, detail=False):
        D = np.atleast_2d(D)
        sup = np.stack([(V @ D.T).max(axis=0) for V in self.verts])  # (geoms, dirs)
        ref = (self.refs @ D.T).min(axis=0)
        if not detail:
            return sup.max(axis=0) - ref
        return sup.max(axis=0) - ref, sup - ref

    def minimise(self, d0, u, cmax):
        """Local search around d0; returns (d, h)."""
        d_best, h_best = np.asarray(d0, dtype=float), float(self.h(d0)[0])
        for radius, n in ((np.radians(4.0), 500), (np.radians(0.8), 300), (np.radians(0.15), 200), (np.radians(0.03), 100)):
            D = cap_dirs(d_best, radius, n)
            if cmax is not None:
                D = D[np.abs(D @ u) <= cmax]
            if len(D) == 0:
                continue
            hh = self.h(D)
            k = int(np.argmin(hh))
            if hh[k] < h_best:
                d_best, h_best = D[k], float(hh[k])
        return d_best, h_best

    def lowest(self, d, tol=0.0003):
        """Geoms within ``tol`` of the lowest point along d: [(name, mm above the lowest point, pose index)]."""
        _, per = self.h(d, detail=True)
        per = per[:, 0]
        order = np.argsort(-per)
        return [(self.names[k][2:], round(float(per[order[0]] - per[k]) * 1000, 2), self.pose_of[k]) for k in order if per[order[0]] - per[k] <= tol]


def angles(d, u):
    """Tilt of the pinch line from horizontal [deg] for 'down' = d."""
    return round(float(np.degrees(np.arcsin(np.clip(abs(d @ u), 0, 1)))), 1)


def describe_pose(hg, q, setting, d, refs, u, steps=None):
    """Summary of one (pose, direction) with the exact hulls."""
    pr = Protrusion(hg, setting, [q], refs)
    out = {
        "h_mm": round(float(pr.h(d)[0]) * 1000, 2),
        "down_in_grasp_frame": np.round(d, 4).tolist(),
        "pinch_line_tilt_deg": angles(d, u),
        "lowest_geoms": [(n, c) for n, c, _ in pr.lowest(d)],
        "other_fingers": setting,
        "joints": {j: round(q[j], 4) for j in ik.FINGER_JOINTS["thumb"] + ik.FINGER_JOINTS["index"]},
    }
    if steps is not None:
        ps = Protrusion(hg, setting, steps, refs)
        hs = float(ps.h(d)[0])
        low = ps.lowest(d, tol=0.0)[0]
        out["sweep_at_this_direction"] = {
            "h_mm": round(hs * 1000, 2),
            "extra_protrusion_mm": round(hs * 1000 - out["h_mm"], 2),
            "lowest_geom": low[0],
            "at_tip_gap_mm": round(hg.gap(steps[low[2]])[0] * 1000, 1) if low[2] >= 0 else None,
            "sweep_starts_at_tip_gap_mm": round(hg.gap(steps[0])[0] * 1000, 1),
        }
    return out


# ----------------------------------------------------------------------------- touching family
def touching_family(hg, gap, n, rng, D, S_static, log):
    """Sample poses with the distal hulls ``gap`` apart; coarse h over the directions D for the three
    other-finger settings.  Returns a list of dicts."""
    hand, out, tried = hg.hand, [], 0
    for _ in range(n):
        tried += 1
        q = hg.base_q()
        for j in FREE:
            q[j] = float(rng.uniform(hand.limits[j][0], hg.hi[j]))
        q = hg.solve_index_pitch(q, gap)
        if q is None:
            continue
        out.append(coarse_eval(hg, q, gap, D, S_static))
    log(f"gap {gap * 1000:.1f} mm: {len(out)} poses with that gap out of {tried} samples")
    return out, tried


def coarse_eval(hg, q, gap, D, S_static):
    dist, pt, pi = hg.gap(q)
    u = (pi - pt) / max(np.linalg.norm(pi - pt), 1e-12)
    refs = np.array([0.5 * (pt + pi)]) if gap <= 2 * TOUCH else np.array([pt, pi])
    sup_m = (np.concatenate(hg.world(hg.moving, red=True)) @ D.T).max(axis=0)
    ref = (refs @ D.T).min(axis=0)
    du = np.abs(D @ u)
    rec = {"q": q, "refs": refs, "u": u, "gap": dist, "coarse": {}}
    for s in OTHER_FINGERS:
        h = np.maximum(sup_m, S_static[s]) - ref
        for cn, cmax in CONSTRAINTS.items():
            hh = h if cmax is None else np.where(du <= cmax, h, np.inf)
            k = int(np.argmin(hh))
            rec["coarse"][(s, cn)] = (float(hh[k]), k)
    return rec


def best_of_family(hg, fam, D, setting, cn, top=40):
    """Refine the ``top`` coarse-best poses with the exact hulls; returns (h, rec, d) sorted by h."""
    cmax = CONSTRAINTS[cn]
    cand = sorted(fam, key=lambda r: r["coarse"][(setting, cn)][0])[:top]
    res = []
    for r in cand:
        h0, k = r["coarse"][(setting, cn)]
        if not np.isfinite(h0):
            continue
        d, h = Protrusion(hg, setting, [dict(r["q"], **hg.other_cfg(setting))], r["refs"]).minimise(D[k], r["u"], cmax)
        res.append((h, r, d))
    res.sort(key=lambda t: t[0])
    return res


def polish(hg, rec, d, h, gap, setting, cn, rng, iters=250):
    """Random local search in the four free joints (index pitch re-solved each time) to lower h."""
    cmax, hand = CONSTRAINTS[cn], hg.hand
    span = np.array([hg.hi[j] - hand.limits[j][0] for j in FREE])
    best = (h, rec["q"], d, rec["refs"], rec["u"])
    for it in range(iters):
        sigma = 0.06 * (1 - it / iters) + 0.004
        q = dict(best[1])
        for j, sp_ in zip(FREE, span):
            q[j] = float(np.clip(q[j] + rng.normal(0, sigma * sp_), hand.limits[j][0], hg.hi[j]))
        q = hg.solve_index_pitch(q, gap)
        if q is None:
            continue
        q.update(hg.other_cfg(setting))
        dist, pt, pi = hg.gap(q)
        u = (pi - pt) / max(np.linalg.norm(pi - pt), 1e-12)
        refs = np.array([0.5 * (pt + pi)]) if gap <= 2 * TOUCH else np.array([pt, pi])
        d0 = best[2]
        if cmax is not None and abs(d0 @ u) > cmax:  # project the start direction back into the allowed band
            d0 = d0 - (d0 @ u) * u * (1 - cmax / abs(d0 @ u) * 0.98)
            d0 /= np.linalg.norm(d0)
            if abs(d0 @ u) > cmax:
                continue
        d1, h1 = Protrusion(hg, setting, [q], refs).minimise(d0, u, cmax)
        if h1 < best[0]:
            best = (h1, q, d1, refs, u)
    return best


# ----------------------------------------------------------------------------- settings used by tip_pinch_search.py
def script_rows(hand, samples=150000, evaluate=1200):
    """Rebuild the (recess, joints, tip points, down, tip distance) list of tip_pinch_search.py (same random numbers)."""
    trimesh.load = functools.lru_cache(maxsize=None)(trimesh.load)  # the same meshes are read for every pose
    kin = ik.HandKinematics(hand)
    pads = H.fingertip_pads(hand)
    tl = {f: tip_local(hand, f) for f in ("thumb", "index")}
    rng = np.random.default_rng(0)
    js = ik.FINGER_JOINTS["thumb"] + ik.FINGER_JOINTS["index"]
    dirs = geomfilter._fibonacci(600)
    cands = []
    for _ in range(samples):
        q = dict(hand.config["open"])
        for j in js:
            q[j] = float(rng.uniform(hand.limits[j][0], flex_hi(hand, j)))
        for f in ("middle", "ring", "pinky"):
            q[f + "_mcp_pitch"] = min(1.3, flex_hi(hand, f + "_mcp_pitch"))
        t = tips(kin, pads, tl, q)
        d = float(np.linalg.norm(t["index"] - t["thumb"]))
        if 0.006 <= d <= 0.035:
            cands.append((q, t, d))
    rows = []
    for q, t, d in cands[:evaluate]:
        g = geomfilter.OpenHandGeometry(hand, q, n_dirs=48)
        sup = (g.all_vertices @ dirs.T).max(axis=0)
        rec = np.maximum(sup - t["thumb"] @ dirs.T, sup - t["index"] @ dirs.T)
        u = (t["index"] - t["thumb"]) / d
        rec[np.abs(dirs @ u) > 0.35] = np.inf
        k = int(np.argmin(rec))
        rows.append((float(rec[k]), q, t, dirs[k], d))
    rows.sort(key=lambda r: r[0])
    return rows


def measure_script_row(hg, row, widths, lift=0.0005):
    """What one tip_pinch_search.py setting does without object: where the tips meet relative to the
    table the script assumed (tip points ``lift`` above it, 'down' as chosen by the script)."""
    rec, q, t, down, dist = row
    mid0 = 0.5 * (t["thumb"] + t["index"])
    table = float(mid0 @ down) + lift  # table plane in the 'down' coordinate (larger = lower)
    lams = np.linspace(0, 1, 41)
    gaps = [hg.gap(hg.closing_line(q, lam)) for lam in lams]
    g = np.array([x[0] for x in gaps])
    out = {"tip_recess_script_mm": round(rec * 1000, 2), "tip_point_distance_mm": round(dist * 1000, 1), "geom_gap_open_mm": round(g[0] * 1000, 1)}
    pr_open = Protrusion(hg, "script_folded", [q], [mid0])
    out["hand_below_table_open_mm"] = round((float(pr_open.h(down)[0]) - lift) * 1000, 2)
    out["lowest_geom_open"] = pr_open.lowest(down, tol=0.0)[0][0]

    def first_below(target):
        if g[0] <= target:
            return 0.0
        idx = np.nonzero(g <= target)[0]
        if len(idx) == 0:
            return None
        a, b = lams[idx[0] - 1], lams[idx[0]]
        for _ in range(14):
            c = 0.5 * (a + b)
            if hg.gap(hg.closing_line(q, c))[0] > target:
                a = c
            else:
                b = c
        return float(b)

    lam_t = first_below(TOUCH)
    out["tips_meet"] = lam_t is not None
    out["min_geom_gap_mm"] = round(float(g.min()) * 1000, 2)
    lam_m = lam_t if lam_t is not None else float(lams[int(np.argmin(g))])
    qm = hg.closing_line(q, lam_m)
    _, pt, pi = hg.gap(qm)
    pm = 0.5 * (pt + pi)
    out["meeting_point_above_table_mm"] = round((table - float(pm @ down)) * 1000, 2)
    steps = [hg.closing_line(q, lam) for lam in np.linspace(0, lam_m, 13)]
    ps = Protrusion(hg, "script_folded", steps, [mid0])
    out["hand_below_table_sweep_mm"] = round((float(ps.h(down)[0]) - lift) * 1000, 2)
    out["lowest_geom_sweep"] = ps.lowest(down, tol=0.0)[0][0]
    out["contact_heights_mm"] = {}
    for w in widths:
        lam_w = first_below(w)
        if lam_w is None:
            continue
        _, a, b = hg.gap(hg.closing_line(q, lam_w))
        out["contact_heights_mm"][f"{w * 1000:.1f}"] = [round((table - float(a @ down)) * 1000, 2), round((table - float(b @ down)) * 1000, 2)]
    # best direction for this closed pose (exact hulls), same definition as the touching family
    u = (pi - pt) / max(np.linalg.norm(pi - pt), 1e-12)
    out["_closed"] = (qm, np.array([pm]), u)
    return out


# ----------------------------------------------------------------------------- parts
def part_table():
    cfg = objects.load_config()
    out = {}
    for oid in THIN + REFERENCE:
        P = objects.load_prepared(oid, cfg)["points"]
        xs = np.quantile(P[:, 0], [0.25, 0.5, 0.75]) if np.ptp(P[:, 0]) > 0.02 else [float(np.median(P[:, 0]))]
        widths = [float(np.ptp(P[np.abs(P[:, 0] - x) < 0.002][:, 1])) for x in xs]  # as tip_pinch_search.py
        out[oid] = {"thickness_mm": round(float(P[:, 2].max()) * 1000, 2), "widths_mm": [round(w * 1000, 1) for w in widths], "thin": oid in THIN}
    return out


# ----------------------------------------------------------------------------- stages
def stage_geom(a, path):
    log = lambda s: print(s, flush=True)  # noqa: E731
    hand = H.load_hand()
    hg = HandGeom(hand)
    rng = np.random.default_rng(a.seed)
    D = geomfilter._fibonacci(a.dirs)
    S_static = {s: np.stack([(V @ D.T).max(axis=0) for V in hg.static_world(s)]).max(axis=0) for s in OTHER_FINGERS}
    parts = part_table()
    widths = sorted({round(w / 1000, 4) for p in parts.values() for w in p["widths_mm"]})
    # merge widths closer than 0.5 mm
    gaps = []
    for w in widths:
        if not gaps or w - gaps[-1] > 0.0005:
            gaps.append(w)
    res = {"hand": a.hand, "gripper": H.GRIPPER_NAME, "parts": parts,
           "method": {"directions_coarse": a.dirs, "samples_per_gap": a.samples, "touch_gap_mm": TOUCH * 1000, "seed": a.seed,
                      "h": "height of the meeting point (gap 0) or of the higher of the two closest points (gap > 0) above the lowest point of any hand collision hull",
                      "joint_ranges": "thumb roll/yaw/pitch and index roll/pitch within the URDF limits, flexion capped where a coupled joint reaches its limit"},
           "gaps": {}}
    sim_cands = []
    for gap in [TOUCH] + gaps:
        fam, tried = touching_family(hg, gap, a.samples, rng, D, S_static, log)
        key = "0" if gap == TOUCH else f"{gap * 1000:.1f}"
        entry = {"poses_found": len(fam), "samples": tried, "by_other_fingers": {}}
        best_main = None
        for s in OTHER_FINGERS:
            entry["by_other_fingers"][s] = {}
            for cn in CONSTRAINTS:
                top = best_of_family(hg, fam, D, s, cn)
                if not top:
                    continue
                h, r, d = top[0]
                q = dict(r["q"], **hg.other_cfg(s))
                steps = hg.open_steps(q, gap + a.open_gap) if cn == MAIN_C else None
                entry["by_other_fingers"][s][cn] = dict(describe_pose(hg, q, s, d, r["refs"], r["u"], steps), tenth_best_h_mm=round(top[min(9, len(top) - 1)][0] * 1000, 2))
                if cn == MAIN_C:
                    if best_main is None or h < best_main[0]:
                        best_main = (h, r, d, s)
                    if gap in gaps and abs(gap - 0.0125) < 0.0006:
                        sim_cands += [(hh, dict(rr["q"], **hg.other_cfg(s)), dd, s, gap) for hh, rr, dd in top[:20]]
            log(f"  {s}: " + ", ".join(f"{cn}={v['h_mm']}" for cn, v in entry["by_other_fingers"][s].items()))
        # local search from the best pose (main constraint) and the sweep with the direction re-optimised
        h, r, d, s = best_main
        hp, qp, dp, refs, u = polish(hg, dict(r, q=dict(r["q"], **hg.other_cfg(s))), d, h, gap, s, MAIN_C, rng, a.polish)
        steps = hg.open_steps(qp, gap + a.open_gap)
        pol = describe_pose(hg, qp, s, dp, refs, u, steps)
        ps = Protrusion(hg, s, steps, refs)
        k = int(np.argmin(np.where(np.abs(D @ u) <= CONSTRAINTS[MAIN_C], ps.h(D), np.inf)))
        ds, hs = ps.minimise(D[k], u, CONSTRAINTS[MAIN_C])
        pol["sweep_best_direction"] = {"h_mm": round(hs * 1000, 2), "down_in_grasp_frame": np.round(ds, 4).tolist(), "pinch_line_tilt_deg": angles(ds, u),
                                       "lowest_geoms": sorted({n for n, _, _ in ps.lowest(ds)})}
        pol["refs"] = np.round(refs, 6).tolist()
        pol["u"] = np.round(u, 5).tolist()
        pol["full_joints"] = {k_: round(float(v), 5) for k_, v in qp.items()}
        entry["best_after_local_search"] = pol
        log(f"  after local search ({s}, {MAIN_C}): h = {pol['h_mm']} mm, lowest {pol['lowest_geoms']}, sweep {pol['sweep_at_this_direction']}")
        if gap in gaps and abs(gap - 0.0125) < 0.0006:
            sim_cands.insert(0, (hp, qp, dp, s, gap))
        res["gaps"][key] = entry
        json.dump(res, open(path, "w"), indent=1)

    # --- the settings tip_pinch_search.py used
    log("rebuilding the settings of tip_pinch_search.py ...")
    rows = script_rows(hand)
    meas = [measure_script_row(hg, r, gaps) for r in rows]
    closed_best = []
    for m_ in meas:
        qm, refs, u = m_.pop("_closed")
        if not m_["tips_meet"]:
            continue
        ce = coarse_eval(hg, qm, TOUCH, D, S_static)
        closed_best.append(ce["coarse"][("script_folded", MAIN_C)][0])
    ss = {"settings": len(rows), "tips_meet_when_closed": int(sum(m_["tips_meet"] for m_ in meas)),
          "note": "table = 0.5 mm below the script's tip points along the script's 'down' (the script also used 1.5 mm: add 1.0 to the heights)"}

    def stats(v):
        v = np.asarray(v, dtype=float)
        return {"n": int(len(v)), "min": round(float(v.min()), 2), "median": round(float(np.median(v)), 2), "max": round(float(v.max()), 2)} if len(v) else {"n": 0}

    ss["all"] = {
        "meeting_point_above_table_mm": stats([m_["meeting_point_above_table_mm"] for m_ in meas if m_["tips_meet"]]),
        "hand_below_table_open_mm": stats([m_["hand_below_table_open_mm"] for m_ in meas]),
        "hand_below_table_sweep_mm": stats([m_["hand_below_table_sweep_mm"] for m_ in meas]),
        "best_direction_h_closed_mm_coarse": stats(np.array(closed_best) * 1000),
    }
    ss["per_part"] = {}
    for oid, p in parts.items():
        sel_all = []
        for w_mm in p["widths_mm"]:
            w = w_mm / 1000
            sel = [m_ for r, m_ in zip(rows, meas) if w + 0.002 <= r[4] <= w + 0.008][:20]  # the script's choice (--keep 20)
            gk = f"{min(gaps, key=lambda g_: abs(g_ - w)) * 1000:.1f}"
            sel_all += [(m_, gk) for m_ in sel]
        hi_c = [max(m_["contact_heights_mm"][gk]) for m_, gk in sel_all if gk in m_["contact_heights_mm"]]
        lo_c = [min(m_["contact_heights_mm"][gk]) for m_, gk in sel_all if gk in m_["contact_heights_mm"]]
        t = p["thickness_mm"]
        ss["per_part"][oid] = {
            "settings_used": len(sel_all),
            "higher_contact_point_above_table_mm": stats(hi_c),
            "lower_contact_point_above_table_mm": stats(lo_c),
            "settings_with_both_contact_points_below_part_top": f"{int(sum(h_ <= t for h_ in hi_c))}/{len(hi_c)}",
            "settings_with_both_contact_points_below_part_top_at_1.5mm_lift": f"{int(sum(h_ + 1.0 <= t for h_ in hi_c))}/{len(hi_c)}",
            "hand_below_table_open_mm": stats([m_["hand_below_table_open_mm"] for m_, _ in sel_all]),
            "hand_below_table_sweep_mm": stats([m_["hand_below_table_sweep_mm"] for m_, _ in sel_all]),
            "lowest_geom_sweep": dict(collections.Counter(m_["lowest_geom_sweep"] for m_, _ in sel_all)),
        }
        log(f"  script settings for {oid}: {ss['per_part'][oid]}")
    res["script_settings"] = ss

    # --- reachability table
    g0 = res["gaps"]["0"]
    h0 = min(v[MAIN_C]["h_mm"] for v in g0["by_other_fingers"].values() if MAIN_C in v)
    h0 = min(h0, g0["best_after_local_search"]["h_mm"])
    h0s = g0["best_after_local_search"]["sweep_best_direction"]["h_mm"]
    res["h_min_mm"] = {"closed": h0, "closing_sweep": h0s, "lowest_geoms": g0["best_after_local_search"]["lowest_geoms"]}
    res["reachability"] = {}
    for oid, p in parts.items():
        t = p["thickness_mm"]
        row = {"thickness_mm": t, "half_thickness_mm": round(t / 2, 2),
               "tips_meeting": {"h_min_mm": h0, "margin_to_half_thickness_mm": round(t / 2 - h0, 2), "reachable": bool(h0 <= t / 2),
                                "sweep_h_min_mm": h0s, "sweep_margin_to_half_thickness_mm": round(t / 2 - h0s, 2)},
               "tips_at_part_width": []}
        for w_mm in sorted(set(p["widths_mm"])):
            gk = f"{min(gaps, key=lambda g_: abs(g_ - w_mm / 1000)) * 1000:.1f}"
            hw = res["gaps"][gk]["best_after_local_search"]["h_mm"]
            row["tips_at_part_width"].append({"width_mm": w_mm, "gap_used_mm": float(gk), "higher_contact_point_h_min_mm": hw,
                                              "margin_to_half_thickness_mm": round(t / 2 - hw, 2), "margin_to_top_mm": round(t - hw, 2),
                                              "below_half_thickness": bool(hw <= t / 2), "below_top": bool(hw <= t)})
        res["reachability"][oid] = row
    seen, uniq = set(), []
    for hh, q, d, s, gap in sorted(sim_cands, key=lambda c: c[0]):
        k_ = tuple(round(q[j], 2) for j in FREE) + (s,)
        if k_ not in seen:
            seen.add(k_)
            uniq.append({"h_mm": round(hh * 1000, 2), "q": {k2: round(float(v), 5) for k2, v in q.items()}, "down": np.round(d, 5).tolist(), "other_fingers": s, "gap_mm": round(gap * 1000, 1)})
    res["sim_candidates"] = uniq
    json.dump(res, open(path, "w"), indent=1)
    log(f"h_min closed {h0} mm, sweep {h0s} mm -> {path}")


def stage_sim(a, path):
    """tip_pinch_search-style trials at the best poses/directions for the 12.5 mm wide thin parts."""
    res = json.load(open(path))
    hand = H.load_hand()
    hg = HandGeom(hand)
    sp = scene.SimParams()
    cfg = objects.load_config()
    cands = res["sim_candidates"][: a.sim_poses]
    variants = (("closed", 0.0003), ("sweep", 0.0003), ("closed", 0.001))  # which hand pose clears the table, and by how much
    out = {"poses": len(cands), "variants": [f"{k}+{c * 1000:.1f}mm" for k, c in variants], "open_gap_extra_mm": a.sim_open_extra * 1000,
           "h_mm_of_poses": [cands[0]["h_mm"], cands[-1]["h_mm"]] if cands else None, "objects": {}}
    for oid in a.sim_objects:
        obj = objects.load_prepared(oid, cfg)
        pos, quat, _, placement = scene.settle_placement(obj, sp, oid)
        Ro = describe._quat_to_mat(quat)
        sim = trial.GraspSim(obj, hand, sp)
        c = collections.Counter()
        by_var = collections.defaultdict(collections.Counter)
        P = obj["points"]
        x = float(np.median(P[:, 0]))
        best = None
        for cand in cands:
            q, down, s = cand["q"], np.array(cand["down"]), cand["other_fingers"]
            down = down / np.linalg.norm(down)
            _, pt, pi = hg.gap(q)
            u, mid = (pi - pt) / np.linalg.norm(pi - pt), 0.5 * (pt + pi)
            steps = hg.open_steps(q, cand["gap_mm"] / 1000 + a.sim_open_extra)
            q_open = steps[0]
            low = {"closed": float(Protrusion(hg, s, [q], [mid]).h(down)[0]), "sweep": float(Protrusion(hg, s, steps, [mid]).h(down)[0])}
            for sgn in (1, -1):
                for kind, clear in variants:
                    R = rot_align(down, DOWN, 0.0)
                    uw = R @ u
                    yw = sgn * (Ro @ np.array([0, 1.0, 0]))
                    ang = np.arctan2(uw[0] * yw[1] - uw[1] * yw[0], uw[:2] @ yw[:2])
                    R = trimesh.transformations.rotation_matrix(float(ang), [0, 0, 1])[:3, :3] @ R
                    T = np.eye(4)
                    T[:3, :3] = R
                    target = pos + Ro @ np.array([x, 0, 0])
                    target[2] = low[kind] + clear  # meeting point this high: the hand's lowest point is ``clear`` above the table
                    T[:3, 3] = target - R @ mid
                    c["poses"] += 1
                    vk = f"{kind}+{clear * 1000:.1f}mm"
                    pen = sim.static_penetration(T, q_open, pos, quat)
                    if pen["table"] > 0.005 or pen["object"] > 0.003:
                        c["static_collision"] += 1
                        by_var[vk]["static_collision"] += 1
                        continue
                    tp = trial.TrialParams(open_cfg=q_open, flex_joints=PITCH, approach_dir=(0, 0, -1.0), pregrasp_dist=0.05)
                    r = sim.run(T, pos, quat, tp)
                    c["simulated"] += 1
                    c[r["outcome"]] += 1
                    by_var[vk]["simulated"] += 1
                    by_var[vk][r["outcome"]] += 1
                    if r["outcome"] in ("dropped", "success"):
                        c["touched_by_thumb_and_index"] += {"thumb", "index"} <= set(r.get("fingers_in_contact", []))
                        c["rose_2mm_or_more"] += r.get("max_dz_mm", 0) >= 2.0
                    if r.get("success"):
                        hf, _ = taxonomy.holding(r)
                        ok2 = set(hf) - {"palm"} <= {"thumb", "index"}
                        c["success_thumb_index_only"] += ok2
                        c["shake_ok"] += bool(r.get("shake_ok")) and ok2
                        if best is None:
                            best = {"T": np.round(T, 5).tolist(), "open_cfg": q_open, "variant": vk}
        out["objects"][oid] = dict(c, placement=placement, by_variant={k: dict(v) for k, v in by_var.items()})
        if best:
            out["objects"][oid]["example"] = best
        print(oid, out["objects"][oid], flush=True)
        res["sim"] = out
        json.dump(res, open(path, "w"), indent=1)


def stage_fig(a, path, fig_path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    res = json.load(open(path))
    hand = H.load_hand()
    hg = HandGeom(hand)
    b = res["gaps"]["0"]["best_after_local_search"]
    q, s = b["full_joints"], b["other_fingers"]
    d = np.array(b["down_in_grasp_frame"])
    d /= np.linalg.norm(d)
    u, p = np.array(b["u"]), np.array(b["refs"][0])
    R = rot_align(d, DOWN, 0.0)
    uw = R @ u
    R = trimesh.transformations.rotation_matrix(-float(np.arctan2(uw[1], uw[0])), [0, 0, 1])[:3, :3] @ R  # pinch line along world x
    hg.set(q)
    names = list(hg.gid)
    W = {n: v @ R.T for n, v in zip(names, hg.world(names))}
    zmin = min(v[:, 2].min() for v in W.values())
    t = -R @ p
    t[2] = -zmin
    W = {n: v + t for n, v in W.items()}
    pm = R @ p + t
    low = {n for n, _ in b["lowest_geoms"]}
    # rendering: same pose in the MuJoCo scene (table top at z = 0)
    m, dd = hg.m, hg.d
    m.body_pos[hg.kin.root] = 0
    m.body_pos[mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "hand_mount")] = t
    m.body_quat[hg.kin.root] = trial.mat_to_quat(R)
    for n, g in hg.gid.items():
        m.geom_rgba[g] = [0.9, 0.25, 0.2, 1] if n[2:] in low else ([0.35, 0.55, 0.85, 1] if n[2:].startswith(("thumb", "index")) else [0.75, 0.77, 0.8, 1])
    hg.set(q)
    mujoco.mj_forward(m, dd)
    ren = mujoco.Renderer(m, 720, 960)
    imgs = []
    for az, dist in ((90, 0.30), (0, 0.30)):
        cam = mujoco.MjvCamera()
        cam.lookat[:] = [0, 0, 0.035]
        cam.distance, cam.azimuth, cam.elevation = dist, az, -4
        ren.update_scene(dd, cam)
        imgs.append(ren.render().copy())
    ren.close()
    thin_t = min(v["thickness_mm"] for v in res["parts"].values() if v["thin"])
    fig, axs = plt.subplots(2, 2, figsize=(13, 10))
    for ax, im, ttl in zip(axs[0], imgs, ("side view, pinch line left-right", "side view along the pinch line")):
        ax.imshow(im)
        ax.set_title(ttl, fontsize=10)
        ax.axis("off")
    for ax, (i, lab) in zip(axs[1], ((0, "along the pinch line [mm]"), (1, "across the pinch line [mm]"))):
        for n, v in W.items():
            pts = v[:, [i, 2]] * 1000
            if np.abs(pts[:, 0] - pm[i] * 1000).min() > 40 or pts[:, 1].min() > 30:
                continue
            hull = pts[ConvexHull(pts).vertices]
            col = "#d9402f" if n[2:] in low else ("#3b6fb5" if n[2:].startswith(("thumb", "index")) else "#888888")
            ax.fill(hull[:, 0], hull[:, 1], facecolor=col, alpha=0.18, edgecolor=col, lw=1.2)
            cx, cy = hull[:, 0].mean(), hull[:, 1].mean()
            if abs(cx - pm[i] * 1000) < 26 and cy < 24:
                ax.text(cx, min(cy, 23), n[2:], fontsize=7, color=col, ha="center")
        ax.axhline(0, color="k", lw=1.5)
        ax.axhspan(-3, 0, color="#cccccc", alpha=0.6)
        ax.axhline(thin_t / 2, color="#2a8f4a", ls="--", lw=1)
        ax.axhline(thin_t, color="#2a8f4a", ls=":", lw=1)
        ax.text(pm[i] * 1000 + 27.5, thin_t / 2, f"{thin_t / 2:.2f}", fontsize=7, color="#2a8f4a", va="bottom", ha="right")
        ax.text(pm[i] * 1000 + 27.5, thin_t, f"{thin_t:.2f} (part top)", fontsize=7, color="#2a8f4a", va="bottom", ha="right")
        ax.plot([pm[i] * 1000], [pm[2] * 1000], "o", color="k", ms=5)
        ax.annotate(f"meeting point {pm[2] * 1000:.2f} mm", (pm[i] * 1000, pm[2] * 1000), (pm[i] * 1000 - 26, 22.5), fontsize=8, arrowprops=dict(arrowstyle="-", lw=0.6))
        ax.set_xlim(pm[i] * 1000 - 28, pm[i] * 1000 + 28)
        ax.set_ylim(-3, 26)
        ax.set_aspect("equal")
        ax.set_xlabel(lab)
        ax.set_ylabel("height above table [mm]")
        ax.set_title("outline of the collision hulls (red: lowest, touching the table)", fontsize=10)
    fig.suptitle(f"{res['hand']} ({res['gripper']}): thumb and index tips meeting, best pose and orientation found, no object\n"
                 f"meeting point {b['h_mm']} mm above the table; lowest hulls: {', '.join(sorted(low))}; other fingers: {s}", fontsize=11)
    fig.tight_layout()
    os.makedirs(os.path.dirname(fig_path), exist_ok=True)
    fig.savefig(fig_path, dpi=110)
    print("wrote", fig_path)


def main():
    root = os.path.join(HERE, "..")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--hand", required=True, help="label used in file names (v6, l20lite); the model itself comes from L10EVAL_GRIPPER")
    ap.add_argument("--out", default=os.path.join(root, "results", "2026-12-09_coverage"))
    ap.add_argument("--figs", default=os.path.join(root, "docs", "figs"))
    ap.add_argument("--stage", nargs="*", default=["geom", "fig"], choices=["geom", "sim", "fig"])
    ap.add_argument("--samples", type=int, default=2500, help="joint samples per tip gap")
    ap.add_argument("--dirs", type=int, default=6000, help="'down' directions in the coarse pass")
    ap.add_argument("--polish", type=int, default=250, help="iterations of the local search around the best pose")
    ap.add_argument("--open-gap", type=float, default=0.008, help="closing sweep starts this much wider than the final gap [m]")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--sim-objects", nargs="*", default=["stemfie_washer", "stemfie_brace"])
    ap.add_argument("--sim-poses", type=int, default=25, help="poses per object; each is run with 2 directions x 3 heights")
    ap.add_argument("--sim-open-extra", type=float, default=0.004, help="start the trial with the tips this much wider than the part [m]")
    a = ap.parse_args()
    if a.hand in LABELS and H.GRIPPER_NAME != LABELS[a.hand]:
        sys.exit(f"--hand {a.hand} expects L10EVAL_GRIPPER={LABELS[a.hand]}, but it is {H.GRIPPER_NAME}")
    os.makedirs(a.out, exist_ok=True)
    path = os.path.join(a.out, f"pinch_reach_{a.hand}.json")
    if "geom" in a.stage:
        stage_geom(a, path)
    if "sim" in a.stage:
        stage_sim(a, path)
    if "fig" in a.stage:
        stage_fig(a, path, os.path.join(a.figs, f"pinch_reach_{a.hand}.png"))


if __name__ == "__main__":
    main()
