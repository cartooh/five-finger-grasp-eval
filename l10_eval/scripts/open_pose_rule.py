# SPDX-License-Identifier: Apache-2.0
"""Apply the automatic open-pose rule of ``build_l10_gripper_config.py --hand l20lite`` to either hand.

The rule (copied from the l20lite branch of that script, not changed):
  thumb yaw at its upper limit; thumb roll scanned over 21 equally spaced values of its joint range;
  for every roll, the smallest distance between the thumb tip and the middle of the index and middle
  tips over a 40 x 60 grid of (thumb pitch, finger pitch) within the flex limits (``find_close_pose``);
  the roll with the smallest such distance is selected.

This script only reports the curve and the selected value; it writes no gripper folder.  Build the
variant afterwards with ``build_l10_gripper_config.py --thumb-roll <value> --name <name>``.

    python l10_eval/scripts/open_pose_rule.py --hand l10v6 --json <out.json> [--extra -0.4 -0.55 -0.25]
"""
import argparse
import json
import os
import sys
import xml.etree.ElementTree as ET

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_l10_gripper_config as B  # noqa: E402

URDF = {"l10v6": B.SRC_URDF, "l20lite": "ext/linkerhand-urdf/L20lite/right/linkerhand_l20lite_right.urdf"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True, choices=list(URDF))
    ap.add_argument("--points", type=int, default=21, help="grid points over the roll range (the rule uses 21)")
    ap.add_argument("--extra", nargs="*", type=float, default=[], help="more roll values to evaluate (not used for the selection)")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()
    path = os.path.join(B.REPO_ROOT, URDF[a.hand])
    lim, mim = {}, {}
    for j in ET.parse(path).getroot().findall("joint"):
        if j.find("limit") is not None:
            lim[j.get("name")] = (float(j.find("limit").get("lower")), float(j.find("limit").get("upper")))
        if j.find("mimic") is not None:
            mim[j.get("name")] = (j.find("mimic").get("joint"), float(j.find("mimic").get("multiplier")))
    if a.hand == "l20lite":  # same flex limits as the build script uses for this hand

        def flex_limit(joint):
            return min([lim[joint][1]] + [lim[m][1] / k for m, (p_, k) in mim.items() if p_ == joint and k > 0])

        B.THUMB_PITCH_LIMIT = flex_limit("thumb_cmc_pitch")
        B.FINGER_PITCH_LIMIT = min(flex_limit(j) for j in B.FINGER_JOINTS)
    robot = B.load(path)
    lo, hi = lim["thumb_cmc_roll"]
    yaw = lim["thumb_cmc_yaw"][1]

    def evaluate(roll):
        B.OPEN = dict(B.OPEN, thumb_cmc_roll=float(roll), thumb_cmc_yaw=yaw)
        d, tp, fp = B.find_close_pose(robot, B.canonical_frame(robot))
        return {"roll": float(roll), "distance_mm": 1000 * d, "thumb_pitch": tp, "finger_pitch": fp,
                "thumb_at_limit": bool(tp >= B.THUMB_PITCH_LIMIT - 1e-9), "fingers_at_limit": bool(fp >= B.FINGER_PITCH_LIMIT - 1e-9)}

    grid = [evaluate(r) for r in np.linspace(lo, hi, a.points)]
    best = None
    for g in grid:  # first strict minimum, as in the build script
        if best is None or g["distance_mm"] < best["distance_mm"]:
            best = g
    extra = [evaluate(r) for r in a.extra if lo <= r <= hi]
    out = {"hand": a.hand, "roll_range": [lo, hi], "thumb_yaw": yaw, "grid_points": a.points,
           "thumb_pitch_limit": B.THUMB_PITCH_LIMIT, "finger_pitch_limit": B.FINGER_PITCH_LIMIT,
           "selected_roll": round(best["roll"], 4), "selected_distance_mm": best["distance_mm"], "grid": grid, "extra": extra}
    print(f"{a.hand}: roll range {lo}..{hi}, yaw {yaw}, flex limits thumb {B.THUMB_PITCH_LIMIT:.4f} fingers {B.FINGER_PITCH_LIMIT:.4f}")
    print("| roll [rad] | tip distance [mm] | thumb pitch | finger pitch | at flex limit |\n|---|---|---|---|---|")
    for g in grid + extra:
        lims = "/".join(n for n, f in (("thumb", g["thumb_at_limit"]), ("fingers", g["fingers_at_limit"])) if f) or "-"
        mark = " (selected)" if g is best else (" (extra)" if any(g is e for e in extra) else "")
        print(f"| {g['roll']:.4f}{mark} | {g['distance_mm']:.1f} | {g['thumb_pitch']:.3f} | {g['finger_pitch']:.3f} | {lims} |")
    print(f"selected roll {out['selected_roll']} rad, distance {best['distance_mm']:.1f} mm")
    if a.json:
        os.makedirs(os.path.dirname(os.path.abspath(a.json)), exist_ok=True)
        with open(a.json, "w") as f:
            json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
