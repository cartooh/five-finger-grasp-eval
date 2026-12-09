# SPDX-License-Identifier: Apache-2.0
"""Do thin parts (3-5 mm) become graspable by a two-finger tip pinch when the support lets
the fingertips go below the part?

Support conditions (``--conditions``):

``table``         part flat on the table, thumb + index from above (baseline, as tip_pinch_search.py)
``table_tol5``    the same, but the open hand may start up to 5 mm inside the table (the tolerance
                  of the earlier search; kept only to compare with it)
``table_middle``  as ``table`` with thumb + middle
``pedestal``      part on a block narrower than the part across the pinch direction
                  (block width = part width - 6 mm, at least 2 mm; height 15 mm); thumb + index
                  come down on both sides of the block
``edge_side``     part overhangs the table edge along its length; thumb + index from above pinch
                  the overhanging half across its width
``edge_topbottom``  same support; the hand comes from the front, one tip under and one tip over
                  the overhanging half (pinch across the thickness)

Search (same style as tip_pinch_search.py, random instead of a fixed grid):
  1. library of open settings per finger pair: random joints of the two fingers, the collision
     shapes of the two fingertips 4-35 mm apart;
  2. per part width: settings that are 2-10 mm wider than the part when open and whose closing
     path brings the fingertips to the part width (+0.5 mm); the two closest points of the
     fingertips at that moment are the pinch points; the 40 settings with the smallest "tip
     recess" (how far the hand reaches beyond the pinch points) are kept;
  3. one sample = (setting, which finger on which side, place along the part, height of the
     pinch points, small yaw and sideways offsets); the hand is placed so that the pinch points
     of the closed hand lie on both sides of the part;
  4. static check with the open hand at the grasp pose: more than ``--support-tol`` (1 mm) into
     the table / block, or more than 3 mm into the part -> rejected, not simulated;
  5. sampling stops at ``--valid`` statically valid poses or ``--max-samples`` samples; every
     valid pose is simulated with l10eval.trial (lift, shake, tilt unchanged).

A thick part that the tip pinch lifted before (``--control-objects``) is run on the table as a
check of the search itself.

Before the search the part is settled on the support without the hand; if it does not stay,
the cell is reported as ``unstable`` (for the edge the overhang is then reduced step by step).

    python l10_eval/scripts/thin_part_support.py --hand v6 --out <dir>
    python l10_eval/scripts/thin_part_support.py --hand v6 --out <dir> --stage frames --figs <dir>
"""
import argparse
import collections
import json
import os
import sys

LABELS = {"v6": "linkerhand_l10", "l20lite": "linkerhand_l20lite"}
_pre = argparse.ArgumentParser(add_help=False)
_pre.add_argument("--hand")
_a, _ = _pre.parse_known_args()
if _a.hand in LABELS:
    os.environ["L10EVAL_GRIPPER"] = LABELS[_a.hand]
os.environ.setdefault("MUJOCO_GL", "egl")

import mujoco  # noqa: E402
import numpy as np  # noqa: E402
import trimesh  # noqa: E402
from scipy.spatial.transform import Rotation  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l10eval import describe, geomfilter, hand as H, ik, objects, scene, trial  # noqa: E402
from grasp_search import flex_hi, rot_align  # noqa: E402

OBJECTS = ["stemfie_nut", "stemfie_washer", "stemfie_brace", "stemfie_screw_short", "stemfie_screw_long"]
CONDITIONS = ["table", "table_tol5", "table_middle", "pedestal", "edge_side", "edge_topbottom"]
CONTROL_OBJECTS = ["nist_nut_m16"]  # thick part that the tip pinch lifted before: checks the search itself
CONTROL_CONDITIONS = ("table", "table_tol5")
SUPPORT_TOL_OVERRIDE = {"table_tol5": 0.005}  # the tolerance of the earlier search, for comparison only
PAIR = {"table": "index", "table_tol5": "index", "table_middle": "middle", "pedestal": "index", "edge_side": "index", "edge_topbottom": "index"}
FLEX = {"index": "index_mcp_pitch", "middle": "middle_mcp_pitch"}
TABLE_GEOM = 'size="0.6 0.6 0.02" pos="0 0 -0.02"'
PEDESTAL_H = 0.015
PEDESTAL_NARROWER = 0.006
PEDESTAL_MIN_W = 0.002
EDGE_OVERHANGS = (0.5, 0.4, 0.3)
GAP_EXTRA = (0.002, 0.010)
TOP_K = 40
CONTACT_CLEAR = 0.0005  # the pose is built where the tips are this much wider apart than the part
# height of the pinch points above the top of the support: from DZ_TOP[0] to part height + DZ_TOP[1]
DZ_TOP = (0.0003, 0.0005)
YAW_JITTER = np.radians(10.0)
SIDE_JITTER = 0.0015


