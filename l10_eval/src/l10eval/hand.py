# SPDX-License-Identifier: Apache-2.0
"""LinkerHand L10 model for MuJoCo, built from the GraspGenX gripper asset.

The MJCF is generated from ``assets/x_grippers/linkerhand_l10/gripper.urdf`` so
that the simulated hand and the hand GraspGenX was conditioned on are the same
file.  Design decisions (all of them are simplifications listed in the README):

* Root frame = the URDF ``world`` link = the GraspGenX grasp frame
  (+Z approach, +X closing direction).
* The hand base is a physical body driven through six actuated joints
  (3 slides in world axes + 3 hinges), not a mocap body.
* URDF ``mimic`` joints become MuJoCo joint equality constraints.
* Collision geometry = convex hull of each link mesh (MuJoCo's mesh collision).
* Hand links do not collide with each other (contype/conaffinity bits).
"""
from __future__ import annotations

import json
import os
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field

import numpy as np

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
# hand model: assets/x_grippers/<name>; choose with the environment variable L10EVAL_GRIPPER
GRIPPER_NAME = os.environ.get("L10EVAL_GRIPPER", "linkerhand_l10")

# labels used in result file names -> hand model they must be built with
LABEL_GRIPPER = {"v6": "linkerhand_l10", "l20lite": "linkerhand_l20lite"}


def require_label(label):
    """Stop if a table for a known hand label is about to be built with another hand's kinematics."""
    want = LABEL_GRIPPER.get(label)
    if want and want != GRIPPER_NAME:
        raise SystemExit(f"--hand {label} needs L10EVAL_GRIPPER={want} (now: {GRIPPER_NAME})")
GRIPPER_DIR = os.path.join(REPO_ROOT, "assets", "x_grippers", GRIPPER_NAME)

# Collision bits
BIT_HAND, BIT_OBJECT, BIT_TABLE = 1, 2, 4

FINGERS = ("thumb", "index", "middle", "ring", "pinky")
BASE_JOINTS = ("base_x", "base_y", "base_z", "base_rx", "base_ry", "base_rz")


@dataclass
class HandParams:
    """Tunable physical parameters of the simulated hand."""

    finger_kp: float = 20.0  # N*m/rad position gain on actuated finger joints
    finger_kv: float = 0.6  # N*m*s/rad
    finger_torque: float = 1.5  # N*m torque limit of every finger actuator
    joint_damping: float = 0.05
    joint_armature: float = 0.002
    joint_frictionloss: float = 0.01
    base_kp_lin: float = 20000.0  # N/m
    base_kv_lin: float = 600.0
    base_kp_rot: float = 600.0  # N*m/rad
    base_kv_rot: float = 20.0
    friction: tuple = (0.6, 0.02, 0.0001)  # slide, torsional, rolling


@dataclass
class HandModel:
    """Parsed URDF + everything needed to emit MJCF and to interpret qpos."""

    links: dict
    joints: list
    root_link: str
    config: dict
    actuated: list = field(default_factory=list)  # URDF actuated joint names (10)
    mimic: dict = field(default_factory=dict)  # joint -> (parent joint, multiplier, offset)
    limits: dict = field(default_factory=dict)

    def finger_of(self, name: str) -> str | None:
        for f in FINGERS:
            if name.startswith(f):
                return f
        return None

    def full_joint_cfg(self, actuated_cfg: dict) -> dict:
        """Expand an actuated-joint dict to all joints through the mimic relations."""
        q = {j: float(actuated_cfg.get(j, 0.0)) for j in self.actuated}
        for j, (p, mult, off) in self.mimic.items():
            lo, hi = self.limits[j]
            q[j] = float(np.clip(q[p] * mult + off, lo, hi))
        return q


def _floats(s, n=3):
    return [float(v) for v in (s or " ".join(["0"] * n)).split()]


