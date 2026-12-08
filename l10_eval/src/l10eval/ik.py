# SPDX-License-Identifier: Apache-2.0
"""Inverse kinematics for user-specified finger placements on the L10 hand.

Unknowns: the 6-DOF pose of the hand and the actuated joints of the fingers that are
asked to touch (coupled joints follow the URDF mimic relations).  Each requested contact
is "pad of finger F at point p, pad facing against the surface normal n".
"""
from __future__ import annotations

from dataclasses import dataclass

import mujoco
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation

from .hand import BASE_JOINTS, FINGERS, HandModel
from .scene import SimParams, build_xml, compile_model

FINGER_JOINTS = {
    "thumb": ["thumb_cmc_roll", "thumb_cmc_yaw", "thumb_cmc_pitch"],
    "index": ["index_mcp_roll", "index_mcp_pitch"],
    "middle": ["middle_mcp_pitch"],
    "ring": ["ring_mcp_roll", "ring_mcp_pitch"],
    "pinky": ["pinky_mcp_roll", "pinky_mcp_pitch"],
}


@dataclass
class IKResult:
    success: bool
    T: np.ndarray  # grasp-frame pose in the world
    joints: dict  # actuated joints
    pos_err_mm: dict  # per finger
    normal_err_deg: dict
    cost: float


