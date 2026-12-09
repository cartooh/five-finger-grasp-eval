# SPDX-License-Identifier: Apache-2.0
"""Object preparation: canonical frame, convex decomposition, part labels.

Output per object (``<root>/<id>/``):
    visual.obj          surface mesh, metres, canonical frame (see configs/objects.yaml)
    collision_NN.obj    convex pieces used for physics
    parts.npz           points (N,3), normals (N,3), labels (N,) int, label_names
    meta.json           mass, extents, source, licence, number of hulls ...
"""
from __future__ import annotations

import json
import os

import numpy as np
import trimesh
import yaml

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
CONFIG = os.path.join(REPO_ROOT, "l10_eval", "configs", "objects.yaml")
COMMITTED_ROOT = os.path.join(REPO_ROOT, "l10_eval", "assets", "objects")
FETCHED_ROOT = os.path.join(REPO_ROOT, "ext", "l10_objects")
N_PART_POINTS = 20000


def load_config(path: str | None = None) -> dict:
    # L10EVAL_OBJECTS: optional path of another objects file (unset: configs/objects.yaml)
    with open(path or os.environ.get("L10EVAL_OBJECTS") or CONFIG) as f:
        return yaml.safe_load(f)["objects"]


def object_dir(obj_id: str, cfg: dict | None = None) -> str:
    cfg = cfg or load_config()
    root = COMMITTED_ROOT if cfg[obj_id].get("redistribute") else FETCHED_ROOT
    return os.path.join(root, obj_id)


# --------------------------------------------------------------------------- primitives
def _cyl(radius, length, axis="x", center=(0, 0, 0), sections=48):
    m = trimesh.creation.cylinder(radius=radius, height=length, sections=sections)
    if axis == "x":
        m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
    m.apply_translation(center)
    return m


def _primitive(spec: dict):
    """Return (visual mesh, list of convex collision meshes) in the canonical frame."""
    k = spec["kind"]
    if k == "peg_round":
        c = _cyl(spec["diameter"] / 2, spec["length"], "x", (0, 0, spec["diameter"] / 2))
        return c, [c]
    if k == "peg_square":
        b = trimesh.creation.box([spec["length"], spec["width"], spec["height"]])
        b.apply_translation([0, 0, spec["height"] / 2])
        return b, [b]
    if k == "bolt":  # standing on its head
        hh, sl = spec["head_height"], spec["shank_length"]
        head = _cyl(spec["head_diameter"] / 2, hh, "z", (0, 0, hh / 2))
        shank = _cyl(spec["shank_diameter"] / 2, sl, "z", (0, 0, hh + sl / 2))
        return trimesh.util.concatenate([head, shank]), [head, shank]
    if k == "hex_nut":
        t, ro, ri = spec["thickness"], spec["across_flats"] / np.sqrt(3), spec["bore"] / 2
        pieces = []
        for i in range(6):
            a0, a1 = np.pi / 3 * i, np.pi / 3 * (i + 1)
            pts = []
            for z in (0.0, t):
                for rr, aa in ((ro, a0), (ro, a1), (ri, a0), (ri, a1), (ri, (a0 + a1) / 2)):
                    pts.append([rr * np.cos(aa), rr * np.sin(aa), z])
            pieces.append(trimesh.convex.convex_hull(np.array(pts)))
        return trimesh.util.concatenate(pieces), pieces
    if k == "gear":
        z_t, mod, t = spec["teeth"], spec["module"], spec["thickness"]
        r_pitch, r_tip, r_root = z_t * mod / 2, z_t * mod / 2 + mod, z_t * mod / 2 - 1.25 * mod
        body = _cyl(r_root, t, "z", (0, 0, t / 2), sections=80)
        teeth = []
        for i in range(z_t):
            a = 2 * np.pi * i / z_t
            b = trimesh.creation.box([r_tip - r_root + 0.0005, np.pi * mod / 2 * 0.9, t])
            b.apply_translation([(r_tip + r_root) / 2, 0, t / 2])
            b.apply_transform(trimesh.transformations.rotation_matrix(a, [0, 0, 1]))
            teeth.append(b)
        # physics: one cylinder at the tip radius (teeth are visual only); bore ignored
        return trimesh.util.concatenate([body] + teeth), [_cyl(r_tip, t, "z", (0, 0, t / 2), sections=80)]
    if k == "screwdriver":  # lying, handle centred on the origin, shaft towards +x
        hr, hl, sr, sl = spec["handle_diameter"] / 2, spec["handle_length"], spec["shaft_diameter"] / 2, spec["shaft_length"]
        handle = _cyl(hr, hl, "x", (0, 0, hr))
        shaft = _cyl(sr, sl, "x", (hl / 2 + sl / 2, 0, hr))
        return trimesh.util.concatenate([handle, shaft]), [handle, shaft]
    raise ValueError(k)


