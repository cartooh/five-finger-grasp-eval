# Analysis 3: targeted check of missing grips

`generated`: candidates of all seeds (full point cloud). `pose match`: approach class and aimed part match the grip. `success, fingers`: lifted with the requested finger group on the requested part.


## Bottle: grasp the cap from above

Generated candidates:

| planner | generated | pose match | collision-free | success | success, fingers |
|---|---|---|---|---|---|
| diffusion | 1200 | 61 | 61 | 22 | 9 |
| moe_topandside | 300 | 0 | 0 | 0 | 0 |

Direct finger placement (IK + static check + lift):

| placement | IK (solutions / starts) | pad error mm | normal error deg | static penetration, pre-opened hand (table / object) mm | approach used | lift outcome | fingers in contact | tilt deg | shake ok | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| thumb+index | ok (46/48) | 0.95 | 31.3 | 0.0 / 0.0 | grasp +Z | dropped | thumb+index | 1.7 | - | reachable, but the object is not held during the lift |
| thumb+middle | ok (33/48) | 1.08 | 38.8 | 0.0 / 1.9 | palm normal | dropped | thumb+middle | 1.3 | - | reachable, but the object is not held during the lift |
| thumb+index+middle | fail (0/48) | 2.78 | 50.4 | - / - | - | - | - | - | - | unreachable: no hand pose puts the pads on the requested points within 4 mm / 50 deg |
| thumb+index, others folded | ok (46/48) | 0.95 | 31.3 | 0.0 / 23.46 | grasp +Z | object_collision | - | - | - | reachable, but the hand intersects the object |

## Flat cup: pinch the wall at the rim from above (one finger inside, one outside)

Generated candidates:

| planner | generated | pose match | collision-free | success | success, fingers |
|---|---|---|---|---|---|
| diffusion | 1200 | 147 | 60 | 34 | 11 |
| moe_topandside | 300 | 1 | 1 | 1 | 0 |

Direct finger placement (IK + static check + lift):

| placement | IK (solutions / starts) | pad error mm | normal error deg | static penetration, pre-opened hand (table / object) mm | approach used | lift outcome | fingers in contact | tilt deg | shake ok | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| thumb inside, index outside | ok (7/48) | 3.23 | 36.4 | 0.0 / 10.63 | along thumb finger | object_collision | - | - | - | reachable, but the hand intersects the object |
| index inside, thumb outside | ok (10/48) | 3.23 | 36.4 | 7.16 / 14.17 | grasp +Z | table_collision | - | - | - | reachable, but the hand is in the table |
| thumb inside, middle outside | ok (24/48) | 1.8 | 30.4 | 6.9 / 12.96 | grasp +Z | table_collision | - | - | - | reachable, but the hand is in the table |
| thumb inside, index outside, others folded | ok (7/48) | 3.23 | 36.4 | 0.0 / 10.63 | along thumb finger | object_collision | - | - | - | reachable, but the hand intersects the object |
| index inside, thumb outside, others folded | ok (10/48) | 3.23 | 36.4 | 7.16 / 14.17 | grasp +Z | table_collision | - | - | - | reachable, but the hand is in the table |

## Flat cup: pinch across the rim from outside with thumb and index/middle wide open

Generated candidates:

| planner | generated | pose match | collision-free | success | success, fingers |
|---|---|---|---|---|---|
| diffusion | 1200 | 147 | 60 | 34 | 16 |
| moe_topandside | 300 | 1 | 1 | 1 | 0 |

Direct finger placement (IK + static check + lift):

| placement | IK (solutions / starts) | pad error mm | normal error deg | static penetration, pre-opened hand (table / object) mm | approach used | lift outcome | fingers in contact | tilt deg | shake ok | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| thumb+index | ok (37/48) | 0.36 | 12.8 | 0.0 / 0.0 | grasp +Z | success | thumb+index | 1.1 | True | reachable and lifts |
| thumb+middle | ok (42/48) | 0.46 | 14.9 | 0.0 / 0.0 | grasp +Z | success | thumb+middle | 1.4 | True | reachable and lifts |
| thumb+index+middle | ok (31/48) | 1.29 | 46.7 | 35.15 / 0.0 | grasp +Z | table_collision | - | - | - | reachable, but the hand is in the table |

## Mug: hook the handle without the thumb (index only / index + middle)

Generated candidates:

| planner | generated | pose match | collision-free | success | success, fingers |
|---|---|---|---|---|---|
| diffusion | 1200 | 47 | 28 | 25 | 0 |
| moe_topandside | 300 | 1 | 1 | 1 | 0 |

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

## Mug: power grasp of the handle (fingers through the handle, thumb on top)

Generated candidates:

| planner | generated | pose match | collision-free | success | success, fingers |
|---|---|---|---|---|---|
| diffusion | 1200 | 47 | 28 | 25 | 19 |
| moe_topandside | 300 | 1 | 1 | 1 | 1 |

Direct finger placement (IK + static check + lift):

| placement | IK (solutions / starts) | pad error mm | normal error deg | static penetration, pre-opened hand (table / object) mm | approach used | lift outcome | fingers in contact | tilt deg | shake ok | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| index through + thumb on top | ok (48/48) | 0.76 | 18.6 | 29.35 / 3.53 | against contact normals | table_collision | - | - | - | reachable, but the hand is in the table |
| index+middle through + thumb on top | ok (45/48) | 1.55 | 9.4 | 29.64 / 0.0 | against contact normals | table_collision | - | - | - | reachable, but the hand is in the table |
| index through + thumb on the outer bar | ok (15/48) | 2.27 | 40.3 | 0.0 / 21.83 | grasp +Z | object_collision | - | - | - | reachable, but the hand intersects the object |

## Teapot: power grasp of the handle

Generated candidates:

| planner | generated | pose match | collision-free | success | success, fingers |
|---|---|---|---|---|---|
| diffusion | 1200 | 338 | 159 | 124 | 110 |
| moe_topandside | 300 | 255 | 193 | 88 | 76 |

Direct finger placement (IK + static check + lift):

| placement | IK (solutions / starts) | pad error mm | normal error deg | static penetration, pre-opened hand (table / object) mm | approach used | lift outcome | fingers in contact | tilt deg | shake ok | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| index through + thumb on the outer bar | ok (16/48) | 2.47 | 40.8 | 0.0 / 21.79 | grasp +Z | object_collision | - | - | - | reachable, but the hand intersects the object |
| index+middle through + thumb on the outer bar | ok (22/48) | 2.86 | 38.2 | 0.0 / 20.81 | grasp +Z | object_collision | - | - | - | reachable, but the hand intersects the object |