def wilson(k, n, z=1.96):
    if n == 0:
        return [None, None]
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(max(0.0, c - h), 4), round(min(1.0, c + h), 4)]


# --------------------------------------------------------------------------- hand settings
class Library:
    """Open settings for thumb + ``other`` and, per part width, the point of their closing
    path at which the two fingertips are that far apart.

    Distance and pinch points come from the collision shapes of the two distal links (their
    closest points), not from a fixed "tip point".  The closing path is the one trial.py
    commands: the two closing joints move together on a straight line from the open setting
    to their upper limits."""

    N_PATH = 41

    def __init__(self, hand, kin, other, samples, evaluate, seed):
        self.hand, self.kin, self.other = hand, kin, other
        self.flex = ("thumb_cmc_pitch", FLEX[other])
        self.dirs = geomfilter._fibonacci(600)
        G = mujoco.mjtObj.mjOBJ_GEOM
        self.g = [mujoco.mj_name2id(kin.m, G, f"g_{f}_distal") for f in ("thumb", other)]
        assert min(self.g) >= 0
        # convex-hull vertices of every hand collision mesh, in the geom frame (what MuJoCo collides)
        from scipy.spatial import ConvexHull

        self.hulls = []
        fine = geomfilter._fibonacci(5000)
        for gid in range(kin.m.ngeom):
            name = mujoco.mj_id2name(kin.m, G, gid) or ""
            if name.startswith("g_") and kin.m.geom_type[gid] == mujoco.mjtGeom.mjGEOM_MESH:
                mid = kin.m.geom_dataid[gid]
                v = kin.m.mesh_vert[kin.m.mesh_vertadr[mid] : kin.m.mesh_vertadr[mid] + kin.m.mesh_vertnum[mid]]
                v = np.array(v[ConvexHull(v).vertices], dtype=float)
                v = v[np.unique(np.argmax(v @ fine.T, axis=0))]  # support points along 5000 directions (error < 0.05 mm)
                self.hulls.append((gid, v))
        rng = np.random.default_rng(seed)
        js = ik.FINGER_JOINTS["thumb"] + ik.FINGER_JOINTS[other]
        unused = [f for f in ("index", "middle", "ring", "pinky") if f != other]
        self.settings = []
        self.n_open_ok = 0
        for _ in range(samples):
            q = dict(hand.config["open"])
            for j in js:
                q[j] = float(rng.uniform(hand.limits[j][0], flex_hi(hand, j)))
            for f in unused:
                q[f + "_mcp_pitch"] = min(1.3, flex_hi(hand, f + "_mcp_pitch"))  # unused fingers folded
            if other == "middle" and rng.random() < 0.5:
                q["index_mcp_pitch"] = 0.0  # thumb + middle: the index is tried folded and straight
            d = self.closest(q)[0]
            if 0.004 <= d <= 0.035:
                self.n_open_ok += 1
                if len(self.settings) < evaluate:
                    gaps = np.array([self.closest(self.q_at(q, s))[0] for s in np.linspace(0, 1, self.N_PATH)])
                    self.settings.append((q, gaps))
        self.cache = {}

    def closest(self, q):
        """(distance, point on the thumb tip, point on the other tip) in the grasp frame."""
        self.kin.fk(np.eye(4), q)
        ft = np.zeros(6)
        d = mujoco.mj_geomDistance(self.kin.m, self.kin.d, self.g[0], self.g[1], 0.2, ft)
        return float(d), ft[:3].copy(), ft[3:].copy()

    def hand_vertices(self, q):
        """Hull vertices of all hand links in the grasp frame for the actuated setting ``q``."""
        self.kin.fk(np.eye(4), q)
        d = self.kin.d
        return np.concatenate([v @ d.geom_xmat[g].reshape(3, 3).T + d.geom_xpos[g] for g, v in self.hulls])

    def q_at(self, q, s):
        q = dict(q)
        for j in self.flex:
            q[j] = q[j] + s * (self.hand.limits[j][1] - q[j])
        return q

    def entries(self, span):
        """[(recess, q_open, (thumb point, other point) at contact, down, open gap, s_contact)] for a
        part ``span`` wide, sorted by recess = how far the hand at contact reaches beyond the
        higher of the two pinch points along ``down``; best TOP_K."""
        key = int(round(span * 2000))
        if key in self.cache:
            return self.cache[key]
        span = key / 2000.0
        tgt = span + CONTACT_CLEAR
        S = np.linspace(0, 1, self.N_PATH)
        rows = []
        stat = collections.Counter()
        for q, gaps in self.settings:
            if not (span + GAP_EXTRA[0] <= gaps[0] <= span + GAP_EXTRA[1]):
                continue
            stat["open_gap_matched"] += 1
            below = np.nonzero(gaps <= tgt)[0]
            if len(below) == 0 or below[0] == 0:
                continue
            i = int(below[0])
            lo, hi = float(S[i - 1]), float(S[i])
            for _ in range(12):  # bisection on the closing fraction
                mid = 0.5 * (lo + hi)
                if self.closest(self.q_at(q, mid))[0] > tgt:
                    lo = mid
                else:
                    hi = mid
            s = 0.5 * (lo + hi)
            qc = self.q_at(q, s)
            d, pt, po = self.closest(qc)
            if d < 1e-4:
                continue
            stat["closes_to_width"] += 1
            u = (po - pt) / d
            dirs = self.dirs[np.abs(self.dirs @ u) <= 0.35]  # "down" roughly perpendicular to the pinch line
            sup = (self.hand_vertices(qc) @ dirs.T).max(axis=0)
            rec = np.maximum(sup - pt @ dirs.T, sup - po @ dirs.T)
            k = int(np.argmin(rec))
            down = dirs[k] - (dirs[k] @ u) * u  # exactly perpendicular: pinch line level
            rows.append((float(rec[k]), q, (pt, po), down / np.linalg.norm(down), float(gaps[0]), s))
        rows.sort(key=lambda r: r[0])
        self.cache[key] = (rows[:TOP_K], dict(stat, span_mm=span * 1000, recess_mm_best=round(rows[0][0] * 1000, 2) if rows else None,
                                              recess_mm_kth=round(rows[min(TOP_K, len(rows)) - 1][0] * 1000, 2) if rows else None))
        return self.cache[key]


