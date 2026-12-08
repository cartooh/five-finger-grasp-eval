# Summary: tag `all`, planner `diffusion`

Rates pool the seeds. top-1 is given as successes/seeds.

## Success

| object | condition | seeds | top1 | top10 | top100 | grasp_types | shake_ok | tilt_ok | part_match |
|---|---|---|---|---|---|---|---|---|---|
| bottle | full | 3 | 0/3 | 3% | 12% | 7 | 90% | 100% | 78% |
| flat_cup | full | 3 | 0/3 | 0% | 0% | 1 | 100% | 0% | 0% |
| mug | full | 3 | 0/3 | 0% | 7% | 17 | 90% | 90% | 60% |

## Failure breakdown (share of the top-100 candidates)

| object | condition | top100 | table_collision | object_collision | no_contact | dropped |
|---|---|---|---|---|---|---|
| bottle | full | 12% | 33% | 53% | 0% | 2% |
| flat_cup | full | 0% | 98% | 2% | 0% | 0% |
| mug | full | 7% | 77% | 14% | 0% | 2% |

## Grasp variation (per aimed part and approach direction)

`generated` counts candidates by the part they aim at; `success` counts successes by the part the fingers actually hold. Finger-group columns split the successes.

| object | condition | part | approach | generated | feasible | success | pinch (thumb+1) | 3-finger | 4-5 finger | no-thumb hook | other | palm | closing_axis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bottle | full | body | top | 67 | 10 | 14 | 0 | 0 | 14 | 0 | 0 | down:13 sideways:1 | horizontal:14 |
| bottle | full | body | oblique | 103 | 12 | 12 | 0 | 0 | 12 | 0 | 0 | sideways:9 down:3 | horizontal:11 diagonal:1 |
| bottle | full | body | side | 747 | 100 | 96 | 0 | 0 | 96 | 0 | 0 | sideways:95 down:1 | horizontal:87 diagonal:9 |
| bottle | full | body | below | 239 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | cap | top | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| bottle | full | cap | oblique | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| bottle | full | cap | side | 4 | 2 | 14 | 0 | 0 | 14 | 0 | 0 | sideways:13 down:1 | horizontal:10 diagonal:4 |
| bottle | full | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | neck | top | 22 | 22 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | neck | oblique | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | neck | side | 13 | 11 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | diagonal:1 |
| bottle | full | neck | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | top | 105 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | oblique | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | side | 514 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | below | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | side | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| flat_cup | full | rim | below | 137 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | top | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | oblique | 44 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | side | 247 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | below | 62 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | body | top | 151 | 35 | 13 | 2 | 2 | 8 | 0 | 1 | down:12 sideways:1 | horizontal:13 |
| mug | full | body | oblique | 104 | 33 | 13 | 0 | 0 | 13 | 0 | 0 | sideways:10 down:3 | horizontal:13 |
| mug | full | body | side | 644 | 40 | 21 | 0 | 2 | 19 | 0 | 0 | sideways:21 | horizontal:21 |
| mug | full | body | below | 263 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | top | 5 | 0 | 4 | 1 | 0 | 3 | 0 | 0 | down:4 | horizontal:4 |
| mug | full | handle | oblique | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:2 | horizontal:2 |
| mug | full | handle | side | 3 | 0 | 3 | 0 | 1 | 2 | 0 | 0 | sideways:3 | horizontal:3 |
| mug | full | handle | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | rim | top | 0 | 0 | 12 | 0 | 2 | 10 | 0 | 0 | down:11 sideways:1 | horizontal:12 |
| mug | full | rim | oblique | 0 | 0 | 7 | 0 | 0 | 7 | 0 | 0 | sideways:5 down:2 | horizontal:7 |
| mug | full | rim | side | 3 | 1 | 5 | 0 | 2 | 3 | 0 | 0 | sideways:5 | horizontal:3 diagonal:2 |
| mug | full | rim | below | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |

## Missing grasp types

Combinations (object, part, approach) with no success under any condition.

| object | part | approach | generated | collision-free | reason |
|---|---|---|---|---|---|
| bottle | neck | top | 22 | 22 | generated, none holds |
| bottle | neck | oblique | 5 | 5 | generated, none holds |
| flat_cup | bottom | top | 105 | 0 | generated, all collide |
| flat_cup | bottom | oblique | 41 | 0 | generated, all collide |
| flat_cup | bottom | side | 514 | 2 | generated, none holds |
| flat_cup | rim | top | 0 | 0 | never generated |
| flat_cup | rim | oblique | 0 | 0 | never generated |
| flat_cup | wall | top | 39 | 0 | generated, all collide |
| flat_cup | wall | oblique | 44 | 1 | generated, none holds |
| flat_cup | wall | side | 247 | 1 | generated, none holds |
