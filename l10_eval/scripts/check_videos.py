# SPDX-License-Identifier: Apache-2.0
"""Cross-check videos against the numbers in results/.

For every entry of <videos>/manifest_<tag>.json: the video file exists and is non-empty, the
trial file still records the same outcome for that rank, and the outcome obtained while
rendering equals the recorded one (lift height within 2 mm).  Exits non-zero on any mismatch.

    python l10_eval/scripts/check_videos.py --run l10_eval/results/<run> --tag base [--videos DIR]
"""
import argparse
import json
import os
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--tag", default="base")
    ap.add_argument("--videos", default=None)
    a = ap.parse_args()
    vdir = a.videos or os.path.join(a.run, "videos")
    manifest = json.load(open(os.path.join(vdir, f"manifest_{a.tag}.json")))
    bad = 0
    for e in manifest:
        problems = []
        p = os.path.join(vdir, e["video"])
        if not (os.path.isfile(p) and os.path.getsize(p) > 0):
            problems.append("video missing")
        tf = os.path.join(a.run, "trials", e["trial_file"])
        if not os.path.isfile(tf):
            problems.append("trial file missing")
        else:
            t = json.load(open(tf))["trials"][e["rank"]]
            if t["rank"] != e["rank"] or t["outcome"] != e["recorded_outcome"]:
                problems.append(f"trial file now says {t['outcome']}")
        if e["rendered_outcome"] != e["recorded_outcome"]:
            problems.append(f"rendered {e['rendered_outcome']} != recorded {e['recorded_outcome']}")
        a_, b_ = e.get("recorded_lift_dz_mm"), e.get("rendered_lift_dz_mm")
        if a_ is not None and b_ is not None and abs(a_ - b_) > 2.0:
            problems.append(f"lift height differs: {a_} vs {b_} mm")
        if e.get("recorded_shake_ok") != e.get("rendered_shake_ok"):
            problems.append("shake result differs")
        if problems:
            bad += 1
            print(f"MISMATCH {e['video']}: {'; '.join(problems)}")
    print(f"{len(manifest) - bad}/{len(manifest)} videos consistent with results")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
