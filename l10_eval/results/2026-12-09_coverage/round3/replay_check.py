# SPDX-License-Identifier: Apache-2.0
"""Replay round-3 example poses and look at the palm contact.

For each chosen record of search_<hand>.json (direct round-3 records with a strict example pose) the trial is run
again with the stored pose.  Written to replay/:

  <hand>__<object>__<placement>__<part>.jpg   3 x 3 frames: rows = end of closing, during the lift, holding;
        columns = seen along the knuckle line (palm, fingers and object in profile), from the opposite side,
        and towards the palm side (from above while the object is near the table, from below once it is lifted).
  replay_<hand>.json                          forces [N] on thumb / fingers / palm after closing, after the lift and
        after the shake, palm-object distance, realised type and part, object tilt.

    L10EVAL_GRIPPER=<gripper> python l10_eval/results/2026-12-09_coverage/round3/replay_check.py --hand <label> [--n 6] [--cells object:placement:part ...]
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts"))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "src"))
import grasp_search as G  # noqa: E402
from l10eval import render as rd, taxonomy, trial  # noqa: E402


class Views:
    """Several cameras that follow the object's height (the hand lifts it by 15 cm)."""

    def __init__(self, sim, azimuths_elevations):
        self.sim = sim
        self.ae = azimuths_elevations
        self.r = [rd.Recorder(sim.m, distance=0.36 if e <= 0 else 0.26, azimuth=a, elevation=e, width=480, height=360) for a, e in azimuths_elevations]

    def capture(self, m, d, phase, force=False):
        p = self.sim.obj_pose()[0]
        for r, (_, e) in zip(self.r, self.ae):
            r.cam.lookat[:] = (p[0], p[1], p[2] + 0.01)
            # a camera that looks up from below is used only once the object is high enough above the table; before that it looks down
            r.cam.elevation = e if (e <= 0 or p[2] > 0.5 * r.cam.distance) else -e
            r.capture(m, d, phase, force)

    def close(self):
        for r in self.r:
            r.close()


def main():
    import imageio.v3 as iio
    import mujoco

    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True)
    ap.add_argument("--n", type=int, default=6)
    ap.add_argument("--cells", nargs="*", default=None)
    a = ap.parse_args()
    recs = [r for r in json.load(open(os.path.join(HERE, f"search_{a.hand}.json")))
            if r.get("example_pose") and r["example_pose"].get("strict") and "by-product" not in r["source"]]
    if a.cells:
        recs = [r for r in recs if f"{r['object']}:{r['placement']}:{r['part']}" in a.cells]
    else:
        recs = recs[:: max(1, len(recs) // a.n)][: a.n] if recs else []
    G._init(a.hand)
    out_dir = os.path.join(HERE, "replay")
    os.makedirs(out_dir, exist_ok=True)
    out = []
    for r in recs:
        c = G.context(r["object"], r["placement"])
        sim, e = c["sim"], r["example_pose"]
        T = np.array(e["T"])
        lat = T[:3, 1]  # knuckle line (grasp-frame y) in the world
        az = float(np.degrees(np.arctan2(lat[1], lat[0])))
        pn = T[:3, :3] @ G._S["palm_n"]  # direction the palm faces; the third camera looks against it, from below
        az_p = float(np.degrees(np.arctan2(-pn[1], -pn[0]))) if np.hypot(pn[0], pn[1]) > 0.3 else az + 90
        views = Views(sim, [(az, -5), (az + 180, -5), (az_p, 25)])
        tp = trial.TrialParams(open_cfg=e["open_cfg"], flex_joints=tuple(e["flex"]), hook=e["hook"], approach_dir=tuple(e["approach"]), pregrasp_dist=0.06)
        res = sim.run(T, c["pos"], c["quat"], tp, views)
        end = {k: round(v, 2) for k, v in sim.finger_object_forces().items()}  # state after the shake
        palm = [g for g, k in sim.geom_kind.items() if k == "palm"]
        objs = [g for g, k in sim.geom_kind.items() if k == "object"]
        gap = min(mujoco.mj_geomDistance(sim.m, sim.d, x, y, 0.05, None) for x in palm for y in objs)
        hf, hp = taxonomy.holding(res)
        real = taxonomy.classify(hf, hp, res.get("joint_pos_at_grasp"), G._S["kin"], G._S["cfg"][r["object"]], T, c["pos"], c["Ro"])
        after_lift = {k: round(sum(v.values()), 2) for k, v in res.get("holding_parts", {}).items()}
        row = dict(object=r["object"], placement=r["placement"], part=r["part"], outcome=res["outcome"], type_realised=real, parts=taxonomy.part_label(hp),
                   shake_ok=res.get("shake_ok"), tilt_deg=res.get("tilt_deg"), palm_faces_z=round(float(pn[2]), 2),
                   forces_after_closing_N=res.get("finger_forces_N"), forces_after_lift_N=after_lift, forces_after_shake_N=end,
                   palm_object_distance_after_shake_mm=round(float(gap) * 1000, 2))
        out.append(row)
        print(json.dumps(row, ensure_ascii=False))
        r0 = views.r[0]
        rows = []
        for ph in ("close", "lift", "hold"):
            ii = [i for i, p in enumerate(r0.phases) if p.startswith(ph)]
            if ii:
                j = ii[-1] if ph != "lift" else ii[len(ii) // 2]
                rows.append(np.hstack([v.frames[j] for v in views.r]))
        if rows:
            iio.imwrite(os.path.join(out_dir, f"{a.hand}__{r['object']}__{r['placement']}__{r['part']}.jpg"), np.vstack(rows), quality=75)
        views.close()
    json.dump(out, open(os.path.join(HERE, f"replay_{a.hand}.json"), "w"), indent=1, ensure_ascii=False)


if __name__ == "__main__":
    main()