# --------------------------------------------------------------------------- supports
def patch_xml(xml, table_x_max=None):
    """Move the table so that its +x edge is at ``table_x_max`` (None: unchanged)."""
    if table_x_max is None:
        return xml
    assert TABLE_GEOM in xml, "table geom of scene.build_xml changed"
    return xml.replace(TABLE_GEOM, f'size="0.6 0.6 0.02" pos="{table_x_max - 0.6:.6f} 0 -0.02"')


def pedestal_fixture(cx, cy, len_x, width_y):
    return (f'<geom name="fix_pedestal" type="box" size="{len_x / 2:.6f} {width_y / 2:.6f} {PEDESTAL_H / 2:.6f}" '
            f'pos="{cx:.6f} {cy:.6f} {PEDESTAL_H / 2:.6f}" contype="{H.BIT_TABLE}" conaffinity="{H.BIT_HAND | H.BIT_OBJECT}" '
            f'friction="0.6 0.02 0.0001" condim="4" rgba="0.35 0.45 0.35 1"/>')


class SupportSim(trial.GraspSim):
    """GraspSim on a modified support (block fixture and / or shifted table edge)."""

    def __init__(self, obj, hand, sp, fixtures="", table_x_max=None):
        orig = trial.build_xml
        trial.build_xml = lambda *a, **k: patch_xml(orig(*a, **k), table_x_max)
        try:
            super().__init__(obj, hand, sp, fixtures=fixtures)
        finally:
            trial.build_xml = orig


def settle_on_support(obj, sp, pos0, quat0, top_z, fixtures="", table_x_max=None):
    """Drop the part 1 mm above the support without the hand; (pos, quat, info).  Stable = it
    stays within 1 mm of the expected height, tilts < 3 deg and no longer moves."""
    start = np.array([pos0[0], pos0[1], pos0[2] + top_z + 0.001])
    xml = patch_xml(scene.build_xml(obj, None, sp, obj_pos=start, obj_quat=quat0, fixtures=fixtures), table_x_max)
    m = scene.compile_model(xml, obj, None)
    d = mujoco.MjData(m)
    n = int(1.0 / sp.timestep)
    for _ in range(n):
        mujoco.mj_step(m, d)
    p1, q1 = d.qpos[:3].copy(), d.qpos[3:7].copy()
    for _ in range(n):
        mujoco.mj_step(m, d)
    p2, q2 = d.qpos[:3].copy(), d.qpos[3:7].copy()
    info = {
        "height_error_mm": round(float(p2[2] - pos0[2] - top_z) * 1000, 3),
        "tilt_deg": round(trial.quat_angle_deg(np.asarray(quat0, dtype=float), q2), 2),
        "drift_last_second_mm": round(float(np.linalg.norm(p2 - p1)) * 1000, 3),
        "shift_xy_mm": round(float(np.linalg.norm(p2[:2] - start[:2])) * 1000, 3),
    }
    info["stable"] = bool(abs(info["height_error_mm"]) < 1.0 and info["tilt_deg"] < 3.0 and info["drift_last_second_mm"] < 0.2)
    return p2, q2, info


