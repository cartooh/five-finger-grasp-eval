# SPDX-License-Identifier: Apache-2.0
"""Build ``assets/x_grippers/linkerhand_l10/`` non-interactively.

``scripts/gripper_config_wizard.py`` is a Viser GUI.  To make the L10 config
reproducible (and reviewable) this script performs the same six wizard steps
with explicit numbers and re-uses the wizard's own helper functions for the
parts that are pure computation (bounding box, merged visual mesh).  The output
files and ``config.json`` keys are the ones the wizard writes.

Wizard step -> what happens here
  1 Align base frame   : a fixed ``world -> hand_base_link`` joint is added to the
                         URDF (same trick as inspire_hand / sharpa_wave in
                         gripper_descriptions) so that +Z is the approach axis,
                         +X the closing direction (fingers at -X, thumb at +X)
                         and the grasp centre lies on the Z axis.
  2 Open configuration : thumb opposed (cmc_yaw, cmc_roll), everything else 0.
  3 Open sweep volume  : box between the index/middle pads and the thumb pad.
  4 Half-open volume   : same, at the midpoint between open and close.
  5 Review             : ``--figure`` writes a 3-view plot instead of the animation.
  6 Save               : type ``revolute_3f``, symmetric False.

Usage:
    bash l10_eval/scripts/fetch_linkerhand_urdf.sh
    uv run python l10_eval/scripts/build_l10_gripper_config.py --figure l10_eval/docs/figs/l10_config.png
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import xml.etree.ElementTree as ET

import numpy as np
import trimesh
import trimesh.transformations as tra
import yourdfpy

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO_ROOT)
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))

SRC_URDF = "ext/linkerhand-urdf/archive/l10v6/right/linkerhand_l10v6_right.urdf"
OUT_DIR = "assets/x_grippers/linkerhand_l10"

# --- Step 2: open pose (actuated joints only; mimic joints follow) ----------
# thumb_cmc_yaw = 1.57 swings the thumb in front of the palm.  thumb_cmc_roll is
# chosen so that, while the thumb flexes (its coupled MCP/IP joints make the tip
# travel sideways as well), the tip passes between the index and middle tips:
# at -0.4 rad the tips meet; at the -0.785 limit the thumb slides past the index.
OPEN = {
    "thumb_cmc_roll": -0.4,
    "thumb_cmc_yaw": 1.57,
    "thumb_cmc_pitch": 0.0,
    "index_mcp_roll": 0.0,
    "index_mcp_pitch": 0.0,
    "middle_mcp_pitch": 0.0,
    "ring_mcp_roll": 0.0,
    "ring_mcp_pitch": 0.0,
    "pinky_mcp_roll": 0.0,
    "pinky_mcp_pitch": 0.0,
}
# --- Step 4: close pose ------------------------------------------------------
# The pose where the thumb tip meets the index/middle tips (found numerically
# below within the joint limits).  This is a fingertip pinch, not a fist.
THUMB_PITCH_LIMIT = 0.5286
FINGER_PITCH_LIMIT = 1.325
FINGER_JOINTS = ["index_mcp_pitch", "middle_mcp_pitch", "ring_mcp_pitch", "pinky_mcp_pitch"]

# Sweep-volume box sizes that are annotation choices rather than computed:
PAD_CLEARANCE = 0.012  # m, finger half-thickness removed at each side of the gap
SV_Z_EXTENT = 0.04  # m, like the other five-finger hands in gripper_descriptions
STANDOFF = [0.0, 0.005]  # same as inspire_hand / surge_hand / sharpa_wave


def load(urdf_path):
    return yourdfpy.URDF.load(
        urdf_path, build_collision_scene_graph=False, load_collision_meshes=False
    )


def link_vertices(robot, cfg, key, T=None):
    """Vertices (N,3) of the visual geometry whose name contains ``key``."""
    robot.update_cfg(cfg)
    out = []
    for g in robot.scene.geometry:
        if key in g:
            M = robot.scene.graph.get(g)[0]
            if T is not None:
                M = T @ M
            out.append(tra.transform_points(robot.scene.geometry[g].vertices, M))
    return np.concatenate(out)


def tip_point(robot, cfg, finger, T=None):
    """Centroid of the distal-link mesh: a robust stand-in for the pad centre."""
    return link_vertices(robot, cfg, f"{finger}_distal", T).mean(axis=0)


def canonical_frame(robot):
    """4x4 pose of hand_base_link in the canonical (GraspGenX) frame."""
    thumb = tip_point(robot, OPEN, "thumb")
    fingers = 0.5 * (tip_point(robot, OPEN, "index") + tip_point(robot, OPEN, "middle"))
    x = thumb - fingers
    x[1] = 0.0  # keep the hand's lateral axis (URDF y) as the canonical y axis
    x /= np.linalg.norm(x)
    y = np.array([0.0, 1.0, 0.0])
    z = np.cross(x, y)
    if z[2] < 0:  # approach must point away from the wrist
        z = -z
        y = -y
    mid = 0.5 * (thumb + fingers)
    R_bc = np.stack([x, y, z], axis=1)
    # Origin: grasp centre on the canonical Z axis, wrist flange at z = 0.
    origin = mid - z * float(mid @ z)
    T_b_c = np.eye(4)
    T_b_c[:3, :3] = R_bc
    T_b_c[:3, 3] = origin
    return np.linalg.inv(T_b_c)


def find_close_pose(robot, T):
    """(thumb pitch, finger pitch) minimising the thumb-tip to index/middle-tip distance."""
    best = (np.inf, 0.0, 0.0)
    for tp in np.linspace(0.0, THUMB_PITCH_LIMIT, 40):
        for fp in np.linspace(0.0, FINGER_PITCH_LIMIT, 60):
            cfg = dict(OPEN, thumb_cmc_pitch=tp, **{j: fp for j in FINGER_JOINTS})
            f = 0.5 * (tip_point(robot, cfg, "index", T) + tip_point(robot, cfg, "middle", T))
            d = float(np.linalg.norm(f - tip_point(robot, cfg, "thumb", T)))
            if d < best[0]:
                best = (d, float(tp), float(fp))
    return best


def sweep_box(robot, cfg, T):
    """Inner box between the index/middle pads (-X side) and the thumb pad (+X side)."""
    t = tip_point(robot, cfg, "thumb", T)
    fi = tip_point(robot, cfg, "index", T)
    fm = tip_point(robot, cfg, "middle", T)
    f = 0.5 * (fi + fm)
    x_lo, x_hi = f[0] + PAD_CLEARANCE, t[0] - PAD_CLEARANCE
    width = max(x_hi - x_lo, 0.02)
    # Y: span of the index + middle distal links (the fingers the thumb meets),
    # as in inspire_hand whose box also covers two fingers.
    ys = np.concatenate(
        [link_vertices(robot, cfg, f"{k}_distal", T)[:, 1] for k in ("index", "middle")]
    )
    y_ext = float(ys.max() - ys.min())
    y_c = float(0.5 * (ys.max() + ys.min()))
    z_c = float(0.5 * (t[2] + f[2]))
    return [round(width, 3), round(y_ext, 3), SV_Z_EXTENT], [0.0, round(y_c, 3), round(z_c, 3)], (x_lo + x_hi) / 2


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-urdf", default=os.path.join(REPO_ROOT, SRC_URDF))
    ap.add_argument("--out-dir", default=os.path.join(REPO_ROOT, OUT_DIR))
    ap.add_argument("--figure", default=None, help="write a 3-view review figure (PNG)")
    ap.add_argument("--hand", default="l10v6", choices=["l10v6", "l20lite"],
                    help="l10v6: archived V6 model (default). l20lite: the model the upstream README lists as L10 today")
    ap.add_argument("--thumb-roll", type=float, default=None,
                    help="open-pose thumb_cmc_roll [rad] instead of the built-in choice (config sensitivity studies)")
    ap.add_argument("--name", default=None,
                    help="gripper name: URDF robot name and folder assets/x_grippers/<name> (default: by --hand)")
    args = a = ap.parse_args()
    global OPEN, THUMB_PITCH_LIMIT, FINGER_PITCH_LIMIT
    robot_name = "linkerhand_l10"
    if a.name and a.out_dir == os.path.join(REPO_ROOT, OUT_DIR):
        a.out_dir = os.path.join(REPO_ROOT, "assets/x_grippers", a.name)
    if a.thumb_roll is not None and a.hand == "l10v6":
        OPEN = dict(OPEN, thumb_cmc_roll=float(a.thumb_roll))
    if a.hand == "l20lite":
        robot_name = "linkerhand_l20lite"
        if a.src_urdf == os.path.join(REPO_ROOT, SRC_URDF):
            a.src_urdf = os.path.join(REPO_ROOT, "ext/linkerhand-urdf/L20lite/right/linkerhand_l20lite_right.urdf")
        if a.out_dir == os.path.join(REPO_ROOT, OUT_DIR):
            a.out_dir = os.path.join(REPO_ROOT, "assets/x_grippers/linkerhand_l20lite")
        lim, mim = {}, {}
        for j in ET.parse(a.src_urdf).getroot().findall("joint"):
            if j.find("limit") is not None:
                lim[j.get("name")] = (float(j.find("limit").get("lower")), float(j.find("limit").get("upper")))
            if j.find("mimic") is not None:
                mim[j.get("name")] = (j.find("mimic").get("joint"), float(j.find("mimic").get("multiplier")))

        def flex_limit(joint):  # upper limit that also keeps the coupled joints inside their limits
            return min([lim[joint][1]] + [lim[m][1] / k for m, (p_, k) in mim.items() if p_ == joint and k > 0])

        THUMB_PITCH_LIMIT = flex_limit("thumb_cmc_pitch")
        FINGER_PITCH_LIMIT = min(flex_limit(j) for j in FINGER_JOINTS)
        # open pose: thumb yaw at its upper limit (thumb in front of the palm); thumb roll chosen as the
        # value for which the closing thumb tip comes closest to the index/middle tips (same rule as for V6)
        src0 = load(a.src_urdf)
        best = None
        if a.thumb_roll is not None and not lim["thumb_cmc_roll"][0] <= a.thumb_roll <= lim["thumb_cmc_roll"][1]:
            ap.error(f"--thumb-roll outside the joint range {lim['thumb_cmc_roll']}")
        rolls = np.linspace(lim["thumb_cmc_roll"][0], lim["thumb_cmc_roll"][1], 21) if a.thumb_roll is None else [a.thumb_roll]
        for roll in rolls:
            OPEN = dict(OPEN, thumb_cmc_roll=float(roll), thumb_cmc_yaw=lim["thumb_cmc_yaw"][1])
            d = find_close_pose(src0, canonical_frame(src0))[0]
            if best is None or d < best[0]:
                best = (d, float(roll))
        OPEN = dict(OPEN, thumb_cmc_roll=round(best[1], 4), thumb_cmc_yaw=lim["thumb_cmc_yaw"][1])
        print(f"l20lite open pose: thumb roll {best[1]:.3f} rad{' (given)' if a.thumb_roll is not None else ''} (tip distance at closing {best[0] * 1000:.1f} mm), "
              f"flex limits thumb {THUMB_PITCH_LIMIT:.3f} fingers {FINGER_PITCH_LIMIT:.3f}")

    if a.name:
        robot_name = a.name

    from gripper_config_wizard import compute_gripper_bbox, export_merged_mesh

    src = load(args.src_urdf)
    T_c_b = canonical_frame(src)

    # Second pass: centre the open sweep box exactly on x = 0.
    _, _, x_mid = sweep_box(src, OPEN, T_c_b)
    shift = np.eye(4)
    shift[0, 3] = -x_mid
    # ... and put the lateral (Y) origin midway between the index and middle tips.
    shift[1, 3] = -0.5 * float(tip_point(src, OPEN, "index", T_c_b)[1] + tip_point(src, OPEN, "middle", T_c_b)[1])
    T_c_b = shift @ T_c_b

    # ---- write URDF with the world joint (step 1) --------------------------
    os.makedirs(args.out_dir, exist_ok=True)
    tree = ET.parse(args.src_urdf)
    root = tree.getroot()
    root.set("name", robot_name)
    world = ET.Element("link", {"name": "world"})
    joint = ET.Element("joint", {"name": "world_joint", "type": "fixed"})
    ET.SubElement(joint, "parent", {"link": "world"})
    ET.SubElement(joint, "child", {"link": "hand_base_link"})
    rpy = tra.euler_from_matrix(T_c_b, "sxyz")
    ET.SubElement(
        joint,
        "origin",
        {
            "xyz": " ".join(f"{v:.6f}" for v in T_c_b[:3, 3]),
            "rpy": " ".join(f"{v:.6f}" for v in rpy),
        },
    )
    root.insert(0, joint)
    root.insert(0, world)
    ET.indent(tree, space="  ")
    dst_urdf = os.path.join(args.out_dir, "gripper.urdf")
    tree.write(dst_urdf, encoding="utf-8", xml_declaration=True)
    dst_meshes = os.path.join(args.out_dir, "meshes")
    if os.path.isdir(dst_meshes):
        shutil.rmtree(dst_meshes)
    shutil.copytree(os.path.join(os.path.dirname(args.src_urdf), "meshes"), dst_meshes)

    robot = load(dst_urdf)  # canonical frame is now the URDF root frame
    I = np.eye(4)
    gap, tp, fp = find_close_pose(robot, I)
    print(f"close pose: thumb_cmc_pitch={tp:.4f} finger mcp_pitch={fp:.4f} tip-centroid gap={gap*1000:.1f} mm")
    CLOSE = dict(OPEN, thumb_cmc_pitch=round(tp, 4), **{j: round(fp, 4) for j in FINGER_JOINTS})
    MID = {k: 0.5 * (OPEN[k] + CLOSE[k]) for k in OPEN}

    ext, off, _ = sweep_box(robot, OPEN, I)
    ext2, off2, x_mid2 = sweep_box(robot, MID, I)
    off2[0] = round(float(x_mid2), 3)

    bbox_min, bbox_max = compute_gripper_bbox(robot, dict(OPEN), base_T=I)
    config = {
        "open": OPEN,
        "close": CLOSE,
        "fingertip": [0.0, 0.0, round(off[2] + ext[2] / 2 - STANDOFF[1], 3)],
        "sweep_volume": {"extents": ext, "offset": off, "extents2": ext2, "offset2": off2},
        "links": [l.name for l in robot.robot.links],
        "standoff": STANDOFF,
        "symmetric": False,
        "type": "revolute_3f",
        "bbox": [bbox_min, bbox_max],
        "base_rotation": I.tolist(),
    }
    with open(os.path.join(args.out_dir, "config.json"), "w") as f:
        json.dump(config, f, indent=4)
    export_merged_mesh(robot, dict(OPEN), os.path.join(args.out_dir, "vis_mesh.obj"), base_T=I)
    # The scene collision filter samples the gripper surface from coll_mesh.obj:
    # per-link convex hulls at the open pose (small file, closed surfaces).
    robot.update_cfg(dict(OPEN))
    hulls = []
    for g in robot.scene.geometry:
        h = robot.scene.geometry[g].convex_hull.copy()
        h.apply_transform(robot.scene.graph.get(g)[0])
        hulls.append(h)
    trimesh.util.concatenate(hulls).export(os.path.join(args.out_dir, "coll_mesh.obj"))
    for stale in ("material.mtl",):
        p = os.path.join(args.out_dir, stale)
        if os.path.exists(p):
            os.remove(p)

    print(json.dumps({k: config[k] for k in ("open", "close", "fingertip", "sweep_volume", "bbox")}, indent=1))
    print("world_joint xyz", T_c_b[:3, 3].round(4), "rpy", np.round(rpy, 4))

    if args.figure:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        sv = config["sweep_volume"]
        fig, ax = plt.subplots(3, 3, figsize=(13, 13))
        for i, (nm, q) in enumerate([("open", OPEN), ("half-open", MID), ("close", CLOSE)]):
            robot.update_cfg(q)
            P = np.concatenate(
                [
                    tra.transform_points(robot.scene.geometry[g].vertices, robot.scene.graph.get(g)[0])[::40]
                    for g in robot.scene.geometry
                ]
            )
            for j, (a, b) in enumerate([(0, 2), (1, 2), (0, 1)]):
                A = ax[i, j]
                A.scatter(P[:, a], P[:, b], s=0.4, c="gray")
                for e, o, col in [(sv["extents"], sv["offset"], "tab:blue"), (sv["extents2"], sv["offset2"], "tab:orange")]:
                    A.add_patch(plt.Rectangle((o[a] - e[a] / 2, o[b] - e[b] / 2), e[a], e[b], fill=False, ec=col, lw=2))
                A.set_aspect("equal")
                A.set_xlabel("xyz"[a] + " [m]")
                A.set_ylabel("xyz"[b] + " [m]")
                A.set_title(f"{nm} (blue: open sweep box, orange: half-open)")
                A.grid(alpha=0.3)
        plt.tight_layout()
        os.makedirs(os.path.dirname(os.path.abspath(args.figure)), exist_ok=True)
        plt.savefig(args.figure, dpi=70)


if __name__ == "__main__":
    main()
