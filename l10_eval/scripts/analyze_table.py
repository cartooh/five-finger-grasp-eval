# SPDX-License-Identifier: Apache-2.0
"""Analysis 1: where do the candidates that sink into the table come from?

For every candidate (all generated ones, not only the top 100) this script computes,
without simulation, the approach direction, the wrist height, the depth of the lowest
open-hand point below the table, the hand link that is lowest, and which observed
points lie in the open sweep box (the evidence the grasp is "built on").

    python l10_eval/scripts/analyze_table.py --run l10_eval/results/<run> --tag all

Writes <run>/analysis_table.md, <run>/analysis_table.csv and figures under <run>/figs/.
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import describe, geomfilter, hand as H  # noqa: E402


def sweep_box_points(T, cloud, sv):
    p = (cloud - T[:3, 3]) @ T[:3, :3]
    e, o = np.array(sv["extents"]), np.array(sv["offset"])
    return cloud[np.all(np.abs(p - o) <= e / 2, axis=1)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="all")
    ap.add_argument("--planner", default="diffusion")
    a = ap.parse_args()
    hand = H.load_hand()
    geom = geomfilter.OpenHandGeometry(hand)
    sv = hand.config["sweep_volume"]
    rows = []
    examples = {}
    for gf in sorted(glob.glob(os.path.join(a.run, "grasps", f"*_{a.planner}.npz"))):
        g = np.load(gf)
        stem = os.path.basename(gf)[:-4]
        oid, seed, cond = str(g["object"]), int(g["seed"]), str(g["condition"])
        s = np.load(os.path.join(a.run, "scenes", f"{oid}_seed{seed}.npz"))
        cloud = s["pc_" + cond].astype(float)
        tfs = glob.glob(os.path.join(a.run, "trials", f"{stem}__{a.tag}_*.json"))
        trials = json.load(open(tfs[0]))["trials"] if tfs else []
        G = g["grasps"]
        pen = geom.table_penetration(G)
        obj_h = float(cloud[:, 2].max())
        for i, T in enumerate(G):
            inbox = sweep_box_points(T, cloud, sv)
            r = {
                "object": oid, "seed": seed, "condition": cond, "rank": i, "confidence": float(g["confidence"][i]),
                "approach": describe.approach_class(float(T[2, 2])), "approach_z": float(T[2, 2]),
                "wrist_height_mm": float(T[2, 3] * 1000),
                "centre_height_mm": float((T[:3, 3] + T[:3, :3] @ np.array(sv["offset"]))[2] * 1000),
                "table_pen_mm": float(pen[i] * 1000), "lowest_link": geom.lowest_link(T) if pen[i] > 0.005 else "",
                "points_in_sweep_box": int(len(inbox)),
                "box_points_min_z_mm": float(inbox[:, 2].min() * 1000) if len(inbox) else np.nan,
                "object_height_mm": obj_h * 1000,
                "sim_outcome": trials[i]["outcome"] if i < len(trials) else "",
                "sim_pen_table_mm": trials[i].get("pen_table_mm", np.nan) if i < len(trials) else np.nan,
            }
            rows.append(r)
            if pen[i] > 0.005 and i < 20 and (oid, cond) not in examples:
                examples[(oid, cond)] = (T.copy(), cloud, r)

    os.makedirs(os.path.join(a.run, "figs"), exist_ok=True)
    with open(os.path.join(a.run, "analysis_table.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    objs = list(dict.fromkeys(r["object"] for r in rows))
    # ---- figure 1: approach direction vs table penetration ----------------------
    fig, ax = plt.subplots(1, 2, figsize=(13, 4.6))
    A = np.array([[r["approach_z"], r["table_pen_mm"], r["object_height_mm"]] for r in rows])
    sc = ax[0].scatter(np.degrees(np.arcsin(np.clip(-A[:, 0], -1, 1))), A[:, 1], s=2, c=A[:, 2], cmap="viridis", alpha=0.5)
    plt.colorbar(sc, ax=ax[0], label="object height [mm]")
    ax[0].axhline(5, color="r", lw=1, ls="--")
    ax[0].set_xlabel("approach elevation [deg]  (90 = straight down, 0 = horizontal, <0 = from below)")
    ax[0].set_ylabel("open-hand depth below table [mm]")
    ax[0].set_title("All candidates: approach direction vs depth below the table (red: 5 mm tolerance)")
    share = []
    for o in objs:
        R = [r for r in rows if r["object"] == o]
        c = collections.Counter(r["approach"] for r in R if r["table_pen_mm"] > 5)
        ok = sum(r["table_pen_mm"] <= 5 for r in R)
        share.append([ok] + [c.get(k, 0) for k in ("top", "oblique", "side", "below")])
    share = np.array(share, dtype=float)
    share = share / share.sum(axis=1, keepdims=True) * 100
    left = np.zeros(len(objs))
    for k, (lab, col) in enumerate(zip(["clear of table", "top, in table", "oblique, in table", "side, in table", "from below, in table"],
                                       ["#4caf50", "#ffcc80", "#ffa726", "#ef5350", "#8e24aa"])):
        ax[1].barh(objs, share[:, k], left=left, label=lab, color=col)
        left += share[:, k]
    ax[1].invert_yaxis()
    ax[1].set_xlabel("share of all generated candidates [%]")
    ax[1].legend(fontsize=7, loc="lower right")
    ax[1].set_title("Candidates sinking into the table, by approach direction")
    plt.tight_layout()
    plt.savefig(os.path.join(a.run, "figs", "table_collision_overview.png"), dpi=80)
    plt.close()

    # ---- figure 2: examples (side view of hand hulls, cloud, sweep box) -------------
    ex = [k for k in examples if k[1] == "full"][:6]
    if ex:
        fig, ax = plt.subplots(1, len(ex), figsize=(4.2 * len(ex), 4.2), squeeze=False)
        for k, key in enumerate(ex):
            T, cloud, r = examples[key]
            Ax = ax[0, k]
            a_h = T[:3, 2].copy()
            a_h[2] = 0
            u = a_h / np.linalg.norm(a_h) if np.linalg.norm(a_h) > 1e-3 else np.array([1.0, 0, 0])
            hv = geom.all_vertices @ T[:3, :3].T + T[:3, 3]
            Ax.scatter(hv @ u * 1000, hv[:, 2] * 1000, s=1, c="gray", label="open hand (hull vertices)")
            Ax.scatter(cloud[::4] @ u * 1000, cloud[::4, 2] * 1000, s=1, c="tab:orange", label="object point cloud")
            inbox = sweep_box_points(T, cloud, sv)
            if len(inbox):
                Ax.scatter(inbox @ u * 1000, inbox[:, 2] * 1000, s=3, c="tab:blue", label="points in open sweep box")
            p0 = T[:3, 3]
            for axis, col, nm in ((2, "b", "approach +Z"), (0, "r", "closing +X")):
                p1 = p0 + 0.06 * T[:3, axis]
                Ax.plot([p0 @ u * 1000, p1 @ u * 1000], [p0[2] * 1000, p1[2] * 1000], col, lw=2, label=nm)
            Ax.axhline(0, color="k", lw=1.5)
            Ax.set_aspect("equal")
            Ax.set_title(f"{key[0]} rank {r['rank']} conf {r['confidence']:.2f}\n{r['approach']} approach, "
                         f"{r['table_pen_mm']:.0f} mm below table\nlowest: {r['lowest_link']}", fontsize=8)
            Ax.set_xlabel("along approach heading [mm]")
            Ax.set_ylabel("height [mm]")
            if k == 0:
                Ax.legend(fontsize=6, markerscale=4)
        plt.tight_layout()
        plt.savefig(os.path.join(a.run, "figs", "table_collision_examples.png"), dpi=80)
        plt.close()

    # ---- markdown ---------------------------------------------------------------------
    with open(os.path.join(a.run, "analysis_table.md"), "w") as f:
        f.write("# Analysis 1: candidates that sink into the table\n\n")
        f.write("All generated candidates (400 per scene and condition), geometry only. `in table` = the open hand at the "
                "grasp pose reaches more than 5 mm below the table plane.\n\n")
        f.write("| object | condition | height mm | in table | of those: top / oblique / side / below | median depth mm | "
                "median wrist height mm | most frequent lowest link | below-approach share | box points touching table |\n")
        f.write("|---|---|---|---|---|---|---|---|---|---|\n")
        for o in objs:
            for c in ("full", "single"):
                R = [r for r in rows if r["object"] == o and r["condition"] == c]
                if not R:
                    continue
                B = [r for r in R if r["table_pen_mm"] > 5]
                cnt = collections.Counter(r["approach"] for r in B)
                ll = collections.Counter(r["lowest_link"] for r in B).most_common(1)
                bottom = np.mean([r["box_points_min_z_mm"] < 2 for r in B if r["points_in_sweep_box"] > 0]) if B else np.nan
                f.write(f"| {o} | {c} | {R[0]['object_height_mm']:.0f} | {100 * len(B) / len(R):.0f}% | "
                        f"{cnt.get('top', 0)} / {cnt.get('oblique', 0)} / {cnt.get('side', 0)} / {cnt.get('below', 0)} | "
                        f"{np.median([r['table_pen_mm'] for r in B]) if B else 0:.0f} | "
                        f"{np.median([r['wrist_height_mm'] for r in B]) if B else 0:.0f} | {ll[0][0] if ll else '-'} | "
                        f"{100 * np.mean([r['approach'] == 'below' for r in R]):.0f}% | {100 * bottom:.0f}% |\n")
        sim = [r for r in rows if r["sim_outcome"]]
        if sim:
            agree = np.mean([(r["table_pen_mm"] > 5) == (r["sim_outcome"] == "table_collision") for r in sim])
            f.write(f"\nGeometric check vs simulator static check (`table_collision`): they agree on {100 * agree:.1f}% of "
                    f"{len(sim)} simulated candidates.\n")
    print(open(os.path.join(a.run, "analysis_table.md")).read())


if __name__ == "__main__":
    main()
