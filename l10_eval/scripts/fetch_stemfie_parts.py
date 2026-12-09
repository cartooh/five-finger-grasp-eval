# SPDX-License-Identifier: Apache-2.0
"""Fetch official STEMFIE part files (CERN-OHL-W v2) from get.stemfie.org.

Each file is checked against a pinned SHA-256.

    python l10_eval/scripts/fetch_stemfie_parts.py
"""
from __future__ import annotations

import hashlib
import os
import urllib.parse
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEST = os.path.join(REPO_ROOT, "ext", "stemfie_parts")
BASE = "https://get.stemfie.org"
# id: (family folder, part name, SPN, sha256)
PARTS = {
    "screw_short": ("Fasteners - Screws - Fully Threaded - Rounded Head", "Screw FL-RH RHD BU01.00", "SPN-SCR-0084",
                    "e66f6cc8ee52fd6efb32e1d3eaa38a3d5f3bf98678b9d9a5ee36dbdd24aceb7d"),
    "screw_long": ("Fasteners - Screws - Fully Threaded - Rounded Head", "Screw FL-RH RHD BU03.00", "SPN-SCR-0092",
                   "00091da2fabfc1fb0ab9ab7565f830a27eb37b2c08836d2c5eac622455efa838"),
    "nut": ("Fasteners - Nuts - Threaded - Open", "Nut RH BU01.00x00.25", "SPN-NUT-0002",
            "89a56ff92066e76b64137404db38cf8e3f5f6c06154d639e693ec45c87cacea1"),
    "washer": ("Fasteners - Washers - Free", "Washer FRE OCT BU01.00x00.25", "SPN-WSR-0038",
               "8493c36e732163a87ee25e83a11303cefe63fa42807ab2cac7f455715cdd4b33"),
    "beam_1x5": ("Beams - Straight - Standard - Square Ends", "Beam STR STD ESS BU05x01x01", "SPN-BEM-0042",
                 "4c73c63d7477ac33f7562f0c1d7ae69a1152ae368da2706f9bb96849b19ce716"),
    "brace_1x5": ("Braces - Straight - Standard - Round Ends", "Brace STR STD ERR BU05x01x00.25", "SPN-BRC-0004",
                  "bd20068e6922ad07ec9bf0f1800a19af29aee3088b5f36d598a1e4e5d7f59ea7"),
}


def main():
    os.makedirs(DEST, exist_ok=True)
    for pid, (family, name, spn, sha) in PARTS.items():
        out = os.path.join(DEST, f"{pid}.stl")
        if not os.path.exists(out):
            url = f"{BASE}/{urllib.parse.quote(family)}/{urllib.parse.quote(f'{name} - {spn} (stemfie.org).stl')}"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with open(out, "wb") as f:
                f.write(urllib.request.urlopen(req).read())
        got = hashlib.sha256(open(out, "rb").read()).hexdigest()
        if got != sha:
            raise SystemExit(f"{pid}: sha256 mismatch ({got})")
        print(f"{pid}: {spn} ok -> {out}")


if __name__ == "__main__":
    main()
