# Analysis 3: targeted check of missing grips

`generated`: candidates of all seeds (full point cloud). `pose match`: approach class and aimed part match the grip. `success, fingers`: lifted with the requested finger group on the requested part.


## Mug: hook the handle without the thumb (index only / index + middle)

Generated candidates:

| planner | generated | pose match | collision-free | success | success, fingers |
|---|---|---|---|---|---|
| diffusion | 1200 | 47 | 28 | 25 | 0 |

Direct finger placement (IK + static check + lift):

| placement | IK (solutions / starts) | pad error mm | normal error deg | static penetration, pre-opened hand (table / object) mm | approach used | lift outcome | fingers in contact | tilt deg | shake ok | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| index under the top of the handle | ok (48/48) | 0.0 | 0.0 | 0.0 / 0.0 | palm normal | dropped | - | 3.7 | - | reachable, but the object is not held during the lift |
| index on the inside of the outer bar | ok (48/48) | 0.0 | 0.0 | 10.49 / 0.0 | grasp +Z | table_collision | - | - | - | reachable, but the hand is in the table |
| index + middle on the inside of the outer bar | ok (48/48) | 0.02 | 0.3 | 28.0 / 0.0 | against contact normals | table_collision | - | - | - | reachable, but the hand is in the table |
| index under the top, thumb left in the open pose | ok (48/48) | 0.0 | 0.0 | 0.0 / 0.0 | palm normal | dropped | - | 3.8 | - | reachable, but the object is not held during the lift |
| index middle phalanx under the top | ok (48/48) | 0.0 | 0.0 | 0.0 / 0.0 | palm normal | dropped | index | 6.1 | - | reachable, but the object is not held during the lift |
| index middle phalanx under the top, others folded | ok (48/48) | 0.0 | 0.0 | 0.0 / 0.4 | palm normal | dropped | index | 148.7 | - | reachable, but the object is not held during the lift |
| index + middle (middle phalanges) under the top | ok (48/48) | 0.86 | 6.8 | 0.0 / 6.12 | world down | object_collision | - | - | - | reachable, but the hand intersects the object |
| index under the top, other fingers folded | ok (48/48) | 0.0 | 0.0 | 0.0 / 0.0 | palm normal | dropped | - | 3.8 | - | reachable, but the object is not held during the lift |
