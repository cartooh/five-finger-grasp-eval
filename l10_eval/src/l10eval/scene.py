# SPDX-License-Identifier: Apache-2.0
"""MuJoCo (>= 4.0.1) scene: table + object + L10 hand.  Assets are passed through MjVfs."""
from __future__ import annotations

from dataclasses import dataclass, field

import os

import mujoco
import numpy as np

from .hand import BIT_HAND, BIT_OBJECT, BIT_TABLE, HandModel, HandParams, hand_mesh_files, hand_mjcf

assert tuple(int(v) for v in mujoco.__version__.split(".")[:3]) >= (4, 0, 1), "MuJoCo >= 4.0.1 required"


@dataclass
class SimParams:
    timestep: float = 0.002
    friction: float = 0.6  # sliding friction of every geom (hand, object, table)
    torsional: float = 0.02
    impratio: float = 10.0
    noslip_iterations: int = 2
    mass_scale: float = 1.0
    hand: HandParams = field(default_factory=HandParams)


def _fmt(v):
    return " ".join(f"{float(x):.7g}" for x in v)


def yaw_quat(yaw: float):
    return np.array([np.cos(yaw / 2), 0.0, 0.0, np.sin(yaw / 2)])


def build_xml(obj: dict | None, hand: HandModel | None, sp: SimParams, obj_pos=(0, 0, 0), obj_quat=(1, 0, 0, 0),
              hand_pos=(0, 0, 0.5), hand_quat=(1, 0, 0, 0), fixtures: str = "") -> str:
    fr = f"{sp.friction} {sp.torsional} 0.0001"
    hp = HandParams(**{**sp.hand.__dict__, "friction": (sp.friction, sp.torsional, 0.0001)})
    assets, body, eq, act = "", "", "", ""
    if obj is not None:
        meta = obj["meta"]
        assets += '<mesh name="obj_visual" file="obj/visual.obj"/>\n'
        vols = np.array(meta["hull_volumes"])
        masses = meta["mass"] * sp.mass_scale * vols / vols.sum()
        body += f'<body name="object" pos="{_fmt(obj_pos)}" quat="{_fmt(obj_quat)}">\n  <freejoint name="object_free"/>\n'
        body += '  <geom name="obj_visual" type="mesh" mesh="obj_visual" contype="0" conaffinity="0" mass="0" group="2" rgba="0.85 0.55 0.2 1"/>\n'
        for i in range(meta["n_hulls"]):
            assets += f'<mesh name="obj_c{i}" file="obj/collision_{i:02d}.obj"/>\n'
            body += (
                f'  <geom name="obj_c{i}" type="mesh" mesh="obj_c{i}" mass="{masses[i]:.9g}" contype="{BIT_OBJECT}" '
                f'conaffinity="{BIT_HAND | BIT_TABLE}" friction="{fr}" condim="4" group="3" rgba="0.2 0.6 0.9 0.4"/>\n'
            )
        body += "</body>\n"
    if hand is not None:
        h = hand_mjcf(hand, hp, hand_pos, hand_quat)
        assets += h["assets"] + "\n"
        body += h["tree"]
        eq, act = h["equality"], h["actuator"]
    return f"""<mujoco model="l10_grasp_eval">
  <compiler angle="radian" autolimits="true"/>
  <option timestep="{sp.timestep}" integrator="implicitfast" cone="elliptic" impratio="{sp.impratio}"
          noslip_iterations="{sp.noslip_iterations}"/>
  <size memory="256M"/>
  <visual>
    <global offwidth="960" offheight="720"/>
    <quality shadowsize="2048"/>
    <headlight ambient="0.45 0.45 0.45" diffuse="0.5 0.5 0.5" specular="0.1 0.1 0.1"/>
  </visual>
  <asset>
    <texture name="grid" type="2d" builtin="checker" rgb1="0.82 0.82 0.80" rgb2="0.74 0.74 0.72" width="256" height="256"/>
    <material name="table" texture="grid" texrepeat="10 10" reflectance="0.05"/>
    {assets}
  </asset>
  <worldbody>
    <light pos="0.3 -0.3 1.2" dir="-0.2 0.2 -1" diffuse="0.6 0.6 0.6"/>
    <geom name="table" type="box" size="0.6 0.6 0.02" pos="0 0 -0.02" material="table"
          contype="{BIT_TABLE}" conaffinity="{BIT_HAND | BIT_OBJECT}" friction="{fr}" condim="4"/>
    {fixtures}
    {body}
  </worldbody>
  <equality>
    {eq}
  </equality>
  <actuator>
    {act}
  </actuator>
</mujoco>
"""


def compile_model(xml: str, obj: dict | None, hand: HandModel | None) -> mujoco.MjModel:
    """Compile with all meshes supplied through a virtual file system (MjVfs)."""
    with mujoco.MjVfs() as vfs:
        if obj is not None:
            for name, data in obj["files"].items():
                vfs["obj/" + name] = data
        if hand is not None:
            for name, data in hand_mesh_files(hand).items():
                vfs[name] = data
        vfs["scene.xml"] = xml.encode()
        return mujoco.MjModel.from_xml_path("scene.xml", vfs=vfs)


def settle_object(obj: dict, sp: SimParams, yaw: float = 0.0, xy=(0.0, 0.0), seconds: float = 0.6, quat=None, z: float = 0.001):
    """Drop the object 1 mm above the table without the hand; return its rest pose (pos, quat wxyz).

    ``quat``/``z`` override the start pose (e.g. to stand an object on its end)."""
    xml = build_xml(obj, None, sp, obj_pos=(xy[0], xy[1], z), obj_quat=yaw_quat(yaw) if quat is None else quat)
    m = compile_model(xml, obj, None)
    d = mujoco.MjData(m)
    for _ in range(int(seconds / sp.timestep)):
        mujoco.mj_step(m, d)
    return d.qpos[:3].copy(), d.qpos[3:7].copy()


PLACEMENTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "configs", "placements.yaml")


def load_placements() -> dict:
    import yaml

    with open(PLACEMENTS) as f:
        return yaml.safe_load(f)


def settle_placement(obj: dict, sp: SimParams, obj_id: str, placement: str | None = None, yaw: float = 0.0):
    """Rest pose (pos, quat, stable) of ``obj_id`` in the named placement (default: the first one)."""
    from scipy.spatial.transform import Rotation

    pl = load_placements()[obj_id.split("@")[0]]
    name = placement or next(iter(pl))
    R = Rotation.from_euler("z", yaw) * Rotation.from_euler("xyz", pl[name], degrees=True)
    z = -float((obj["points"] @ R.as_matrix().T)[:, 2].min()) + 0.001
    q0 = R.as_quat()[[3, 0, 1, 2]]
    pos, quat = settle_object(obj, sp, quat=q0, z=z, seconds=1.0)
    dq = Rotation.from_quat(np.asarray(quat)[[1, 2, 3, 0]]) * R.inv()
    # rotation about the vertical is allowed (rolling of round parts is not a change of placement class)
    tilt = np.degrees(np.arccos(np.clip((dq.as_matrix() @ np.array([0, 0, 1.0]))[2], -1, 1)))
    return pos, quat, bool(tilt < 60.0), name