class HandKinematics:
    def __init__(self, hand: HandModel):
        self.hand = hand
        self.m = compile_model(build_xml(None, hand, SimParams(), hand_pos=(0, 0, 0)), None, hand)
        self.d = mujoco.MjData(self.m)
        J, S = mujoco.mjtObj.mjOBJ_JOINT, mujoco.mjtObj.mjOBJ_SITE
        self.jq = {j["name"]: self.m.jnt_qposadr[mujoco.mj_name2id(self.m, J, j["name"])] for j in hand.joints if j["type"] != "fixed"}
        self.bq = [self.m.jnt_qposadr[mujoco.mj_name2id(self.m, J, n)] for n in BASE_JOINTS]
        self.site = {f: mujoco.mj_name2id(self.m, S, "pad_" + f) for f in FINGERS}
        for f in FINGERS:  # optional middle-phalanx sites
            sid = mujoco.mj_name2id(self.m, S, f"pad_{f}_mid")
            if sid >= 0:
                self.site[f + "_mid"] = sid
        self.root = mujoco.mj_name2id(self.m, mujoco.mjtObj.mjOBJ_BODY, "hand_root")

    def fk(self, T, actuated: dict):
        """Pad positions and outward pad normals in the world for grasp-frame pose T."""
        m, d = self.m, self.d
        d.qpos[:] = 0
        for k, v in self.hand.full_joint_cfg(actuated).items():
            d.qpos[self.jq[k]] = v
        mujoco.mj_kinematics(m, d)
        R, t = np.asarray(T)[:3, :3], np.asarray(T)[:3, 3]
        out = {}
        for f, sid in self.site.items():
            out[f] = (R @ d.site_xpos[sid] + t, R @ d.site_xmat[sid].reshape(3, 3)[:, 0])
        return out

    def solve(self, contacts: list, rest: dict | None = None, n_starts: int = 48, seed: int = 0,
              w_normal: float = 0.01, pos_tol: float = 0.004, normal_tol_deg: float = 50.0, return_all: bool = False,
              joint_lo: dict | None = None):
        """contacts: [{"finger": str, "point": (3,), "normal": (3,) outward surface normal}]"""
        hand = self.hand
        rest = dict(hand.config["open"], **(rest or {}))
        used = [c["finger"] for c in contacts]
        key = [c["finger"] + ("_mid" if c.get("phalanx") == "middle" else "") for c in contacts]
        var_joints = [j for f in dict.fromkeys(used) for j in FINGER_JOINTS[f]]
        lo = np.array([hand.limits[j][0] for j in var_joints])
        hi = np.array([hand.limits[j][1] for j in var_joints])
        for i, j in enumerate(var_joints):  # e.g. force a curled (hook-shaped) finger
            if joint_lo and j in joint_lo:
                lo[i] = max(lo[i], joint_lo[j])
        # thumb flexion is limited by its coupled joints (thumb_mcp = 2.24 * pitch must stay <= its limit)
        for i, j in enumerate(var_joints):
            for mj, (pj, mult, _) in hand.mimic.items():
                if pj == j and mult > 0:
                    hi[i] = min(hi[i], hand.limits[mj][1] / mult)
        P = np.array([c["point"] for c in contacts], dtype=float)
        N = np.array([c["normal"] for c in contacts], dtype=float)
        N /= np.linalg.norm(N, axis=1, keepdims=True)
        rng = np.random.default_rng(seed)

        def unpack(x):
            T = np.eye(4)
            T[:3, :3] = Rotation.from_rotvec(x[3:6]).as_matrix()
            T[:3, 3] = x[:3]
            q = dict(rest)
            q.update({j: float(v) for j, v in zip(var_joints, x[6:])})
            return T, q

        def residual(x):
            T, q = unpack(x)
            fk = self.fk(T, q)
            r = []
            for kf, p, n in zip(key, P, N):
                pp, pn = fk[kf]
                r.extend(pp - p)
                r.extend(w_normal * (pn + n))
            return np.array(r)

        def to_result(sol):
            T, q = unpack(sol.x)
            fk = self.fk(T, q)
            pe, ne = {}, {}
            for kf, p, n in zip(key, P, N):
                pp, pn = fk[kf]
                pe[kf] = round(float(np.linalg.norm(pp - p)) * 1000, 2)
                ne[kf] = round(float(np.degrees(np.arccos(np.clip(-pn @ n, -1, 1)))), 1)
            ok = max(pe.values()) <= pos_tol * 1000 and max(ne.values()) <= normal_tol_deg
            return IKResult(ok, T, {j: round(float(v), 4) for j, v in q.items()}, pe, ne, float(sol.cost))

        best = None
        sols = []
        for s in range(n_starts):
            R0 = Rotation.random(random_state=rng.integers(1 << 31))
            q0 = lo + rng.uniform(0.15, 0.6, len(lo)) * (hi - lo)
            T0 = np.eye(4)
            T0[:3, :3] = R0.as_matrix()
            fk0 = self.fk(T0, dict(rest, **dict(zip(var_joints, q0))))
            c0 = np.mean([fk0[f][0] for f in key], axis=0)
            x0 = np.concatenate([P.mean(axis=0) - c0, R0.as_rotvec(), q0])
            lb = np.concatenate([[-2] * 3, [-np.inf] * 3, lo])
            ub = np.concatenate([[2] * 3, [np.inf] * 3, hi])
            sol = least_squares(residual, x0, bounds=(lb, ub), xtol=1e-10, ftol=1e-10, max_nfev=200)
            sols.append(sol)
            if best is None or sol.cost < best.cost:
                best = sol
        if return_all:
            rs = [to_result(s_) for s_ in sols]
            return [r for r in rs if r.success] or [to_result(best)]
        T, q = unpack(best.x)
        fk = self.fk(T, q)
        pe, ne = {}, {}
        for c, p, n in zip(contacts, P, N):
            pp, pn = fk[c["finger"]]
            pe[c["finger"]] = round(float(np.linalg.norm(pp - p)) * 1000, 2)
            ne[c["finger"]] = round(float(np.degrees(np.arccos(np.clip(-pn @ n, -1, 1)))), 1)
        ok = max(pe.values()) <= pos_tol * 1000 and max(ne.values()) <= normal_tol_deg
        return IKResult(ok, T, {j: round(float(v), 4) for j, v in q.items()}, pe, ne, float(best.cost))

    def max_aperture(self, finger: str, n: int = 9000, seed: int = 0, cone_deg: float = 45.0):
        """Largest pad-to-pad distance between the thumb and ``finger`` over the joint ranges,
        with the pads facing each other (both pad normals within ``cone_deg`` of the line
        joining the pads). Returns (distance, joints)."""
        hand = self.hand
        rng = np.random.default_rng(seed)
        js = FINGER_JOINTS["thumb"] + FINGER_JOINTS[finger]
        best = (0.0, None)
        for _ in range(n):
            q = dict(hand.config["open"])
            for j in js:
                lo, hi = hand.limits[j]
                q[j] = float(rng.uniform(lo, hi))
            fk = self.fk(np.eye(4), q)
            (pt, nt), (pf, nf) = fk["thumb"], fk[finger]
            d = pf - pt
            dist = float(np.linalg.norm(d))
            u = d / dist
            if nt @ u > np.cos(np.radians(cone_deg)) and nf @ -u > np.cos(np.radians(cone_deg)) and dist > best[0]:
                best = (dist, {j: round(q[j], 3) for j in js})
        return best