class Geometry:
    """Width / thickness of the part along its x axis (object frame)."""

    def __init__(self, P):
        self.P = P
        self.xmin, self.xmax = float(P[:, 0].min()), float(P[:, 0].max())
        self.length = self.xmax - self.xmin
        self.height = float(P[:, 2].max())
        self.long = self.length > 0.02

    def width(self, x):
        s = self.P[np.abs(self.P[:, 0] - x) < 0.002]
        return float(np.ptp(s[:, 1])) if len(s) else 0.0

    def pinch_range(self):
        if self.long:
            return tuple(float(v) for v in np.quantile(self.P[:, 0], [0.25, 0.75]))
        c = float(np.median(self.P[:, 0]))
        return (c - 0.001, c + 0.001)


def make_support(cond, obj, sp, geo, pos0, quat0):
    """Scene variant for one condition: dict(fixtures, table_x_max, top_z, pos, quat, settle, x_range, ...)."""
    s = {"fixtures": "", "table_x_max": None, "top_z": 0.0, "desc": {}}
    if cond in ("table", "table_tol5", "table_middle"):
        s["x_range"] = geo.pinch_range()
    elif cond == "pedestal":
        xr = geo.pinch_range()
        wmin = min(geo.width(x) for x in np.linspace(xr[0], xr[1], 9))
        wp = max(wmin - PEDESTAL_NARROWER, PEDESTAL_MIN_W)
        cx = pos0[0] + 0.5 * (geo.xmin + geo.xmax)
        s["fixtures"] = pedestal_fixture(cx, pos0[1], geo.length, wp)
        s["top_z"] = PEDESTAL_H
        s["x_range"] = xr
        s["desc"] = {"block_width_mm": round(wp * 1000, 2), "block_length_mm": round(geo.length * 1000, 2), "block_height_mm": PEDESTAL_H * 1000,
                     "part_width_in_pinch_range_mm": round(wmin * 1000, 2)}
    else:  # edge: the +x part of the object hangs over the table edge
        tried = []
        for f in EDGE_OVERHANGS:
            xe = geo.xmax - f * geo.length
            p, q, info = settle_on_support(obj, sp, pos0, quat0, 0.0, table_x_max=pos0[0] + xe)
            tried.append({"overhang_fraction": f, **info})
            if info["stable"]:
                break
        s["table_x_max"] = pos0[0] + xe
        s["x_edge_obj"] = xe
        s["x_range"] = (xe, geo.xmax - 0.0015)
        s["desc"] = {"overhang_fraction": f, "overhang_mm": round(f * geo.length * 1000, 2), "overhang_tried": tried}
    p, q, info = settle_on_support(obj, sp, pos0, quat0, s["top_z"], s["fixtures"], s["table_x_max"])
    s.update(pos=p, quat=q, settle=info)
    return s


