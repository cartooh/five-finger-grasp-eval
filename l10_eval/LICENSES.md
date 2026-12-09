# Licences of everything used by `l10_eval`

| item | source | licence | in this repository? |
|---|---|---|---|
| GraspGenX code | https://github.com/NVlabs/GraspGenX | Apache-2.0 (`LICENSE`) | yes (fork) |
| GraspGenX model weights | https://huggingface.co/adithyamurali/GraspGenXModel (downloaded automatically by GraspGenX on first import) | NVIDIA Open Model License | **no** - downloaded to `ext/`, never committed |
| gripper_descriptions (other hands, read only for comparison) | https://huggingface.co/datasets/adithyamurali/gripper_descriptions (cloned by GraspGenX to `ext/gripper_descriptions`) | see that dataset | no |
| LinkerHand L10 URDF and meshes (`archive/l10v6/right`) | https://github.com/linker-bot/linkerhand-urdf | Apache-2.0 | yes: `assets/x_grippers/linkerhand_l10/` (with `LICENSE.txt`, `NOTICE.md` listing the changes) |
| RoboTwin 2.0 objects (mug, bottle, pill bottle, can) | Hugging Face `TianxingChen/RoboTwin2.0`, `objects.zip` | repository labelled MIT; origin of the individual meshes is not documented | **no** - `scripts/fetch_robotwin_objects.py` downloads only the needed entries; derived meshes stay in `ext/` |
| Google Scanned Objects (flat cup = ramekin, teapot) | Gazebo Fuel, "Google Research" collection | CC-BY 4.0 | converted geometry in `l10_eval/assets/objects/` (attribution: Google Research, *Google Scanned Objects*, Downs et al. 2022; changes: rescaled, re-centred, convex decomposition, textures dropped) |
| STEMFIE parts (screws, nut, washer, beam, brace) | https://get.stemfie.org (official files, pinned by SHA-256 in `scripts/fetch_stemfie_parts.py`) | CERN-OHL-W v2 (designs); "STEMFIE" is a trademark of its owner | converted geometry in `l10_eval/assets/objects/stemfie_*` (changes: unit conversion, re-centring, convex decomposition). The same licence applies to these derived files |
| NIST assembly task board parts (pegs, M16 bolt/nut, gear) | nominal dimensions of the NIST Assembly Task Board parts (published by NIST) and ISO metric sizes | NIST material is US public domain; vendor CAD files are **not** used | shapes re-created from the nominal dimensions by `l10eval/objects.py` (simplified: no threads, gear teeth visual only) |
| Screwdriver | self-made (cylinder handle + shaft) | Apache-2.0 (this repository) | yes |
| DexGraspBench (BODex) | https://github.com/JYChen18/DexGraspBench | **no licence file** | no code copied; only the published conventions (file fields, lift test, friction values) were followed and re-implemented |
| MuJoCo 4.1.0 | PyPI `mujoco` | Apache-2.0 | dependency |
| `l10_eval/` code, configs, results | this work | Apache-2.0 | yes |
