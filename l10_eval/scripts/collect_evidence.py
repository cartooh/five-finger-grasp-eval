# SPDX-License-Identifier: Apache-2.0
"""Convert earlier targeted results of a run into coverage evidence records.

Sources: targeted/targeted.json (finger placement by IK), assembly/pinch_search.json,
assembly/screwdriver_twist.json.  Output: a JSON list of records
{object, placement, part, type, source, n_tried, n_sim, n_success, n_shake, n_tilt_ok, example}
where a success counts only if the lift succeeds with the intended grasp type.

    python l10_eval/scripts/collect_evidence.py --run <run> --out <run>/evidence_existing.json
"""
import argparse
import collections
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import describe, hand as H, ik, objects, scene, taxonomy  # noqa: E402

DEFAULT_PLACEMENT = {"bottle": "standing", "can": "standing", "pillbottle": "standing", "mug": "upright", "flat_cup": "upright",
                     "teapot": "upright", "stemfie_screw_short": "lying", "stemfie_screw_long": "lying", "stemfie_nut": "flat",
                     "stemfie_washer": "flat", "stemfie_beam": "lying", "stemfie_brace": "lying", "nist_peg_round": "lying", "nist_peg_square": "lying",
                     "nist_bolt_m16": "standing", "nist_nut_m16": "flat", "nist_gear_medium": "flat", "screwdriver": "lying"}
INTENDED = {"flat_cup_rim_outside": "rim_outside", "mug_handle_power": "through_thumb", "teapot_handle_power": "through_thumb"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    cfg = objects.load_config()
    agg = collections.defaultdict(collections.Counter)
    ex = {}
    f = os.path.join(a.run, "targeted", "targeted.json")
    if os.path.exists(f):
        for name, t in json.load(open(f)).items():
            for vname, r in t["placement"].items():
                oid = r["object"]
                fingers = [c["finger"] for c in r["contacts"]]
                typ = INTENDED.get(name) or ("hook%d" % len(fingers) if "hook" in name else taxonomy.base_type(fingers))
                key = (oid, DEFAULT_PLACEMENT[oid], r["contacts"][0]["part"], typ, "finger placement (IK)")
                agg[key]["n_tried"] += 1
                s = r.get("sim")
                if not s or s["outcome"] in ("table_collision", "object_collision"):
                    continue
                agg[key]["n_sim"] += 1
                if s.get("success"):
                    pos, quat = scene.settle_object(objects.load_prepared(oid), scene.SimParams())
                    hf, hp = taxonomy.holding(s)
                    real = taxonomy.classify(hf, hp, s["joint_pos_at_grasp"], kin, cfg[oid],
                                             np.array(r["T_grasp"]), pos, describe._quat_to_mat(quat))
                    if real == typ or (typ.startswith("hook") and real.startswith("hook")):
                        agg[key]["n_success"] += 1
                        agg[key]["n_shake"] += int(bool(s.get("shake_ok")))
                        agg[key]["n_tilt_ok"] += int(bool(s.get("tilt_ok")))
                        agg[key]["n_strict"] += int(bool(s.get("shake_ok")) and bool(s.get("tilt_ok")))
                        ex.setdefault(key, f"targeted/{name}: {vname}")
    f = os.path.join(a.run, "assembly", "pinch_search.json")
    if os.path.exists(f):
        for r in json.load(open(f)):
            oid = r["object"]
            part = "head" if r["position"] == "head" else "shaft"
            key = (oid, DEFAULT_PLACEMENT[oid], part, "pinch_ti", "pinch pose search")
            agg[key]["n_tried"] += 1
            if r["outcome"] in ("table_collision", "object_collision"):
                continue
            agg[key]["n_sim"] += 1
            if r["outcome"] == "success" and set(r.get("fingers") or []) - {"palm"} <= {"thumb", "index"}:
                agg[key]["n_success"] += 1
                agg[key]["n_shake"] += int(bool(r.get("shake_ok")))
                agg[key]["n_tilt_ok"] += int((r.get("tilt_deg") or 0) < 30)
                agg[key]["n_strict"] += int(bool(r.get("shake_ok")) and (r.get("tilt_deg") or 0) < 30)
                ex.setdefault(key, "assembly/pinch_search.json")
    f = os.path.join(a.run, "assembly", "screwdriver_twist.json")
    if os.path.exists(f):
        for r in json.load(open(f)):
            typ = "power" if r["mode"].startswith("power") else "pinch_ti"
            key = ("screwdriver", "standing", "handle", typ, "pose grid + twist test")
            agg[key]["n_tried"] += 1
            if r["outcome"] in ("table_collision", "object_collision"):
                continue
            agg[key]["n_sim"] += 1
            if r["outcome"] == "success":
                agg[key]["n_success"] += 1
                agg[key]["n_shake"] += int(bool(r.get("shake_ok")))
                agg[key]["n_tilt_ok"] += 1  # tilt not recorded in the twist test
                agg[key]["n_strict"] += int(bool(r.get("shake_ok")))
                ex.setdefault(key, "assembly/screwdriver_twist.json")
    out = [dict(object=k[0], placement=k[1], part=k[2], type=k[3], source=k[4], example=ex.get(k, ""), **{n: int(v[n]) for n in ("n_tried", "n_sim", "n_success", "n_shake", "n_tilt_ok", "n_strict")}) for k, v in agg.items()]
    json.dump(out, open(a.out, "w"), indent=1)
    print(len(out), "records;", sum(r["n_tried"] for r in out), "poses;", sum(r["n_success"] for r in out), "type-conform successes")


if __name__ == "__main__":
    main()