# --------------------------------------------------------------------------- poses
def sample_pose(rng, cond, lib, other, geo, sup):
    """One random grasp pose.  Returns (T, q, meta) or None when no setting matches the part there."""
    pos, Ro = sup["pos"], describe._quat_to_mat(sup["quat"])
    x = float(rng.uniform(*sup["x_range"]))
    span = geo.height if cond == "edge_topbottom" else geo.width(x)
    sel, _ = lib.entries(span)
    if not sel:
        return None
    k = int(rng.integers(len(sel)))
    rec, q, t, down, gap0, s_c = sel[k]
    u = (t[1] - t[0]) / np.linalg.norm(t[1] - t[0])
    mid = 0.5 * (t[0] + t[1])
    sgn = 1 if rng.random() < 0.5 else -1
    jit = float(rng.uniform(-YAW_JITTER, YAW_JITTER))
    side = float(rng.uniform(-SIDE_JITTER, SIDE_JITTER))
    xw, yw, zw = Ro[:, 0], Ro[:, 1], np.array([0, 0, 1.0])
    if cond == "edge_topbottom":
        # tips lead towards the table (-x of the part), pinch line vertical
        a = -xw / np.linalg.norm(xw)
        R = rot_align(down, a, 0.0)
        uw = R @ u
        tgt = sgn * zw
        ang = np.arctan2(np.cross(uw, tgt) @ a, uw @ tgt) + jit
        R = Rotation.from_rotvec(ang * a).as_matrix() @ R
        dz = float(rng.uniform(-0.0015, 0.0015))
        target = pos + Ro @ np.array([x, side, 0.0])
        target[2] = sup["top_z"] + 0.5 * geo.height + dz
        approach = tuple(float(v) for v in a)
    else:
        R = rot_align(down, np.array([0, 0, -1.0]), 0.0)
        uw = R @ u
        ywd = sgn * yw
        ang = np.arctan2(uw[0] * ywd[1] - uw[1] * ywd[0], uw[:2] @ ywd[:2]) + jit
        R = trimesh.transformations.rotation_matrix(float(ang), [0, 0, 1])[:3, :3] @ R
        dz = float(rng.uniform(DZ_TOP[0], geo.height + DZ_TOP[1]))
        target = pos + Ro @ np.array([x, side, 0.0])
        target[2] = sup["top_z"] + dz
        approach = (0.0, 0.0, -1.0)
    T = np.eye(4)
    T[:3, :3] = R
    T[:3, 3] = target - R @ mid
    meta = {"x_mm": round(x * 1000, 2), "pinch_dz_mm": round(dz * 1000, 2), "sgn": sgn, "yaw_jitter_deg": round(float(np.degrees(jit)), 1),
            "side_mm": round(side * 1000, 2), "open_gap_mm": round(gap0 * 1000, 2), "close_fraction_at_contact": round(s_c, 3), "tip_recess_mm": round(rec * 1000, 2), "approach": approach}
    return T, q, meta


def static_pen(sim, T, q, obj_pos, obj_quat):
    """Same depths as GraspSim.static_penetration (open hand placed kinematically), but only
    kinematics + collision detection are run, which is much faster for rejected poses."""
    m, d = sim.m, sim.d
    m.jnt_range[:] = sim._jnt_range0
    m.body_pos[sim.mount_id] = T[:3, 3]
    m.body_quat[sim.root_id] = trial.mat_to_quat(T[:3, :3])
    mujoco.mj_resetData(m, d)
    d.qpos[sim.obj_qadr : sim.obj_qadr + 3] = obj_pos
    d.qpos[sim.obj_qadr + 3 : sim.obj_qadr + 7] = obj_quat
    for k, v in sim.hand.full_joint_cfg(q).items():
        d.qpos[sim.jq[k]] = v
    mujoco.mj_kinematics(m, d)
    mujoco.mj_collision(m, d)
    pen = {"table": 0.0, "object": 0.0}
    for i in range(d.ncon):
        c = d.contact[i]
        kinds = {sim.geom_kind.get(int(c.geom[0])), sim.geom_kind.get(int(c.geom[1]))}
        if None in kinds or kinds == {"object", "table"}:
            continue
        for k in ("table", "object"):
            if k in kinds and (kinds - {k}):
                pen[k] = max(pen[k], -float(c.dist))
    return pen


def trial_params(q, other, approach, support_tol):
    return trial.TrialParams(open_cfg=q, flex_joints=("thumb_cmc_pitch", FLEX[other]), approach_dir=approach, pregrasp_dist=0.05,
                             table_pen_tol=support_tol)


def classify(r, other):
    """Flags of one simulated trial."""
    hold = set(r.get("fingers_holding", [])) - {"palm"}
    lift = bool(r.get("success"))
    both = lift and hold == {"thumb", other}
    ok = both and bool(r.get("shake_ok")) and bool(r.get("tilt_ok")) and r.get("shake_tilt_deg", 180.0) < 30.0
    return lift, both, ok, "+".join(sorted(r.get("fingers_holding", []))) if lift else ""


