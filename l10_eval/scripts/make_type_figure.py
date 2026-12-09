# SPDX-License-Identifier: Apache-2.0
"""One figure that shows every grasp type of the coverage table on a real example.

The grasp types are defined in code (``l10eval.taxonomy.classify``) and the pose
constraints used to look for them in ``grasp_search.sample`` / ``grasp_search.preshapes``.
This script confirms them visually: for each type it takes example poses stored by the
pose search (``search_<hand>.json``, field ``example_pose``), replays them with the same
trial as everywhere else and keeps the picture at the start of the hold phase (object
lifted).  The replay is classified again, so a panel is marked

    strict     lifted, kept through the shake, tilt below the limit, and the replay is of the type
    lift only  lifted and of the type, but not strict
    MISMATCH   the replay did not reproduce the type (shown anyway, with what it gave)

Candidates are ordered: strict examples first, then the part on which the type is easiest
to recognise (rim for rim_outside, handle for hook / through types, body otherwise), then
well-known objects (mug, teapot, bottle, ...); the first candidate whose replay is strict is used, otherwise the best
replay seen.  Types without a stored example pose (types that are not searched for and
only occur as by-products) get a text panel with their counts.

Camera: look-at half-way between the object and the centre of the hand-object contacts,
0.38 m away; of several azimuths / elevations the view is kept in which the hand links
that touch the object are least hidden (pixel count in a segmentation image, relative to
the best view of each link; the worst link decides).

    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/make_type_figure.py --hand v6 \
        --search l10_eval/results/<run>/search_v6.json --out l10_eval/docs/figs/grasp_types_v6.png
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

GRIPPERS = {"v6": "linkerhand_l10", "l20lite": "linkerhand_l20lite"}
PREFERRED = ["mug", "teapot", "bottle", "can", "flat_cup", "screwdriver", "pillbottle"]
AZIMUTHS = (20, 65, 110, 155, 200, 245, 290, 335)
ELEVATIONS = (-20, -50)
DISTANCE = 0.38
MAX_REPLAYS = 4

# One line per type: the rule as coded in taxonomy.base_type / taxonomy.classify.
RULE_JA = {
    "power": "親指+他の指3本以上+掌が接触",
    "multi_tip": "親指+他の指3本以上、掌は非接触",
    "tripod": "親指+他の指ちょうど2本(掌は不問)",
    "pinch_ti": "親指+人差し指のみ(掌は不問)",
    "pinch_tm": "親指+中指のみ(掌は不問)",
    "pinch_other": "親指+薬指または小指のみ(掌は不問)",
    "lateral": "親指+人差し指で、親指腹が人差し指の横方向にある",
    "rim_outside": "親指+指1-2本、開き>=縁外径の60%、接触はrim/wall/bodyのみ",
    "hook1": "親指も掌も非接触、指1本",
    "hook2": "親指も掌も非接触、指2本",
    "hook3p": "親指も掌も非接触、指3本以上",
    "finger_palm": "親指なし、指1本以上+掌",
    "through_thumb": "親指+指、指腹が取っ手の穴の箱の中",
    "through_thumb_top": "穴に指+親指が取っ手に接触し通した指より5mm以上高い",
    "other": "親指のみ/掌のみ/接触なし",
}
RULE_EN = {
    "power": "thumb + >= 3 other fingers + palm in contact",
    "multi_tip": "thumb + >= 3 other fingers, no palm contact",
    "tripod": "thumb + exactly 2 other fingers (palm ignored)",
    "pinch_ti": "thumb + index only (palm ignored)",
    "pinch_tm": "thumb + middle only (palm ignored)",
    "pinch_other": "thumb + ring or pinky only (palm ignored)",
    "lateral": "thumb + index, thumb pad lateral of the index pad",
    "rim_outside": "thumb + 1-2 fingers, aperture >= 60 % rim diameter, contacts on rim/wall/body only",
    "hook1": "no thumb, no palm, 1 finger",
    "hook2": "no thumb, no palm, 2 fingers",
    "hook3p": "no thumb, no palm, >= 3 fingers",
    "finger_palm": "no thumb, >= 1 finger + palm",
    "through_thumb": "thumb + finger(s), a finger pad inside the handle-hole box",
    "through_thumb_top": "finger in the hole + thumb on the handle, > 5 mm above the fingers",
    "other": "thumb only / palm only / nothing",
}
TYPE_EN = {
    "power": "power (palm + thumb + >= 3 fingers)", "multi_tip": "4-5 finger precision (no palm)", "tripod": "3-finger pinch",
    "pinch_ti": "thumb + index", "pinch_tm": "thumb + middle", "pinch_other": "thumb + ring/pinky", "lateral": "lateral pinch",
    "rim_outside": "rim held from outside", "hook1": "hook (1 finger)", "hook2": "hook (2 fingers)", "hook3p": "hook (>= 3 fingers)",
    "finger_palm": "finger(s) against palm (no thumb)", "through_thumb": "finger through hole + thumb",
    "through_thumb_top": "finger through hole + thumb on top of handle", "other": "other",
}
TXT = {
    True: dict(strict="厳密成功", lift="持ち上げのみ(厳密成功ではない)", mismatch="再生が型を再現せず", holding="保持", replay="再生結果",
               none="姿勢つきの例なし(探索対象外の型)", byprod="他セルの副産物として: 持ち上げ {a} 回 / 厳密成功 {b} 回", nostrict="厳密成功の例なし",
               title="把持型の定義と確認図", legend="各パネル: 型 / 物体・置き方・部位 / コード上の判定規則 / 再生結果(保持した指)"),
    False: dict(strict="strict success", lift="lift only (not strict)", mismatch="replay does not reproduce the type", holding="holding", replay="replay",
                none="no stored example pose (type is not searched for)", byprod="as by-product of other cells: {a} lifts / {b} strict", nostrict="no strict example",
                title="Grasp types: definition and visual check", legend="panel: type / object, placement, part / coded rule / replay result (holding fingers)"),
}


def japanese_font():
    """Name of a matplotlib-usable font with Japanese glyphs, or None."""
    from matplotlib import font_manager as fm

    wanted = ("Noto Sans CJK JP", "Noto Sans JP", "IPAexGothic", "IPAGothic", "TakaoGothic", "VL Gothic", "Noto Serif CJK JP")
    have = {f.name for f in fm.fontManager.ttflist}
    for w in wanted:
        if w in have:
            return w
    try:  # fonts that fontconfig knows but matplotlib has not indexed
        out = subprocess.run(["fc-list", ":lang=ja", "file"], capture_output=True, text=True, timeout=20).stdout
    except (OSError, subprocess.SubprocessError):
        return None
    for line in sorted(out.splitlines()):
        path = line.split(":")[0].strip()
        if path.lower().endswith((".ttf", ".otf", ".ttc")) and "serif" not in os.path.basename(path).lower():
            try:
                fm.fontManager.addfont(path)
                return fm.FontProperties(fname=path).get_name()
            except (OSError, RuntimeError):
                continue
    return None


def candidates(recs, typ):
    """Stored examples of the type: strict first, then the typical part, well-known objects, upright placement, stable order."""
    part = "rim" if typ == "rim_outside" else "handle" if typ.startswith(("hook", "through")) else "body"

    def key(r):
        o = r["object"]
        return (not r["example_pose"].get("strict"), r["part"] != part, PREFERRED.index(o) if o in PREFERRED else len(PREFERRED), r["placement"] != "upright",
                not r["example_pose"].get("shake_ok"), o, r["placement"], r["part"])
    return sorted((r for r in recs if r["type"] == typ and r.get("example_pose")), key=key)


def make_shooter(rd, mujoco, np, sim):
    class HoldShot(rd.Recorder):
        """Renders only once, at the first step of the hold phase, from the best of several views."""

        def __init__(self, model):
            super().__init__(model, distance=DISTANCE)
            self.view = None

        def capture(self, m, d, phase, force=False):
            if self.frames or not phase.startswith("hold"):
                return
            bodies, pts = set(), []
            for i in range(d.ncon):
                c = d.contact[i]
                ka, kb = sim.geom_kind.get(int(c.geom[0])), sim.geom_kind.get(int(c.geom[1]))
                if "object" in (ka, kb) and None not in (ka, kb) and "table" not in (ka, kb):
                    g = int(c.geom[1] if ka == "object" else c.geom[0])
                    bodies.add(int(m.geom_bodyid[g]))
                    pts.append(np.array(c.pos))
            obj_p = np.array(d.xpos[sim.obj_body])
            self.cam.lookat[:] = 0.5 * (obj_p + np.mean(pts, axis=0)) if pts else obj_p
            views = [(az, el) for el in ELEVATIONS for az in AZIMUTHS]
            counts = np.zeros((len(views), max(len(bodies), 1)))
            order = sorted(bodies)
            self.renderer.enable_segmentation_rendering()
            for v, (az, el) in enumerate(views):
                self.cam.azimuth, self.cam.elevation = az, el
                self.renderer.update_scene(d, camera=self.cam, scene_option=self.opt)
                seg = self.renderer.render()
                gid = seg[..., 0][seg[..., 1] == int(mujoco.mjtObj.mjOBJ_GEOM)]
                bid = m.geom_bodyid[gid[gid >= 0]]
                for k, b in enumerate(order):
                    counts[v, k] = np.count_nonzero(bid == b)
            self.renderer.disable_segmentation_rendering()
            rel = counts / np.maximum(counts.max(axis=0, keepdims=True), 1.0)
            best = int(np.argmax(rel.min(axis=1) + 1e-3 * rel.mean(axis=1)))
            self.cam.azimuth, self.cam.elevation = views[best]
            self.view = dict(azimuth=views[best][0], elevation=views[best][1], worst_link_visibility=round(float(rel[best].min()), 2))
            self.renderer.update_scene(d, camera=self.cam, scene_option=self.opt)
            self.frames.append(self.renderer.render().copy())
            self.phases.append(phase)

    return HoldShot


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--hand", required=True, help="hand label of the search file (v6, l20lite)")
    ap.add_argument("--search", required=True, help="search_<hand>.json written by grasp_search.py")
    ap.add_argument("--out", required=True, help="output PNG")
    ap.add_argument("--panels-dir", default=None, help="optional: also write each panel picture as <dir>/<hand>__<type>.png")
    ap.add_argument("--english", action="store_true", help="English labels even if a Japanese font is available")
    a = ap.parse_args()
    if a.hand in GRIPPERS:
        os.environ.setdefault("L10EVAL_GRIPPER", GRIPPERS[a.hand])
    os.environ.setdefault("MUJOCO_GL", "egl")

    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import mujoco
    import numpy as np

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import grasp_search as gs  # also puts ../src on the path
    from l10eval import hand as H, render as rd, taxonomy, trial

    if a.hand in GRIPPERS and H.GRIPPER_NAME != GRIPPERS[a.hand]:
        sys.exit(f"--hand {a.hand} expects L10EVAL_GRIPPER={GRIPPERS[a.hand]}, but the loaded gripper is {H.GRIPPER_NAME}")

    font = None if a.english else japanese_font()
    ja = font is not None
    if ja:
        matplotlib.rcParams["font.family"] = font
    print("labels:", f"Japanese ({font})" if ja else "English (no Japanese font used)")
    txt, rule, tname = TXT[ja], (RULE_JA if ja else RULE_EN), (taxonomy.TYPE_JA if ja else TYPE_EN)

    recs = json.load(open(a.search))
    gs._init(a.hand)
    panels, report = [], []
    for typ in taxonomy.TYPES:
        of_type = [r for r in recs if r["type"] == typ]
        cands = candidates(recs, typ)
        best = None
        for r in cands[:MAX_REPLAYS]:
            c = gs.context(r["object"], r["placement"])
            e = r["example_pose"]
            rec = make_shooter(rd, mujoco, np, c["sim"])(c["sim"].m)
            tp = trial.TrialParams(open_cfg=e["open_cfg"], flex_joints=tuple(e["flex"]), hook=e["hook"], approach_dir=tuple(e["approach"]), pregrasp_dist=0.06)
            T = np.array(e["T"])
            res = c["sim"].run(T, c["pos"], c["quat"], tp, rec)
            frame, view = (rec.frames[0] if rec.frames else None), rec.view
            rec.close()
            real, part, hf = None, "", []
            if res.get("success"):
                hf, hp = taxonomy.holding(res)
                real = taxonomy.classify(hf, hp, res.get("joint_pos_at_grasp"), gs._S["kin"], gs._S["cfg"][r["object"]], T, c["pos"], c["Ro"])
                part = taxonomy.part_label(hp)
            conform = real == typ and r["part"] in part.split("+")
            strict = conform and bool(res.get("shake_ok")) and bool(res.get("tilt_ok"))
            status = "strict" if strict else "lift" if conform else "mismatch"
            cur = dict(rec=r, frame=frame, view=view, status=status, real=real, part=part, holding=hf, outcome=res["outcome"], stored_strict=bool(e.get("strict")))
            if frame is not None and (best is None or ("strict", "lift", "mismatch").index(status) < ("strict", "lift", "mismatch").index(best["status"])):
                best = cur
            if strict:
                break
        if a.panels_dir and best is not None:
            os.makedirs(a.panels_dir, exist_ok=True)
            plt.imsave(os.path.join(a.panels_dir, f"{a.hand}__{typ}.png"), best["frame"])
        panels.append((typ, best, of_type))
        report.append(dict(type=typ, n_stored_examples=len(cands), n_stored_strict=sum(bool(r["example_pose"].get("strict")) for r in cands),
                           n_lift_counted=sum(r["n_success"] for r in of_type), n_strict_counted=sum(r["n_strict"] for r in of_type),
                           shown=None if best is None else dict(object=best["rec"]["object"], placement=best["rec"]["placement"], part=best["rec"]["part"], status=best["status"],
                                                                replay_type=best["real"], replay_part=best["part"], holding=best["holding"], view=best["view"])))
        print(json.dumps(report[-1], ensure_ascii=False), flush=True)

    ncol = 5
    nrow = -(-len(panels) // ncol)
    fig, axes = plt.subplots(nrow, ncol, figsize=(4.3 * ncol, 4.45 * nrow))
    colour = {"strict": "#1a7f37", "lift": "#b06000", "mismatch": "#c62828"}
    for ax, (typ, best, of_type) in zip(axes.ravel(), panels):
        ax.set_xticks([])
        ax.set_yticks([])
        head = f"{tname[typ]}  [{typ}]\n"
        if best is None:
            ax.set_facecolor("#eeeeee")
            n_lift, n_strict = sum(r["n_success"] for r in of_type), sum(r["n_strict"] for r in of_type)
            ax.text(0.5, 0.5, txt["none"] + "\n\n" + txt["byprod"].format(a=n_lift, b=n_strict), ha="center", va="center", fontsize=9, transform=ax.transAxes, wrap=True)
            ax.set_title(head + "-\n" + rule[typ], fontsize=8.5, loc="left")
            continue
        r = best["rec"]
        ax.imshow(best["frame"])
        ax.set_title(head + f"{r['object']} ({r['placement']}) / {r['part']}\n{rule[typ]}", fontsize=8.5, loc="left")
        line = txt[best["status"]]
        if best["status"] == "mismatch":
            line += f": {best['real'] or best['outcome']}"
        elif best["status"] == "lift" and not any(x["example_pose"].get("strict") for x in of_type if x.get("example_pose")):
            line += " / " + txt["nostrict"]
        ax.set_xlabel(f"{txt['replay']}: {line}\n{txt['holding']}: {', '.join(best['holding']) or '-'}", fontsize=8.5, color=colour[best["status"]], loc="left")
        for s in ax.spines.values():
            s.set_edgecolor(colour[best["status"]])
            s.set_linewidth(2)
    for ax in axes.ravel()[len(panels):]:
        ax.axis("off")
    fig.suptitle(f"{txt['title']}  ({a.hand}, {H.GRIPPER_NAME})\n{txt['legend']}", fontsize=12)
    fig.tight_layout(rect=(0, 0, 1, 0.965), h_pad=2.2)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    fig.savefig(a.out, dpi=110)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
