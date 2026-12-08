# Summary: tag `all`, planner `diffusion`

Rates pool the seeds. top-1 is given as successes/seeds.

## Success

| object | condition | seeds | top1 | top10 | top100 | grasp_types | shake_ok | tilt_ok | part_match |
|---|---|---|---|---|---|---|---|---|---|
| bottle | full | 3 | 3/3 | 100% | 79% | 1 | 100% | 100% | 100% |
| bottle | single | 3 | 3/3 | 97% | 83% | 4 | 100% | 100% | 99% |
| can | full | 3 | 1/3 | 33% | 40% | 6 | 98% | 100% | 93% |
| can | single | 3 | 1/3 | 37% | 53% | 6 | 97% | 100% | 85% |
| flat_cup | full | 3 | 0/3 | 0% | 0% | 1 | 100% | 100% | 0% |
| flat_cup | single | 3 | 1/3 | 10% | 4% | 6 | 100% | 100% | 0% |
| mug | full | 3 | 0/3 | 3% | 18% | 9 | 100% | 95% | 71% |
| mug | single | 3 | 1/3 | 53% | 34% | 15 | 99% | 93% | 67% |
| nist_bolt_m16 | full | 3 | 1/3 | 3% | 3% | 4 | 100% | 80% | 60% |
| nist_bolt_m16 | single | 3 | 0/3 | 0% | 6% | 4 | 100% | 88% | 82% |
| nist_gear_medium | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_gear_medium | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_nut_m16 | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_nut_m16 | single | 3 | 0/3 | 0% | 0% | 1 | 0% | 100% | 100% |
| nist_peg_round | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_round | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_square | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_square | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| pillbottle | full | 3 | 3/3 | 90% | 62% | 4 | 100% | 100% | 83% |
| pillbottle | single | 3 | 1/3 | 60% | 60% | 7 | 100% | 100% | 76% |
| screwdriver | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| screwdriver | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_beam | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_beam | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_nut | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_nut | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_screw_long | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_screw_long | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_screw_short | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_screw_short | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_washer | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| stemfie_washer | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| teapot | full | 3 | 1/3 | 23% | 30% | 17 | 93% | 41% | 68% |
| teapot | single | 3 | 0/3 | 10% | 14% | 15 | 74% | 56% | 77% |

## Failure breakdown (share of the top-100 candidates)

| object | condition | top100 | table_collision | object_collision | no_contact | dropped |
|---|---|---|---|---|---|---|
| bottle | full | 79% | 13% | 7% | 0% | 0% |
| bottle | single | 83% | 9% | 8% | 0% | 0% |
| can | full | 40% | 56% | 0% | 2% | 2% |
| can | single | 53% | 39% | 0% | 1% | 7% |
| flat_cup | full | 0% | 100% | 0% | 0% | 0% |
| flat_cup | single | 4% | 96% | 0% | 0% | 0% |
| mug | full | 18% | 80% | 1% | 0% | 1% |
| mug | single | 34% | 63% | 2% | 0% | 1% |
| nist_bolt_m16 | full | 3% | 93% | 0% | 2% | 1% |
| nist_bolt_m16 | single | 6% | 80% | 0% | 14% | 0% |
| nist_gear_medium | full | 0% | 100% | 0% | 0% | 0% |
| nist_gear_medium | single | 0% | 100% | 0% | 0% | 0% |
| nist_nut_m16 | full | 0% | 100% | 0% | 0% | 0% |
| nist_nut_m16 | single | 0% | 99% | 0% | 1% | 0% |
| nist_peg_round | full | 0% | 100% | 0% | 0% | 0% |
| nist_peg_round | single | 0% | 100% | 0% | 0% | 0% |
| nist_peg_square | full | 0% | 100% | 0% | 0% | 0% |
| nist_peg_square | single | 0% | 100% | 0% | 0% | 0% |
| pillbottle | full | 62% | 30% | 7% | 1% | 0% |
| pillbottle | single | 60% | 29% | 10% | 0% | 0% |
| screwdriver | full | 0% | 100% | 0% | 0% | 0% |
| screwdriver | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_beam | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_beam | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_nut | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_nut | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_long | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_long | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_short | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_short | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_washer | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_washer | single | 0% | 100% | 0% | 0% | 0% |
| teapot | full | 30% | 20% | 9% | 6% | 35% |
| teapot | single | 14% | 10% | 8% | 5% | 63% |

