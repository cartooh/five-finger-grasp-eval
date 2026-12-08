# SPDX-License-Identifier: Apache-2.0
"""Prepare all (or the named) objects: canonical frame, convex pieces, part labels.

    python l10_eval/scripts/prepare_objects.py [--force] [--figure out.png] [ids ...]
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from l10eval import objects  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--figure", default=None, help="write a part-label overview figure")
    a = ap.parse_args()
    cfg = objects.load_config()
    ids = a.ids or list(cfg)
    for i in ids:
        d = objects.prepare(i, cfg, force=a.force)
        m = objects.load_prepared(i, cfg)["meta"]
        print(f"{i:22s} ext_mm={[round(e * 1000) for e in m['extents']]} hulls={m['n_hulls']:2d} "
              f"mass={m['mass']} parts={m['part_fraction']} -> {os.path.relpath(d, objects.REPO_ROOT)}")
    if a.figure:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import numpy as np

        n = len(ids)
        fig, ax = plt.subplots(2, n, figsize=(2.6 * n, 5.4), squeeze=False)
        for k, i in enumerate(ids):
            o = objects.load_prepared(i, cfg)
            P, L = o["points"][::4] * 1000, o["labels"][::4]
            for row, (u, v) in enumerate([(0, 2), (0, 1)]):
                A = ax[row, k]
                for li, name in enumerate(o["label_names"]):
                    s = L == li
                    A.scatter(P[s, u], P[s, v], s=0.5, label=name)
                A.set_aspect("equal")
                A.set_title(f"{i}\n{'side x-z' if row == 0 else 'top x-y'} [mm]", fontsize=8)
                A.tick_params(labelsize=6)
                if row == 0:
                    A.legend(fontsize=6, markerscale=8, loc="upper right")
        plt.tight_layout()
        plt.savefig(a.figure, dpi=80)


if __name__ == "__main__":
    main()
