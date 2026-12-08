# SPDX-License-Identifier: Apache-2.0
"""Fetch Google Scanned Objects meshes (CC-BY 4.0) from Gazebo Fuel.

Only the geometry (``meshes/model.obj``) is downloaded; textures carry brand
artwork and are not needed for the evaluation.

    python l10_eval/scripts/fetch_gso_objects.py                       # objects in configs/objects.yaml
    python l10_eval/scripts/fetch_gso_objects.py Threshold_Porcelain_Teapot_White
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEST = os.path.join(REPO_ROOT, "ext", "gso_objects")
BASE = "https://fuel.gazebosim.org/1.0/GoogleResearch/models"


def wanted_from_config():
    import yaml

    with open(os.path.join(REPO_ROOT, "l10_eval", "configs", "objects.yaml")) as f:
        cfg = yaml.safe_load(f)
    return [o["gso"]["name"] for o in cfg["objects"].values() if "gso" in o]


def main():
    for name in sys.argv[1:] or wanted_from_config():
        out_dir = os.path.join(DEST, name)
        os.makedirs(out_dir, exist_ok=True)
        meta = json.load(urllib.request.urlopen(f"{BASE}/{name}"))
        if meta.get("owner") != "GoogleResearch":
            raise SystemExit(f"{name}: unexpected owner {meta.get('owner')}")
        with open(os.path.join(out_dir, "fuel_metadata.json"), "w") as f:
            json.dump({k: meta.get(k) for k in ("name", "owner", "license_name", "license_url", "version")}, f, indent=1)
        out = os.path.join(out_dir, "model.obj")
        if not os.path.exists(out):
            urllib.request.urlretrieve(f"{BASE}/{name}/tip/files/meshes/model.obj", out)
        print(f"{name}: {meta.get('license_name')} -> {out}")


if __name__ == "__main__":
    main()