# --------------------------------------------------------------------------- loading
def _load_source(obj_id: str, o: dict) -> trimesh.Trimesh:
    if "robotwin" in o:
        d = os.path.join(REPO_ROOT, "ext", "robotwin_objects", o["robotwin"]["folder"])
        v = o["robotwin"]["variant"]
        with open(os.path.join(d, f"model_data{v}.json")) as f:
            scale = np.array(json.load(f)["scale"], dtype=float)
        m = trimesh.load(os.path.join(d, "visual", f"base{v}.glb"), force="mesh")
        m = trimesh.Trimesh(m.vertices * scale, m.faces, process=True)
        m.apply_transform(np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]]))  # Y-up -> Z-up
        return m
    if "gso" in o:
        m = trimesh.load(os.path.join(REPO_ROOT, "ext", "gso_objects", o["gso"]["name"], "model.obj"), force="mesh")
        m = trimesh.Trimesh(m.vertices, m.faces, process=True)
        m.merge_vertices()
        return m
    if "stemfie" in o:
        s = o["stemfie"]
        m = trimesh.load(os.path.join(REPO_ROOT, "ext", "stemfie_parts", s["id"] + ".stl"), force="mesh")
        m.apply_scale(0.001)
        if s.get("axis") == "y":  # shank +Y -> +X
            m.apply_transform(np.array([[0, 1, 0, 0], [-1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]]))
        return m
    raise ValueError(obj_id)


def _canonicalise(m: trimesh.Trimesh, o: dict, rng) -> tuple[trimesh.Trimesh, float]:
    """Centre / align the mesh; returns (mesh, R_BODY)."""
    P = m.sample(20000)
    axisym = "robotwin" in o or "gso" in o
    if axisym:
        c = np.median(P[:, :2], axis=0)
        m.apply_translation([-c[0], -c[1], 0])
        P = P - [c[0], c[1], 0]
    elif o.get("stemfie", {}).get("center") or o.get("stemfie", {}).get("id") in ("nut", "washer"):
        c = m.bounds.mean(axis=0)
        m.apply_translation([-c[0], -c[1], 0])
        P = P - [c[0], c[1], 0]
    r = np.linalg.norm(P[:, :2], axis=1)
    r_body = float(np.median(r))
    if o.get("align_handle"):
        far = P[r > 1.08 * r_body]
        # the handle is the protrusion with the larger vertical extent at large radius
        ang = np.arctan2(far[:, 1], far[:, 0])
        hist, edges = np.histogram(ang, bins=36, range=(-np.pi, np.pi))
        a = 0.5 * (edges[np.argmax(hist)] + edges[np.argmax(hist) + 1])
        a += np.deg2rad(o.get("handle_yaw_offset_deg", 0.0))
        m.apply_transform(trimesh.transformations.rotation_matrix(-a, [0, 0, 1]))
    m.apply_translation([0, 0, -m.bounds[0, 2]])
    return m, r_body


