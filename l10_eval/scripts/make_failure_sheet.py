# SPDX-License-Identifier: Apache-2.0
"""Contact sheet of how grasps fail, from videos written by render_videos.py.

One row per object: for each failure type that has a video, frames at the static check,
at the end of closing and at the end of the trial, with the share of that failure among
all generated candidates of the run.

    python l10_eval/scripts/make_failure_sheet.py --run <run> --videos <run>/videos_nosuccess --objects a b c --out fig.png
"""
import argparse
import collections
import glob
import json
import os

import imageio.v3 as iio
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

ORDER = ["table_collision", "object_collision", "no_contact", "dropped"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--videos", required=True)
    ap.add_argument("--objects", nargs="+", required=True)
    ap.add_argument("--planner", default="diffusion")
    ap.add_argument("--tag", default="all")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cols = [("table_collision", 0.0, "static check"), ("no_contact", 0.0, "at grasp pose"), ("no_contact", 0.6, "closing"), ("no_contact", 0.97, "after closing"),
            ("dropped", 0.5, "closed"), ("dropped", 0.97, "after lift")]
    fig, ax = plt.subplots(len(a.objects), len(cols), figsize=(3.1 * len(cols), 2.5 * len(a.objects)), squeeze=False)
    for i, o in enumerate(a.objects):
        cnt = collections.Counter()
        for f in glob.glob(os.path.join(a.run, "trials", f"{o}_seed*_{a.planner}__{a.tag}_*.json")):
            cnt.update(t["outcome"] for t in json.load(open(f))["trials"])
        n = sum(cnt.values())
        for j, (oc, frac, lab) in enumerate(cols):
            A = ax[i, j]
            A.axis("off")
            vids = sorted(glob.glob(os.path.join(a.videos, o, f"*_{oc}.mp4")))
            if not vids:
                A.text(0.5, 0.5, f"no '{oc}' case", ha="center", va="center", fontsize=8, color="gray")
                continue
            fr = iio.imread(vids[0])
            im = fr[min(len(fr) - 1, int(frac * len(fr)))]
            h, w = im.shape[:2]
            A.imshow(im[int(0.22 * h): int(0.9 * h), int(0.2 * w): int(0.8 * w)])
            A.set_title(f"{o}\n{oc} ({cnt[oc]}/{n} = {100 * cnt[oc] / max(n, 1):.1f}%): {lab}" if j in (0, 1, 4) else lab, fontsize=7)
    plt.tight_layout()
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    plt.savefig(a.out, dpi=95)


if __name__ == "__main__":
    main()
