# SPDX-License-Identifier: Apache-2.0
"""Pose search and example replay for a subset of objects with the seeds of the existing runs.

``grasp_search.py`` draws the seed of a cell from its position in the list of all cells, so
calling it with ``--objects`` would give other seeds than the full run.  This driver calls the
functions of grasp_search.py (run_cell, run_cell_round2, cells, round2_cells; nothing is
re-implemented) with the seeds the cells had in

    results/2026-12-09_coverage/search_<hand>.json           round 1, --seed 0
    results/2026-12-09_coverage/round2/search_<hand>.json    round 2, --seed 2
    results/2026-12-09_coverage/round3/search_<hand>.json    round 3, --seed 3 (power cells)

Round 2 searches the round-1 cells of --first without a strict success.  A cell that was also
selected in the existing round 2 keeps its seed; a cell that is selected only now gets the next
free position after the existing list (written to the params file).

    python l10_eval/scripts/meshfit_run.py meshfit_search.py --hand v6 --round 1 --objects mug teapot --out <dir>
    python l10_eval/scripts/meshfit_run.py meshfit_search.py --hand v6 --round 2 --objects mug teapot --first <dir>/search_v6.json --out <dir>/round2
    python l10_eval/scripts/meshfit_run.py meshfit_search.py --hand v6 --replay --objects mug teapot --out <dir>

Round 3 searches the power cells of --coverage (a coverage_<hand>.csv) that are not 'feasible',
after the geometric pre-check of grasp_search.py; seeds by the position in the existing round-3
cell list (round3/geometry_<hand>.json), new cells appended.

    python l10_eval/scripts/meshfit_run.py meshfit_search.py --hand v6 --round 3 --objects mug teapot --coverage <csv> --out <dir>/round3

--replay: every stored example pose of the searches in --replay-dir (default: the existing
searches) is simulated once (same trial parameters as grasp_search.render) and classified with
the active objects file; --replay-tag is added to the output file name.
--only CELL ...: restrict to cells "object:placement:part:type" (used to check the driver
against the existing records with the default objects file).
"""
from __future__ import annotations

import argparse
import collections
import json
import multiprocessing as mp
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
L10 = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "..", "src"))
sys.path.insert(0, HERE)
import grasp_search as gs  # noqa: E402
from l10eval import hand as H, objects, scene, taxonomy, trial  # noqa: E402

COV = os.path.join(L10, "results", "2026-12-09_coverage")
SEED1, SEED2, SEED3 = 0, 2, 3


def replay_one(job):
    src, r = job
    c = gs.context(r["object"], r["placement"])
    e = r["example_pose"]
    T = np.array(e["T"], dtype=float)
    tp = trial.TrialParams(open_cfg=e["open_cfg"], flex_joints=tuple(e["flex"]), hook=e["hook"], approach_dir=tuple(e["approach"]), pregrasp_dist=0.06)
    res = c["sim"].run(T, c["pos"], c["quat"], tp)
    hf, hp = taxonomy.holding(res)
    typ = taxonomy.classify(hf, hp, res.get("joint_pos_at_grasp"), gs._S["kin"], gs._S["cfg"][r["object"]], T, c["pos"], c["Ro"])
    keep = ("outcome", "success", "shake_ok", "tilt_ok", "lift_dz_mm", "max_dz_mm", "tilt_deg", "shake_tilt_deg", "fingers_in_contact", "fingers_holding",
            "finger_forces_N", "joint_pos_at_grasp", "contact_parts", "holding_parts")
    return dict(source=src, object=r["object"], placement=r["placement"], part=r["part"], type=r["type"], stored_strict=bool(e.get("strict")),
                replay_type=typ, replay_part=taxonomy.part_label(hp), **{k: res.get(k) for k in keep})


def collect(recs, by, rec, b):
    recs.append(rec)
    for (part, typ, fld), n in b.items():
        by.setdefault((rec["object"], rec["placement"], part, typ), collections.Counter())[fld] += n


