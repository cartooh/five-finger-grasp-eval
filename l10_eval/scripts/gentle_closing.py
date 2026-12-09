# SPDX-License-Identifier: Apache-2.0
"""Do the thin round parts (STEMFIE nut, washer) on the narrow block / at the table edge become
graspable when the fingers close more gently?

Poses: exactly those of thin_part_support.py (same library, same sampler, same seed, same static
check, same stop rule), re-sampled here.  Every statically valid pose is simulated once per
closing setting, so the settings are compared on identical poses.

Closing settings = closing speed factor x torque limit factor, applied to the existing
``TrialParams`` fields only (``close_time`` = default / speed, ``grasp_torque`` = default x force);
l10eval.trial is not changed.  The setting (1, 1) is the existing study and must reproduce its
stored trials (checked by ``--stage report``).

Extra records per trial (read-only observers, they do not alter the simulation):
  * which fingers touched the part before the lift, the largest simultaneous force of the two
    pinching fingers while closing, where the part was at the end of the closing;
  * finger forces after the hold (as before) and after the shake.

    python l10_eval/scripts/gentle_closing.py --hand v6 --out <dir> --stage plan
    python l10_eval/scripts/gentle_closing.py --hand v6 --out <dir> --objects stemfie_nut
    python l10_eval/scripts/gentle_closing.py --hand v6 --out <dir> --stage report --ref <dir of thin_part_support>
    python l10_eval/scripts/gentle_closing.py --hand v6 --out <dir> --stage frames --figs <dir>
"""
import argparse
import collections
import dataclasses
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import thin_part_support as TPS  # noqa: E402  (sets L10EVAL_GRIPPER from --hand before l10eval is imported)

import numpy as np  # noqa: E402
from l10eval import hand as H, ik, objects, scene, trial  # noqa: E402

OBJECTS = ["stemfie_nut", "stemfie_washer"]
CONDITIONS = ["pedestal", "edge_side", "edge_topbottom"]
CONTROL = {"nist_nut_m16": ["table"]}  # thick part on the table: do the knobs change a grasp that works?
SPEEDS = (1.0, 0.5, 0.25)
FORCES = (1.0, 0.5)
SETTINGS = [(s, f) for f in FORCES for s in SPEEDS]  # baseline (1, 1) first
WEAK_N = 1.0  # a hold whose weaker finger presses with less than this is called a wedge, not a pinch
MOVED_MM = 5.0
PLANNED_SHIFT_MM = 10.0
FELL_MM = 5.0

CATS = ["blocked", "never_touched", "knocked", "touched_not_gripped", "dropped_in_lift", "dropped_in_shake", "tilt", "other_fingers", "ok"]


def sname(s, f):
    return f"speed{s:g}_force{f:g}"


def setting_params(tp, s, f):
    d = trial.TrialParams()
    return dataclasses.replace(tp, close_time=d.close_time / s, grasp_torque=d.grasp_torque * f)


class TouchLog:
    """Observer passed as ``recorder``: hand-part contact before the lift.  Reads only."""

    def __init__(self, sim, other):
        self.sim, self.pair = sim, ("thumb", other)
        ng = sim.m.ngeom
        self.is_obj = np.zeros(ng, dtype=bool)
        self.is_hand = np.zeros(ng, dtype=bool)
        for g, k in sim.geom_kind.items():
            if k == "object":
                self.is_obj[g] = True
            elif k != "table":
                self.is_hand[g] = True
        self.touched = set()
        self.max_force = collections.defaultdict(float)
        self.max_pair = 0.0
        self.t_first = None
        self.t_pair = None
        self.t_close0 = None
        self.p_close = None

    def capture(self, m, d, phase, force=False):
        c = phase[0]
        if c not in "ac" or force:
            return
        if c == "c":
            if self.t_close0 is None:
                self.t_close0 = d.time
            self.p_close = d.qpos[self.sim.obj_qadr : self.sim.obj_qadr + 3].copy()
        if d.ncon == 0:
            return
        g = d.contact.geom[: d.ncon]
        a, b = g[:, 0], g[:, 1]
        if not np.any((self.is_obj[a] & self.is_hand[b]) | (self.is_obj[b] & self.is_hand[a])):
            return
        f = self.sim.finger_object_forces()
        for k, v in f.items():
            if v > 0:
                self.touched.add(k)
                self.max_force[k] = max(self.max_force[k], v)
        if self.touched and self.t_first is None:
            self.t_first = d.time
        pair = min(f[self.pair[0]], f[self.pair[1]])
        if pair > 0 and self.t_pair is None:
            self.t_pair = d.time
        self.max_pair = max(self.max_pair, pair)


