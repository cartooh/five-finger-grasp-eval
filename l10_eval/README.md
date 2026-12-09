# LinkerHand L10 on GraspGenX: MuJoCo 4 grasp evaluation

[日本語版](README.ja.md) · [Open issues](ISSUES.md) · [Licences](LICENSES.md) · [Upstream PR draft](docs/UPSTREAM_PR_DRAFT.md)

## Purpose
Add the five-finger LinkerHand L10 to GraspGenX, evaluate the generated grasps in MuJoCo 4 (hand only, object on a table), find which grasps are missing and why, and improve the result without a simulator in the loop. Only public code, models, data and papers are used.

Every statement below is marked **[measured]** (value produced by a command in this repository, file given) or **[guess]** (interpretation, not proven).

## Environment
Two environments, coupled only through files (`.npz` grasps in, `.json` trials out):

| env | Python | contents | why |
|---|---|---|---|
| `.venv` | 3.11 | GraspGenX (`uv sync --python 3.11 --extra visualization --extra training`) | GraspGenX runs on 3.11 with CUDA **[measured]**; `--extra training` is needed because `demo_object_mesh.py` imports `h5py` |
| `.venv-sim` | 3.12 | `pip install -r l10_eval/requirements-sim.txt` (mujoco 4.1.0, numpy, scipy, trimesh, coacd, ...) | MuJoCo 4 needs Python >= 3.11; kept apart so that GraspGenX pins are untouched |

MuJoCo 4 points: assets are passed through `MjVfs` (`scene.py`); no `solmix`, no `mjContact.H`; `scene.py` asserts `mujoco >= 4.0.1`.

## Folder layout
```
assets/x_grippers/linkerhand_l10/   L10 gripper config for GraspGenX (URDF, meshes, config.json)
l10_eval/
  configs/      objects.yaml (objects, parts, licences), targeted_grasps.yaml
  scripts/      fetch_* (downloads), build_l10_gripper_config.py, prepare_objects.py, make_scenes.py,
                generate_grasps.py (.venv), run_eval.py, summarize.py, compare_variants.py,
                analyze_table.py, make_filtered_grasps.py, run_targeted.py, place_fingers.py,
                assembly_grasps.py, pinch_exposure.py, render_videos.py, check_videos.py
  src/l10eval/  hand.py scene.py trial.py objects.py pointcloud.py describe.py geomfilter.py ik.py render.py
  assets/objects/  redistributable object meshes (Git LFS)
  results/<date>_<condition>/  scenes/ grasps/ trials/ + tables; trial files are named
                <object>_seed<k>_<cloud>_<planner>__<tag>_<commit>.json
  docs/         figures, sample_videos/ (a few samples only), UPSTREAM_PR_DRAFT.md
ext/            downloads (git-ignored): weights, RoboTwin objects, source URDF
```
Videos are **not** committed (except six samples); `render_videos.py` regenerates them and `check_videos.py` verifies that every video shows the outcome recorded in `trials/`.

## Reproduction
```bash
bash l10_eval/scripts/fetch_linkerhand_urdf.sh
python l10_eval/scripts/build_l10_gripper_config.py --figure              # .venv
python l10_eval/scripts/fetch_robotwin_objects.py && python l10_eval/scripts/fetch_gso_objects.py && python l10_eval/scripts/fetch_stemfie_parts.py
python l10_eval/scripts/prepare_objects.py                                 # .venv-sim from here unless noted
RUN=l10_eval/results/<date>_base
python l10_eval/scripts/make_scenes.py --out $RUN/scenes --seeds 0 1 2
python l10_eval/scripts/generate_grasps.py --scenes $RUN/scenes --out $RUN/grasps --num-grasps 400   # .venv
python l10_eval/scripts/run_eval.py --run $RUN --tag all --top-k 400
python l10_eval/scripts/summarize.py --run $RUN --tag all
python l10_eval/scripts/analyze_table.py --run $RUN --tag all
python l10_eval/scripts/make_filtered_grasps.py --run $RUN && python l10_eval/scripts/run_eval.py --run $RUN --tag all --top-k 100 --only filter
python l10_eval/scripts/compare_variants.py --run $RUN --planners diffusion diffusion-filter diffusion-retreat-filter --out $RUN/compare_filter.md
python l10_eval/scripts/run_targeted.py --run $RUN --planners diffusion moe_topandside --videos
python l10_eval/scripts/assembly_grasps.py --out $RUN/assembly --videos
python l10_eval/scripts/render_videos.py --run $RUN --tag all && python l10_eval/scripts/check_videos.py --run $RUN --tag all
```

