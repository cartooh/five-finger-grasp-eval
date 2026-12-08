# SPDX-License-Identifier: Apache-2.0
"""Simulate the top-K grasp candidates of every grasp file (simulation environment).

    python l10_eval/scripts/run_eval.py --run l10_eval/results/<run> [--top-k 100] [--tag base]
           [--friction 0.6] [--grasp-torque 0.6] [--mass-scale 1.0] [--only <substring>]

Reads  <run>/scenes/*.npz and <run>/grasps/*.npz
Writes <run>/trials/<object>_seed<k>_<condition>_<planner>__<tag>_<commit>.json
"""
from __future__ import annotations

import argparse
import glob
import json
import multiprocessing as mp
import os
import subprocess
import sys
import time

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import describe, hand as H, objects, scene, trial  # noqa: E402

_STATE = {}


def _init(sim_kwargs, trial_kwargs):
    _STATE["hand"] = H.load_hand()
    hp = H.HandParams(**sim_kwargs.pop("hand", {}))
    _STATE["sp"] = scene.SimParams(hand=hp, **sim_kwargs)
    _STATE["tp"] = trial.TrialParams(**trial_kwargs)
    _STATE["sims"] = {}
    _STATE["cfg"] = objects.load_config()


def _work(task):
    oid, obj_pose, T, rank, conf, src = task
    if oid not in _STATE["sims"]:
        obj = objects.load_prepared(oid, _STATE["cfg"])
        _STATE["sims"][oid] = trial.GraspSim(obj, _STATE["hand"], _STATE["sp"])
    sim = _STATE["sims"][oid]
    pos, quat = np.array(obj_pose[:3]), np.array(obj_pose[3:])
    r = {"rank": rank, "confidence": round(float(conf), 5), "source": src}
    r.update(describe.describe(T, _STATE["hand"], sim.obj, pos, quat, sim.part_tree))
    try:
        r.update(sim.run(np.array(T), pos, quat, _STATE["tp"]))
    except Exception as e:  # keep the batch alive, but make the failure visible
        r.update({"outcome": "sim_error", "success": False, "detail": repr(e)[:200]})
    r["finger_class"] = describe.finger_class(r.get("fingers_in_contact", []))
    return r


def git_commit():
    try:
        root = os.path.dirname(os.path.abspath(__file__))
        h = subprocess.check_output(["git", "-C", root, "rev-parse", "--short", "HEAD"], text=True).strip()
        dirty = subprocess.check_output(["git", "-C", root, "status", "--porcelain", "--", "l10_eval/src", "l10_eval/scripts", "assets/x_grippers/linkerhand_l10"], text=True).strip()
        return h + ("-dirty" if dirty else "")
    except Exception:
        return "nogit"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--grasps-dir", default=None, help="default: <run>/grasps")
    ap.add_argument("--top-k", type=int, default=100)
    ap.add_argument("--tag", default="base")
    ap.add_argument("--only", default=None, help="substring filter on grasp file names")
    ap.add_argument("--friction", type=float, default=None)
    ap.add_argument("--grasp-torque", type=float, default=None)
    ap.add_argument("--mass-scale", type=float, default=None)
    ap.add_argument("--fingers", default=None,
                    help="comma list of fingers that close (others stay open), e.g. thumb,index for a pinch")
    ap.add_argument("--close-mode", default=None, choices=["force_limit", "contact_stop"])
    ap.add_argument("--seeds", nargs="*", type=int, default=None)
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 2))
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args()

    sim_kwargs, trial_kwargs = {}, {}
    if a.friction is not None:
        sim_kwargs["friction"] = a.friction
    if a.mass_scale is not None:
        sim_kwargs["mass_scale"] = a.mass_scale
    if a.grasp_torque is not None:
        trial_kwargs["grasp_torque"] = a.grasp_torque
    if a.fingers:
        fl = a.fingers.split(",")
        trial_kwargs["flex_joints"] = tuple(j for j in trial.FLEX_JOINTS if any(j.startswith(f) for f in fl))
    if a.close_mode:
        trial_kwargs["close_mode"] = a.close_mode
    commit = git_commit()
    out_dir = os.path.join(a.run, "trials")
    os.makedirs(out_dir, exist_ok=True)
    sp = scene.SimParams(**sim_kwargs)
    tp = trial.TrialParams(**trial_kwargs)
    params = {"sim": {k: (v.__dict__ if k == "hand" else v) for k, v in sp.__dict__.items()},
              "trial": trial.trial_params_dict(tp), "top_k": a.top_k, "tag": a.tag, "commit": commit}
    with open(os.path.join(a.run, f"params_{a.tag}.json"), "w") as f:
        json.dump(params, f, indent=1, default=list)

    files = sorted(glob.glob(os.path.join(a.grasps_dir or os.path.join(a.run, "grasps"), "*.npz")))
    if a.only:
        files = [f for f in files if a.only in os.path.basename(f)]
    if a.seeds is not None:
        files = [f for f in files if any(f"_seed{k}_" in os.path.basename(f) for k in a.seeds)]
    t0 = time.time()
    with mp.Pool(a.workers, initializer=_init, initargs=(dict(sim_kwargs), dict(trial_kwargs))) as pool:
        for path in files:
            stem = os.path.basename(path)[:-4]
            existing = glob.glob(os.path.join(out_dir, f"{stem}__{a.tag}_*.json"))
            if existing and not a.force:
                continue
            g = np.load(path)
            oid = str(g["object"])
            k = min(a.top_k, len(g["grasps"]))
            tasks = [(oid, g["obj_pose"].tolist(), g["grasps"][i].tolist(), i, g["confidence"][i], str(g["source"][i]))
                     for i in range(k)]
            res = pool.map(_work, tasks, chunksize=4)
            for e in existing:
                os.remove(e)
            out = os.path.join(out_dir, f"{stem}__{a.tag}_{commit}.json")
            with open(out, "w") as f:
                json.dump({"object": oid, "seed": int(g["seed"]), "condition": str(g["condition"]),
                           "planner": str(g["planner"]), "tag": a.tag, "commit": commit, "params": params,
                           "n_candidates": int(len(g["grasps"])), "trials": res}, f)
            oc = {}
            for r in res:
                oc[r["outcome"]] = oc.get(r["outcome"], 0) + 1
            print(f"{stem:55s} top{k}: {oc}  [{time.time() - t0:.0f}s]", flush=True)


if __name__ == "__main__":
    main()