## Grasp variation (per aimed part and approach direction)

`generated` counts candidates by the part they aim at; `success` counts successes by the part the fingers actually hold. Finger-group columns split the successes.

| object | condition | part | approach | generated | feasible | success | pinch (thumb+1) | 3-finger | 4-5 finger | no-thumb hook | other | palm | closing_axis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bottle | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | body | side | 300 | 239 | 238 | 0 | 0 | 238 | 0 | 0 | sideways:238 | horizontal:233 diagonal:5 |
| bottle | full | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | body | oblique | 2 | 2 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:2 | horizontal:2 |
| bottle | single | body | side | 294 | 244 | 245 | 0 | 0 | 245 | 0 | 0 | sideways:245 | horizontal:243 diagonal:2 |
| bottle | single | body | below | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| bottle | single | cap | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | cap | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | cap | side | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| bottle | single | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | neck | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | neck | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | neck | side | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | neck | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | body | top | 28 | 28 | 22 | 0 | 5 | 17 | 0 | 0 | down:22 | horizontal:22 |
| can | full | body | oblique | 13 | 12 | 8 | 0 | 0 | 8 | 0 | 0 | sideways:6 down:2 | horizontal:8 |
| can | full | body | side | 211 | 82 | 89 | 0 | 5 | 84 | 0 | 0 | sideways:89 | horizontal:87 diagonal:2 |
| can | full | body | below | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | top | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | down:1 | horizontal:1 |
| can | full | top | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | side | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | body | top | 61 | 61 | 55 | 0 | 13 | 42 | 0 | 0 | down:52 sideways:3 | horizontal:55 |
| can | single | body | oblique | 11 | 11 | 12 | 0 | 0 | 12 | 0 | 0 | sideways:10 down:2 | horizontal:12 |
| can | single | body | side | 169 | 80 | 91 | 0 | 4 | 87 | 0 | 0 | sideways:91 | horizontal:86 diagonal:5 |
| can | single | body | below | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | top | 8 | 8 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| can | single | top | oblique | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | side | 21 | 20 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | top | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | side | 239 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | below | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | top | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | down:1 | horizontal:1 |
| flat_cup | full | rim | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | side | 53 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | top | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | side | 137 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | below | 58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | rim | top | 0 | 0 | 8 | 4 | 2 | 2 | 0 | 0 | down:8 | horizontal:8 |
| flat_cup | single | rim | oblique | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| flat_cup | single | rim | side | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| flat_cup | single | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | oblique | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | side | 91 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| flat_cup | single | wall | below | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | body | top | 37 | 35 | 20 | 0 | 1 | 19 | 0 | 0 | down:20 | horizontal:20 |
| mug | full | body | oblique | 11 | 9 | 7 | 0 | 2 | 5 | 0 | 0 | sideways:5 down:2 | horizontal:7 |
| mug | full | body | side | 172 | 12 | 12 | 0 | 3 | 9 | 0 | 0 | sideways:12 | horizontal:11 diagonal:1 |
| mug | full | body | below | 77 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | top | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | side | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | rim | top | 0 | 0 | 14 | 0 | 1 | 13 | 0 | 0 | down:14 | horizontal:14 |
| mug | full | rim | oblique | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:2 | horizontal:2 |
| mug | full | rim | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | body | top | 63 | 60 | 36 | 0 | 4 | 32 | 0 | 0 | down:35 sideways:1 | horizontal:36 |
| mug | single | body | oblique | 20 | 17 | 10 | 0 | 1 | 9 | 0 | 0 | sideways:6 down:4 | horizontal:10 |
| mug | single | body | side | 127 | 22 | 19 | 0 | 3 | 16 | 0 | 0 | sideways:19 | horizontal:19 |
| mug | single | body | below | 62 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | handle | top | 4 | 2 | 10 | 0 | 5 | 5 | 0 | 0 | down:10 | horizontal:10 |
| mug | single | handle | oblique | 3 | 2 | 3 | 0 | 1 | 2 | 0 | 0 | sideways:2 down:1 | horizontal:3 |
| mug | single | handle | side | 9 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| mug | single | handle | below | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | rim | top | 1 | 1 | 15 | 0 | 0 | 15 | 0 | 0 | down:15 | horizontal:15 |
| mug | single | rim | oblique | 0 | 0 | 4 | 0 | 0 | 4 | 0 | 0 | sideways:2 down:2 | horizontal:4 |
| mug | single | rim | side | 2 | 1 | 3 | 0 | 1 | 2 | 0 | 0 | sideways:3 | diagonal:2 horizontal:1 |
| mug | single | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | side | 75 | 5 | 2 | 1 | 1 | 0 | 0 | 0 | sideways:2 | horizontal:2 |
| nist_bolt_m16 | full | head | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | top | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | side | 184 | 7 | 8 | 4 | 4 | 0 | 0 | 0 | sideways:8 | horizontal:8 |
| nist_bolt_m16 | full | shaft | below | 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | top | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | oblique | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | side | 30 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | top | 40 | 35 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | oblique | 13 | 7 | 1 | 1 | 0 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| nist_bolt_m16 | single | shaft | side | 161 | 15 | 16 | 3 | 12 | 0 | 1 | 0 | sideways:16 | horizontal:16 |
| nist_bolt_m16 | single | shaft | below | 49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | side | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | side | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | top | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | oblique | 25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | side | 208 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | below | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | top | 54 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | oblique | 31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | side | 201 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| nist_nut_m16 | single | body | below | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | top | 56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | oblique | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | side | 113 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | below | 96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | top | 45 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | oblique | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | side | 104 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | below | 91 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | top | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | oblique | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | side | 188 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | below | 43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | top | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | oblique | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | side | 214 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | below | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | body | top | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| pillbottle | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | body | side | 246 | 145 | 176 | 0 | 0 | 176 | 0 | 0 | sideways:176 | horizontal:176 |
| pillbottle | full | body | below | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | top | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | side | 45 | 40 | 9 | 0 | 1 | 8 | 0 | 0 | sideways:9 | horizontal:9 |
| pillbottle | full | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | body | top | 0 | 0 | 15 | 0 | 0 | 15 | 0 | 0 | down:13 sideways:2 | horizontal:15 |
| pillbottle | single | body | oblique | 4 | 1 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:1 down:1 | horizontal:1 diagonal:1 |
| pillbottle | single | body | side | 212 | 107 | 134 | 0 | 0 | 134 | 0 | 0 | sideways:134 | horizontal:132 diagonal:2 |
| pillbottle | single | body | below | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | cap | top | 21 | 21 | 5 | 0 | 0 | 5 | 0 | 0 | down:5 | horizontal:5 |
| pillbottle | single | cap | oblique | 10 | 10 | 8 | 0 | 0 | 8 | 0 | 0 | sideways:6 down:2 | horizontal:8 |
| pillbottle | single | cap | side | 46 | 44 | 17 | 0 | 3 | 14 | 0 | 0 | sideways:17 | horizontal:17 |
| pillbottle | single | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | top | 55 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | oblique | 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | side | 104 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | below | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | top | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | below | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | top | 59 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | oblique | 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | side | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | below | 88 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | top | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | oblique | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | side | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | below | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | side | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | top | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | oblique | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | side | 140 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | below | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | side | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | top | 78 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | oblique | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | side | 152 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | below | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | top | 67 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | oblique | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | side | 113 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | below | 98 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | top | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | oblique | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | side | 96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | below | 111 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | oblique | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | side | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | top | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | oblique | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | side | 199 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | below | 32 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | side | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | top | 44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | oblique | 29 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | side | 155 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | below | 61 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | top | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | oblique | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | side | 77 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | below | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | top | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | oblique | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | side | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | below | 79 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | top | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | oblique | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | side | 76 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | below | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | top | 49 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | oblique | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | side | 44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | below | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | top | 80 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | oblique | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | side | 108 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | below | 86 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | top | 70 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | oblique | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | side | 116 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | below | 92 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | body | top | 6 | 4 | 4 | 0 | 0 | 4 | 0 | 0 | down:4 | horizontal:3 diagonal:1 |
| teapot | full | body | oblique | 5 | 5 | 2 | 0 | 0 | 2 | 0 | 0 | down:2 | horizontal:2 |
| teapot | full | body | side | 27 | 13 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:1 down:1 | horizontal:1 diagonal:1 |
| teapot | full | body | below | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | handle | top | 19 | 19 | 20 | 0 | 4 | 16 | 0 | 0 | down:15 sideways:5 | horizontal:18 diagonal:2 |
| teapot | full | handle | oblique | 19 | 19 | 15 | 0 | 4 | 11 | 0 | 0 | sideways:8 down:7 | horizontal:9 diagonal:6 |
| teapot | full | handle | side | 48 | 38 | 32 | 0 | 2 | 30 | 0 | 0 | sideways:28 down:2 up:2 | horizontal:23 diagonal:9 |
| teapot | full | handle | below | 21 | 2 | 2 | 0 | 2 | 0 | 0 | 0 | up:2 | horizontal:1 diagonal:1 |
| teapot | full | lid | top | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | lid | oblique | 0 | 0 | 3 | 0 | 1 | 2 | 0 | 0 | down:2 sideways:1 | horizontal:1 diagonal:1 vertical:1 |
| teapot | full | lid | side | 3 | 2 | 2 | 0 | 0 | 2 | 0 | 0 | down:2 | diagonal:2 |
| teapot | full | lid | below | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | spout | top | 22 | 20 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| teapot | full | spout | oblique | 43 | 38 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| teapot | full | spout | side | 63 | 49 | 7 | 0 | 4 | 3 | 0 | 0 | sideways:5 down:2 | diagonal:5 vertical:1 horizontal:1 |
| teapot | full | spout | below | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | body | top | 3 | 3 | 2 | 0 | 0 | 2 | 0 | 0 | down:2 | horizontal:2 |
| teapot | single | body | oblique | 2 | 2 | 3 | 0 | 0 | 3 | 0 | 0 | down:3 | horizontal:3 |
| teapot | single | body | side | 9 | 9 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | diagonal:1 |
| teapot | single | body | below | 5 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | handle | top | 9 | 8 | 10 | 0 | 1 | 9 | 0 | 0 | down:8 sideways:2 | horizontal:8 diagonal:2 |
| teapot | single | handle | oblique | 9 | 8 | 7 | 0 | 0 | 7 | 0 | 0 | sideways:5 down:2 | horizontal:5 diagonal:2 |
| teapot | single | handle | side | 3 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | diagonal:1 |
| teapot | single | handle | below | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | up:1 | diagonal:1 |
| teapot | single | lid | top | 4 | 4 | 2 | 0 | 0 | 2 | 0 | 0 | down:2 | horizontal:2 |
| teapot | single | lid | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | lid | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | lid | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | spout | top | 65 | 58 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | spout | oblique | 56 | 49 | 2 | 0 | 1 | 1 | 0 | 0 | sideways:1 down:1 | diagonal:1 horizontal:1 |
| teapot | single | spout | side | 114 | 96 | 11 | 0 | 1 | 10 | 0 | 0 | sideways:5 down:5 up:1 | vertical:5 horizontal:4 diagonal:2 |
| teapot | single | spout | below | 18 | 4 | 3 | 0 | 2 | 1 | 0 | 0 | sideways:3 | horizontal:3 |