## L10 gripper config
- Source: `linker-bot/linkerhand-urdf`, `archive/l10v6/right` (Apache-2.0). 20 joints, 10 actuated, 10 coupled (PIP = 1.18 x MCP, DIP = 0.7493 x MCP; thumb MCP = 2.24 x, IP = 2.38 x CMC pitch) **[measured: URDF]**.
- `type: revolute_3f`, `symmetric: false`: every five-finger hand in `gripper_descriptions` (inspire_hand, surge_hand, sharpa_wave, wuji_hand) is configured this way, with a tilted `world` joint so that the thumb-finger gap opens along +Z **[measured: their config.json]**. `parallel_2f`/`revolute_2f` would describe a symmetric two-jaw closing, which the L10 does not have.
- Open box 134 x 35 x 40 mm at z = 167 mm; the closed pose is the numerically found thumb-index fingertip meeting pose. Figure: `docs/figs/l10_config.png`.
- Check against the manual **[measured: PDFs of L10B / L20 Lite manuals]**: 10 DoF / 20 joints agrees; joint ranges do not agree with `l10v6` for most joints, and `l10v6` is an older revision. See ISSUES 1.

### Which L10 revision is used, and why
Checked in the full history of `linker-bot/linkerhand-urdf` at commit `49f26021` (2026-10-20, head of `main`) **[measured: `git log`, `git show` in `ext/linkerhand-urdf`]**.

**Adopted: `archive/l10v6/right` (the old V6 revision).** The only change to the file is the added `world` link and `world_joint`.

| | old V6: `archive/l10v6/right` (adopted) | current: `L20lite/right` (what the upstream README row "L10" links to) | first upload: `l10/right` on 2025-06-03 (no longer in the tree) |
|---|---|---|---|
| robot name | `linkerhand_l10v6_right` | `linkerhand_l20lite_right` (`linkerhand_l10_7_right.urdf` while the folder was still `l10/`) | `linker_hand_l10_right` |
| links / joints | 21 / 20 | 21 / 20 | 26 / 25 |
| link names | `hand_base_link`, `thumb_metacarpals_base1`, `thumb_metacarpals_base2`, `thumb_metacarpals`, `thumb_proximal`, `thumb_distal`, `index_metacarpals`, `index_proximal`, `index_middle`, `index_distal`, `middle_proximal`, `middle_middle`, `middle_distal`, `ring_metacarpals`, `ring_proximal`, `ring_middle`, `ring_distal`, `pinky_metacarpals`, `pinky_proximal`, `pinky_middle`, `pinky_distal` | **identical list** | `base_link`, `thumb_link0`-`thumb_link5`, `index_link0`-`index_link4`, `middle_link0`-`middle_link3`, `ring_link0`-`ring_link4`, `little_link0`-`little_link4` |
| `ring_link3`, `thumb_link4` | **absent** | **absent** | **present** |

- `ring_link3` and `thumb_link4` exist in neither the old V6 nor the current folder. They belong only to the first L10 upload: right hand from 2025-06-03 until it was replaced on 2025-06-19, left hand until 2025-08-01. No URDF at the head of `main` contains them.
- There is **no folder named `L10` at the head of `main`**. History: `l10v6/` added 2025-08-01 -> moved to `old/l10v6/` 2025-10-20 -> moved to `Archive/l10v6/` in commit `a242d17` (**2026-05-18 14:11:40 +0800**, "refactor: archive legacy models and add L20lite/O20 assets") -> renamed to `archive/l10v6/` in `f276108` (2026-05-18 16:11:40 +0800). The same commit `a242d17` renamed the then-current `l10/` (the V7 model) to `L20lite/`.
- Old V6 and current differ in the numbers, not the names: all 20 joint limits, all 10 coupling ratios and all 20 joint origins are different (e.g. DIP = 0.7493 x MCP -> 0.46 x MCP, PIP 1.18 -> 1.30/1.34, thumb MCP 2.24 -> 1.38 x CMC pitch, thumb roll range -0.785..0.785 -> 0..1.03 rad).

