# SPDX-License-Identifier: Apache-2.0
"""Audit of the geometric values in an objects file against the prepared meshes.

For every object that has ``handle_hole``, ``rim_diameter`` or part expressions, the quantity
the value stands for is measured from the prepared mesh (visual.obj, the mesh the collision
hulls and the part points were made from; for the opening and the rim the collision hulls are
measured as well) and listed next to the configured value.  Nothing is changed.

How each quantity is measured
  handle opening   slices y = const of the visual mesh (0.5 mm apart) are rasterised at 0.5 mm
                   (even-odd rule, check_type_rules._slice_empty_enclosed); the slices that
                   have an empty region enclosed by material outside the body radius give the
                   handle slab [y_lo, y_hi].  The opening common to all slices of the slab is
                   the intersection of those regions; its bounding box and the largest
                   axis-aligned rectangle inside it are reported.  The same is done at the
                   mid-plane for the union of the collision hulls.
  rim diameter     check_type_rules.rim_profile: circle fit to the outward-facing surface
                   points of the upper quarter (handle excluded), then the median radius of
                   outward-facing points per 3 mm of height; the largest value in the top 15 %
                   of the height, times 2.  Collision hulls: largest vertex radius about the
                   same centre in the top 15 %, handle side (|theta| < 60 deg) excluded.
  body axis        circle fit to outward-facing points of 2 mm slices in the side sectors
                   (within 45 deg of +-Y); median centre over the slices of the middle half.
  protrusions      (handle, spout) surface points whose distance from the body axis exceeds
                   the body profile (99th percentile radius of the side sectors per 1 mm of
                   height) by more than 2 mm; x > 0 is the handle, x < 0 the spout.  The part
                   labels of the objects file are compared with this on the stored part points.
  height features  outer radius (largest distance from the body axis) of horizontal sections
                   0.5 mm apart; the edge named in the table is read from this profile.
  screw head       width of sections x = const, 0.5 mm apart.

    python l10_eval/scripts/meshfit_audit.py [--config l10_eval/configs/objects_meshfit.yaml] --out <dir>
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np
import trimesh

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
from l10eval import objects  # noqa: E402
import check_type_rules as C  # noqa: E402

RES = C.HOLE_RES


def largest_rectangle(mask):
    """Largest all-True axis-aligned rectangle of a boolean matrix: (area, r0, r1, c0, c1), inclusive."""
    h = np.zeros(mask.shape[1], int)
    best = (0, 0, 0, 0, 0)
    for i in range(mask.shape[0]):
        h = np.where(mask[i], h + 1, 0)
        stack = []
        for j in range(len(h) + 1):
            cur = h[j] if j < len(h) else 0
            start = j
            while stack and stack[-1][1] >= cur:
                s, hh = stack.pop()
                if hh * (j - s) > best[0]:
                    best = (hh * (j - s), i - hh + 1, i, s, j - 1)
                start = s
            stack.append((start, cur))
    return best


def opening(meshes, r_body, ys):
    """Common enclosed empty region of the slices ``ys`` of the union of ``meshes``."""
    common, grid = None, None
    for y in ys:
        solid = None
        for m in meshes:
            got = _solid(m, y, meshes)
            if got is None:
                continue
            solid = got[0] if solid is None else (solid | got[0])
            grid = got[1:]
        if solid is None:
            return None
        e = _enclosed(solid, grid[0], r_body)
        if e is None:
            return None
        common = e if common is None else (common & e)
    return common, grid[0], grid[1]


def _bounds(meshes):
    lo = np.min([m.bounds[0] for m in meshes], axis=0)[[0, 2]] - 0.004
    hi = np.max([m.bounds[1] for m in meshes], axis=0)[[0, 2]] + 0.004
    return np.arange(lo[0], hi[0], RES) + RES / 2, np.arange(lo[1], hi[1], RES) + RES / 2


def _solid(mesh, y0, meshes):
    seg = trimesh.intersections.mesh_plane(mesh, [0, 1, 0], [0, y0, 0])
    xs, zs = _bounds(meshes)
    if len(seg) == 0:
        return None
    seg = seg[:, :, [0, 2]]
    a, b = seg[:, 0], seg[:, 1]
    solid = np.zeros((len(zs), len(xs)), bool)
    for i, z in enumerate(zs):
        k = (a[:, 1] > z) != (b[:, 1] > z)
        xc = a[k, 0] + (z - a[k, 1]) / (b[k, 1] - a[k, 1]) * (b[k, 0] - a[k, 0])
        solid[i] = (np.sum(xc[None, :] > xs[:, None], axis=1) % 2) == 1
    return solid, xs, zs


def _enclosed(solid, xs, x_min):
    from scipy import ndimage

    lab, n = ndimage.label(~solid)
    border = set(lab[0]) | set(lab[-1]) | set(lab[:, 0]) | set(lab[:, -1])
    best = None
    for l in range(1, n + 1):
        if l in border:
            continue
        m = lab == l
        area = m.sum() * RES ** 2
        if area < C.HOLE_MIN_AREA or xs[np.nonzero(m)[1]].mean() <= x_min:
            continue
        if best is None or area > best[0]:
            best = (area, m)
    return None if best is None else best[1]


def describe_region(mask, xs, zs):
    zz, xx = np.nonzero(mask)
    _, r0, r1, c0, c1 = largest_rectangle(mask)
    mm = lambda v: round(float(v) * 1000, 1)  # noqa: E731
    return dict(area_cm2=round(float(mask.sum() * RES ** 2 * 1e4), 2),
                bbox_x_mm=[mm(xs[xx].min() - RES / 2), mm(xs[xx].max() + RES / 2)], bbox_z_mm=[mm(zs[zz].min() - RES / 2), mm(zs[zz].max() + RES / 2)],
                rect_x_mm=[mm(xs[c0] - RES / 2), mm(xs[c1] + RES / 2)], rect_z_mm=[mm(zs[r0] - RES / 2), mm(zs[r1] + RES / 2)])


def measure_hole(obj, vis, hulls, box):
    r_body = obj["meta"]["r_body"]
    ys = np.round(np.arange(-0.03, 0.03001, 0.0005), 4)
    has = [opening([vis], r_body, [y]) is not None for y in ys]
    runs, start = [], None
    for i, h in enumerate(has + [False]):
        if h and start is None:
            start = i
        if not h and start is not None:
            runs.append((start, i - 1))
            start = None
    s, e = max(runs, key=lambda r: r[1] - r[0])
    out = dict(slab_y_mm=[round(float(ys[s]) * 1000, 1), round(float(ys[e]) * 1000, 1)])
    mask, xs, zs = opening([vis], r_body, ys[s:e + 1])
    out["visual_common"] = describe_region(mask, xs, zs)
    y_mid = float(0.5 * (ys[s] + ys[e]))
    mid = opening([vis], r_body, [y_mid])
    out["visual_mid"] = describe_region(*mid)
    hm = opening(hulls, r_body, [y_mid])
    out["hulls_mid"] = None if hm is None else describe_region(*hm)
    # share of the configured x-z rectangle that lies inside the common opening
    X, Z = np.meshgrid(xs, zs)
    inbox = (X >= box["x"][0]) & (X <= box["x"][1]) & (Z >= box["z"][0]) & (Z <= box["z"][1])
    out["config_box_inside_opening"] = round(float((mask & inbox).sum() / max(inbox.sum(), 1)), 3)
    out["config_box_mm"] = {k: [round(v * 1000, 1) for v in box[k]] for k in "xyz"}
    return out


def circle(P):
    A = np.c_[2 * P[:, 0], 2 * P[:, 1], np.ones(len(P))]
    s = np.linalg.lstsq(A, (P[:, :2] ** 2).sum(1), rcond=None)[0]
    return s[:2], float(np.sqrt(s[2] + s[0] ** 2 + s[1] ** 2))


def body_axis(P, N, height):
    th = np.arctan2(P[:, 1], P[:, 0])
    side = np.abs(np.abs(th) - np.pi / 2) < np.pi / 4
    cs, rs, zs = [], [], []
    for z0 in np.arange(0.001, height, 0.002):
        k = side & (np.abs(P[:, 2] - z0) < 0.001)
        if k.sum() < 50:
            continue
        c, _ = circle(P[k])
        d = P[k, :2] - c
        ko = (N[k, :2] * d).sum(1) / np.linalg.norm(d, axis=1) > 0.3
        if ko.sum() < 30:
            continue
        c, r = circle(P[k][ko])
        cs.append(c), rs.append(r), zs.append(z0)
    cs, rs, zs = np.array(cs), np.array(rs), np.array(zs)
    mid = (zs > 0.25 * height) & (zs < 0.75 * height)
    return np.median(cs[mid], axis=0), float(rs.max()), float(np.median(rs[mid]))


def protrusion(P, c, margin=0.002):
    d = P[:, :2] - c
    rc = np.linalg.norm(d, axis=1)
    side = np.abs(np.abs(np.arctan2(d[:, 1], d[:, 0])) - np.pi / 2) < np.pi / 4
    zb = np.arange(0, P[:, 2].max() + 0.001, 0.001)
    prof = np.full(len(zb), np.nan)
    for i, z in enumerate(zb):
        k = side & (P[:, 2] >= z) & (P[:, 2] < z + 0.001)
        if k.sum() > 20:
            prof[i] = np.percentile(rc[k], 99)
    ok = ~np.isnan(prof)
    return rc > np.interp(P[:, 2], zb[ok] + 0.0005, prof[ok]) + margin, d[:, 0]


def radius_profile(vis, c, z0, z1):
    out = []
    for z in np.arange(z0, z1, 0.0005):
        seg = trimesh.intersections.mesh_plane(vis, [0, 0, 1], [0, 0, z])
        if len(seg):
            out.append((round(float(z) * 1000, 1), round(float(np.linalg.norm(seg.reshape(-1, 3)[:, :2] - c, axis=1).max()) * 1000, 1)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=None, help="objects file to audit (default: the active one)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = objects.load_config(a.config) if a.config else objects.load_config()
    res = {}
    for oid, o in cfg.items():
        if not (o.get("parts") or o.get("handle_hole") or o.get("rim_diameter")):
            continue
        obj = objects.load_prepared(oid, cfg)
        vis = trimesh.load(os.path.join(obj["dir"], "visual.obj"), force="mesh")
        hulls = [trimesh.load(f, force="mesh") for f in sorted(glob.glob(os.path.join(obj["dir"], "collision_*.obj")))]
        height = float(vis.bounds[1, 2])
        r = dict(height_mm=round(height * 1000, 2), r_body_mm=round(obj["meta"]["r_body"] * 1000, 2), bounds_mm=np.round(vis.bounds * 1000, 1).tolist())
        labels, names = objects.label_points(np.asarray(obj["points"], float), o, obj["meta"]["r_body"], height)
        r["labels_differ_from_stored"] = int((labels != obj["labels"]).sum()) if names == obj["label_names"] else -1
        r["part_fraction"] = {n: round(float((labels == i).mean()), 4) for i, n in enumerate(names)}
        if o["category"] == "daily":
            P, fid = trimesh.sample.sample_surface(vis, 400000, seed=1)
            N = vis.face_normals[fid]
            c, r_max, r_med = body_axis(P, N, height)
            r["body_axis_xy_mm"] = [round(float(v) * 1000, 2) for v in c]
            r["body_radius_max_mm"], r["body_radius_mid_mm"] = round(r_max * 1000, 2), round(r_med * 1000, 2)
            if o.get("align_handle"):
                Q = np.asarray(obj["points"], float)
                gt, dx = protrusion(P, c)
                r["protrusion_mm"] = {}
                for nm, k in (("handle", gt & (dx > 0)), ("spout", gt & (dx < 0))):
                    if nm in names and k.sum() > 100:
                        r["protrusion_mm"][nm] = dict(x=[round(float(P[k, 0].min()) * 1000, 1), round(float(P[k, 0].max()) * 1000, 1)],
                                                      y=[round(float(P[k, 1].min()) * 1000, 1), round(float(P[k, 1].max()) * 1000, 1)],
                                                      z=[round(float(P[k, 2].min()) * 1000, 1), round(float(P[k, 2].max()) * 1000, 1)])
                gq, dq = protrusion_like(P, c, Q)
                r["label_vs_protrusion"] = {}
                for nm, sgn in (("handle", 1), ("spout", -1)):
                    if nm not in names:
                        continue
                    truth = gq & (dq * sgn > 0)
                    lab = labels == names.index(nm)
                    r["label_vs_protrusion"][nm] = dict(labelled=int(lab.sum()), protruding=int(truth.sum()), labelled_not_protruding=int((lab & ~truth).sum()),
                                                        protruding_not_labelled=int((truth & ~lab).sum()),
                                                        protruding_labelled_as={n: int((truth & (labels == i)).sum()) for i, n in enumerate(names) if (truth & (labels == i)).sum()})
            if o.get("rim_diameter"):
                rp = C.rim_profile(obj)
                top = rp["zc"] > 0.85 * rp["z_top"]
                r["rim"] = dict(config_mm=round(o["rim_diameter"] * 1000, 1), centre_mm=[round(float(v) * 1000, 2) for v in rp["c"]],
                                outer_diameter_mm=round(2000 * float(rp["ro"][top].max()), 1),
                                outer_diameter_by_height_mm={f"{1000 * z:.1f}": round(2000 * float(v), 1) for z, v in zip(rp["zc"][top], rp["ro"][top])})
                V = np.vstack([h.vertices for h in hulls])
                k = (V[:, 2] > 0.85 * height) & ((np.abs(np.arctan2(V[:, 1], V[:, 0])) > np.pi / 3) | (not o.get("align_handle")))
                r["rim"]["hulls_outer_diameter_mm"] = round(2000 * float(np.linalg.norm(V[k, :2] - rp["c"], axis=1).max()), 1)
            if o.get("handle_hole"):
                r["hole"] = measure_hole(obj, vis, hulls, o["handle_hole"])
            r["radius_profile_top_mm"] = radius_profile(vis, c, 0.7 * height, height)
        if "stemfie" in o and o["stemfie"].get("head_at"):
            w = []
            for x in np.arange(vis.bounds[0, 0] + 0.0002, min(vis.bounds[1, 0], 0.006), 0.0005):
                seg = trimesh.intersections.mesh_plane(vis, [1, 0, 0], [x, 0, 0])
                if len(seg):
                    p = seg.reshape(-1, 3)
                    w.append((round(float(x) * 1000, 1), round(float(p[:, 1].max() - p[:, 1].min()) * 1000, 1)))
            r["width_along_x_mm"] = w
        res[oid] = r
    os.makedirs(a.out, exist_ok=True)
    name = "audit_" + os.path.splitext(os.path.basename(a.config or os.environ.get("L10EVAL_OBJECTS") or objects.CONFIG))[0] + ".json"
    with open(os.path.join(a.out, name), "w") as f:
        json.dump(res, f, indent=1)
    for oid, r in res.items():
        print(oid, json.dumps({k: v for k, v in r.items() if k not in ("radius_profile_top_mm", "width_along_x_mm")}))


def protrusion_like(P, c, Q, margin=0.002):
    """Protrusion test of ``protrusion`` (profile from the dense sample P) applied to the points Q."""
    d = P[:, :2] - c
    rc = np.linalg.norm(d, axis=1)
    side = np.abs(np.abs(np.arctan2(d[:, 1], d[:, 0])) - np.pi / 2) < np.pi / 4
    zb = np.arange(0, P[:, 2].max() + 0.001, 0.001)
    prof = np.full(len(zb), np.nan)
    for i, z in enumerate(zb):
        k = side & (P[:, 2] >= z) & (P[:, 2] < z + 0.001)
        if k.sum() > 20:
            prof[i] = np.percentile(rc[k], 99)
    ok = ~np.isnan(prof)
    dq = Q[:, :2] - c
    return np.linalg.norm(dq, axis=1) > np.interp(Q[:, 2], zb[ok] + 0.0005, prof[ok]) + margin, dq[:, 0]


if __name__ == "__main__":
    main()