# --------------------------------------------------------------------------- search
def run_search(a):
    os.makedirs(a.out, exist_ok=True)
    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    sp = scene.SimParams()
    cfg = objects.load_config()
    out_path = os.path.join(a.out, f"{a.hand}.json")
    summary = {"hand": a.hand, "gripper": H.GRIPPER_NAME, "cells": {}, "library": {}}
    if a.resume and os.path.exists(out_path):
        summary = json.load(open(out_path))
    libs = {}
    for other in sorted({PAIR[c] for c in a.conditions}):
        libs[other] = Library(hand, kin, other, a.lib_samples, a.lib_evaluate, seed=0)
        summary["library"]["thumb+" + other] = {"samples": a.lib_samples, "tips_4_35mm_apart": libs[other].n_open_ok, "evaluated": len(libs[other].settings), "per_width": {}}
        print("library thumb+" + other, summary["library"]["thumb+" + other], flush=True)
    for oid in list(a.objects) + list(a.control_objects):
        obj = objects.load_prepared(oid, cfg)
        geo = Geometry(obj["points"])
        pos0, quat0, _, placement = scene.settle_placement(obj, sp, oid)
        for ci, cond in enumerate(a.conditions):
            key = f"{cond}/{oid}"
            if (a.resume and key in summary["cells"]) or (oid in a.control_objects and cond not in CONTROL_CONDITIONS):
                continue
            tol = SUPPORT_TOL_OVERRIDE.get(cond, a.support_tol)
            other = PAIR[cond]
            sup = make_support(cond, obj, sp, geo, pos0, quat0)
            cell = {"condition": cond, "object": oid, "fingers": "thumb+" + other, "placement": placement, "part_height_mm": round(geo.height * 1000, 2),
                    "support": sup["desc"], "settle": sup["settle"], "support_tol_mm": tol * 1000, "control": oid in a.control_objects}
            c = collections.Counter()
            holders = collections.Counter()
            trials, examples = [], []
            min_pen = np.inf
            if not sup["settle"]["stable"]:
                cell["status"] = "unstable"
            else:
                cell["status"] = "searched"
                sim = SupportSim(obj, hand, sp, sup["fixtures"], sup["table_x_max"])
                rng = np.random.default_rng([a.seed, OBJECTS.index(oid) if oid in OBJECTS else 99, CONDITIONS.index(cond)])
                check = sim.static_penetration if a.slow_static else static_pen
                while c["valid"] < a.valid and c["samples"] < a.max_samples:
                    c["samples"] += 1
                    sm = sample_pose(rng, cond, libs[other], other, geo, sup)
                    if sm is None:
                        c["no_setting_for_width"] += 1
                        continue
                    T, q, meta = sm
                    pen = check(T, q, sup["pos"], sup["quat"]) if a.slow_static else check(sim, T, q, sup["pos"], sup["quat"])
                    min_pen = min(min_pen, pen["table"])
                    if pen["table"] > tol:
                        c["static_support_collision"] += 1
                        continue
                    if pen["object"] > 0.003:
                        c["static_object_collision"] += 1
                        continue
                    c["valid"] += 1
                    r = sim.run(T, sup["pos"], sup["quat"], trial_params(q, other, meta["approach"], tol))
                    lift, both, ok, hf = classify(r, other)
                    c["outcome_" + r["outcome"]] += 1
                    c["lift"] += lift
                    c["lift_both_fingers"] += both
                    c["shake_tilt_ok"] += ok
                    c["part_moved_over_5mm_before_lift"] += bool((r.get("grasp_obj_shift_mm") or 0.0) > 5.0)
                    if lift:
                        holders[hf] += 1
                    rec = {**meta, "outcome": r["outcome"], "lift": lift, "both": both, "shake_tilt_ok": ok, "holding": hf,
                           "contact_after_close": "+".join(sorted(r.get("fingers_in_contact", []))),
                           "pen_support_mm": round(pen["table"] * 1000, 2), "tilt_deg": r.get("tilt_deg"), "shake_tilt_deg": r.get("shake_tilt_deg"),
                           "grasp_obj_shift_mm": r.get("grasp_obj_shift_mm"), "holding_forces_N": {k: round(sum(v.values()), 2) for k, v in (r.get("holding_parts") or {}).items()} if lift else None}
                    trials.append(rec)
                    if lift and len(examples) < 6:
                        examples.append({"T": np.round(T, 6).tolist(), "open_cfg": q, "meta": meta, "both": both, "shake_tilt_ok": ok, "holding": hf})
            for kk, (_, st) in libs[other].cache.items():
                summary["library"]["thumb+" + other]["per_width"]["%.1f" % (kk / 2)] = st
            n = c["valid"]
            cell["min_static_support_pen_mm"] = None if not np.isfinite(min_pen) else round(min_pen * 1000, 2)  # smallest over all samples
            cell.update(counts=dict(c), trials_n=n, lift=c["lift"], lift_both_fingers=c["lift_both_fingers"], shake_tilt_ok=c["shake_tilt_ok"],
                        lift_ci95=wilson(c["lift"], n), lift_both_fingers_ci95=wilson(c["lift_both_fingers"], n), shake_tilt_ok_ci95=wilson(c["shake_tilt_ok"], n),
                        holding_fingers=dict(holders), touched_after_close=sum(1 for t in trials if t["contact_after_close"]),
                        obj_pose={"pos": np.round(sup["pos"], 6).tolist(), "quat": np.round(sup["quat"], 6).tolist()},
                        fixtures=sup["fixtures"], table_x_max=sup["table_x_max"], examples=examples, trials=trials)
            summary["cells"][key] = cell
            print(a.hand, key, cell["status"], sup["settle"], dict(c), dict(holders), flush=True)
            json.dump(summary, open(out_path, "w"), indent=1)
    json.dump(summary, open(out_path, "w"), indent=1)


