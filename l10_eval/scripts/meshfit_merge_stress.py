# SPDX-License-Identifier: Apache-2.0
"""Combine two stress_<hand>.csv files of stress_examples.py into one that covers all objects.

The rows of --objects are taken from --new (a replay of other example poses of these objects),
all other rows from --base.  Rows of --objects in --base and rows of other objects in --new are
dropped.  Only the rounds named in --rounds are taken from --new (the base file holds rounds 1
and 2).  The result is sorted like the output of stress_examples.py.

    python l10_eval/scripts/meshfit_merge_stress.py --base <dir>/stress_v6.csv --new <dir2>/stress_v6.csv \
        --objects mug teapot bottle pillbottle --out <dir3>/stress_v6.csv
"""
from __future__ import annotations

import argparse
import csv


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--objects", nargs="+", required=True)
    ap.add_argument("--rounds", type=int, nargs="+", default=[1, 2], help="rounds taken from --new")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    with open(a.base, newline="") as f:
        rd = csv.reader(f)
        head = next(rd)
        base = list(rd)
    with open(a.new, newline="") as f:
        rd = csv.reader(f)
        assert next(rd) == head, "the two files have different columns"
        new = list(rd)
    io, ir = head.index("object"), head.index("round")
    keep = [r for r in base if r[io] not in a.objects]
    take = [r for r in new if r[io] in a.objects and int(r[ir]) in a.rounds]
    rows = sorted(keep + take, key=lambda r: (r[0], r[1], r[2], r[3], int(r[ir])))
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(rows)
    print(f"{len(rows)} rows: {len(keep)} from the base file ({len(base) - len(keep)} dropped), {len(take)} from the new file ({len(new) - len(take)} dropped)")


if __name__ == "__main__":
    main()