def categorize(r, rec, other):
    """One label per trial, first match in this order."""
    if r["outcome"] in ("table_collision", "object_collision"):
        return "blocked"
    if not rec["lift"]:
        if not rec["touched_before_lift"]:
            return "never_touched"
        if (r.get("max_dz_mm") or 0.0) > 20.0:
            return "dropped_in_lift"
        if (rec["grasp_obj_shift_mm"] or 0.0) > MOVED_MM or (rec["close_end_dz_mm"] is not None and rec["close_end_dz_mm"] < -FELL_MM):
            return "knocked"
        return "touched_not_gripped"
    if not r.get("shake_ok"):
        return "dropped_in_shake"
    if not (r.get("tilt_ok") and r.get("shake_tilt_deg", 180.0) < 30.0):
        return "tilt"
    if not rec["both"]:
        return "other_fingers"
    return "ok"


def sample_cell(a, cond, oid, obj, hand, sp, lib, geo, pos0, quat0):
    """Generator over the statically valid poses of one cell, in the order of thin_part_support."""
    tol = TPS.SUPPORT_TOL_OVERRIDE.get(cond, a.support_tol)
    other = TPS.PAIR[cond]
    sup = TPS.make_support(cond, obj, sp, geo, pos0, quat0)
    c = collections.Counter()
    info = {"sup": sup, "tol": tol, "other": other, "counts": c, "sim": None}
    yield info
    if not sup["settle"]["stable"]:
        return
    sim = TPS.SupportSim(obj, hand, sp, sup["fixtures"], sup["table_x_max"])
    info["sim"] = sim
    rng = np.random.default_rng([a.seed, TPS.OBJECTS.index(oid) if oid in TPS.OBJECTS else 99, TPS.CONDITIONS.index(cond)])
    while c["valid"] < a.valid and c["samples"] < a.max_samples:
        c["samples"] += 1
        sm = TPS.sample_pose(rng, cond, lib, other, geo, sup)
        if sm is None:
            c["no_setting_for_width"] += 1
            continue
        T, q, meta = sm
        pen = TPS.static_pen(sim, T, q, sup["pos"], sup["quat"])
        if pen["table"] > tol:
            c["static_support_collision"] += 1
            continue
        if pen["object"] > 0.003:
            c["static_object_collision"] += 1
            continue
        c["valid"] += 1
        yield T, q, meta, pen


def run_one(sim, sup, T, q, meta, pen, other, tol, s, f, recorder=None):
    tp = setting_params(TPS.trial_params(q, other, meta["approach"], tol), s, f)
    log = TouchLog(sim, other)

    class Both:
        def capture(self, m, d, phase, force=False):
            log.capture(m, d, phase, force)
            if recorder is not None:
                recorder.capture(m, d, phase, force)

    r = sim.run(T, sup["pos"], sup["quat"], tp, Both())
    lift, both, ok, hf = TPS.classify(r, other)
    hold = {k: round(sum(v.values()), 2) for k, v in (r.get("holding_parts") or {}).items()} if lift else None
    after_shake = {k: round(v, 2) for k, v in sim.finger_object_forces().items() if v > 0.005} if lift else None
    rec = {"outcome": r["outcome"], "lift": lift, "both": both, "shake_tilt_ok": ok, "holding": hf,
           "contact_after_close": "+".join(sorted(r.get("fingers_in_contact", []))),
           "pen_support_mm": round(pen["table"] * 1000, 2), "tilt_deg": r.get("tilt_deg"), "shake_tilt_deg": r.get("shake_tilt_deg"),
           "grasp_obj_shift_mm": r.get("grasp_obj_shift_mm"), "holding_forces_N": hold}
    weak = min((hold or {}).get("thumb", 0.0), (hold or {}).get(other, 0.0)) if lift else None
    weak_shake = min((after_shake or {}).get("thumb", 0.0), (after_shake or {}).get(other, 0.0)) if lift else None
    rec.update(detail=r.get("detail", ""), shake_ok=r.get("shake_ok"), max_dz_mm=r.get("max_dz_mm"),
               touched_before_lift="+".join(sorted(log.touched)), close_max_pair_force_N=round(log.max_pair, 2),
               close_max_force_N={k: round(v, 2) for k, v in log.max_force.items()},
               t_first_touch_s=None if log.t_first is None or log.t_close0 is None else round(log.t_first - log.t_close0, 3),
               t_both_touch_s=None if log.t_pair is None or log.t_close0 is None else round(log.t_pair - log.t_close0, 3),
               close_end_dz_mm=None if log.p_close is None else round(float(log.p_close[2] - sup["pos"][2]) * 1000, 2),
               forces_after_shake_N=after_shake, weak_finger_N=weak, weak_finger_after_shake_N=weak_shake,
               shake_obj_shift_mm=r.get("shake_obj_shift_mm"))
    rec["category"] = categorize(r, rec, other)
    return rec, r