def write_params(a):
    tp = trial.trial_params_dict(trial_params({}, "index", (0, 0, -1.0), a.support_tol))
    tp.pop("open_cfg")
    params = {
        "budget": {"valid_poses_per_cell": a.valid, "max_samples_per_cell": a.max_samples, "rule": "stop at whichever comes first; every statically valid pose is simulated"},
        "static_check": {"support_tolerance_mm": a.support_tol * 1000, "support_tolerance_override_mm": {k: v * 1000 for k, v in SUPPORT_TOL_OVERRIDE.items()}, "object_tolerance_mm": 3.0, "support_means": "table and block (collision geoms of the scene)"},
        "library": {"samples": a.lib_samples, "evaluated": a.lib_evaluate, "open_tip_distance_mm": [4, 35], "top_k_per_width": TOP_K, "gap_minus_part_mm": [GAP_EXTRA[0] * 1000, GAP_EXTRA[1] * 1000], "seed": 0},
        "pose_sampling": {"seed": a.seed, "pinch_point_height_above_support_mm": [DZ_TOP[0] * 1000, "part height + %.1f" % (DZ_TOP[1] * 1000)],
                          "edge_topbottom_pinch_height_from_part_mid_mm": [-1.5, 1.5], "contact_clearance_mm": CONTACT_CLEAR * 1000, "yaw_jitter_deg": 10.0, "side_offset_mm": SIDE_JITTER * 1000,
                          "along_part": "long parts: 25-75 % quantile of the surface points along x; round parts: centre +-1 mm; edge: from the table edge to 1.5 mm before the end"},
        "supports": {"pedestal": {"height_mm": PEDESTAL_H * 1000, "width": "narrowest part width in the pinch range - 6 mm, at least 2 mm", "length": "part length"},
                     "edge": {"overhang_fractions_tried_in_order": list(EDGE_OVERHANGS), "overhanging_end": "+x of the part (shank end of the screws)"}},
        "settle": {"seconds": 2.0, "stable_if": "height error < 1 mm, tilt < 3 deg, drift in the last second < 0.2 mm"},
        "conditions": {k: "thumb+" + v for k, v in PAIR.items()}, "objects": OBJECTS, "control_objects": {"objects": a.control_objects, "conditions": list(CONTROL_CONDITIONS)},
        "trial_params": tp, "sim_params": {k: v for k, v in scene.SimParams().__dict__.items() if k != "hand"},
        "success_definitions": {"lift": "trial success (rose >= 100 mm and still touched)", "lift_both_fingers": "lift and the holding fingers (palm ignored) are exactly the two intended ones",
                                "shake_tilt_ok": "lift_both_fingers and still held after the shake and tilt < 30 deg after lift and after shake"},
    }
    json.dump(params, open(os.path.join(a.out, "params.json"), "w"), indent=1)


# --------------------------------------------------------------------------- frames
class FrameGrabber:
    """Stand-in for render.Recorder: keeps the last frame of every phase, camera follows the part."""

    def __init__(self, sim, views, width=400, height=300):
        self.sim, self.views = sim, views
        self.renderer = mujoco.Renderer(sim.m, height=height, width=width)
        self.opt = mujoco.MjvOption()
        self.opt.geomgroup[3] = 0
        self.last, self._next = {}, 0.0

    def capture(self, m, d, phase, force=False):
        if not force and d.time < self._next:
            return
        self._next = d.time + 1.0 / 30
        p = self.sim.obj_pose()[0]
        ims = []
        for az, el, dist in self.views:
            cam = mujoco.MjvCamera()
            cam.type = mujoco.mjtCamera.mjCAMERA_FREE
            cam.lookat[:] = p
            cam.distance, cam.azimuth, cam.elevation = dist, az, el
            self.renderer.update_scene(d, camera=cam, scene_option=self.opt)
            ims.append(self.renderer.render().copy())
        f = {k: round(v, 2) for k, v in self.sim.finger_object_forces().items() if v > 0.005}
        sup = sum(fn for ka, kb, _, fn, _ in self.sim.contacts() if {ka, kb} == {"object", "table"})
        self.last[phase.split(" ")[0]] = (np.concatenate(ims, axis=0), f, round(sup, 2), round(float(p[2]) * 1000, 1))


