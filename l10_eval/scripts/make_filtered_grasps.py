# SPDX-License-Identifier: Apache-2.0
"""Improvement: screen the generated candidates geometrically (no simulator), then rank.

Variants written next to the original grasp files (planner name gets a suffix):

  <planner>-filter          drop candidates whose open hand reaches > 5 mm below the table
                            plane or encloses observed object points; keep confidence order
  <planner>-retreat-filter  first slide each candidate back along its own approach axis by
                            the smallest distance (<= --max-retreat) that clears the table,
                            then apply the same screening

Only the hand model, the table plane and the observed point cloud are used.

    python l10_eval/scripts/make_filtered_grasps.py --run l10_eval/results/<run> [--planner diffusion]
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import geomfilter, hand as H  # noqa: E402


def retreat_to_clear(geom, grasps, max_retreat, clearance=0.001):
    """Slide back along -approach until the lowest open-hand point is ``clearance`` above the table."""
    G = grasps.copy()
    pen = geom.table_penetration(G)
    a_z = G[:, 2, 2]  # z component of the approach axis; moving back by s raises the hand by -a_z * s
    need = np.where(pen > 0, (pen + clearance) / np.maximum(-a_z, 1e-6), 0.0)
    ok = (a_z < -0.2) & (need <= max_retreat)
    shift = np.where(ok, need, 0.0)
    G[:, :3, 3] -= shift[:, None] * G[:, :3, 2]
    return G, shift


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--planner", default="diffusion")
    ap.add_argument("--table-tol", type=float, default=0.005)
    ap.add_argument("--inside-margin", type=float, default=0.003)
    ap.add_argument("--max-inside", type=int, default=5)
    ap.add_argument("--max-retreat", type=float, default=0.03)
    ap.add_argument("--cloud-points", type=int, default=1500)
    a = ap.parse_args()
    hand = H.load_hand()
    geom = geomfilter.OpenHandGeometry(hand, n_dirs=48)
    stats = []
    for gf in sorted(glob.glob(os.path.join(a.run, "grasps", f"*_{a.planner}.npz"))):
        g = dict(np.load(gf))
        oid, seed, cond = str(g["object"]), int(g["seed"]), str(g["condition"])
        s = np.load(os.path.join(a.run, "scenes", f"{oid}_seed{seed}.npz"))
        cloud = s["pc_" + cond].astype(float)
        rng = np.random.default_rng(0)
        if len(cloud) > a.cloud_points:
            cloud = cloud[rng.choice(len(cloud), a.cloud_points, replace=False)]
        for variant in ("filter", "retreat-filter"):
            G = g["grasps"].astype(float)
            shift = np.zeros(len(G))
            if variant == "retreat-filter":
                G, shift = retreat_to_clear(geom, G, a.max_retreat)
            r = geomfilter.screen(geom, G, cloud, a.table_tol, a.inside_margin, a.max_inside)
            keep = np.nonzero(r["keep"])[0]
            out = dict(g)
            out["planner"] = f"{a.planner}-{variant}"
            for k in ("grasps", "confidence", "source", "pregrasp_qpos", "grasp_qpos", "squeeze_qpos"):
                out[k] = g[k][keep]
            out["grasps"] = G[keep]
            out["grasp_qpos"] = out["grasp_qpos"].copy()
            out["grasp_qpos"][:, :3] = G[keep, :3, 3]
            out["squeeze_qpos"] = out["squeeze_qpos"].copy()
            out["squeeze_qpos"][:, :3] = G[keep, :3, 3]
            out["pregrasp_qpos"] = out["pregrasp_qpos"].copy()
            out["pregrasp_qpos"][:, :3] = G[keep, :3, 3] - 0.10 * G[keep, :3, 2]
            out["original_rank"] = keep
            out["retreat_m"] = shift[keep]
            out["screen_table_pen"] = r["table_pen"][keep]
            out["screen_points_inside"] = r["points_inside"][keep]
            np.savez_compressed(gf.replace(f"_{a.planner}.npz", f"_{a.planner}-{variant}.npz"), **out)
            stats.append({"object": oid, "seed": seed, "condition": cond, "variant": variant, "generated": len(G),
                          "rejected_table": int((r["table_pen"] > a.table_tol).sum()),
                          "rejected_points": int((r["points_inside"] > a.max_inside).sum()),
                          "kept": int(len(keep)), "retreated": int((shift[keep] > 0).sum())})
        print(f"{oid:22s} seed={seed} {cond:6s} kept filter={stats[-2]['kept']:3d} retreat-filter={stats[-1]['kept']:3d} "
              f"(retreated {stats[-1]['retreated']})", flush=True)
    with open(os.path.join(a.run, f"filter_stats_{a.planner}.json"), "w") as f:
        json.dump({"params": vars(a), "stats": stats}, f, indent=1)


if __name__ == "__main__":
    main()