Why V6 was adopted: at the pinned commit it is the only model in the repository that still carries the name L10 (folder and robot name), and the task named "linkerhand-urdf (L10)". This is a weak reason. The model the manufacturer currently lists as L10 is the `L20lite` folder, and the manual that could be read (L10B / L20 Lite) describes that lineage. **All results in this README are for the V6 kinematics and should not be assumed to hold for the current hand**; the hook, pinch and aperture findings depend directly on the coupling ratios that changed. Re-running with `L20lite` is the first item in [ISSUES.md](ISSUES.md).

## Evaluation method
Conventions follow DexGraspBench (tabletop lift, friction 0.6 / torsional 0.02, elliptic cones, `impratio` 10, `noslip` 2, grasp files with `obj_pose`, `pregrasp_qpos`, `grasp_qpos`, `squeeze_qpos`); its code has no licence and was not copied.
- Hand base: a physical body with 3 slide + 3 hinge joints driven by position actuators (not mocap). Fingers: position actuators with a torque limit (0.6 N*m, about 7 N at a fingertip) and a ratchet (a joint does not move back), as a stand-in for the non-backdrivable transmission. Finger self-collision is off.
- Sequence: static check of the open hand at the grasp pose -> approach from 10 cm -> close -> lift 15 cm -> hold -> shake (10 mm, 3 Hz, three axes).
- **Success** = object raised >= 10 cm and still in contact. Recorded separately: survives the shake, tilt < 30 deg, contact on the part the grasp aimed at.
- **Failures**: `table_collision`, `object_collision` (open hand deeper than 5 mm / 10 mm, or blocked on approach), `no_contact`, `dropped`.
- Conditions: full point cloud and single depth view; top-1 / top-10 / top-100 by discriminator confidence; 3 seeds (object yaw and camera).
- An evaluator fault was found and fixed by rendering one trial: with contact-stop closing the grip force fell to about 1.3 N when the object shifted; with torque-limited closing the per-finger force stays at 6-8 N (can, seed 0: 19 -> 39 successes of 100) **[measured]**.

### What the numbers mean
- **top-1** is what a robot that executes the best-ranked grasp gets: the target there is 100%.
- **top-10 / top-100** are yield: how much of the candidate list is usable. A low value is not a failure by itself if the top of the list is good, but it shows how much the ranking can be trusted.
- **grasp types** counts distinct (part, approach, finger group) among successes: diversity, reported separately from top-1.

## Results (run `results/2026-12-09_base`, 17 objects x 3 seeds x 2 clouds)
All tables: `results/2026-12-09_base/summary_all_diffusion.md`. Excerpt, full cloud **[measured]**:

| object | top-1 | top-10 | top-100 | grasp types | table collision | dropped |
|---|---|---|---|---|---|---|
| bottle | 3/3 | 100% | 84% | 1 | 10% | 0% |
| pill bottle | 3/3 | 77% | 64% | 3 | 30% | 0% |
| can | 1/3 | 33% | 38% | 7 | 56% | 3% |
| teapot | 1/3 | 23% | 28% | 18 | 22% | 38% |
| mug | 0/3 | 3% | 18% | 12 | 78% | 3% |
| NIST M16 bolt | 1/3 | 3% | 5% | 4 | 93% | 0% |
| flat cup | 0/3 | 0% | 0% | 0 | 100% | 0% |
| pegs, nut, gear, STEMFIE parts, screwdriver (lying) | 0/3 | 0% | 0% | 0 | 97-100% | 0% |

Over everything: top-1 17/102, top-100 14%. Single view against full cloud differs by 0-11 points per object in either direction (can 49% vs 38%, teapot 15% vs 28%); with 3 seeds no direction can be claimed.

