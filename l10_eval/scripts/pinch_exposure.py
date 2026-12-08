# SPDX-License-Identifier: Apache-2.0
"""How close to a flat surface can a thumb-index pinch get?

Samples thumb and index joints over their ranges (coupled joints follow), keeps poses
where the two fingertip pads face each other with a small gap, and measures how far the
pinch point (mid-point of the pads) lies inside the convex outline of the whole hand:
the smallest distance, over all directions, from the pinch point to the supporting plane
of the hand.  A part lying on a table can only be pinched if this "recess" is smaller
than the height of the part (plus the allowed table contact).

    python l10_eval/scripts/pinch_exposure.py --out l10_eval/results/<run>/assembly/pinch_exposure.json
"""
import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import geomfilter, hand as H, ik  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--samples", type=int, default=40000)
    ap.add_argument("--evaluate", type=int, default=400)
    ap.add_argument("--gap", nargs=2, type=float, default=[0.003, 0.012])
    a = ap.parse_args()
    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    rng = np.random.default_rng(0)
    js = ik.FINGER_JOINTS["thumb"] + ik.FINGER_JOINTS["index"]
    dirs = geomfilter._fibonacci(400)
    cands = []
    for _ in range(a.samples):
        q = dict(hand.config["open"])
        for j in js:
            lo, hi = hand.limits[j]
            if j == "thumb_cmc_pitch":
                hi = min(hi, hand.limits["thumb_mcp"][1] / 2.24)
            q[j] = float(rng.uniform(lo, hi))
        fk = kin.fk(np.eye(4), q)
        (pt, nt), (pf, nf) = fk["thumb"], fk["index"]
        d = pf - pt
        g = float(np.linalg.norm(d))
        if a.gap[0] <= g <= a.gap[1] and nt @ d / g > 0.7 and nf @ -d / g > 0.7:
            cands.append((q, 0.5 * (pt + pf), g))
    rows = []
    for rest in ("open", "curled"):
        for q, mid, g in cands[: a.evaluate]:
            q2 = dict(q)
            if rest == "curled":
                q2.update({"middle_mcp_pitch": 1.3, "ring_mcp_pitch": 1.3, "pinky_mcp_pitch": 1.3})
            geom = geomfilter.OpenHandGeometry(hand, q2, n_dirs=48)
            recess = (geom.all_vertices @ dirs.T).max(axis=0) - mid @ dirs.T
            rows.append({"rest": rest, "gap_mm": round(g * 1000, 1), "recess_mm": round(float(recess.min()) * 1000, 1),
                         "joints": {j: round(q2[j], 3) for j in js}})
    out = {"samples": a.samples, "opposed_poses": len(cands), "evaluated_per_rest": min(len(cands), a.evaluate)}
    for rest in ("open", "curled"):
        r = [x["recess_mm"] for x in rows if x["rest"] == rest]
        out[rest] = {"min_recess_mm": min(r), "median_recess_mm": float(np.median(r)), "best": min((x for x in rows if x["rest"] == rest), key=lambda x: x["recess_mm"])} if r else None
    cl = dict(hand.config["open"], **hand.config["close"])
    fk = kin.fk(np.eye(4), cl)
    mid = 0.5 * (fk["thumb"][0] + fk["index"][0])
    geom = geomfilter.OpenHandGeometry(hand, cl, n_dirs=48)
    out["config_close_pose_recess_mm"] = round(float(((geom.all_vertices @ dirs.T).max(axis=0) - mid @ dirs.T).min()) * 1000, 1)
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps({k: v for k, v in out.items()}, indent=1)[:1500])


if __name__ == "__main__":
    main()