def run_frames(a):
    from PIL import Image, ImageDraw

    hand = H.load_hand()
    sp = scene.SimParams()
    cfg = objects.load_config()
    summary = json.load(open(os.path.join(a.out, f"{a.hand}.json")))
    os.makedirs(a.figs, exist_ok=True)
    notes = {}
    for cond in a.conditions:
        cells = [c for c in summary["cells"].values() if c["condition"] == cond and c.get("examples") and not c.get("control")]
        if not cells:
            continue
        cells.sort(key=lambda c: -c["shake_tilt_ok"])
        cell = cells[0]
        ex = sorted(cell["examples"], key=lambda e: (not e["shake_tilt_ok"], not e["both"]))[0]
        obj = objects.load_prepared(cell["object"], cfg)
        sim = SupportSim(obj, hand, sp, cell["fixtures"], cell["table_x_max"])
        other = cell["fingers"].split("+")[1]
        views = [(0, -15, 0.13), (90, -3, 0.11)] if cond == "edge_topbottom" else [(180, -3, 0.11), (90, -3, 0.11)]  # (azimuth, elevation, distance)
        g = FrameGrabber(sim, views=views)
        r = sim.run(np.array(ex["T"]), np.array(cell["obj_pose"]["pos"]), np.array(cell["obj_pose"]["quat"]),
                    trial_params(ex["open_cfg"], other, ex["meta"]["approach"], cell["support_tol_mm"] / 1000), g)
        cols = []
        info = {}
        for ph in ("approach", "close", "lift", "hold", "shake"):
            if ph not in g.last:
                continue
            im, f, sup, z = g.last[ph]
            im = Image.fromarray(im)
            dr = ImageDraw.Draw(im)
            dr.rectangle([0, 0, im.width, 26], fill=(0, 0, 0))
            dr.text((3, 1), f"{a.hand} {cond} {cell['object']} | end of {ph} | z={z}mm", fill=(255, 255, 255))
            dr.text((3, 13), f"finger N: {f} support N: {sup}", fill=(255, 255, 0))
            cols.append(np.asarray(im))
            info[ph] = {"finger_forces_N": f, "support_force_N": sup, "part_z_mm": z}
        path = os.path.join(a.figs, f"thin_support_{a.hand}_{cond}.jpg")
        Image.fromarray(np.concatenate(cols, axis=1)).save(path, quality=62)
        lift, both, ok, hf = classify(r, other)
        notes[cond] = {"object": cell["object"], "replay_outcome": r["outcome"], "lift": lift, "both": both, "shake_tilt_ok": ok, "holding": hf,
                       "phases": info, "file": os.path.basename(path), "bytes": os.path.getsize(path)}
        print(cond, json.dumps(notes[cond]), flush=True)
        g.renderer.close()
    path = os.path.join(a.out, f"frames_{a.hand}.json")
    if os.path.exists(path):  # keep the notes of conditions not redone in this call
        notes = {**json.load(open(path)), **notes}
    json.dump(notes, open(path, "w"), indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True, choices=sorted(LABELS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", default="search", choices=["search", "frames"])
    ap.add_argument("--figs", default=None)
    ap.add_argument("--objects", nargs="*", default=OBJECTS)
    ap.add_argument("--conditions", nargs="*", default=CONDITIONS)
    ap.add_argument("--valid", type=int, default=150, help="stop a cell at this many statically valid (= simulated) poses")
    ap.add_argument("--max-samples", type=int, default=20000, help="or at this many sampled poses")
    ap.add_argument("--support-tol", type=float, default=0.001, help="allowed static penetration of the open hand into table / block [m]")
    ap.add_argument("--lib-samples", type=int, default=150000)
    ap.add_argument("--lib-evaluate", type=int, default=4000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--control-objects", nargs="*", default=CONTROL_OBJECTS)
    ap.add_argument("--slow-static", action="store_true", help="use GraspSim.static_penetration (full forward step) for the static check")
    ap.add_argument("--resume", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    if a.stage == "search":
        write_params(a)
        run_search(a)
    else:
        run_frames(a)


if __name__ == "__main__":
    main()