### 1. Why candidates sink into the table (`results/2026-12-09_base/analysis_table.md`, `figs/table_collision_*.png`)
- **[measured]** 17-28% of all candidates approach from below the horizontal for every object, including ones lying flat. The generator sees only the object points; nothing tells it where the table is.
- **[measured]** For objects lower than about 45 mm, 83-100% of candidates put the open hand more than 5 mm into the table (median depth 65-91 mm); the lowest link is the palm (`hand_base_link`) in every row. The grasp frame origin is the hand base, 167 mm behind the grasp centre, and the hand is 190 mm wide, so a side approach at the height of a low object cannot clear the table.
- **[measured]** In 73-100% of those cases the points inside the open box reach down to the table (z < 2 mm): the grasp is built around the bottom of the object.
- **[measured]** The geometric test agrees with the simulator's static check on 99.9% of 17,200 candidates.

### 2. Grasp variation and missing grasps (`results/2026-12-09_base/summary_all_diffusion.md`, sections "Grasp variation", "Missing grasp types")
Per object, part and approach the table lists generated / collision-free / successful candidates, fingers used, palm direction and wrist roll. Not found among the top-100: bottle from the top, flat cup wall/rim from the top, mug handle from the side, and every grasp of the low assembly parts.

### 3. Missing grasps: generated or not, and whose fault (`results/2026-12-09_base/targeted/targeted.md`)
Counts are over all 1,200 diffusion candidates per object (full cloud) **[measured]**:

| grip | generated (pose match) | collision-free | success | direct finger placement (IK + lift) | conclusion |
|---|---|---|---|---|---|
| bottle, cap from above | 61 | 61 | 22 | thumb+index reachable but drops (0.5 kg on a 37 mm cap) | generated but ranked low (none in the top-100): **ranking**, not the hand |
| flat cup, across the rim from outside | 147 | 60 | 34 | thumb+index and thumb+middle both lift | hand can do it (open pad distance 165 mm vs 89 mm cup); candidates exist but 59% are in the table: **no table knowledge** |
| flat cup, wall pinched inside/outside | (same poses) | | 11 with pinch fingers | IK solutions exist but the hand is 7-14 mm inside cup or table | **[guess]** hand geometry (thumb about 23 mm thick, coupled flexion) |
| mug handle, hook without thumb | 47 | 28 | 0 with hook fingers | pose reachable (48/48 IK), never holds through the lift | the evaluation closes all fingers, so a hook can only appear by accident (0 cases); placed directly, the hook does not hold. Not proven impossible |
| mug handle, fingers through + thumb | 47 | 28 | 19 | table or object collision in all 3 placements | four fingers need 75 mm (pitch 20 mm, width 17 mm), the hole is about 28 x 43 mm: a full power grasp **cannot fit** **[measured]**; one finger fits |

Alternative generator (GraspMoE, OBB candidates "top and side", top-100 only): totals 16/102 top-1, 16% top-100, against 17/102 and 14%. It gives no bottle-top and one flat-cup-top candidate in its top-100 (`results/2026-12-09_base/compare_planners.md`) **[measured]**.

L10 config ablation (sweep volume changed, 400 candidates x 3 seeds, bottle / flat cup / mug; `results/2026-12-09_sweep-*`) **[measured]**:

| sweep volume | bottle-top candidates / successes | flat-cup rim candidates / successes | success of all 400 (bottle / flat cup / mug) |
|---|---|---|---|
| as configured (134 mm wide, z 167 mm) | 61 / 22 | 147 / 34 | 49% / 4% / 18% |
| narrow (100 mm) | 75 / 32 | 204 / 33 | 52% / 3% / 20% |
| wide (165 mm) | 71 / 30 | 132 / 33 | 49% / 4% / 19% |
| shallow (z 120 mm) | 22 / 10 | 83 / 0 | 12% / 0% / 7% |

Width matters little; the depth of the grasp centre matters a lot. The configured value is not the cause of the missing grasps.

### 4. Targeted finger placement (`scripts/place_fingers.py`)
Input: surface points and the finger for each. Output: IK result (hand pose + actuated joints, coupled joints follow; the collision-free solution is chosen among 48 starts), static penetration, approach direction, lift outcome, optional video.
```bash
python l10_eval/scripts/place_fingers.py --json '{"object":"flat_cup","contacts":[{"finger":"thumb","point":[0.0425,0,0.03]},{"finger":"index","point":[-0.0425,0,0.03]}]}' --video out.mp4
```

