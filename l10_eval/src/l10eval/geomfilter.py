# SPDX-License-Identifier: Apache-2.0
"""Simulator-free geometric screening of grasp candidates.

The open hand is approximated by one small convex hull per link (support points of
the link mesh along 96 directions).  For a grasp pose we test

* table: how far the lowest hull vertex lies below the table plane z = 0;
* observed points: how many points of the observed object cloud lie inside a hull
  (deeper than ``inside_margin``).

Both use only what a real system has before grasping: the hand model, the table
plane and the observed point cloud.
"""
from __future__ import annotations

import os

import numpy as np
import trimesh

from .hand import GRIPPER_DIR, HandModel, _rpy_to_quat
from .describe import _quat_to_mat


def _fibonacci(n):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = np.pi * (1 + 5**0.5) * i
    return np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], axis=1)


class OpenHandGeometry:
    def __init__(self, hand: HandModel, joint_cfg: dict | None = None, n_dirs: int = 96, gripper_dir: str = GRIPPER_DIR):
        q = hand.full_joint_cfg(joint_cfg or hand.config["open"])
        dirs = _fibonacci(n_dirs)
        by_parent = {}
        for j in hand.joints:
            by_parent.setdefault(j["parent"], []).append(j)
        self.link_names, self.vertices, self.planes = [], [], []

        def walk(link, T):
            l = hand.links[link]
            if l["mesh"]:
                v = np.asarray(trimesh.load(os.path.join(gripper_dir, l["mesh"]), force="mesh").vertices)
                Tm = np.eye(4)
                Tm[:3, :3] = _quat_to_mat(_rpy_to_quat(l["mesh_rpy"]))
                Tm[:3, 3] = l["mesh_xyz"]
                v = v @ (T @ Tm)[:3, :3].T + (T @ Tm)[:3, 3]
                sup = v[np.unique(np.argmax(v @ dirs.T, axis=0))]
                hull = trimesh.convex.convex_hull(sup)
                self.link_names.append(link)
                self.vertices.append(np.asarray(hull.vertices))
                n = np.asarray(hull.face_normals)
                d = -np.einsum("ij,ij->i", n, np.asarray(hull.triangles)[:, 0])
                self.planes.append((n, d))
            for j in by_parent.get(link, []):
                Tj = np.eye(4)
                Tj[:3, :3] = _quat_to_mat(_rpy_to_quat(j["rpy"]))
                Tj[:3, 3] = j["xyz"]
                if j["type"] != "fixed":
                    a = np.asarray(j["axis"], dtype=float)
                    Rj = trimesh.transformations.rotation_matrix(q[j["name"]], a)
                    Tj = Tj @ Rj
                walk(j["child"], T @ Tj)

        walk(hand.root_link, np.eye(4))
        self.all_vertices = np.concatenate(self.vertices)

    def table_penetration(self, grasps: np.ndarray) -> np.ndarray:
        """(K,) depth [m] of the lowest open-hand point below z = 0 (0 if above)."""
        z = np.einsum("kj,nj->kn", grasps[:, 2, :3], self.all_vertices) + grasps[:, 2, 3:4]
        return np.maximum(0.0, -z.min(axis=1))

    def lowest_link(self, grasp: np.ndarray) -> str:
        best, name = np.inf, ""
        for n, v in zip(self.link_names, self.vertices):
            z = (v @ grasp[2, :3] + grasp[2, 3]).min()
            if z < best:
                best, name = z, n
        return name

    def points_inside(self, grasps: np.ndarray, cloud: np.ndarray, inside_margin: float = 0.003) -> np.ndarray:
        """(K,) number of cloud points lying deeper than ``inside_margin`` inside any link hull."""
        out = np.zeros(len(grasps), dtype=int)
        for k, T in enumerate(grasps):
            p = (cloud - T[:3, 3]) @ T[:3, :3]  # cloud in the grasp frame
            inside = np.zeros(len(p), dtype=bool)
            lo, hi = self.all_vertices.min(axis=0), self.all_vertices.max(axis=0)
            cand = np.all((p > lo) & (p < hi), axis=1)
            if cand.any():
                pc = p[cand]
                ins = np.zeros(len(pc), dtype=bool)
                for n, d in self.planes:
                    ins |= np.all(pc @ n.T + d < -inside_margin, axis=1)
                inside[cand] = ins
            out[k] = int(inside.sum())
        return out


def screen(geom: OpenHandGeometry, grasps, cloud, table_tol=0.005, inside_margin=0.003, max_inside=5):
    """Return dict of per-grasp measurements and the boolean keep mask."""
    grasps = np.asarray(grasps, dtype=float)
    pen = geom.table_penetration(grasps)
    inside = geom.points_inside(grasps, np.asarray(cloud, dtype=float), inside_margin)
    keep = (pen <= table_tol) & (inside <= max_inside)
    return {"table_pen": pen, "points_inside": inside, "keep": keep}