def load_hand(gripper_dir: str = GRIPPER_DIR) -> HandModel:
    root = ET.parse(os.path.join(gripper_dir, "gripper.urdf")).getroot()
    links = {}
    for l in root.findall("link"):
        d = {"name": l.get("name"), "mesh": None, "mass": 0.0}
        vis = l.find("visual")
        if vis is not None and vis.find("geometry/mesh") is not None:
            d["mesh"] = vis.find("geometry/mesh").get("filename")
            o = vis.find("origin")
            d["mesh_xyz"] = _floats(o.get("xyz") if o is not None else None)
            d["mesh_rpy"] = _floats(o.get("rpy") if o is not None else None)
        inr = l.find("inertial")
        if inr is not None:
            d["mass"] = float(inr.find("mass").get("value"))
            o = inr.find("origin")
            d["com"] = _floats(o.get("xyz") if o is not None else None)
            i = inr.find("inertia")
            d["inertia"] = [float(i.get(k)) for k in ("ixx", "iyy", "izz", "ixy", "ixz", "iyz")]
        links[d["name"]] = d
    joints, mimic, limits, actuated = [], {}, {}, []
    children = set()
    for j in root.findall("joint"):
        o = j.find("origin")
        d = {
            "name": j.get("name"),
            "type": j.get("type"),
            "parent": j.find("parent").get("link"),
            "child": j.find("child").get("link"),
            "xyz": _floats(o.get("xyz") if o is not None else None),
            "rpy": _floats(o.get("rpy") if o is not None else None),
        }
        children.add(d["child"])
        if d["type"] != "fixed":
            d["axis"] = _floats(j.find("axis").get("xyz"))
            lim = j.find("limit")
            limits[d["name"]] = (float(lim.get("lower")), float(lim.get("upper")))
            m = j.find("mimic")
            if m is not None:
                mimic[d["name"]] = (m.get("joint"), float(m.get("multiplier", 1)), float(m.get("offset", 0)))
            else:
                actuated.append(d["name"])
        joints.append(d)
    root_link = [n for n in links if n not in children][0]
    with open(os.path.join(gripper_dir, "config.json")) as f:
        config = json.load(f)
    return HandModel(links, joints, root_link, config, actuated, mimic, limits)


def _rpy_to_quat(rpy):
    r, p, y = rpy
    cr, sr, cp, sp, cy, sy = np.cos(r / 2), np.sin(r / 2), np.cos(p / 2), np.sin(p / 2), np.cos(y / 2), np.sin(y / 2)
    return [
        cr * cp * cy + sr * sp * sy,
        sr * cp * cy - cr * sp * sy,
        cr * sp * cy + sr * cp * sy,
        cr * cp * sy - sr * sp * cy,
    ]


def _fmt(v):
    return " ".join(f"{x:.7g}" for x in v)


def hand_mesh_files(hand: HandModel, gripper_dir: str = GRIPPER_DIR) -> dict:
    """{vfs name: bytes} for all link meshes."""
    out = {}
    for l in hand.links.values():
        if l["mesh"]:
            with open(os.path.join(gripper_dir, l["mesh"]), "rb") as f:
                out["hand/" + os.path.basename(l["mesh"])] = f.read()
    return out


_PAD_CACHE = {}


def fingertip_pads(hand: HandModel, gripper_dir: str = GRIPPER_DIR) -> dict:
    """{finger: (distal link name, pad point in the link frame, outward pad normal)}.

    Every flexion joint rotates about +Y with the finger along +Z, so the palmar side of
    a distal link is its +X side.  The pad point is taken on that side of the distal
    mesh, in the upper 40 % of its length.
    """
    if gripper_dir in _PAD_CACHE:
        return _PAD_CACHE[gripper_dir]
    import trimesh

    pads = {}
    for f in FINGERS:
        l = hand.links[f"{f}_distal"]
        v = np.asarray(trimesh.load(os.path.join(gripper_dir, l["mesh"]), force="mesh").vertices)
        top = v[v[:, 2] > np.quantile(v[:, 2], 0.6)]
        pad = np.array([np.quantile(top[:, 0], 0.98), np.median(top[:, 1]), np.median(top[:, 2])])
        pads[f] = (l["name"], pad, np.array([1.0, 0.0, 0.0]))
        lm = hand.links.get(f"{f}_middle")  # palmar mid-point of the middle phalanx (hook contacts); the thumb has none
        if lm is not None and lm["mesh"]:
            v = np.asarray(trimesh.load(os.path.join(gripper_dir, lm["mesh"]), force="mesh").vertices)
            mid = v[np.abs(v[:, 2] - np.median(v[:, 2])) < 0.25 * np.ptp(v[:, 2])]
            pads[f + "_mid"] = (lm["name"], np.array([np.quantile(mid[:, 0], 0.98), np.median(mid[:, 1]), np.median(mid[:, 2])]), np.array([1.0, 0.0, 0.0]))
    _PAD_CACHE[gripper_dir] = pads
    return pads


