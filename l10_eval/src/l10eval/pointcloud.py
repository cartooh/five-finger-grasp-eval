# SPDX-License-Identifier: Apache-2.0
"""Object point clouds for grasp generation: full surface and single depth view."""
from __future__ import annotations

import os

os.environ.setdefault("MUJOCO_GL", "egl")

import mujoco  # noqa: E402
import numpy as np  # noqa: E402

from .render import make_camera  # noqa: E402
from .scene import SimParams, build_xml, compile_model  # noqa: E402


def quat_to_mat(q):
    R = np.zeros(9)
    mujoco.mju_quat2Mat(R, np.asarray(q, dtype=float))
    return R.reshape(3, 3)


def full_cloud(obj: dict, pos, quat, n: int = 8000, seed: int = 0):
    """Points sampled on the whole surface (including the face resting on the table)."""
    rng = np.random.default_rng(seed)
    idx = rng.choice(len(obj["points"]), size=min(n, len(obj["points"])), replace=False)
    return (obj["points"][idx] @ quat_to_mat(quat).T + np.asarray(pos)).astype(np.float32)


def single_view_cloud(obj: dict, pos, quat, sp: SimParams, azimuth=135.0, elevation=-35.0, distance=None,
                      width=640, height=480, return_camera=False):
    """Back-projected depth pixels of the object seen from one camera (table occludes the bottom)."""
    m = compile_model(build_xml(obj, None, sp, obj_pos=pos, obj_quat=quat), obj, None)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    centre = np.asarray(pos) + quat_to_mat(quat) @ obj["points"].mean(axis=0)
    if distance is None:
        # 0.6 m for hand-sized objects; closer for small parts so that they still cover enough pixels
        diag = float(np.linalg.norm(obj["points"].max(axis=0) - obj["points"].min(axis=0)))
        distance = float(np.clip(0.15 + 3.0 * diag, 0.25, 0.6))
    cam = make_camera(centre, distance, azimuth, elevation)
    r = mujoco.Renderer(m, height=height, width=width)
    r.update_scene(d, camera=cam)
    c = r.scene.camera[0]
    cam_pos = 0.5 * (np.array(r.scene.camera[0].pos) + np.array(r.scene.camera[1].pos))
    fwd, up = np.array(c.forward), np.array(c.up)
    right = np.cross(fwd, up)
    r.enable_depth_rendering()
    depth = r.render().copy()
    r.disable_depth_rendering()
    r.enable_segmentation_rendering()
    seg = r.render().copy()
    r.close()
    obj_body = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "object")
    obj_geoms = [g for g in range(m.ngeom) if m.geom_bodyid[g] == obj_body]
    mask = np.isin(seg[..., 0], obj_geoms) & (seg[..., 1] == int(mujoco.mjtObj.mjOBJ_GEOM))
    f = 0.5 * height / np.tan(np.radians(m.vis.global_.fovy) / 2)
    v, u = np.nonzero(mask)
    z = depth[v, u]
    x = (u - (width - 1) / 2) / f * z
    y = -(v - (height - 1) / 2) / f * z
    pts = cam_pos + x[:, None] * right + y[:, None] * up + z[:, None] * fwd
    pts = pts.astype(np.float32)
    if return_camera:
        return pts, {"pos": cam_pos.tolist(), "forward": fwd.tolist(), "up": up.tolist(),
                     "azimuth": azimuth, "elevation": elevation, "distance": distance}
    return pts
