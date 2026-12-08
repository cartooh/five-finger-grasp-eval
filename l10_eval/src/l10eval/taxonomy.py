# SPDX-License-Identifier: Apache-2.0
"""Grasp types for the coverage table (a subset of the GRASP taxonomy of Feix et al. 2016).

A grasp is classified after closing, from which fingers and palm touch the object, on
which parts, and from the finger posture (forward kinematics):

  power          palm + thumb + >= 3 fingers                      (Feix: power, palm opposition)
  multi_tip      thumb + >= 3 fingers, no palm                    (prismatic 4 finger / precision)
  tripod         thumb + 2 fingers                                (tripod / prismatic 2 finger)
  pinch_ti       thumb + index                                    (palmar pinch / tip pinch)
  pinch_tm       thumb + middle
  pinch_other    thumb + ring or pinky
  lateral        thumb + index, thumb pad on the side of the index (lateral pinch)
  rim_outside    thumb and finger(s) on opposite outer sides of an open rim, aperture >= 60 % of the rim diameter
  hook1 / hook2  no thumb, 1 / 2 fingers                          (hook)
  hook3p         no thumb, >= 3 fingers
  finger_palm    no thumb, finger(s) press the object against the palm
  through_thumb  >= 1 finger passes through the handle opening and the thumb also holds
  through_thumb_top  as above, with the thumb on the handle and above the finger(s) that pass through
  other          thumb only, palm only, nothing
"""
from __future__ import annotations

import numpy as np

TYPES = ["power", "multi_tip", "tripod", "pinch_ti", "pinch_tm", "pinch_other", "lateral", "rim_outside",
         "hook1", "hook2", "hook3p", "finger_palm", "through_thumb", "through_thumb_top", "other"]
TYPE_JA = {"power": "握り込み(掌+親指+3指以上)", "multi_tip": "4-5指つまみ(掌なし)", "tripod": "3指つまみ", "pinch_ti": "親指+人差し指",
           "pinch_tm": "親指+中指", "pinch_other": "親指+薬指/小指", "lateral": "横つまみ(親指腹と人差し指の側面)", "rim_outside": "縁を外から挟む",
           "hook1": "引っ掛け(指1本)", "hook2": "引っ掛け(指2本)", "hook3p": "引っ掛け(3本以上)", "finger_palm": "指と掌で挟む(親指なし)", "through_thumb": "穴に指+親指(胴や側面を押さえる)", "through_thumb_top": "穴に指+親指で取っ手を上から押さえる", "other": "その他"}


def base_type(fingers: list) -> str:
    f = set(fingers) - {"palm"}
    palm = "palm" in fingers
    others = f - {"thumb"}
    n = len(others)
    if "thumb" not in f:
        if palm and n:
            return "finger_palm"
        return {0: "other", 1: "hook1", 2: "hook2"}.get(n, "hook3p")
    if n == 0:
        return "other"
    if n >= 3:
        return "power" if palm else "multi_tip"
    if n == 2:
        return "tripod"
    return {"index": "pinch_ti", "middle": "pinch_tm"}.get(next(iter(others)), "pinch_other")


def part_label(contact_parts: dict, share: float = 0.2) -> str:
    """Parts that carry at least ``share`` of the contact force, joined with '+'."""
    tot = {}
    for v in contact_parts.values():
        for k, f in v.items():
            tot[k] = tot.get(k, 0.0) + f
    s = sum(tot.values())
    if s <= 0:
        return ""
    return "+".join(sorted(k for k, f in tot.items() if f >= share * s))


def classify(fingers, contact_parts, joints, kin, obj_cfg: dict, T=None, obj_pos=None, obj_R=None) -> str:
    """fingers: names in contact (may include 'palm'); joints: actuated joint positions at the grasp;
    kin: ik.HandKinematics; T, obj_pos, obj_R: grasp pose and object pose (needed for the handle-opening test)."""
    t = base_type(fingers)
    f = set(fingers) - {"palm"}
    if not joints:
        return t
    fk = kin.fk(np.eye(4) if T is None else T, joints)
    hole = obj_cfg.get("handle_hole")
    if hole and T is not None and "thumb" in f and len(f) >= 2:
        for g in f - {"thumb"}:
            for key in (g, g + "_mid"):
                if key in fk:
                    q = obj_R.T @ (fk[key][0] - obj_pos)
                    if all(hole[a][0] <= q[i] <= hole[a][1] for i, a in enumerate("xyz")):
                        # thumb on the handle and higher than every finger that passes through: pressing from above
                        if "handle" in contact_parts.get("thumb", {}) and fk["thumb"][0][2] > max(fk[h][0][2] for h in f - {"thumb"}) + 0.005:
                            return "through_thumb_top"
                        return "through_thumb"
    rim = obj_cfg.get("rim_diameter")
    if rim and "thumb" in f and t in ("pinch_ti", "pinch_tm", "pinch_other", "tripod"):
        ap = max(np.linalg.norm(fk[g][0] - fk["thumb"][0]) for g in f - {"thumb"})
        parts = {k for v in contact_parts.values() for k in v}
        if ap >= 0.6 * rim and parts <= {"rim", "wall", "body"}:
            return "rim_outside"
    if t == "pinch_ti":
        # thumb pad relative to the index distal frame: +X palmar, +Y lateral
        sid = kin.site["index"]
        Ri = (np.eye(3) if T is None else np.asarray(T)[:3, :3]) @ kin.d.site_xmat[sid].reshape(3, 3)
        v = Ri.T @ (fk["thumb"][0] - fk["index"][0])
        if abs(v[1]) > abs(v[0]) and abs(v[1]) > abs(v[2]):
            return "lateral"
    return t


def wilson(k: int, n: int, z: float = 1.96):
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def holding(t: dict):
    """(fingers, contact parts) that define the grasp type of a trial: for a success the
    fingers that still hold after the lift (contacts at the end of closing can differ: a
    finger may touch first and others take over), otherwise the contacts after closing."""
    if t.get("success") and t.get("fingers_holding"):
        f = t["fingers_holding"]
        parts = t.get("holding_parts") or {k: v for k, v in t.get("contact_parts", {}).items() if k in f} or t.get("contact_parts", {})
        return f, parts
    return t.get("fingers_in_contact", []), t.get("contact_parts", {})
