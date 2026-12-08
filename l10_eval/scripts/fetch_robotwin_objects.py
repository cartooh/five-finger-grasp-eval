# SPDX-License-Identifier: Apache-2.0
"""Fetch selected RoboTwin 2.0 object assets without downloading the 3.7 GB archive.

The objects ship as one ``objects.zip`` on Hugging Face
(dataset ``TianxingChen/RoboTwin2.0``, labelled MIT).  This script reads the zip's
central directory and the requested members with HTTP range requests.

The assets are *not* committed to this repository (see l10_eval/LICENSES.md);
run this script to obtain them:

    python l10_eval/scripts/fetch_robotwin_objects.py            # objects in configs/objects.yaml
    python l10_eval/scripts/fetch_robotwin_objects.py 039_mug:3  # explicit <folder>:<variant>
"""
from __future__ import annotations

import io
import os
import sys
import urllib.request
import zipfile

URL = "https://huggingface.co/datasets/TianxingChen/RoboTwin2.0/resolve/main/objects.zip"
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEST = os.path.join(REPO_ROOT, "ext", "robotwin_objects")


class HttpRangeFile(io.RawIOBase):
    """Read-only, seekable file object backed by HTTP range requests."""

    def __init__(self, url: str):
        head = urllib.request.urlopen(urllib.request.Request(url, method="HEAD"))
        self.url = head.geturl()
        self.size = int(head.headers["Content-Length"])
        self.pos = 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, offset, whence=0):
        self.pos = offset if whence == 0 else (self.pos + offset if whence == 1 else self.size + offset)
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size or len(b) == 0:
            return 0
        end = min(self.pos + len(b), self.size) - 1
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{end}"})
        data = urllib.request.urlopen(req).read()
        b[: len(data)] = data
        self.pos += len(data)
        return len(data)


def wanted_from_config():
    import yaml

    with open(os.path.join(REPO_ROOT, "l10_eval", "configs", "objects.yaml")) as f:
        cfg = yaml.safe_load(f)
    return [
        f"{o['robotwin']['folder']}:{o['robotwin']['variant']}"
        for o in cfg["objects"].values()
        if "robotwin" in o
    ]


def main():
    specs = sys.argv[1:] or wanted_from_config()
    zf = zipfile.ZipFile(io.BufferedReader(HttpRangeFile(URL), buffer_size=4 << 20))
    names = set(zf.namelist())
    for spec in specs:
        folder, variant = spec.split(":")
        members = [
            f"objects/{folder}/model_data{variant}.json",
            f"objects/{folder}/points_info.json",
            f"objects/{folder}/visual/base{variant}.glb",
            f"objects/{folder}/collision/base{variant}.glb",
        ]
        for m in members:
            if m not in names:
                print(f"  (not in archive: {m})")
                continue
            out = os.path.join(DEST, m[len("objects/") :])
            if os.path.exists(out):
                continue
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as f:
                f.write(zf.read(m))
            print(f"  fetched {m} ({os.path.getsize(out)} bytes)")
    print(f"done -> {DEST}")


if __name__ == "__main__":
    main()