### 5. Assembly parts (`results/2026-12-09_base/assembly/assembly.md`)
- **Screw, thumb+index pinch [measured]**: STEMFIE screws lying on the table (5 mm high): 0 successes in 1,152 poses; when the fingertips just touch the table the pinch line is still 24 mm above it. M16 bolt standing (41 mm): 11 successes of 192 poses, 10 survive the shake.
- **Screwdriver [measured]**: lying on the table, 0 of the top-100 generated grasps lift it (14% of the candidates left after the screening of section 6). Standing on its handle: power grasp 56/60 collision-free poses succeed; torque about the axis held up to a median 0.64 N*m (max 0.81); thumb+index pinch 0.14 N*m (max 0.21). The pinch value matches 2 x 7 N x 0.6 x 15 mm = 0.13 N*m; the power-grasp value depends on the ratchet model (ISSUES 4).

### 6. Improvement: over-generate, screen geometrically, then rank (`results/2026-12-09_base/compare_filter.md`)
400 candidates per scene; drop those whose open hand reaches > 5 mm below the table plane or encloses observed points; evaluate the top-100 of the rest. No simulator is used for the screening. **[measured]**

| variant | top-1 | top-10 | top-100 | object-conditions with a success |
|---|---|---|---|---|
| diffusion | 17/102 (17%) | 14% | 14% | 13/34 |
| + screening | 34/102 (33%) | 48% | 61% | 18/34 |
| + retreat along the approach axis (<= 30 mm), then screening | 34/102 (33%) | 31% | 40% | 20/34 |

Examples (full cloud, top-1): can 1/3 -> 3/3, mug 0/3 -> 3/3, flat cup 0/3 -> 2/3, M16 bolt 1/3 -> 3/3. For the lowest parts fewer than 100 candidates survive (peg: 5 per scene), so "top-100" there is over fewer trials. Dropped grasps become the main failure (mug 24%, flat cup 46%, teapot 51%).

Ranking rules compared offline on the same simulated candidates (`scripts/rerank_offline.py`, `results/2026-12-09_base/rerank_all.md`, `rerank_robotwin.md`) **[measured]**: on the four RoboTwin objects (bottle, can, mug, pill bottle; 24 scenes) screening gives top-1 22/24, top-10 95%, top-100 84% (confidence only: 15/24, 56%, 53%). Adding a bonus for approaching from above (`confidence + w x downward component`) brings bottle-top grasps into the top-100 only at w = 1.0 (133 candidates, 59 successes over 6 scenes) and costs top-1 there (bottle 6/6 -> 4/6; all objects 34/102 -> 24/102) while grasp types rise 173 -> 193. The weights were tried on the same data they are reported on.

### 7. Robustness (`results/2026-12-09_base/compare_robustness.md`; screened candidates, seed 0, top-50) **[measured]**

| setting | top-1 | top-10 | top-50 |
|---|---|---|---|
| default (friction 0.6, 0.6 N*m, mass x1) | 10/34 | 50% | 57% |
| friction 0.3 / 1.0 | 9/34 / 12/34 | 42% / 56% | 46% / 64% |
| grasp torque 0.3 / 1.2 N*m | 10/34 / 9/34 | 46% / 51% | 51% / 59% |
| mass x0.5 / x2 | 10/34 / 10/34 | 52% / 48% | 60% / 52% |

Friction has the largest effect (flat cup top-50: 16% / 52% / 76%).

## Coverage of grasp variations (`results/2026-12-09_coverage/`)

Question: for every object, placement and part, which ways of holding it does the hand achieve, and which are missing for what reason?

**Axes.** Object x part (labels in `configs/objects.yaml`), placement (`configs/placements.yaml`: standing / lying / upside down), approach (top / oblique / side / below), wrist (palm direction, thumb side) and grasp type (`src/l10eval/taxonomy.py`, after the GRASP taxonomy of Feix et al.): power, 4-5-finger precision, tripod, thumb+index, thumb+middle, thumb+ring/little, lateral, rim from outside, hook with 1 / 2 / 3+ fingers (no thumb), fingers+palm (no thumb), finger(s) through the handle with the thumb on the body, the same with the thumb on top of the handle. The type of a successful grasp is decided from the fingers that carry the object after the lift.

**Verdict per cell** (`coverage_<hand>.md`, `.csv`):

