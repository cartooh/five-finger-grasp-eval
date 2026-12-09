# SPDX-License-Identifier: Apache-2.0
"""Run a script of this folder with the part labels of the active objects file.

The part labels of an object are stored in its ``parts.npz`` when the object is prepared, so an
objects file selected with ``L10EVAL_OBJECTS`` would change ``handle_hole`` / ``rim_diameter`` but
not the labels.  This wrapper recomputes the labels of the stored part points in memory for the
objects whose part expressions differ from ``configs/objects.yaml`` (nothing is written to the
object folders) and then runs the given script unchanged:

    L10EVAL_OBJECTS=l10_eval/configs/objects_meshfit.yaml L10EVAL_GRIPPER=<gripper> MUJOCO_GL=egl \
        python l10_eval/scripts/meshfit_run.py run_eval.py --run <run> --top-k 400 --tag all ...

Only labels change: meshes, collision hulls, masses and scenes are the same, so the physics of a
trial is the same.  Worker processes inherit the patch (process start method ``fork``).
"""
from __future__ import annotations

import os
import runpy
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src"))
from l10eval import objects  # noqa: E402


def changed_objects(base: dict, act: dict) -> list:
    """Objects whose part expressions differ between two objects files."""
    return [k for k in act if k in base and (act[k].get("parts"), act[k]["default_part"]) != (base[k].get("parts"), base[k]["default_part"])]


def install() -> list:
    """Patch objects.load_prepared so that changed objects get labels from the active objects file."""
    import trimesh

    base, act = objects.load_config(objects.CONFIG), objects.load_config()
    todo = set(changed_objects(base, act))
    orig = objects.load_prepared

    def load_prepared(obj_id, cfg=None):
        obj = orig(obj_id, cfg)
        oid = obj_id.split("@")[0]
        if oid in todo:
            height = float(trimesh.load(os.path.join(obj["dir"], "visual.obj"), force="mesh").bounds[1, 2])
            labels, names = objects.label_points(np.asarray(obj["points"], float), act[oid], obj["meta"]["r_body"], height)
            obj["labels"], obj["label_names"] = labels, names
        return obj

    objects.load_prepared = load_prepared
    return sorted(todo)


if __name__ == "__main__":
    import multiprocessing as mp

    assert mp.get_start_method() == "fork", "the label patch needs the fork start method"
    print("part labels recomputed for:", ", ".join(install()) or "-", flush=True)
    script = os.path.join(HERE, sys.argv[1])
    sys.argv = [script] + sys.argv[2:]
    sys.path.insert(0, HERE)
    runpy.run_path(script, run_name="__main__")
