# SPDX-License-Identifier: Apache-2.0
"""Create the evaluation scenes: object rest pose + point clouds (full / single view).

One file per (object, seed): ``<out>/<object>_seed<k>.npz``.  The object yaw is drawn
from the seed; the camera is fixed, so each seed shows a different side of the object.

    MUJOCO_GL=egl python l10_eval/scripts/make_scenes.py --out l10_eval/results/<run>/scenes --seeds 0 1 2
"""
import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import objects, pointcloud, scene  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--objects", nargs="*", default=None)
    ap.add_argument("--seeds", nargs="*", type=int, default=[0])
    ap.add_argument("--figure", default=None)
    ap.add_argument("--extra-placements", action="store_true", help="make scenes for the non-default placements of configs/placements.yaml")
    a = ap.parse_args()
    cfg = objects.load_config()
    ids = a.objects or list(cfg)
    if a.extra_placements:  # "<object>@<placement>" for every non-default placement
        pl = scene.load_placements()
        ids = [f"{o}@{n}" for o in (a.objects or list(pl)) for n in list(pl.get(o, {}))[1:]]
    os.makedirs(a.out, exist_ok=True)
    sp = scene.SimParams()
    rows = []
    for oid in ids:
        obj = objects.load_prepared(oid, cfg)
        for seed in a.seeds:
            rng = np.random.default_rng([seed, abs(hash(oid)) % 10**6] if False else seed * 1000 + ids.index(oid))
            yaw = float(rng.uniform(-np.pi, np.pi))
            pos, quat, stable, pname = scene.settle_placement(obj, sp, oid, oid.split("@")[1] if "@" in oid else None, yaw=yaw)
            if not stable:
                print(f"{oid}: placement does not rest stably, skipped")
                continue
            full = pointcloud.full_cloud(obj, pos, quat, seed=seed)
            single, cam = pointcloud.single_view_cloud(obj, pos, quat, sp, return_camera=True)
            np.savez_compressed(
                os.path.join(a.out, f"{oid}_seed{seed}.npz"), object=oid, seed=seed, yaw=yaw, placement=pname,
                obj_pos=pos, obj_quat=quat, pc_full=full, pc_single=single, camera=json.dumps(cam),
            )
            rows.append((oid, seed, yaw, len(full), len(single)))
            print(f"{oid:22s} seed={seed} yaw={np.degrees(yaw):7.1f} deg full={len(full)} single={len(single)} pts")
    if a.figure:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(2, len(ids), figsize=(2.4 * len(ids), 5), squeeze=False)
        for k, oid in enumerate(ids):
            s = np.load(os.path.join(a.out, f"{oid}_seed{a.seeds[0]}.npz"))
            for row, key in enumerate(("pc_full", "pc_single")):
                P = s[key][:: max(1, len(s[key]) // 3000)] * 1000
                ax[row, k].scatter(P[:, 0], P[:, 1], s=0.4, c=P[:, 2], cmap="viridis")
                ax[row, k].set_aspect("equal")
                ax[row, k].set_title(f"{oid}\n{key} top view [mm]", fontsize=7)
                ax[row, k].tick_params(labelsize=6)
        plt.tight_layout()
        plt.savefig(a.figure, dpi=70)


if __name__ == "__main__":
    main()