def label_points(P: np.ndarray, o: dict, r_body: float, height: float):
    names = [o["default_part"]] + [p["label"] for p in o.get("parts", [])]
    names = list(dict.fromkeys(names))
    labels = np.zeros(len(P), dtype=np.int32)
    env = {
        "x": P[:, 0], "y": P[:, 1], "z": P[:, 2],
        "r": np.linalg.norm(P[:, :2], axis=1), "theta": np.arctan2(P[:, 1], P[:, 0]),
        "h": P[:, 2] / max(height, 1e-9), "R_BODY": r_body, "abs": np.abs,
    }
    done = np.zeros(len(P), dtype=bool)
    for p in o.get("parts", []):
        mask = np.asarray(eval(p["expr"], {"__builtins__": {}}, env)) & ~done  # trusted repo config
        labels[mask] = names.index(p["label"])
        done |= mask
    return labels, names


def prepare(obj_id: str, cfg: dict | None = None, seed: int = 0, force: bool = False) -> str:
    cfg = cfg or load_config()
    o = cfg[obj_id]
    out = object_dir(obj_id, cfg)
    if os.path.exists(os.path.join(out, "meta.json")) and not force:
        return out
    os.makedirs(out, exist_ok=True)
    rng = np.random.default_rng(seed)
    if "primitive" in o:
        vis, hulls = _primitive(o["primitive"])
        r_body = float(np.median(np.linalg.norm(vis.sample(5000)[:, :2], axis=1)))
    else:
        vis, r_body = _canonicalise(_load_source(obj_id, o), o, rng)
        import coacd

        coacd.set_log_level("error")
        parts = coacd.run_coacd(
            coacd.Mesh(np.asarray(vis.vertices), np.asarray(vis.faces)),
            threshold=o.get("coacd_threshold", 0.03), max_convex_hull=o.get("max_hulls", 48),
            preprocess_resolution=80, seed=seed,
        )
        hulls = [trimesh.Trimesh(v, f) for v, f in parts]
    for f in os.listdir(out):
        if f.startswith("collision_"):
            os.remove(os.path.join(out, f))
    vis.export(os.path.join(out, "visual.obj"))
    for i, h in enumerate(hulls):
        h.export(os.path.join(out, f"collision_{i:02d}.obj"))
    np.random.seed(seed)
    P, fid = trimesh.sample.sample_surface(vis, N_PART_POINTS, seed=seed)
    labels, names = label_points(np.asarray(P), o, r_body, float(vis.bounds[1, 2]))
    np.savez_compressed(
        os.path.join(out, "parts.npz"), points=np.asarray(P, dtype=np.float32),
        normals=vis.face_normals[fid].astype(np.float32), labels=labels, label_names=np.array(names),
    )
    vols = [max(float(h.convex_hull.volume), 1e-12) for h in hulls]
    meta = {
        "id": obj_id, "category": o["category"], "mass": o["mass"],
        "extents": [round(float(v), 5) for v in vis.extents],
        "r_body": round(r_body, 5), "n_hulls": len(hulls), "hull_volumes": vols,
        "source": {k: o[k] for k in ("robotwin", "gso", "stemfie", "primitive") if k in o},
        "license": o.get("license", "see l10_eval/LICENSES.md"), "redistribute": bool(o.get("redistribute")),
        "part_names": names,
        "part_fraction": {n: round(float((labels == i).mean()), 4) for i, n in enumerate(names)},
    }
    with open(os.path.join(out, "meta.json"), "w") as f:
        json.dump(meta, f, indent=1)
    return out


def load_prepared(obj_id: str, cfg: dict | None = None) -> dict:
    obj_id = obj_id.split("@")[0]  # "<object>@<placement>" names a placement of the same object
    d = object_dir(obj_id, cfg)
    with open(os.path.join(d, "meta.json")) as f:
        meta = json.load(f)
    parts = np.load(os.path.join(d, "parts.npz"))
    files = {"visual.obj": open(os.path.join(d, "visual.obj"), "rb").read()}
    for i in range(meta["n_hulls"]):
        n = f"collision_{i:02d}.obj"
        files[n] = open(os.path.join(d, n), "rb").read()
    return {
        "dir": d, "meta": meta, "files": files, "points": parts["points"], "normals": parts["normals"],
        "labels": parts["labels"], "label_names": [str(s) for s in parts["label_names"]],
    }
