# SPDX-License-Identifier: Apache-2.0
"""Why did the verdict of a coverage cell change between two builds of the table?

Compares coverage_<hand>.csv of --before and --after for --objects and gives every cell whose
verdict differs one reason class.  The classes are decided from records, in this order:

  label_generated   the verdict from the generated candidates alone differs between the two
                    objects files (--gen-old / --gen-same-format: the same trials, the same
                    record format, only labels and type classification differ) in the same
                    direction as the cell.  Deterministic: no sampling is involved.
  record_format     the verdict from the generated candidates alone differs between
                    --gen-same-format and --gen-new, i.e. only because the re-simulated records
                    carry the parts held after the lift (``holding_parts``) and the old ones do not.
  For the remaining cells the difference comes from the pose search.  The stored example pose
  of the side that has the higher verdict is replayed with the other objects file:
  The example is in the same cell (same type, part, and still strict if the verdict was
  'feasible') with the other objects file as well, so the grasp counts for the cell under both
  label sets and the other search did not draw it.  Then the direct hold counts of the two
  searches (conforming successes / simulated poses of the cell) are compared:
  label_sampling    the counts differ (Fisher exact test, two-sided, p < P_SAMPLING): the labels
                    changed where the search aims, and that changed how often it succeeds.
  resampling_noise  the counts do not differ at that level: not distinguishable from drawing
                    other random poses.
  label_search      the example is in another cell with the other objects file.
  no_example        no stored example for the cell on that side (by-product successes only).

    python l10_eval/scripts/meshfit_classify.py --hand v6 --before <dir> --after <dir> --gen-old <dir> --gen-same-format <dir> \
        --gen-new <dir> --replay-old <json> --replay-new <json> --objects mug teapot bottle pillbottle --out <dir>
"""
from __future__ import annotations

import argparse
import collections
import csv
import json
import os

P_SAMPLING = 0.01
RANK = {None: -1, "unconfirmed": 0, "impossible": 0, "lift_only": 1, "feasible": 2}


def load(d, hand):
    with open(os.path.join(d, f"coverage_{hand}.csv"), newline="") as f:
        return {(r["object"], r["placement"], r["part"], r["type"]): r for r in csv.DictReader(f)}


def differs(ra, rb):
    """Fisher exact test on the direct search counts 'k/n = ..' of two table rows."""
    import re

    from scipy.stats import fisher_exact

    m = [re.match(r"(\d+)/(\d+)", (r or {}).get("hold_search", "")) for r in (ra, rb)]
    if not all(m):
        return False
    (k1, n1), (k2, n2) = [(int(x.group(1)), int(x.group(2))) for x in m]
    return fisher_exact([[k1, n1 - k1], [k2, n2 - k2]])[1] < P_SAMPLING


def sign(x):
    return (x > 0) - (x < 0)


def conforms(reps, key, level):
    """Any replay of an example of cell ``key`` that is in the cell again (and strict, if level is 'feasible')?"""
    ok = False
    for r in reps:
        if (r["object"], r["placement"], r["part"], r["type"]) != key:
            continue
        in_cell = bool(r["success"]) and r["replay_type"] == r["type"] and r["part"] in (r["replay_part"] or "").split("+")
        ok |= in_cell and (level != "feasible" or (bool(r["shake_ok"]) and bool(r["tilt_ok"])))
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hand", required=True)
    ap.add_argument("--before", required=True)
    ap.add_argument("--after", required=True)
    ap.add_argument("--gen-old", required=True)
    ap.add_argument("--gen-same-format", required=True)
    ap.add_argument("--gen-new", required=True)
    ap.add_argument("--replay-old", required=True, help="examples of the old searches replayed with the new objects file")
    ap.add_argument("--replay-new", required=True, help="examples of the new searches replayed with the old objects file")
    ap.add_argument("--objects", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    B, A = load(a.before, a.hand), load(a.after, a.hand)
    go, gs, gn = load(a.gen_old, a.hand), load(a.gen_same_format, a.hand), load(a.gen_new, a.hand)
    rep_old, rep_new = json.load(open(a.replay_old)), json.load(open(a.replay_new))
    v = lambda t, k: (t.get(k) or {}).get("verdict")  # noqa: E731
    rows = []
    for k in sorted(set(B) | set(A)):
        if k[0] not in a.objects or v(B, k) == v(A, k):
            continue
        d = sign(RANK[v(A, k)] - RANK[v(B, k)])
        has = lambda reps: any((r["object"], r["placement"], r["part"], r["type"]) == k for r in reps)  # noqa: E731
        if v(go, k) != v(gs, k) and sign(RANK[v(gs, k)] - RANK[v(go, k)]) == d:
            cls = "label_generated"
        elif v(gs, k) != v(gn, k) and sign(RANK[v(gn, k)] - RANK[v(gs, k)]) == d:
            cls = "record_format"
        elif d < 0:
            cls = "resampling" if conforms(rep_old, k, v(B, k)) else ("label_search" if has(rep_old) else "no_example")
        else:  # the ranks of two different verdicts of these tables always differ
            cls = "resampling" if conforms(rep_new, k, v(A, k)) else ("label_search" if has(rep_new) else "no_example")
        if cls == "resampling":
            cls = "label_sampling" if differs(B.get(k), A.get(k)) else "resampling_noise"
        f = lambda r: "" if not r else f"{r['hold_generated']}; {r['hold_search']} (+{r['byproduct_successes']}; {r['search_shake_and_tilt_ok']})"  # noqa: E731
        rows.append(dict(hand=a.hand, object=k[0], placement=k[1], part=k[2], type=k[3], single_part=int("+" not in k[2]), before=v(B, k) or "(no row)", after=v(A, k) or "(no row)",
                         reason=cls, before_generated_search=f(B.get(k)), after_generated_search=f(A.get(k)),
                         generated_only_before=v(go, k) or "", generated_only_after=v(gn, k) or ""))
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"verdict_changes_{a.hand}.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for single in (1, 0):
        c = collections.Counter(r["reason"] for r in rows if r["single_part"] == single)
        print(a.hand, "single-part" if single else "combined-part", sum(c.values()), dict(c))


if __name__ == "__main__":
    main()