| verdict | meaning |
|---|---|
| feasible | at least one grasp of this type on this part lifted the object, survived the shake and kept it within 30 deg |
| lift only | lifted, but every example fell in the shake or tilted 30 deg or more |
| unconfirmed | no success; the number of poses tried is given |
| impossible | shown by a computation (`configs/impossible_<hand>.yaml`); only the four-finger grip through the mug and teapot handles |

Success rates are given with the number of trials and the Wilson 95 % interval. "Unconfirmed" is never reported as "impossible".

**Evidence.** (1) all generated candidates of the base run and of nine extra placements (not only the top-ranked); (2) the earlier targeted finger placements; (3) a pose search (`scripts/grasp_search.py`) that samples hand poses and finger pre-shapes per cell, without the generator and without prescribing contact points. Budget per cell, fixed before running: 20,000 sampled poses, of which the first 60 that pass the static checks (table <= 5 mm, object <= 3 mm, collision-free straight approach) are simulated. A success counts for the cell only if the realised type and part match; other successes are listed as by-products of the cell they belong to and do not enter its rate. With 0 of 60, the upper end of the 95 % interval is about 6 %.

**Second hand revision.** `assets/x_grippers/linkerhand_l20lite/` holds a config for the current L20lite URDF (the revision that replaced the archived V6; see "Which L10 revision is used"). The open pose is self-made: thumb roll is chosen automatically as the value at which the closing thumb and index tips come closest (0.0515 rad), thumb yaw at its limit (1.4 rad). It has not been checked against a real hand.

### Results **[measured]**

The counts include three search rounds and the brace. "Mesh-fitted" is the table rebuilt with part labels of mug, teapot, bottle and pill bottle corrected against the meshes (`results/2026-12-09_coverage_meshfit/`, see "Follow-up checks"); for these four objects that table is the one to use.

| | V6 | L20lite | V6 (mesh-fitted) | L20lite (mesh-fitted) |
|---|---|---|---|---|
| cells | 767 | 721 | 751 | 712 |
| feasible | 384 | 371 | 356 | 350 |
| lift only | 67 | 37 | 56 | 45 |
| unconfirmed | 314 | 311 | 337 | 315 |
| impossible | 2 | 2 | 2 | 2 |
| feasible or lift-only cells without any success among generated candidates (found only by the pose search) | 266 | 260 | 263 | 256 |
| ... with successes among generated candidates but none in the confidence top-100 | 88 | 60 | 69 | 62 |
| top-1, confidence only (102 scenes) | 17 | 16 |
| top-1 after geometric screening | 34 | 35 |
| top-100 success after screening | 61 % | 71 % |

The cell counts differ between the hands because a cell also appears when a grasp on a combination of parts was observed.

- **No stable grasp by any method** (generated candidates, pose search, tip pinch): STEMFIE short and long screw lying, STEMFIE nut, STEMFIE washer, STEMFIE brace (3-5 mm high), on both hands.
- **Only by the pose search**: round peg, square peg, M16 nut, STEMFIE beam, standing short screw. The generator's candidates for these objects are in the table in 98.7-99.8 % of cases.
- **Hook without thumb on a handle**: two fingers hold mug and teapot on both hands; one finger lifts them but they hang tilted by 64-68 deg ("lift only").
- **Thumb on top of the handle**: feasible on the teapot (both hands) and on the mug handle only with L20lite.
- **Teapot body alone**: V6 4-5-finger precision only; L20lite none in 53-60 simulated poses per type.
- Per-object counts of types, approaches, wrist classes and patterns: `object_summary_<hand>.md`. Differences between the hands with the kinematic quantities behind them: `compare_v6_l20lite.md`.

**Tip pinch of small parts on the table** (`scripts/tip_pinch_search.py`, `tip_pinch/`): thumb and index tips placed 0.5-1.5 mm above the table on either side of the part. Thumb+index only: M16 nut (13 mm high) 84/188 on V6 and 43/128 on L20lite; round peg (16 mm) 60/150 and 48/66. Parts of 5 mm or less: 0 of 53-122 on both hands. In the best poses found, another part of the hand reaches 3.3 mm (V6) or 2.9 mm (L20lite) below the tips; this is the best value found, not a proven bound. A variant in which the wrist follows the table with 2 N while closing (`TrialParams.press_force`, off by default, results kept apart in `*_press.json`) did not help.