## Missing grasp types

Combinations (object, part, approach) with no success under any condition.

| object | part | approach | generated | collision-free | reason |
|---|---|---|---|---|---|
| bottle | body | top | 0 | 0 | never generated |
| bottle | cap | top | 0 | 0 | never generated |
| bottle | cap | oblique | 0 | 0 | never generated |
| bottle | neck | top | 0 | 0 | never generated |
| bottle | neck | oblique | 0 | 0 | never generated |
| bottle | neck | side | 2 | 2 | generated, none holds |
| can | top | oblique | 5 | 5 | generated, none holds |
| can | top | side | 29 | 28 | generated, none holds |
| flat_cup | bottom | top | 9 | 9 | generated, none holds |
| flat_cup | bottom | oblique | 1 | 1 | generated, none holds |
| flat_cup | bottom | side | 376 | 2 | generated, none holds |
| flat_cup | wall | top | 0 | 0 | never generated |
| flat_cup | wall | oblique | 3 | 0 | generated, all collide |
| nist_bolt_m16 | head | top | 2 | 0 | generated, all collide |
| nist_bolt_m16 | head | oblique | 4 | 1 | generated, none holds |
| nist_bolt_m16 | shaft | top | 48 | 43 | generated, none holds |
| nist_gear_medium | body | top | 0 | 0 | never generated |
| nist_gear_medium | body | oblique | 0 | 0 | never generated |
| nist_gear_medium | body | side | 600 | 0 | generated, all collide |
| nist_nut_m16 | body | top | 84 | 2 | generated, none holds |
| nist_nut_m16 | body | oblique | 56 | 0 | generated, all collide |
| nist_peg_round | body | top | 101 | 1 | generated, none holds |
| nist_peg_round | body | oblique | 95 | 0 | generated, all collide |
| nist_peg_round | body | side | 217 | 0 | generated, all collide |
| nist_peg_square | body | top | 98 | 0 | generated, all collide |
| nist_peg_square | body | oblique | 28 | 0 | generated, all collide |
| nist_peg_square | body | side | 402 | 0 | generated, all collide |
| screwdriver | handle | top | 114 | 1 | generated, none holds |
| screwdriver | handle | oblique | 64 | 0 | generated, all collide |
| screwdriver | handle | side | 204 | 0 | generated, all collide |
| screwdriver | shaft | top | 2 | 0 | generated, all collide |
| screwdriver | shaft | oblique | 4 | 0 | generated, all collide |
| screwdriver | shaft | side | 9 | 0 | generated, all collide |
| stemfie_beam | end | top | 0 | 0 | never generated |
| stemfie_beam | end | oblique | 1 | 0 | generated, all collide |
| stemfie_beam | end | side | 5 | 0 | generated, all collide |
| stemfie_beam | middle | top | 153 | 0 | generated, all collide |
| stemfie_beam | middle | oblique | 17 | 0 | generated, all collide |
| stemfie_beam | middle | side | 292 | 0 | generated, all collide |
| stemfie_nut | body | top | 139 | 0 | generated, all collide |
| stemfie_nut | body | oblique | 43 | 0 | generated, all collide |
| stemfie_nut | body | side | 209 | 0 | generated, all collide |
| stemfie_screw_long | head | top | 0 | 0 | never generated |
| stemfie_screw_long | head | oblique | 3 | 0 | generated, all collide |
| stemfie_screw_long | head | side | 22 | 0 | generated, all collide |
| stemfie_screw_long | shaft | top | 81 | 0 | generated, all collide |
| stemfie_screw_long | shaft | oblique | 47 | 0 | generated, all collide |
| stemfie_screw_long | shaft | side | 354 | 0 | generated, all collide |
| stemfie_screw_short | head | top | 31 | 0 | generated, all collide |
| stemfie_screw_short | head | oblique | 32 | 0 | generated, all collide |
| stemfie_screw_short | head | side | 153 | 0 | generated, all collide |
| stemfie_screw_short | shaft | top | 86 | 0 | generated, all collide |
| stemfie_screw_short | shaft | oblique | 20 | 0 | generated, all collide |
| stemfie_screw_short | shaft | side | 90 | 0 | generated, all collide |
| stemfie_washer | body | top | 150 | 0 | generated, all collide |
| stemfie_washer | body | oblique | 48 | 0 | generated, all collide |
| stemfie_washer | body | side | 224 | 0 | generated, all collide |
