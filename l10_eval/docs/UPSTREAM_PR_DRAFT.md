# Draft: add LinkerHand L10 (five-finger hand) and a MuJoCo lift evaluation

## What this adds
- `assets/x_grippers/linkerhand_l10/`: URDF (from linker-bot/linkerhand-urdf, Apache-2.0, with a `world` link added), meshes, `config.json` (`type: revolute_3f`, `symmetric: false`), merged visual and collision meshes. Built with the same six steps as `scripts/gripper_config_wizard.py`; `l10_eval/scripts/build_l10_gripper_config.py` reproduces them without the GUI.
- `l10_eval/`: a self-contained MuJoCo (>= 4.0.1) evaluation of generated grasps: tabletop lift test with a force-limited closing hand, failure breakdown, grasp-variation tables, a simulator-free geometric filter, and analysis scripts. It reads the grasps from files, so it does not add dependencies to GraspGenX itself.

## Why `revolute_3f`
All five-finger hands already in `gripper_descriptions` (inspire_hand, surge_hand, sharpa_wave, wuji_hand) use `revolute_3f` with `symmetric: false` and a tilted `world` joint so that the gap between thumb and fingers opens along +Z. The L10 config follows that convention.

## Notes for reviewers
- No model weights and no third-party object meshes without a redistribution licence are included; they are fetched by scripts.
- Open-box width of the L10 (0.134 m) is slightly above the widths of the `revolute_3f` grippers seen in training (0.097-0.121 m).
- The base install needs the `training` extra for `demo_object_mesh.py` (`h5py` import); this is unrelated to the L10 addition.
- If gripper additions are preferred as a contribution to the `gripper_descriptions` dataset instead of `assets/x_grippers/`, the folder can be moved as is.

## Test
`python scripts/demo_object_mesh.py --gripper_name linkerhand_l10 ...` runs; `l10_eval/README.md` lists the full reproduction commands and results.