**Ranking, with separate data for choosing and for reporting** (`rerank_split_<hand>.md`). The weight of a bonus for approaching from above was chosen on half of the objects with seed 0 and reported on the other objects and seeds. On the held-out data the bonus lowers top-1 (V6 15/32 -> 8/32, L20lite 11/32 -> 8/32) and raises the number of distinct successful grasp patterns (114 -> 142, 111 -> 130). Recommended ranking therefore stays "geometric screening, then confidence".

**How failures look**: `docs/figs/failures_no_success_v6.png`; videos are regenerated by `scripts/render_videos.py` and `scripts/render_failure_cases.py` (no contact / not lifted / slipped / fell in the shake / tilted), whose manifests record that every re-rendered video shows the recorded category. One image per cell found by the search is in `results/2026-12-09_coverage/examples/` (videos are regenerated by `grasp_search.py --render`). When re-rendered, 179 of 181 V6 examples and 193 of 193 L20lite examples of round 1 reproduce the success (round 2: 38 of 39 and 27 of 27).

### Follow-up checks **[measured unless marked]**

The table above includes the second and third search rounds and the STEMFIE brace. Cells that have a second round pool 120 simulated poses from two samplers (more with a third round), the others 60 (`search_sources` column); the second round was aimed at cells chosen after seeing the first, so its rates are not the success rate of the improved sampler.

