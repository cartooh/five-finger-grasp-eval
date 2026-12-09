# SPDX-License-Identifier: Apache-2.0
"""Extra tables for ``open_pose_rule.md`` (the main tables come from ``config_sensitivity.py``).

  1. outcome breakdown of the screened top-100 per run (lift / dropped / no contact / collisions) and
     the share of non-colliding candidates whose thumb touched the object at the end of closing
  2. per run: pooled screened top-100 lift and strict rates, and the mean of the per-scene rates
  3. ``--spread "label:run a:run b:run c"``: for runs that differ only in thumb roll (same hand), per scene
     max - min of the screened top-100 lift rate; mean and max over scenes, and max - min of the pooled rates

    python l10_eval/scripts/open_pose_rule_tables.py --runs "V6 -0.4=<run>" ... \
        --objects mug flat_cup bottle can teapot nist_bolt_m16 --seeds 0 1 2 --spread "V6:V6 -0.55:V6 -0.4:V6 -0.25"
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config_sensitivity import COLLISION, frac, load, strict  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True, help="label=run folder (join several folders with +)")
    ap.add_argument("--objects", nargs="+", required=True)
    ap.add_argument("--seeds", nargs="+", type=int, default=[0])
    ap.add_argument("--conditions", nargs="+", default=["full", "single"])
    ap.add_argument("--spread", nargs="*", default=[])
    a = ap.parse_args()
    runs = [r.split("=", 1) for r in a.runs]
    scenes = [(o, s, c) for o in a.objects for s in a.seeds for c in a.conditions]
    scr = {n: load(p, "diffusion-filter", a.objects, a.seeds) for n, p in runs}

    print(f"\n### outcome of the screened top-100 ({len(scenes)} scenes requested)\n")
    print("| config | scenes | simulated | lift | dropped | no contact | object collision | table collision | other | thumb touched the object (collisions excluded) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for n, _ in runs:
        top = [t for k in scenes if k in scr[n] for t in scr[n][k][:100]]
        cnt = {}
        for t in top:
            cnt[t["outcome"]] = cnt.get(t["outcome"], 0) + 1
        known = ("success", "dropped", "no_contact", "object_collision", "table_collision")
        free = [t for t in top if t["outcome"] not in COLLISION]
        thumb = sum("thumb" in t.get("fingers_in_contact", []) for t in free)
        print(f"| {n} | {sum(k in scr[n] for k in scenes)} | {len(top)} | " + " | ".join(str(cnt.get(k, 0)) for k in known)
              + f" | {sum(v for k, v in cnt.items() if k not in known)} | {frac(thumb, len(free))} |")

    def rate(n, key, ok):
        top = scr[n][key][:100]
        return 100.0 * sum(ok(t) for t in top) / len(top) if top else None

    print("\n### pooled rate and mean of the per-scene rates (screened top-100)\n")
    print("| config | scenes | lift, pooled | lift, mean of scene rates [%] | strict, pooled | strict, mean of scene rates [%] |\n|---|---|---|---|---|---|")
    for n, _ in runs:
        keys = [k for k in scenes if k in scr[n] and scr[n][k]]
        top = [t for k in keys for t in scr[n][k][:100]]
        ml = sum(rate(n, k, lambda t: bool(t["success"])) for k in keys) / len(keys)
        ms = sum(rate(n, k, strict) for k in keys) / len(keys)
        print(f"| {n} | {len(keys)} | {frac(sum(t['success'] for t in top), len(top), True)} | {ml:.1f} | {frac(sum(strict(t) for t in top), len(top), True)} | {ms:.1f} |")

    if a.spread:
        print("\n### spread over thumb roll within one hand (screened top-100 lift)\n")
        print("| hand | configs | scenes | pooled rates [%] | max - min of pooled rates [points] | per scene max - min: mean [points] | median | max | scenes where the middle config is the highest |")
        print("|---|---|---|---|---|---|---|---|---|")
        for spec in a.spread:
            label, *names = spec.split(":")
            keys = [k for k in scenes if all(k in scr[n] and scr[n][k] for n in names)]
            pooled = []
            for n in names:
                top = [t for k in keys for t in scr[n][k][:100]]
                pooled.append(100.0 * sum(t["success"] for t in top) / len(top))
            rng, mid_best = [], 0
            for k in keys:
                r = [rate(n, k, lambda t: bool(t["success"])) for n in names]
                rng.append(max(r) - min(r))
                mid_best += len(names) == 3 and r[1] >= max(r)
            rng.sort()
            print(f"| {label} | {' / '.join(names)} | {len(keys)} | {' / '.join(f'{p:.1f}' for p in pooled)} | {max(pooled) - min(pooled):.1f} "
                  f"| {sum(rng) / len(rng):.1f} | {rng[len(rng) // 2]:.1f} | {rng[-1]:.1f} | {mid_best if len(names) == 3 else '-'} |")


if __name__ == "__main__":
    main()
