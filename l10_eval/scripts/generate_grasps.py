# SPDX-License-Identifier: Apache-2.0
"""Generate GraspGenX grasp candidates for the evaluation scenes (GraspGenX environment).

Reads the scene files written by ``make_scenes.py`` and writes, per
(object, seed, point-cloud condition, planner), one ``.npz`` with all candidates
sorted by discriminator confidence:

    grasps      (N, 4, 4)  grasp-frame pose in the world frame (GraspGenX output)
    confidence  (N,)
    source      (N,)       "diffusion" or "obb"
  DexGraspBench-style fields (root = xyz + wxyz quaternion of the grasp frame, then
  the 10 actuated joints in ``joint_names`` order):
    obj_pose (7,), obj_scale, pregrasp_qpos (N, 17), grasp_qpos (N, 17), squeeze_qpos (N, 17)
  GraspGenX predicts only the 6-DOF pose, so pregrasp/grasp carry the open joint
  configuration and squeeze the joint limits; the simulator closes with contact stop.

    uv run python l10_eval/scripts/generate_grasps.py --scenes <run>/scenes --out <run>/grasps \
        --conditions full single --planners diffusion --num-grasps 200
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

import numpy as np
import torch

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO_ROOT)

from graspgenx._setup_dependencies import get_checkpoints_version_dir  # noqa: E402
from graspgenx.grasp_server import GraspGenXSampler  # noqa: E402
from graspgenx.samplers.graspmoe import run_graspmoe  # noqa: E402
from graspgenx.utils.checkpoint_io import load_model_cfg  # noqa: E402

PREGRASP_DIST = 0.10
PLANNERS = {
    # name: (use OBB branch, obb_density)
    "diffusion": (False, None),
    "moe_sparse": (True, "sparse"),
    "moe_dense": (True, "dense"),
    "moe_topandside": (True, "dense-topandside"),
}


def mat_to_wxyz(R):
    from scipy.spatial.transform import Rotation

    q = Rotation.from_matrix(R).as_quat()  # xyzw
    return np.concatenate([q[..., 3:4], q[..., :3]], axis=-1)


def diffusion(pc, sampler, n):
    g, c = GraspGenXSampler.run_inference(
        pc, sampler, grasp_threshold=-1.0, num_grasps=n, topk_num_grasps=n, min_grasps=n, max_tries=4
    )
    g, c = g.cpu().numpy().astype(np.float64), c.cpu().numpy().astype(np.float64)
    order = np.argsort(-c)[:n]
    return g[order], c[order]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenes", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--gripper", default="linkerhand_l10")
    ap.add_argument("--conditions", nargs="*", default=["full", "single"])
    ap.add_argument("--planners", nargs="*", default=["diffusion"], choices=list(PLANNERS))
    ap.add_argument("--num-grasps", type=int, default=200)
    ap.add_argument("--objects", nargs="*", default=None)
    ap.add_argument("--torch-seed", type=int, default=0)
    ap.add_argument("--sweep-volume", default=None,
                    help="JSON overriding sweep_volume keys (extents/offset/extents2/offset2) for ablations")
    a = ap.parse_args()

    ckpt = str(get_checkpoints_version_dir())
    cfg = load_model_cfg(os.path.join(ckpt, "gen"), os.path.join(ckpt, "dis"))
    sampler = GraspGenXSampler(cfg, a.gripper, assets_dir=os.path.join(REPO_ROOT, "assets"))
    if a.sweep_volume:
        sv = json.loads(a.sweep_volume)
        g = sampler.gripper
        if "extents" in sv or "offset" in sv:
            g.sweep_volume = np.concatenate([sv.get("extents", g.sweep_volume[:3]), sv.get("offset", g.sweep_volume[3:])])
        if "extents2" in sv or "offset2" in sv:
            g.sweep_volume_mid = np.concatenate([sv.get("extents2", g.sweep_volume_mid[:3]), sv.get("offset2", g.sweep_volume_mid[3:])])
        if "depth" in sv:
            g.depth = float(sv["depth"])
        sampler._gripper_input_cache = {}
    with open(os.path.join(REPO_ROOT, "assets", "x_grippers", a.gripper, "config.json")) as f:
        gcfg = json.load(f)
    joint_names = list(gcfg["open"])
    q_open = np.array([gcfg["open"][j] for j in joint_names])
    os.makedirs(a.out, exist_ok=True)

    for path in sorted(glob.glob(os.path.join(a.scenes, "*.npz"))):
        s = np.load(path)
        oid, seed = str(s["object"]), int(s["seed"])
        if a.objects and oid not in a.objects:
            continue
        for cond in a.conditions:
            pc = s["pc_full" if cond == "full" else "pc_single"].astype(np.float32)
            for planner in a.planners:
                torch.manual_seed(a.torch_seed + seed)
                np.random.seed(a.torch_seed + seed)
                use_obb, density = PLANNERS[planner]
                if not use_obb:
                    grasps, conf = diffusion(pc, sampler, a.num_grasps)
                    src = np.array(["diffusion"] * len(grasps))
                else:
                    r = run_graspmoe(pc, sampler, grasp_threshold=-1.0, num_grasps=a.num_grasps,
                                     topk_num_grasps=-1, obb_density=density)
                    grasps = np.concatenate([r["grasps_diff"], r["grasps_obb"]]).astype(np.float64)
                    conf = np.concatenate([r["scores_diff"], r["scores_obb"]]).astype(np.float64)
                    src = np.array(["diffusion"] * len(r["grasps_diff"]) + ["obb"] * len(r["grasps_obb"]))
                    order = np.argsort(-conf)
                    grasps, conf, src = grasps[order], conf[order], src[order]
                grasps[:, 3, :] = [0, 0, 0, 1]
                quat = mat_to_wxyz(grasps[:, :3, :3])
                pos = grasps[:, :3, 3]
                pre = pos - PREGRASP_DIST * grasps[:, :3, 2]
                n = len(grasps)
                q_o = np.tile(q_open, (n, 1))
                out = os.path.join(a.out, f"{oid}_seed{seed}_{cond}_{planner}.npz")
                np.savez_compressed(
                    out, object=oid, seed=seed, condition=cond, planner=planner, gripper=a.gripper,
                    grasps=grasps, confidence=conf, source=src, joint_names=np.array(joint_names),
                    obj_pose=np.concatenate([s["obj_pos"], s["obj_quat"]]), obj_scale=1.0,
                    pregrasp_qpos=np.concatenate([pre, quat, q_o], axis=1),
                    grasp_qpos=np.concatenate([pos, quat, q_o], axis=1),
                    squeeze_qpos=np.concatenate([pos, quat, np.tile(np.array([gcfg["close"][j] for j in joint_names]), (n, 1))], axis=1),
                    sweep_volume=np.concatenate([sampler.gripper.sweep_volume, sampler.gripper.sweep_volume_mid]),
                )
                print(f"{oid:22s} seed={seed} {cond:6s} {planner:15s} n={n:4d} "
                      f"conf {conf.max():.3f}..{conf.min():.3f} obb={int((src == 'obb').sum())}")


if __name__ == "__main__":
    main()