def cells_for(objs):
    return [(o, c) for o in objs for c in (CONTROL[o] if o in CONTROL else CONDITIONS)]


def run_search(a):
    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    sp = scene.SimParams()
    cfg = objects.load_config()
    lib = TPS.Library(hand, kin, "index", a.lib_samples, a.lib_evaluate, seed=0)
    for oid in a.objects:
        out_path = os.path.join(a.out, f"{a.hand}_{oid}.json")
        summary = {"hand": a.hand, "gripper": H.GRIPPER_NAME, "object": oid, "cells": {}}
        obj = objects.load_prepared(oid, cfg)
        geo = TPS.Geometry(obj["points"])
        pos0, quat0, _, placement = scene.settle_placement(obj, sp, oid)
        for _, cond in cells_for([oid]):
            gen = sample_cell(a, cond, oid, obj, hand, sp, lib, geo, pos0, quat0)
            info = next(gen)
            sup, other, tol = info["sup"], info["other"], info["tol"]
            poses = []
            trials = {sname(s, f): [] for s, f in SETTINGS}
            for T, q, meta, pen in gen:
                poses.append(meta)
                for s, f in SETTINGS:
                    rec, _ = run_one(info["sim"], sup, T, q, meta, pen, other, tol, s, f)
                    trials[sname(s, f)].append(rec)
            summary["cells"][f"{cond}/{oid}"] = {
                "condition": cond, "object": oid, "fingers": "thumb+" + other, "placement": placement, "part_height_mm": round(geo.height * 1000, 2),
                "support": sup["desc"], "settle": sup["settle"], "support_tol_mm": tol * 1000, "control": oid in CONTROL,
                "sampling_counts": dict(info["counts"]), "trials_n": len(poses), "poses": poses, "trials": trials}
            print(a.hand, cond, oid, dict(info["counts"]),
                  {k: collections.Counter(t["category"] for t in v).most_common() for k, v in trials.items()}, flush=True)
            json.dump(summary, open(out_path, "w"), separators=(",", ":"))


def budget(a):
    d = trial.TrialParams()
    return {
        "question": "nut and washer on the narrow block / at the table edge: does a gentler closing make them graspable?",
        "fixed_before_running": True,
        "hands": sorted(TPS.LABELS), "objects": OBJECTS, "conditions": CONDITIONS,
        "control": {"cells": CONTROL, "why": "thick part that the tip pinch lifts on the table; shows what the knobs do to a working grasp and to the shake test"},
        "poses": {"source": "thin_part_support.py: same library, sampler, seed, static check and stop rule",
                  "valid_poses_per_cell": a.valid, "max_samples_per_cell": a.max_samples, "seed": a.seed, "support_tol_mm": a.support_tol * 1000,
                  "lib_samples": a.lib_samples, "lib_evaluate": a.lib_evaluate,
                  "rule": "every statically valid pose is simulated once per setting; no pose is added or dropped per setting"},
        "settings": [{"name": sname(s, f), "speed_factor": s, "force_factor": f, "close_time_s": d.close_time / s, "grasp_torque_Nm": d.grasp_torque * f} for s, f in SETTINGS],
        "unchanged": {"squeeze_time_s": d.squeeze_time, "close_mode": d.close_mode, "ratchet_backlash_rad": d.ratchet_backlash, "lift": [d.lift_height, d.lift_time, d.hold_time],
                      "shake": [d.shake_amp, d.shake_freq, d.shake_cycles], "tilt_limit_deg": d.tilt_limit_deg,
                      "note": "the torque limit set for closing stays in force during lift and shake (as in the existing trial code)"},
        "baseline_check": "setting speed1_force1 must give the stored trials of thin_part_support (every field of every trial)",
        "success_definitions": {"lift": "trial success", "both": "lift and exactly the two intended fingers hold (palm ignored)",
                                "shake_tilt_ok": "both, held after the shake, tilt < 30 deg after lift and after shake",
                                "pinch": f"shake_tilt_ok and the weaker of the two fingers presses >= {WEAK_N} N after the hold",
                                "planned": f"pinch and the part moved <= {PLANNED_SHIFT_MM} mm before the lift"},
        "failure_categories_first_match": {
            "blocked": "hand could not reach the pose", "never_touched": "no hand-part contact during approach and closing",
            "dropped_in_lift": "not lifted, but the part rose > 20 mm with the hand", "knocked": f"touched, not lifted, part moved > {MOVED_MM} mm or sank > {FELL_MM} mm by the end of closing",
            "touched_not_gripped": "touched, not lifted, part stayed in place", "dropped_in_shake": "lifted, lost in the shake", "tilt": "lifted and kept, tilt >= 30 deg",
            "other_fingers": "lifted and kept, but not held by exactly the two intended fingers", "ok": "shake_tilt_ok"},
        "workers": "at most 4 processes",
    }


