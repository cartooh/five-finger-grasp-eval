# Summary: tag `all`, planner `diffusion`

Rates pool the seeds. top-1 is given as successes/seeds.

## Success

| object | condition | seeds | top1 | top10 | top100 | grasp_types | shake_ok | tilt_ok | part_match |
|---|---|---|---|---|---|---|---|---|---|
| bottle | full | 3 | 3/3 | 100% | 49% | 13 | 95% | 100% | 84% |
| flat_cup | full | 3 | 0/3 | 0% | 4% | 11 | 93% | 98% | 4% |
| mug | full | 3 | 0/3 | 3% | 19% | 22 | 95% | 95% | 67% |

## Failure breakdown (share of the top-100 candidates)

| object | condition | top100 | table_collision | object_collision | no_contact | dropped |
|---|---|---|---|---|---|---|
| bottle | full | 49% | 33% | 10% | 2% | 7% |
| flat_cup | full | 4% | 90% | 2% | 0% | 4% |
| mug | full | 19% | 73% | 3% | 0% | 5% |

## Grasp variation (per aimed part and approach direction)

`generated` counts candidates by the part they aim at; `success` counts successes by the part the fingers actually hold. Finger-group columns split the successes.

| object | condition | part | approach | generated | feasible | success | pinch (thumb+1) | 3-finger | 4-5 finger | no-thumb hook | other | palm | closing_axis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bottle | full | body | top | 20 | 7 | 28 | 0 | 1 | 27 | 0 | 0 | down:27 sideways:1 | horizontal:28 |
| bottle | full | body | oblique | 88 | 47 | 62 | 0 | 0 | 62 | 0 | 0 | sideways:49 down:13 | horizontal:58 diagonal:4 |
| bottle | full | body | side | 667 | 443 | 432 | 0 | 0 | 432 | 0 | 0 | sideways:429 down:3 | horizontal:400 diagonal:32 |
| bottle | full | body | below | 242 | 8 | 8 | 0 | 0 | 8 | 0 | 0 | sideways:8 | horizontal:8 |
| bottle | full | cap | top | 29 | 29 | 6 | 0 | 3 | 3 | 0 | 0 | down:6 | horizontal:6 |
| bottle | full | cap | oblique | 11 | 11 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:2 | horizontal:2 |
| bottle | full | cap | side | 17 | 17 | 29 | 0 | 1 | 28 | 0 | 0 | sideways:28 down:1 | horizontal:24 diagonal:5 |
| bottle | full | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | neck | top | 42 | 42 | 1 | 0 | 1 | 0 | 0 | 0 | down:1 | horizontal:1 |
| bottle | full | neck | oblique | 32 | 32 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| bottle | full | neck | side | 51 | 50 | 15 | 0 | 0 | 15 | 0 | 0 | sideways:15 | horizontal:12 diagonal:3 |
| bottle | full | neck | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | top | 95 | 40 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | oblique | 32 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | side | 562 | 13 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | below | 126 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | top | 0 | 0 | 28 | 9 | 2 | 7 | 10 | 0 | down:27 sideways:1 | horizontal:28 |
| flat_cup | full | rim | oblique | 0 | 0 | 5 | 0 | 1 | 4 | 0 | 0 | down:3 sideways:2 | horizontal:5 |
| flat_cup | full | rim | side | 0 | 0 | 8 | 0 | 2 | 6 | 0 | 0 | sideways:6 down:2 | horizontal:6 diagonal:2 |
| flat_cup | full | rim | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | top | 43 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | oblique | 59 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | side | 184 | 6 | 5 | 2 | 2 | 1 | 0 | 0 | sideways:5 | horizontal:4 diagonal:1 |
| flat_cup | full | wall | below | 98 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | body | top | 146 | 127 | 58 | 0 | 3 | 55 | 0 | 0 | down:55 sideways:3 | horizontal:58 |
| mug | full | body | oblique | 97 | 70 | 39 | 1 | 1 | 37 | 0 | 0 | sideways:36 down:3 | horizontal:39 |
| mug | full | body | side | 661 | 84 | 50 | 1 | 4 | 45 | 0 | 0 | sideways:50 | horizontal:48 diagonal:2 |
| mug | full | body | below | 266 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | top | 4 | 2 | 13 | 4 | 4 | 5 | 0 | 0 | down:13 | horizontal:13 |
| mug | full | handle | oblique | 4 | 4 | 7 | 0 | 3 | 4 | 0 | 0 | down:4 sideways:3 | horizontal:7 |
| mug | full | handle | side | 14 | 3 | 6 | 1 | 3 | 2 | 0 | 0 | sideways:6 | horizontal:6 |
| mug | full | handle | below | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | rim | top | 0 | 0 | 28 | 0 | 3 | 25 | 0 | 0 | down:27 sideways:1 | horizontal:28 |
| mug | full | rim | oblique | 2 | 2 | 9 | 0 | 0 | 8 | 1 | 0 | sideways:5 down:4 | horizontal:7 diagonal:2 |
| mug | full | rim | side | 2 | 1 | 14 | 0 | 3 | 11 | 0 | 0 | sideways:13 down:1 | horizontal:12 vertical:1 diagonal:1 |
| mug | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |

## Missing grasp types

Combinations (object, part, approach) with no success under any condition.

| object | part | approach | generated | collision-free | reason |
|---|---|---|---|---|---|
| flat_cup | bottom | top | 95 | 40 | generated, none holds |
| flat_cup | bottom | oblique | 32 | 13 | generated, none holds |
| flat_cup | bottom | side | 562 | 13 | generated, none holds |
| flat_cup | wall | top | 43 | 18 | generated, none holds |
| flat_cup | wall | oblique | 59 | 6 | generated, none holds |