def dump(path, recs, by, source):
    out = list(recs)
    for (o, p, part, typ), n in by.items():
        out.append(dict(object=o, placement=p, part=part, type=typ, source=source, n_tried=0, n_static_ok=0, n_sim=0, n_lift=n["n_success"],
                        n_success=n["n_success"], n_shake=n["n_shake"], n_tilt_ok=n["n_tilt_ok"], n_strict=n["n_strict"], example="", example_pose=None))
    out.sort(key=lambda r: (r["object"], r["placement"], r["part"], r["type"], r["source"]))
    json.dump(out, open(path + ".tmp", "w"), indent=0)
    os.replace(path + ".tmp", path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--objects", nargs="+", required=True)
    ap.add_argument("--round", type=int, default=1, choices=[1, 2, 3])
    ap.add_argument("--coverage", default=None, help="round 3: coverage_<hand>.csv whose power cells without a 'feasible' verdict are searched")
    ap.add_argument("--replay-dir", default=COV)
    ap.add_argument("--replay-tag", default="")
    ap.add_argument("--first", default=None, help="round 2: round-1 result whose cells without a strict success are searched")
    ap.add_argument("--replay", action="store_true")
    ap.add_argument("--only", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=1)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    cfg_name = os.path.splitext(os.path.basename(os.environ.get("L10EVAL_OBJECTS") or objects.CONFIG))[0]
    only = None if a.only is None else {tuple(c.split(":")) for c in a.only}

    if a.replay:
        jobs = []
        for src, p in (("round1", "search_{}.json"), ("round2", "round2/search_{}.json"), ("round3", "round3/search_{}.json")):
            if not os.path.exists(os.path.join(a.replay_dir, p.format(a.hand))):
                continue
            for r in json.load(open(os.path.join(a.replay_dir, p.format(a.hand)))):
                if r.get("example_pose") and r["object"] in a.objects:
                    jobs.append((src, r))
        with mp.Pool(a.workers, initializer=gs._init, initargs=(a.hand,)) as pool:
            res = pool.map(replay_one, jobs, chunksize=1)
        json.dump(res, open(os.path.join(a.out, f"replay_{a.hand}_{cfg_name}{a.replay_tag}.json"), "w"), indent=0)
        print(len(res), "examples replayed;", sum(r["success"] for r in res), "lift")
        return

    pl = scene.load_placements()
    out_path = os.path.join(a.out, f"search_{a.hand}.json")
    params = {"N_SAMPLE": gs.N_SAMPLE, "N_SIM": gs.N_SIM, "gripper": H.GRIPPER_NAME, "objects_file": cfg_name, "objects": a.objects}
    if a.round == 1:
        # positions in the cell list of the full run (objects.yaml); the cell list of the active file has the same part names
        index = {c: i for i, c in enumerate(gs.cells(objects.load_config(objects.CONFIG), list(pl), pl))}
        todo = [c for c in gs.cells(objects.load_config(), a.objects, {o: pl[o] for o in a.objects}) if only is None or c in only]
        jobs = [c + (SEED1 * 100003 + index[c],) for c in todo]
        fn, source = gs.run_cell, "pose search (by-product of other cells)"
        params.update(seed=SEED1, cells=len(jobs), seed_position="position of the cell in the full cell list of the existing round 1")
    elif a.round == 3:
        import csv

        orig = [(g["object"], g["placement"], g["part"], "power") for g in json.load(open(os.path.join(COV, "round3", f"geometry_{a.hand}.json")))["cells"]]
        index = {c: i for i, c in enumerate(orig)}
        with open(a.coverage, newline="") as f:
            todo = [(r["object"], r["placement"], r["part"], "power") for r in csv.DictReader(f)
                    if r["type"] == "power" and r["verdict"] != "feasible" and r["object"] in a.objects]
        todo = [c for c in todo if only is None or c in only]
        new = [c for c in todo if c not in index]
        for k, c in enumerate(sorted(new)):
            index[c] = len(orig) + k
        with mp.Pool(a.workers, initializer=gs._init, initargs=(a.hand,)) as pool:
            geo = pool.map(gs.geometry_cell, todo, chunksize=1)
            json.dump({"hand": pool.apply(gs.hand_geometry), "cells": geo}, open(os.path.join(a.out, f"geometry_{a.hand}.json"), "w"), indent=1)
        excl = {(g["object"], g["placement"], g["part"]): g["excluded"] for g in geo if g["excluded"]}
        jobs = [c + (SEED3 * 100003 + 70000 + index[c],) for c in todo if c[:3] not in excl]
        fn, source = gs.run_cell_round3, "pose search, round 3 (by-product of other cells)"
        params.update(seed=SEED3, sampler="round 3", sampler_params=gs.R3, cells_selected=len(todo), cells=len(jobs),
                      cells_excluded_by_geometry={":".join(k): v for k, v in excl.items()}, cells_not_in_existing_round3={":".join(c): index[c] for c in new},
                      seed_position="position of the cell in the cell list of the existing round 3; new cells are appended")
    else:
        orig = gs.round2_cells(json.load(open(os.path.join(COV, f"search_{a.hand}.json"))))
        index = {c: i for i, c in enumerate(orig)}
        todo = [c for c in gs.round2_cells(json.load(open(a.first)), None, a.objects) if only is None or c in only]
        new = [c for c in todo if c not in index]
        for k, c in enumerate(sorted(new)):
            index[c] = len(orig) + k
        jobs = [c + (SEED2 * 100003 + 50000 + index[c],) for c in todo]
        fn, source = gs.run_cell_round2, "pose search, round 2 (by-product of other cells)"
        params.update(seed=SEED2, sampler="round 2", sampler_params=gs.R2, cells=len(jobs), cells_not_in_existing_round2={":".join(c): index[c] for c in new},
                      seed_position="position of the cell in the cell list of the existing round 2; new cells are appended")
    recs, by = [], {}
    with mp.Pool(a.workers, initializer=gs._init, initargs=(a.hand,)) as pool:
        for k, (rec, b) in enumerate(pool.imap(fn, jobs, chunksize=1)):
            collect(recs, by, rec, b)
            print(f"[{k + 1}/{len(jobs)}] {rec['object']}@{rec['placement']} {rec['part']} {rec['type']}: tried {rec['n_tried']} static-ok {rec['n_static_ok']} "
                  f"sim {rec['n_sim']} lift {rec['n_lift']} conform {rec['n_success']} strict {rec['n_strict']}", flush=True)
            dump(out_path, recs, by, source)
            params["cells_done"] = len(recs)
            json.dump(params, open(os.path.join(a.out, f"search_{a.hand}_params.json"), "w"), indent=1)
    dump(out_path, recs, by, source)


if __name__ == "__main__":
    main()