- **Second search round** (`round2/`, cells without a strict success only; sampler changed so that the palm does not go into the table). Of the cells with no success at all in round 1, 8 of 143 (V6) and 8 of 136 (L20lite) became feasible. Power grasps on lying objects still fail: the object is lifted (e.g. V6 bottle lying 52/60) but the palm stays 3-4 cm away, so the grasp counts as a 4-5-finger precision grasp. In round 1, 93-100 % of the power poses for these cells were rejected because the hand was in the table.
- **What the type names mean in the code** (`docs/GRASP_TYPES.ja.md`, figures `docs/figs/grasp_types_<hand>.png`): the classifier is looser than the names. `type_rule_check.md` replays the stored examples and tests name-level definitions from contact positions and normals: rim from outside on opposite sides 9/10 and 9/10 (V6 / L20lite); pinch and tripod with distal links only 90/109 and 105/116; lateral with the thumb on the radial side of the index 14/29 and 9/25 (25/29 and 21/25 with a 60 deg instead of a 45 deg threshold, so this depends on an uncalibrated threshold); handle types with a holding finger through the opening 13/13 and 9/10. The verdicts in the table still use the looser rules; read "lateral" as "thumb and index, side contact not verified".
- **Position error** (`robustness_<hand>.md`): each stored example replayed with offsets of 1 mm and 1 deg (8 variants). Of the examples that are strict at the nominal pose (152 V6, 170 L20lite), none on V6 and 2 on L20lite hold in 2 or fewer variants. One example per cell; the width of the successful region per cell was not measured.
- **Thin parts and fingertip reach** (`pinch_reach.md`, `docs/figs/pinch_reach_<hand>.png`): with thumb and index tips 12.5 mm apart, the higher of the two contact points could not be brought below 3.59 mm (V6) or 4.16 mm (L20lite) above the table without the hand entering the table; the nut, washer and brace are 3.13 mm high. The limiting shapes are the two distal links themselves, not other fingers or the palm. For the 5 mm screws the contact is below the top but 1.0-1.6 mm above the axis. These are the best values found by sampling, with convex collision hulls; the cells stay "unconfirmed" (DECISIONS D21). **[estimate]** For this closing pattern the 3.13 mm parts are limited by the fingertip shape rather than by the search.
- **STEMFIE brace** (62.5 x 12.5 x 3.1 mm, `brace.md`): no lift on either hand from generated candidates, screening or the pose search (12 cells per hand, all unconfirmed).
- **Sensitivity to the open pose, both hands** (`config_sensitivity_both.md`, `l20lite_config_sensitivity.md`, 6 objects): with thumb roll at baseline +0 / +0.45 / +0.95 rad, lift rate of the screened top-100 is 61 -> 36 -> 17 % on V6 and 66 -> 43 -> 28 % on L20lite; all 36 scenes drop at +0.45 rad. The difference between the hands is about 10 points (L20lite higher in 27 of 36 scenes), smaller than the effect of the open pose (25-30 points per 0.45 rad). The baselines were chosen differently: a fixed hand-picked roll on V6 (-0.4 rad), an automatically chosen one on L20lite. Applying L20lite's automatic rule to V6 selects -0.0785 rad and lowers V6 to 45 % (`open_pose_rule.md`); on V6 the rule moves opposite to performance, so it is not a fair way to align the two. Best tested against best tested (V6 at -0.55 rad 63 %, L20lite at 0.0 rad 69 %), L20lite is 9.0 points higher (29 of 36 scenes), about the size of the change caused by +-0.15 rad around a baseline (7-8 points).
- **Nut and washer with gentler closing** (`thin_support/gentle_closing.md`): slower closing changes nothing. Halving the force limit raises L20lite on the pedestal from 4-5/150 to 22-26/150 (nut) and from 0 to 4-6/150 (washer); no gain on V6 or at the table edge. Failures on the pedestal are parts that rotate between the fingertips and pop out.
- **Third search round (power grasps)** (`round3/`): a sampler that puts the palm on the object before closing, run only on power cells that were not feasible. Strict successes in 9 of 32 cells (V6) and 6 of 36 (L20lite); none for parts whose top is about 26 mm or lower. In 5 of the 15 successful examples the palm force is 2 N or less, so they are not wrap-around grasps.
- **Replay under changed conditions** (`stress.md`, column `example_under_stress` of the coverage table): of the examples that pass the strict test (V6 174, L20lite 186), those still passing are 104 / 106 with twice the mass, 166 / 175 with half the mass, 63 / 54 with half the friction, 169 / 146 with finger self-collision on. Cells passing all three of mass x2, friction x0.5 and self-collision: 52 (V6), 38 (L20lite). "Feasible" therefore means feasible at friction 0.6, the configured mass and with fingers allowed to pass through each other.
- **Thin parts on other supports** (`thin_support/`): on a pedestal narrower than the part, or overhanging the table edge, screws and the brace become feasible (e.g. long screw on L20lite 41/150 on the pedestal, 68/150 at the edge); nut and washer stay near 0. On the table there is no valid pose even when 1 mm of table penetration is allowed. The main failure is knocking the part away.
- **Object config checked against the meshes** (`meshfit.md`, `results/2026-12-09_coverage_meshfit/`): part expressions of mug, teapot, bottle and pill bottle did not match the meshes (on the teapot 58-69 % of the points labelled handle or spout are on the belly). Simulation outcomes do not change (0 of 13,600 trials per hand). Because part labels change, the search was rerun for the four objects and the table rebuilt in a separate folder. Verdicts changed in 37 (V6) and 30 (L20lite) single-part cells of these objects: label change 14 / 12, record format 5 / 0, resampling noise 6 / 7, undetermined 12 / 11. Main changes: neck pinches on the standing bottle become feasible (thumb+index on L20lite 0/120 -> 27/120); power, tripod and 4-5-finger grasps on the teapot lid become unconfirmed (they were holding the handle). The handle-hole box keeps its original width, because narrowing it to the measured handle makes hole detection worse (D24). Stress replay and the offset check have not been redone for the new examples of the four objects.
- **Error in building the tables, corrected**: `coverage_l20lite` and `object_summary_l20lite` had been built without selecting the hand, so types were assigned with V6 kinematics. Rebuilding changed counts in 60 rows, removed one row and added two; no verdict changed. The table scripts now stop when the hand label and the selected hand model do not match.

Choices made along the way, with the alternatives and reasons, are recorded in `docs/DECISIONS.md`.

## Limits
- No arm: reachability and collisions of the arm on the way are not checked.
- Simulation only; nothing was validated on hardware.
- The L10 config (frame, sweep volume, closed pose) is self-made and uses an older URDF revision.
- 3 seeds; 100 (or 400) candidates per scene; robustness on 1 seed and 50 candidates.
- Simplifications: no finger self-collision, convex-hull link shapes, convex decomposition of objects (<= 48 hulls), rigid contacts, guessed fingertip force, ratchet closing.
- Substitutes: no teapot in RoboTwin 2.0 (Google Scanned Objects used, also for the flat cup); NIST parts and the screwdriver are primitive shapes; object masses are assumed values.