# --------------------------------------------------------------------------- report
def load_all(out):
    res = {}
    for hand in ("v6", "l20lite"):
        for oid in OBJECTS + list(CONTROL):
            p = os.path.join(out, f"{hand}_{oid}.json")
            if os.path.exists(p):
                for k, c in json.load(open(p))["cells"].items():
                    res[(hand, k)] = c
    return res


def pct(ci):
    return "–" if ci[0] is None else f"{ci[0] * 100:.0f}–{ci[1] * 100:.0f} %"


def frac(k, n):
    return "–" if n == 0 else f"{k}/{n} ({pct(TPS.wilson(k, n))})"


def cell_stats(trials):
    n = len(trials)
    cat = collections.Counter(t["category"] for t in trials)
    ok = [t for t in trials if t["category"] == "ok"]
    lifts = [t for t in trials if t["lift"]]
    pinch = [t for t in ok if t["weak_finger_N"] >= WEAK_N]
    planned = [t for t in pinch if (t["grasp_obj_shift_mm"] or 0.0) <= PLANNED_SHIFT_MM]
    return {"n": n, "lift": len(lifts), "both": sum(t["both"] for t in trials), "ok": len(ok), "pinch": len(pinch), "planned": len(planned),
            "wedge": len(ok) - len(pinch), "categories": {k: cat.get(k, 0) for k in CATS},
            "touched_before_lift": sum(bool(t["touched_before_lift"]) for t in trials),
            "both_fingers_touched_at_once_while_closing": sum(t["close_max_pair_force_N"] > 0 for t in trials),
            "shake_kept_of_lift": [sum(bool(t["shake_ok"]) for t in lifts), len(lifts)],
            "ok_weak_finger_N": sorted(t["weak_finger_N"] for t in ok), "ok_weak_finger_after_shake_N": sorted(t["weak_finger_after_shake_N"] for t in ok),
            "lift_weak_finger_N": sorted(t["weak_finger_N"] for t in lifts),
            "ci95": {k: TPS.wilson(v, n) for k, v in (("lift", len(lifts)), ("ok", len(ok)), ("pinch", len(pinch)))}}