def hand_mjcf(hand: HandModel, p: HandParams, root_pos, root_quat) -> dict:
    """Return MJCF fragments: assets, body tree, equality, actuators.

    ``root_pos`` / ``root_quat`` (wxyz) is the world pose of the grasp frame at
    which all six base joints read zero.
    """
    assets, eq, act = [], [], []
    for l in hand.links.values():
        if l["mesh"]:
            n = os.path.basename(l["mesh"])
            assets.append(f'<mesh name="hand_{l["name"]}" file="hand/{n}"/>')

    by_parent = {}
    for j in hand.joints:
        by_parent.setdefault(j["parent"], []).append(j)
    fr = _fmt(p.friction)
    pads = {link: (f, pt) for f, (link, pt, _) in fingertip_pads(hand).items()}

    def body_xml(link_name, joint, indent):
        l = hand.links[link_name]
        pad = "  " * indent
        s = ""
        pos, quat = (joint["xyz"], _rpy_to_quat(joint["rpy"])) if joint else ([0, 0, 0], [1, 0, 0, 0])
        s += f'{pad}<body name="{link_name}" pos="{_fmt(pos)}" quat="{_fmt(quat)}" gravcomp="1">\n'
        if joint and joint["type"] != "fixed":
            lo, hi = hand.limits[joint["name"]]
            s += (
                f'{pad}  <joint name="{joint["name"]}" type="hinge" axis="{_fmt(joint["axis"])}" '
                f'range="{lo:.6g} {hi:.6g}" damping="{p.joint_damping}" armature="{p.joint_armature}" '
                f'frictionloss="{p.joint_frictionloss}"/>\n'
            )
        if l["mass"] > 0:
            ixx, iyy, izz, ixy, ixz, iyz = l["inertia"]
            s += (
                f'{pad}  <inertial pos="{_fmt(l["com"])}" mass="{l["mass"]:.6g}" '
                f'fullinertia="{_fmt([ixx, iyy, izz, ixy, ixz, iyz])}"/>\n'
            )
        if l["mesh"]:
            s += (
                f'{pad}  <geom name="g_{link_name}" type="mesh" mesh="hand_{link_name}" '
                f'pos="{_fmt(l["mesh_xyz"])}" quat="{_fmt(_rpy_to_quat(l["mesh_rpy"]))}" '
                f'contype="{BIT_HAND}" conaffinity="{BIT_OBJECT | BIT_TABLE}" friction="{fr}" '
                f'condim="4" rgba="0.75 0.77 0.8 1"/>\n'
            )
        if link_name in pads:
            s += f'{pad}  <site name="pad_{pads[link_name][0]}" pos="{_fmt(pads[link_name][1])}" size="0.003" rgba="0 0.8 0 1"/>\n'
        for cj in by_parent.get(link_name, []):
            s += body_xml(cj["child"], cj, indent + 1)
        s += f"{pad}</body>\n"
        return s

    # grasp frame body: slides are expressed in world axes, hinges in the grasp frame
    tree = f'<body name="hand_mount" pos="{_fmt(root_pos)}" gravcomp="1">\n'
    for n, ax in zip(BASE_JOINTS[:3], ("1 0 0", "0 1 0", "0 0 1")):
        tree += f'  <joint name="{n}" type="slide" axis="{ax}" damping="5"/>\n'
    tree += '  <inertial pos="0 0 0" mass="0.5" diaginertia="0.002 0.002 0.002"/>\n'
    tree += f'  <body name="hand_root" quat="{_fmt(root_quat)}" gravcomp="1">\n'
    for n, ax in zip(BASE_JOINTS[3:], ("1 0 0", "0 1 0", "0 0 1")):
        tree += f'    <joint name="{n}" type="hinge" axis="{ax}" damping="0.5"/>\n'
    tree += '    <inertial pos="0 0 0" mass="0.2" diaginertia="0.001 0.001 0.001"/>\n'
    tree += '    <site name="grasp_frame" size="0.004" rgba="1 0 0 0.6"/>\n'
    for j in by_parent.get(hand.root_link, []):
        tree += body_xml(j["child"], j, 2)
    tree += "  </body>\n</body>\n"

    for j, (pj, mult, off) in hand.mimic.items():
        eq.append(f'<joint joint1="{j}" joint2="{pj}" polycoef="{off:.6g} {mult:.6g} 0 0 0" solref="0.005 1"/>')

    for n in BASE_JOINTS[:3]:
        act.append(f'<position name="a_{n}" joint="{n}" kp="{p.base_kp_lin}" kv="{p.base_kv_lin}"/>')
    for n in BASE_JOINTS[3:]:
        act.append(f'<position name="a_{n}" joint="{n}" kp="{p.base_kp_rot}" kv="{p.base_kv_rot}"/>')
    for j in hand.actuated:
        lo, hi = hand.limits[j]
        act.append(
            f'<position name="a_{j}" joint="{j}" kp="{p.finger_kp}" kv="{p.finger_kv}" '
            f'ctrlrange="{lo:.6g} {hi:.6g}" forcerange="{-p.finger_torque:.6g} {p.finger_torque:.6g}"/>'
        )
    return {"assets": "\n".join(assets), "tree": tree, "equality": "\n".join(eq), "actuator": "\n".join(act)}
