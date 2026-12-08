# SPDX-License-Identifier: Apache-2.0
"""One grasp trial: static checks -> approach -> contact-stop closing -> lift -> shake.

Protocol (the measures follow DexGraspBench's tabletop setting in spirit; the code is
written from scratch):

1. Static check with the open hand at the grasp pose: penetration into the table
   (> ``table_pen_tol``) -> ``table_collision``; into the object (> ``object_pen_tol``)
   -> ``object_collision``.  No physics is run for those.
2. The hand starts ``pregrasp_dist`` behind the grasp pose along the approach axis
   and is driven there by its base actuators (the base is a physical body).
3. Fingers close along open -> joint limit.  Two closing modes:
   ``force_limit`` (default): every finger actuator is torque-limited to
   ``grasp_torque`` and keeps pressing; a ratchet on the actuated joints (their lower
   joint limit follows the joint) models the non-backdrivable transmission, so the
   four fingers cannot push the thumb open.
   ``contact_stop``: a finger stops when it touches the object (normal force >
   ``stop_force``) and holds that position with a preload of ``grasp_torque``.
4. No finger touching the object -> ``no_contact``.
5. Lift by ``lift_height`` and hold.  Success = object rose >= ``success_height`` and
   is still touched by the hand.  Otherwise ``dropped``.
6. For successes: shake along x, y, z; record whether the object is still held.
   Tilt = rotation of the object between pre-lift and post-lift.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass

import mujoco
import numpy as np
from scipy.spatial import cKDTree

from .hand import BASE_JOINTS, FINGERS, HandModel
from .scene import SimParams, build_xml, compile_model

FLEX_JOINTS = ("thumb_cmc_pitch", "index_mcp_pitch", "middle_mcp_pitch", "ring_mcp_pitch", "pinky_mcp_pitch")


@dataclass
class TrialParams:
    pregrasp_dist: float = 0.10
    approach_time: float = 1.0
    close_time: float = 1.2
    squeeze_time: float = 0.4
    close_mode: str = "force_limit"  # or "contact_stop"
    ratchet_backlash: float = 0.01  # rad a closed joint may give way before the ratchet holds
    stop_force: float = 0.3  # N, contact_stop mode: finger stops closing above this contact force
    grasp_torque: float = 0.6  # N*m closing torque per finger actuator (about 7 N at the thumb tip)
    lift_height: float = 0.15
    lift_time: float = 1.5
    hold_time: float = 1.0
    success_height: float = 0.10
    shake_amp: float = 0.01
    shake_freq: float = 3.0
    shake_cycles: int = 2
    tilt_limit_deg: float = 30.0
    table_pen_tol: float = 0.005
    object_pen_tol: float = 0.010
    close_targets: dict | None = None  # optional {actuated joint: target}; default = joint limit
    open_cfg: dict | None = None  # optional override of the open pose (actuated joints)
    flex_joints: tuple = FLEX_JOINTS  # joints that close; others stay at open pose
    hook: bool = False  # hook grips: contact may only appear during the lift, so do not stop at "no_contact"
    torque_axis: tuple | None = None  # object-frame axis for the twist test after a successful lift
    torque_max: float = 1.0  # N*m reached at the end of the ramp
    torque_time: float = 4.0  # s
    torque_slip_deg: float = 15.0
    approach_dir: tuple | None = None  # world direction of the pre-grasp -> grasp motion (default: grasp +Z)
    # Non-standard option (off by default): while closing, the wrist is lowered until the hand
    # presses on the table with about this force [N] (a force-controlled wrist following the table).
    press_force: float = 0.0
    press_speed: float = 0.02  # m/s
    press_depth: float = 0.008  # m, largest downward travel


def mat_to_quat(R):
    q = np.zeros(4)
    mujoco.mju_mat2Quat(q, np.asarray(R, dtype=float).reshape(9))
    return q


def quat_angle_deg(q0, q1):
    d = abs(float(np.dot(q0, q1)))
    return float(np.degrees(2 * np.arccos(min(1.0, d))))


def _minjerk(s):
    s = np.clip(s, 0.0, 1.0)
    return s * s * s * (10 - 15 * s + 6 * s * s)


class GraspSim:
    """Compiled scene for one object; trials only change poses and controls."""

    def __init__(self, obj: dict, hand: HandModel, sp: SimParams, fixtures: str = ""):
        self.obj, self.hand, self.sp = obj, hand, sp
        self.m = compile_model(build_xml(obj, hand, sp, fixtures=fixtures), obj, hand)
        self.d = mujoco.MjData(self.m)
        m = self.m
        nid = lambda t, n: mujoco.mj_name2id(m, t, n)  # noqa: E731
        J, A, G, B = mujoco.mjtObj.mjOBJ_JOINT, mujoco.mjtObj.mjOBJ_ACTUATOR, mujoco.mjtObj.mjOBJ_GEOM, mujoco.mjtObj.mjOBJ_BODY
        self.mount_id, self.root_id, self.obj_body = nid(B, "hand_mount"), nid(B, "hand_root"), nid(B, "object")
        self.obj_qadr = m.jnt_qposadr[nid(J, "object_free")]
        self.obj_dadr = m.jnt_dofadr[nid(J, "object_free")]
        self.base_qadr = [m.jnt_qposadr[nid(J, n)] for n in BASE_JOINTS]
        self.base_act = [nid(A, "a_" + n) for n in BASE_JOINTS]
        self.jq = {j["name"]: m.jnt_qposadr[nid(J, j["name"])] for j in hand.joints if j["type"] != "fixed"}
        self.jact = {j: nid(A, "a_" + j) for j in hand.actuated}
        self.table_geom = nid(G, "table")
        self.geom_kind = {}
        for g in range(m.ngeom):
            name = mujoco.mj_id2name(m, G, g) or ""
            if name.startswith("g_"):
                self.geom_kind[g] = hand.finger_of(name[2:]) or "palm"
            elif name.startswith("obj_c"):
                self.geom_kind[g] = "object"
            elif name == "table" or name.startswith("fix_"):
                self.geom_kind[g] = "table"
        self.part_tree = cKDTree(obj["points"])
        self.cfrc = np.zeros(6)
        self.jid = {j: nid(J, j) for j in hand.actuated}
        self._jnt_range0 = m.jnt_range.copy()
        self._act_forcerange0 = m.actuator_forcerange.copy()

    # ------------------------------------------------------------------ helpers
    def obj_pose(self):
        q = self.d.qpos[self.obj_qadr : self.obj_qadr + 7]
        return q[:3].copy(), q[3:7].copy()

    def contacts(self):
        """List of (kind_a, kind_b, dist, normal force, pos) for hand/object/table contacts."""
        out = []
        for i in range(self.d.ncon):
            c = self.d.contact[i]
            ka, kb = self.geom_kind.get(int(c.geom[0])), self.geom_kind.get(int(c.geom[1]))
            if ka is None or kb is None:
                continue
            mujoco.mj_contactForce(self.m, self.d, i, self.cfrc)
            out.append((ka, kb, float(c.dist), float(self.cfrc[0]), np.array(c.pos)))
        return out

    def finger_object_forces(self):
        f = {k: 0.0 for k in FINGERS + ("palm",)}
        for ka, kb, _, fn, _ in self.contacts():
            if "object" in (ka, kb):
                other = kb if ka == "object" else ka
                if other in f:
                    f[other] += fn
        return f

    def penetrations(self):
        pen = {"table": 0.0, "object": 0.0}
        for ka, kb, dist, _, _ in self.contacts():
            kinds = {ka, kb}
            if "object" in kinds and "table" in kinds:
                continue
            for k in ("table", "object"):
                if k in kinds and (kinds - {k}):
                    pen[k] = max(pen[k], -dist)
        return pen

    def contact_parts(self):
        """Per-finger part labels of hand-object contact points (object frame lookup)."""
        pos, quat = self.obj_pose()
        R = np.zeros(9)
        mujoco.mju_quat2Mat(R, quat)
        R = R.reshape(3, 3)
        res = {}
        for ka, kb, _, fn, p in self.contacts():
            if "object" not in (ka, kb) or fn <= 0:
                continue
            other = kb if ka == "object" else ka
            if other == "table":
                continue
            _, idx = self.part_tree.query(R.T @ (p - pos))
            lab = self.obj["label_names"][int(self.obj["labels"][idx])]
            res.setdefault(other, {})
            res[other][lab] = res[other].get(lab, 0.0) + fn
        return res

    def static_penetration(self, T_grasp, actuated_cfg: dict, obj_pos, obj_quat, offset=(0, 0, 0)) -> dict:
        """Penetration depths [m] with the hand placed kinematically (no dynamics)."""
        m, d = self.m, self.d
        T = np.asarray(T_grasp, dtype=float)
        m.jnt_range[:] = self._jnt_range0
        m.body_pos[self.mount_id] = T[:3, 3]
        m.body_quat[self.root_id] = mat_to_quat(T[:3, :3])
        mujoco.mj_resetData(m, d)
        d.qpos[self.obj_qadr : self.obj_qadr + 3] = obj_pos
        d.qpos[self.obj_qadr + 3 : self.obj_qadr + 7] = obj_quat
        for k, v in self.hand.full_joint_cfg(actuated_cfg).items():
            d.qpos[self.jq[k]] = v
        for i in range(3):
            d.qpos[self.base_qadr[i]] = offset[i]
        mujoco.mj_forward(m, d)
        return self.penetrations()

    # ------------------------------------------------------------------ trial
    def run(self, T_grasp, obj_pos, obj_quat, tp: TrialParams, recorder=None) -> dict:
        m, d, hand = self.m, self.d, self.hand
        T = np.asarray(T_grasp, dtype=float)
        a = np.asarray(tp.approach_dir, dtype=float) if tp.approach_dir is not None else T[:3, 2]
        a = a / np.linalg.norm(a)
        p_pre = T[:3, 3] - tp.pregrasp_dist * a
        m.body_pos[self.mount_id] = p_pre
        m.body_quat[self.root_id] = mat_to_quat(T[:3, :3])
        open_cfg = dict(hand.config["open"])
        if tp.open_cfg:
            open_cfg.update(tp.open_cfg)
        q_open = hand.full_joint_cfg(open_cfg)

        def reset(base_offset):
            m.jnt_range[:] = self._jnt_range0
            m.actuator_forcerange[:] = self._act_forcerange0
            mujoco.mj_resetData(m, d)
            d.qpos[self.obj_qadr : self.obj_qadr + 3] = obj_pos
            d.qpos[self.obj_qadr + 3 : self.obj_qadr + 7] = obj_quat
            for k, v in q_open.items():
                d.qpos[self.jq[k]] = v
            for i in range(3):
                d.qpos[self.base_qadr[i]] = base_offset[i]
                d.ctrl[self.base_act[i]] = base_offset[i]
            for j in hand.actuated:
                d.ctrl[self.jact[j]] = open_cfg[j]
            mujoco.mj_forward(m, d)

        res = {"outcome": None, "success": False, "detail": ""}
        # ---- 1. static checks at the grasp pose (open hand) --------------------
        reset(tp.pregrasp_dist * a)
        pen = self.penetrations()
        res["pen_table_mm"] = round(pen["table"] * 1000, 2)
        res["pen_object_mm"] = round(pen["object"] * 1000, 2)
        if recorder:
            recorder.capture(m, d, "static check at grasp pose", force=True)
        if pen["table"] > tp.table_pen_tol:
            res["outcome"] = "table_collision"
            return res
        if pen["object"] > tp.object_pen_tol:
            res["outcome"] = "object_collision"
            return res

        # ---- 2. approach ---------------------------------------------------------
        reset(np.zeros(3))
        dt = m.opt.timestep
        base_target = np.zeros(3)
        targets = {j: open_cfg[j] for j in hand.actuated}

        ratchet = {"on": False}

        def step(phase):
            if ratchet["on"]:
                for j in tp.flex_joints:
                    jid = self.jid[j]
                    m.jnt_range[jid, 0] = max(m.jnt_range[jid, 0], min(d.qpos[self.jq[j]] - tp.ratchet_backlash, m.jnt_range[jid, 1] - 1e-4))
            for i in range(3):
                d.ctrl[self.base_act[i]] = base_target[i]
            for j, v in targets.items():
                d.ctrl[self.jact[j]] = v
            mujoco.mj_step(m, d)
            if recorder:
                recorder.capture(m, d, phase)

        p0, q0 = self.obj_pose()
        n = int(tp.approach_time / dt)
        for k in range(n):
            base_target = _minjerk((k + 1) / n) * tp.pregrasp_dist * a
            step("approach")
        for _ in range(int(0.15 / dt)):
            step("approach")
        base_err = float(np.linalg.norm(np.array([d.qpos[q] for q in self.base_qadr[:3]]) - base_target))
        p1, q1 = self.obj_pose()
        res["approach_base_err_mm"] = round(base_err * 1000, 2)
        res["approach_obj_shift_mm"] = round(float(np.linalg.norm(p1 - p0)) * 1000, 2)
        res["approach_obj_rot_deg"] = round(quat_angle_deg(q0, q1), 2)
        if base_err > 0.01:
            # the hand could not reach the grasp pose: something blocked it
            kinds = set()
            for ka, kb, _, fn, _ in self.contacts():
                if fn > 1.0 and "object" not in (ka, kb):
                    kinds.add("table")
                elif fn > 1.0 and "table" not in (ka, kb):
                    kinds.add("object")
            res["outcome"] = "table_collision" if "table" in kinds else "object_collision"
            res["detail"] = "blocked during approach"
            return res

        # ---- 3. contact-stop closing ----------------------------------------------
        kp = self.sp.hand.finger_kp
        goal = {j: self.hand.limits[j][1] for j in tp.flex_joints}
        if tp.close_targets:
            goal.update({j: v for j, v in tp.close_targets.items() if j in goal})
        n = int((tp.close_time + tp.squeeze_time) / dt)
        if tp.close_mode == "force_limit":
            for j in tp.flex_joints:
                m.actuator_forcerange[self.jact[j]] = [-tp.grasp_torque, tp.grasp_torque]
            ratchet["on"] = True
            pressed, base_grasp = 0.0, base_target.copy()
            for k in range(n):
                s_ = min(1.0, (k + 1) * dt / tp.close_time)
                for j in tp.flex_joints:
                    targets[j] = open_cfg[j] + s_ * (goal[j] - open_cfg[j])
                if tp.press_force > 0 and k % 4 == 0:
                    ft = sum(fn for ka, kb, _, fn, _ in self.contacts() if "table" in (ka, kb) and "object" not in (ka, kb))
                    if ft < tp.press_force and pressed < tp.press_depth:
                        pressed += 4 * dt * tp.press_speed
                    elif ft > 2 * tp.press_force:
                        pressed -= 4 * dt * tp.press_speed
                    base_target = base_grasp + np.array([0, 0, -pressed])
                step("close")
            res["pressed_mm"] = round(pressed * 1000, 2)
        else:
            stopped = {j: False for j in tp.flex_joints}
            lost = {j: 0.0 for j in tp.flex_joints}
            prog = {j: 0.0 for j in tp.flex_joints}
            for k in range(n):
                forces = self.finger_object_forces()
                for j in tp.flex_joints:
                    f = forces[hand.finger_of(j)]
                    qj = d.qpos[self.jq[j]]
                    if not stopped[j]:
                        prog[j] = min(1.0, prog[j] + dt / tp.close_time)
                        targets[j] = open_cfg[j] + prog[j] * (goal[j] - open_cfg[j])
                        if f > tp.stop_force:
                            stopped[j] = True
                            targets[j] = float(np.clip(qj + tp.grasp_torque / kp, *self.hand.limits[j]))
                            lost[j] = 0.0
                    else:
                        lost[j] = 0.0 if f > 0 else lost[j] + dt
                        if lost[j] > 0.1 and prog[j] < 1.0:  # contact lost: resume closing from here
                            stopped[j] = False
                            prog[j] = float(np.clip((qj - open_cfg[j]) / max(goal[j] - open_cfg[j], 1e-6), 0, 1))
                step("close")

        forces = self.finger_object_forces()
        touching = [k for k, v in forces.items() if v > 0.05]
        res["fingers_in_contact"] = touching
        res["finger_forces_N"] = {k: round(v, 2) for k, v in forces.items()}
        res["contact_parts"] = {k: {l: round(f, 2) for l, f in v.items()} for k, v in self.contact_parts().items()}
        res["joint_pos_at_grasp"] = {j: round(float(d.qpos[self.jq[j]]), 4) for j in hand.actuated}
        res["grasp_obj_shift_mm"] = round(float(np.linalg.norm(self.obj_pose()[0] - p0)) * 1000, 2)
        if not touching and not tp.hook:
            res["outcome"] = "no_contact"
            return res

        # ---- 4. lift ---------------------------------------------------------------
        p_g, q_g = self.obj_pose()
        base0 = base_target.copy()
        n = int(tp.lift_time / dt)
        max_dz = 0.0
        for k in range(n):
            base_target = base0 + np.array([0, 0, _minjerk((k + 1) / n) * tp.lift_height])
            step("lift")
            max_dz = max(max_dz, self.obj_pose()[0][2] - p_g[2])
        for _ in range(int(tp.hold_time / dt)):
            step("hold")
            max_dz = max(max_dz, self.obj_pose()[0][2] - p_g[2])
        p_l, q_l = self.obj_pose()
        forces = self.finger_object_forces()
        held = any(v > 0.01 for v in forces.values())
        dz = float(p_l[2] - p_g[2])
        res["lift_dz_mm"] = round(dz * 1000, 1)
        res["max_dz_mm"] = round(max_dz * 1000, 1)
        res["tilt_deg"] = round(quat_angle_deg(q_g, q_l), 1)
        res["tilt_ok"] = bool(res["tilt_deg"] < tp.tilt_limit_deg)
        res["fingers_holding"] = [k for k, v in forces.items() if v > 0.05]
        res["holding_parts"] = {k: {l: round(f, 2) for l, f in v.items()} for k, v in self.contact_parts().items()}
        if not (dz >= tp.success_height and held):
            res["outcome"] = "dropped"
            res["detail"] = "slipped during lift" if max_dz > 0.02 else "not lifted"
            return res
        res["outcome"] = "success"
        res["success"] = True

        # ---- 5. shake --------------------------------------------------------------
        base1 = base_target.copy()
        n = int(tp.shake_cycles / tp.shake_freq / dt)
        for axis in range(3):
            for k in range(n):
                off = np.zeros(3)
                off[axis] = tp.shake_amp * np.sin(2 * np.pi * tp.shake_freq * (k + 1) * dt)
                base_target = base1 + off
                step("shake")
        base_target = base1
        for _ in range(int(0.3 / dt)):
            step("shake")
        p_s, q_s = self.obj_pose()
        forces = self.finger_object_forces()
        res["shake_ok"] = bool(any(v > 0.01 for v in forces.values()) and (p_s[2] - p_g[2]) >= tp.success_height)
        res["shake_obj_shift_mm"] = round(float(np.linalg.norm(p_s - p_l)) * 1000, 1)
        res["shake_tilt_deg"] = round(quat_angle_deg(q_g, q_s), 1)

        # ---- 6. optional twist test: ramp a torque about an object axis until it slips
        if tp.torque_axis is not None and res["shake_ok"]:
            n = int(tp.torque_time / dt)
            res["twist_slip_torque_Nm"] = None
            for k in range(n):
                tau = tp.torque_max * (k + 1) / n
                R = np.zeros(9)
                mujoco.mju_quat2Mat(R, self.obj_pose()[1])
                d.xfrc_applied[self.obj_body, 3:6] = tau * (R.reshape(3, 3) @ np.asarray(tp.torque_axis, dtype=float))
                step("twist %.2f N*m" % tau)
                if quat_angle_deg(q_s, self.obj_pose()[1]) > tp.torque_slip_deg or self.obj_pose()[0][2] - p_g[2] < tp.success_height / 2:
                    res["twist_slip_torque_Nm"] = round(tau, 3)
                    break
            d.xfrc_applied[self.obj_body] = 0
            res["twist_held_max_Nm"] = tp.torque_max if res["twist_slip_torque_Nm"] is None else res["twist_slip_torque_Nm"]
        return res


def trial_params_dict(tp: TrialParams) -> dict:
    return asdict(tp)