def run_report(a):
    res = load_all(a.out)
    check = {}
    for hand in ("v6", "l20lite"):
        ref = json.load(open(os.path.join(a.ref, f"{hand}.json")))["cells"]
        for (h, key), c in res.items():
            if h != hand:
                continue
            old = ref[key]
            base = c["trials"][sname(1.0, 1.0)]
            n_field = n_bad = 0
            bad = []
            for i, (o, m, t) in enumerate(zip(old["trials"], c["poses"], base)):
                new = {**m, **t}
                new["approach"] = list(new["approach"])
                for k, v in o.items():
                    n_field += 1
                    if new.get(k, "<missing>") != v:
                        n_bad += 1
                        bad.append((i, k, v, new.get(k, "<missing>")))
            same_counts = all(old["counts"].get(k, 0) == v for k, v in c["sampling_counts"].items())
            check[f"{hand}/{key}"] = {"stored_trials": len(old["trials"]), "rerun_trials": len(base), "fields_compared": n_field, "fields_different": n_bad,
                                      "sampling_counts_equal": same_counts, "first_differences": bad[:5]}
    stats = {f"{h}/{k}": {s: cell_stats(t) for s, t in c["trials"].items()} for (h, k), c in res.items()}
    json.dump({"baseline_check": check, "stats": stats}, open(os.path.join(a.out, "summary.json"), "w"), indent=1)
    tot = [sum(v[k] for v in check.values()) for k in ("stored_trials", "rerun_trials", "fields_compared", "fields_different")]
    L = ["<!-- generated by scripts/gentle_closing.py --stage report -->", "",
         f"baseline check: stored trials {tot[0]}, rerun {tot[1]}, fields compared {tot[2]}, different {tot[3]}, sampling counts equal in {sum(v['sampling_counts_equal'] for v in check.values())}/{len(check)} cells", ""]
    names = {"stemfie_nut": "nut", "stemfie_washer": "washer", "nist_nut_m16": "nist_nut_m16 (対照)"}
    for hand, title in (("v6", "V6"), ("l20lite", "L20lite")):
        L += [f"### {title}", "", "| 条件 | 部品 | 速さ | 力の上限 | 試行数 | 持ち上げ | 揺すり・傾きも可 | うち弱いほうの指 1 N 以上 | うち計画どおり | 1 N 未満 (引っかかり) |", "|---|---|---|---|---|---|---|---|---|---|"]
        for (h, key), c in res.items():
            if h != hand:
                continue
            for s, f in SETTINGS:
                st = stats[f"{h}/{key}"][sname(s, f)]
                n = st["n"]
                L.append(f"| {c['condition']} | {names[c['object']]} | ×{s:g} | ×{f:g} | {n} | {frac(st['lift'], n)} | {frac(st['ok'], n)} | {frac(st['pinch'], n)} | {frac(st['planned'], n) if n else '–'} | {st['wedge'] if n else '–'} |")
        L.append("")
    L += ["## failure breakdown", ""]
    for hand, title in (("v6", "V6"), ("l20lite", "L20lite")):
        L += [f"### {title}", "", "| 条件 | 部品 | 速さ | 力の上限 | 試行数 | 触れず | 弾いた・落とした | 触れたが挟めず | 持ち上げ中に落下 | 揺すりで落下 | 傾き | 別の指で保持 | 成立 | 閉じる間に 2 本同時に触れた |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for (h, key), c in res.items():
            if h != hand or not c["trials_n"]:
                continue
            for s, f in SETTINGS:
                st = stats[f"{h}/{key}"][sname(s, f)]
                g = st["categories"]
                assert g["blocked"] == 0, "blocked trials need their own column"
                L.append(f"| {c['condition']} | {names[c['object']]} | ×{s:g} | ×{f:g} | {st['n']} | {g['never_touched']} | {g['knocked']} | {g['touched_not_gripped']} | {g['dropped_in_lift']} | {g['dropped_in_shake']} | {g['tilt']} | {g['other_fingers']} | {g['ok']} | {st['both_fingers_touched_at_once_while_closing']} |")
        L.append("")
    L += ["## forces of the holds (weaker of the two fingers, N; after hold -> after shake)", ""]
    for (h, key), c in res.items():
        for s, f in SETTINGS:
            ts = [t for t in c["trials"][sname(s, f)] if t["lift"]]
            if ts and not c["control"]:
                L.append(f"- {h} {key} ×{s:g} ×{f:g}: " + ", ".join(f"{t['weak_finger_N']:.2f}->{t['weak_finger_after_shake_N']:.2f} [{t['category']}, {t['holding']}, shift {t['grasp_obj_shift_mm']} mm]" for t in ts))
    L += ["", "## control: shake kept / lifted, median weaker-finger force of ok holds", ""]
    for (h, key), c in res.items():
        if c["control"]:
            for s, f in SETTINGS:
                st = stats[f"{h}/{key}"][sname(s, f)]
                w, w2 = st["ok_weak_finger_N"], st["ok_weak_finger_after_shake_N"]
                L.append(f"- {h} {key} ×{s:g} ×{f:g}: kept {st['shake_kept_of_lift'][0]}/{st['shake_kept_of_lift'][1]}, weak finger median {np.median(w) if w else float('nan'):.2f} N (min {min(w) if w else float('nan'):.2f}), after shake median {np.median(w2) if w2 else float('nan'):.2f} N")
    L += ["", "## paired changes against the baseline (same pose): ok gained / ok lost", ""]
    for (h, key), c in res.items():
        b = c["trials"][sname(1.0, 1.0)]
        for s, f in SETTINGS[1:]:
            t = c["trials"][sname(s, f)]
            gain = sum(1 for x, y in zip(b, t) if y["category"] == "ok" and x["category"] != "ok")
            lost = sum(1 for x, y in zip(b, t) if y["category"] != "ok" and x["category"] == "ok")
            if gain or lost:
                L.append(f"- {h} {key} ×{s:g} ×{f:g}: +{gain} / -{lost}")
    open(os.path.join(a.out, "tables.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))


# --------------------------------------------------------------------------- frames
def run_frames(a):
    """Replays picked trials ``cond:object:speed:force:index:tag`` and writes one strip per trial."""
    from PIL import Image, ImageDraw

    hand = H.load_hand()
    kin = ik.HandKinematics(hand)
    sp = scene.SimParams()
    cfg = objects.load_config()
    lib = TPS.Library(hand, kin, "index", a.lib_samples, a.lib_evaluate, seed=0)
    os.makedirs(a.figs, exist_ok=True)
    notes = {}
    for pick in a.pick:
        cond, oid, s, f, idx, tag = pick.split(":")
        s, f, idx = float(s), float(f), int(idx)
        stored = json.load(open(os.path.join(a.out, f"{a.hand}_{oid}.json")))["cells"][f"{cond}/{oid}"]["trials"][sname(s, f)][idx]
        obj = objects.load_prepared(oid, cfg)
        geo = TPS.Geometry(obj["points"])
        pos0, quat0, _, _ = scene.settle_placement(obj, sp, oid)
        gen = sample_cell(a, cond, oid, obj, hand, sp, lib, geo, pos0, quat0)
        info = next(gen)
        for i, (T, q, meta, pen) in enumerate(gen):
            if i == idx:
                break
        sim, sup = info["sim"], info["sup"]
        views = [(0, -15, 0.13), (90, -3, 0.11)] if cond == "edge_topbottom" else [(180, -3, 0.11), (90, -3, 0.11)]
        g = TPS.FrameGrabber(sim, views=views, width=320, height=240)
        rec, r = run_one(sim, sup, T, q, meta, pen, info["other"], info["tol"], s, f, recorder=g)
        cols, phases = [], {}
        for ph in ("approach", "close", "lift", "hold", "shake"):
            if ph not in g.last:
                continue
            im, ff, supf, z = g.last[ph]
            im = Image.fromarray(im)
            dr = ImageDraw.Draw(im)
            dr.rectangle([0, 0, im.width, 26], fill=(0, 0, 0))
            dr.text((3, 1), f"{a.hand} {cond} {oid.replace('stemfie_', '')} x{s:g}/x{f:g} | end of {ph} | z={z}mm", fill=(255, 255, 255))
            dr.text((3, 13), f"finger N: {ff} support N: {supf}", fill=(255, 255, 0))
            cols.append(np.asarray(im))
            phases[ph] = {"finger_forces_N": ff, "support_force_N": supf, "part_z_mm": z}
        path = os.path.join(a.figs, f"gentle_closing_{a.hand}_{tag}.jpg")
        Image.fromarray(np.concatenate(cols, axis=1)).save(path, quality=60)
        same = all(rec[k] == stored[k] for k in stored)
        notes[tag] = {"pick": pick, "category": rec["category"], "replay_equals_stored_trial": same, "weak_finger_N": rec["weak_finger_N"],
                      "grasp_obj_shift_mm": rec["grasp_obj_shift_mm"], "touched_before_lift": rec["touched_before_lift"], "phases": phases,
                      "file": os.path.basename(path), "bytes": os.path.getsize(path)}
        print(tag, json.dumps(notes[tag]), flush=True)
        g.renderer.close()
    path = os.path.join(a.out, f"frames_{a.hand}.json")
    if os.path.exists(path):
        notes = {**json.load(open(path)), **notes}
    json.dump(notes, open(path, "w"), indent=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True, choices=sorted(TPS.LABELS))
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", default="search", choices=["plan", "search", "report", "frames"])
    ap.add_argument("--ref", default=None, help="directory with the results of thin_part_support.py (report)")
    ap.add_argument("--figs", default=None)
    ap.add_argument("--pick", nargs="*", default=[])
    ap.add_argument("--objects", nargs="*", default=OBJECTS + list(CONTROL))
    ap.add_argument("--valid", type=int, default=150)
    ap.add_argument("--max-samples", type=int, default=20000)
    ap.add_argument("--support-tol", type=float, default=0.001)
    ap.add_argument("--lib-samples", type=int, default=150000)
    ap.add_argument("--lib-evaluate", type=int, default=4000)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    if a.stage == "plan":
        json.dump(budget(a), open(os.path.join(a.out, "budget.json"), "w"), indent=1)
    elif a.stage == "search":
        run_search(a)
    elif a.stage == "report":
        run_report(a)
    else:
        run_frames(a)


if __name__ == "__main__":
    main()
