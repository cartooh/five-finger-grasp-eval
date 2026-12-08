# SPDX-License-Identifier: Apache-2.0
"""Geometric descriptors of a grasp pose (no simulation): approach, palm, wrist roll, aimed part."""
from __future__ import annotations

import numpy as np
from scipy.spatial import cKDTree

from .hand import HandModel, _rpy_to_quat


def _quat_to_mat(q):
    w, x, y, z = q
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
    ])


def palm_normal_in_grasp_frame(hand: HandModel) -> np.ndarray:
    """The palm faces +X of hand_base_link (fingers flex towards +X)."""
    wj = [j for j in hand.joints if j["parent"] == hand.root_link][0]
    return _quat_to_mat(_rpy_to_quat(wj["rpy"]))[:, 0]


def approach_class(a_z: float) -> str:
    """Approach axis vs gravity: top (within 35 deg of straight down), side (within 30 deg of
    horizontal), oblique (in between, from above), below (pointing upwards by more than 30 deg)."""
    if a_z <= -np.cos(np.radians(35)):
        return "top"
    if a_z > np.sin(np.radians(30)):
        return "below"
    if abs(a_z) <= np.sin(np.radians(30)):
        return "side"
    return "oblique"


def describe(T, hand: HandModel, obj: dict, obj_pos, obj_quat, tree: cKDTree | None = None) -> dict:
    T = np.asarray(T, dtype=float)
    R = T[:3, :3]
    a = R[:, 2]
    palm = R @ palm_normal_in_grasp_frame(hand)
    closing = R[:, 0]
    sv = hand.config["sweep_volume"]
    centre = T[:3, 3] + R @ np.array(sv["offset"])
    Ro = _quat_to_mat(obj_quat)
    c_obj = Ro.T @ (centre - np.asarray(obj_pos))
    tree = tree or cKDTree(obj["points"])
    dist, idx = tree.query(c_obj)
    # lowest point of the open hand's bounding box (rough, for the table analysis)
    palm_cls = "down" if palm[2] < -0.5 else ("up" if palm[2] > 0.5 else "sideways")
    return {
        "approach": approach_class(float(a[2])),
        "approach_z": round(float(a[2]), 3),
        "approach_azimuth_deg": round(float(np.degrees(np.arctan2(a[1], a[0]))), 1),
        "palm": palm_cls,
        "palm_z": round(float(palm[2]), 3),
        # wrist roll about the approach axis: is the thumb-finger closing line vertical or horizontal?
        "closing_axis": "vertical" if abs(closing[2]) > 0.7 else ("horizontal" if abs(closing[2]) < 0.35 else "diagonal"),
        "closing_z": round(float(closing[2]), 3),
        "thumb_side": "up" if closing[2] > 0.35 else ("down" if closing[2] < -0.35 else "level"),
        "aimed_part": obj["label_names"][int(obj["labels"][idx])],
        "aim_dist_mm": round(float(dist) * 1000, 1),
        "grasp_centre_world": [round(float(v), 4) for v in centre],
    }


def finger_class(fingers: list) -> str:
    """Which fingers take part: names follow the request in the task description."""
    f = set(fingers) - {"palm"}
    has_palm = "palm" in fingers
    thumb = "thumb" in f
    others = sorted(f - {"thumb"})
    n = len(others)
    if not f and has_palm:
        return "palm only"
    if not thumb:
        return f"no-thumb hook ({n} finger{'s' if n != 1 else ''})" if n else "none"
    if n == 0:
        return "thumb only"
    if n == 1:
        base = f"thumb+{others[0]} pinch"
    elif n == 2:
        base = "3-finger (thumb+2)"
    elif n == 3:
        base = "4-finger (thumb+3)"
    else:
        base = "5-finger"
    return base + (" + palm" if has_palm else "")
