# Summary: tag `all`, planner `diffusion`

Rates pool the seeds. top-1 is given as successes/seeds.

## Success

| object | condition | seeds | top1 | top10 | top100 | grasp_types | shake_ok | tilt_ok | part_match |
|---|---|---|---|---|---|---|---|---|---|
| bottle | full | 3 | 3/3 | 97% | 52% | 15 | 94% | 100% | 86% |
| flat_cup | full | 3 | 0/3 | 0% | 3% | 15 | 92% | 97% | 16% |
| mug | full | 3 | 0/3 | 7% | 20% | 22 | 93% | 95% | 65% |

## Failure breakdown (share of the top-100 candidates)

| object | condition | top100 | table_collision | object_collision | no_contact | dropped |
|---|---|---|---|---|---|---|
| bottle | full | 52% | 30% | 7% | 2% | 8% |
| flat_cup | full | 3% | 88% | 2% | 1% | 5% |
| mug | full | 20% | 70% | 2% | 1% | 8% |

## Grasp variation (per aimed part and approach direction)

`generated` counts candidates by the part they aim at; `success` counts successes by the part the fingers actually hold. Finger-group columns split the successes.

| object | condition | part | approach | generated | feasible | success | pinch (thumb+1) | 3-finger | 4-5 finger | no-thumb hook | other | palm | closing_axis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bottle | full | body | top | 16 | 13 | 21 | 0 | 0 | 21 | 0 | 0 | down:19 sideways:2 | horizontal:21 |
| bottle | full | body | oblique | 84 | 49 | 53 | 0 | 1 | 52 | 0 | 0 | sideways:40 down:13 | horizontal:50 diagonal:3 |
| bottle | full | body | side | 677 | 489 | 478 | 0 | 0 | 478 | 0 | 0 | sideways:477 down:1 | horizontal:443 diagonal:35 |
| bottle | full | body | below | 231 | 10 | 9 | 0 | 0 | 9 | 0 | 0 | sideways:9 | horizontal:9 |
| bottle | full | cap | top | 42 | 42 | 13 | 0 | 6 | 7 | 0 | 0 | down:13 | horizontal:13 |
| bottle | full | cap | oblique | 20 | 20 | 6 | 0 | 0 | 6 | 0 | 0 | sideways:4 down:2 | horizontal:4 diagonal:2 |
| bottle | full | cap | side | 29 | 29 | 25 | 0 | 3 | 22 | 0 | 0 | sideways:25 | horizontal:22 diagonal:3 |
| bottle | full | cap | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | neck | top | 32 | 32 | 3 | 0 | 1 | 2 | 0 | 0 | down:3 | horizontal:3 |
| bottle | full | neck | oblique | 25 | 25 | 4 | 0 | 0 | 4 | 0 | 0 | sideways:2 down:2 | horizontal:4 |
| bottle | full | neck | side | 43 | 42 | 14 | 0 | 1 | 13 | 0 | 0 | sideways:14 | horizontal:13 diagonal:1 |
| bottle | full | neck | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | top | 54 | 22 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | oblique | 20 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | side | 516 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | below | 113 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | top | 4 | 3 | 21 | 6 | 2 | 6 | 5 | 2 | down:21 | horizontal:21 |
| flat_cup | full | rim | oblique | 2 | 0 | 4 | 0 | 3 | 1 | 0 | 0 | sideways:4 | horizontal:4 |
| flat_cup | full | rim | side | 1 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | sideways:2 | horizontal:2 |
| flat_cup | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | top | 100 | 51 | 3 | 2 | 0 | 0 | 1 | 0 | down:3 | horizontal:3 |
| flat_cup | full | wall | oblique | 78 | 18 | 5 | 2 | 2 | 1 | 0 | 0 | sideways:4 down:1 | horizontal:4 diagonal:1 |
| flat_cup | full | wall | side | 252 | 5 | 3 | 0 | 3 | 0 | 0 | 0 | sideways:3 | horizontal:3 |
| flat_cup | full | wall | below | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | body | top | 169 | 154 | 64 | 0 | 3 | 61 | 0 | 0 | down:62 sideways:2 | horizontal:64 |
| mug | full | body | oblique | 71 | 57 | 35 | 0 | 1 | 34 | 0 | 0 | sideways:27 down:8 | horizontal:35 |
| mug | full | body | side | 579 | 79 | 48 | 1 | 8 | 39 | 0 | 0 | sideways:48 | horizontal:46 diagonal:2 |
| mug | full | body | below | 271 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | top | 8 | 5 | 15 | 2 | 6 | 7 | 0 | 0 | down:15 | horizontal:15 |
| mug | full | handle | oblique | 15 | 11 | 7 | 1 | 4 | 2 | 0 | 0 | sideways:4 down:3 | horizontal:7 |
| mug | full | handle | side | 50 | 9 | 9 | 2 | 4 | 3 | 0 | 0 | sideways:9 | horizontal:9 |
| mug | full | handle | below | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | rim | top | 10 | 10 | 32 | 0 | 2 | 30 | 0 | 0 | down:31 sideways:1 | horizontal:31 diagonal:1 |
| mug | full | rim | oblique | 17 | 17 | 11 | 0 | 0 | 11 | 0 | 0 | sideways:8 down:3 | horizontal:10 diagonal:1 |
| mug | full | rim | side | 0 | 0 | 13 | 1 | 2 | 10 | 0 | 0 | sideways:13 | horizontal:13 |
| mug | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |

## Missing grasp types

Combinations (object, part, approach) with no success under any condition.

| object | part | approach | generated | collision-free | reason |
|---|---|---|---|---|---|
| flat_cup | bottom | top | 54 | 22 | generated, none holds |
| flat_cup | bottom | oblique | 20 | 6 | generated, none holds |
| flat_cup | bottom | side | 516 | 7 | generated, none holds |
