# Summary: tag `base`, planner `diffusion`

Rates pool the seeds. top-1 is given as successes/seeds.

## Success

| object | condition | seeds | top1 | top10 | top100 | grasp_types | shake_ok | tilt_ok | part_match |
|---|---|---|---|---|---|---|---|---|---|
| bottle | full | 3 | 3/3 | 100% | 84% | 1 | 100% | 100% | 100% |
| bottle | single | 3 | 3/3 | 100% | 86% | 3 | 99% | 100% | 100% |
| can | full | 3 | 1/3 | 33% | 38% | 7 | 98% | 100% | 94% |
| can | single | 3 | 3/3 | 47% | 49% | 7 | 95% | 99% | 82% |
| flat_cup | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| flat_cup | single | 3 | 0/3 | 0% | 2% | 4 | 100% | 86% | 0% |
| mug | full | 3 | 0/3 | 3% | 18% | 12 | 93% | 93% | 63% |
| mug | single | 3 | 1/3 | 30% | 25% | 13 | 93% | 92% | 61% |
| nist_bolt_m16 | full | 3 | 1/3 | 3% | 5% | 4 | 86% | 100% | 57% |
| nist_bolt_m16 | single | 3 | 0/3 | 3% | 5% | 5 | 100% | 100% | 81% |
| nist_gear_medium | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_gear_medium | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_nut_m16 | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_nut_m16 | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_round | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_round | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_square | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_square | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| pillbottle | full | 3 | 3/3 | 77% | 64% | 3 | 100% | 100% | 87% |
| pillbottle | single | 3 | 1/3 | 60% | 57% | 7 | 100% | 100% | 84% |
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
| teapot | full | 3 | 1/3 | 23% | 28% | 18 | 89% | 60% | 73% |
| teapot | single | 3 | 0/3 | 7% | 15% | 15 | 71% | 76% | 73% |

## Failure breakdown (share of the top-100 candidates)

| object | condition | top100 | table_collision | object_collision | no_contact | dropped |
|---|---|---|---|---|---|---|
| bottle | full | 84% | 10% | 5% | 0% | 0% |
| bottle | single | 86% | 8% | 6% | 0% | 0% |
| can | full | 38% | 56% | 0% | 2% | 3% |
| can | single | 49% | 38% | 0% | 7% | 7% |
| flat_cup | full | 0% | 100% | 0% | 0% | 0% |
| flat_cup | single | 2% | 96% | 0% | 0% | 1% |
| mug | full | 18% | 78% | 1% | 0% | 3% |
| mug | single | 25% | 65% | 1% | 0% | 9% |
| nist_bolt_m16 | full | 5% | 93% | 0% | 2% | 0% |
| nist_bolt_m16 | single | 5% | 84% | 0% | 9% | 1% |
| nist_gear_medium | full | 0% | 100% | 0% | 0% | 0% |
| nist_gear_medium | single | 0% | 100% | 0% | 0% | 0% |
| nist_nut_m16 | full | 0% | 99% | 0% | 1% | 0% |
| nist_nut_m16 | single | 0% | 97% | 0% | 3% | 0% |
| nist_peg_round | full | 0% | 100% | 0% | 0% | 0% |
| nist_peg_round | single | 0% | 100% | 0% | 0% | 0% |
| nist_peg_square | full | 0% | 100% | 0% | 0% | 0% |
| nist_peg_square | single | 0% | 99% | 0% | 1% | 0% |
| pillbottle | full | 64% | 30% | 5% | 1% | 0% |
| pillbottle | single | 57% | 33% | 7% | 0% | 3% |
| screwdriver | full | 0% | 98% | 0% | 2% | 0% |
| screwdriver | single | 0% | 98% | 0% | 1% | 0% |
| stemfie_beam | full | 0% | 99% | 0% | 1% | 0% |
| stemfie_beam | single | 0% | 99% | 0% | 1% | 0% |
| stemfie_nut | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_nut | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_long | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_long | single | 0% | 99% | 0% | 1% | 0% |
| stemfie_screw_short | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_short | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_washer | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_washer | single | 0% | 99% | 0% | 1% | 0% |
| teapot | full | 28% | 22% | 9% | 4% | 38% |
| teapot | single | 15% | 11% | 7% | 4% | 64% |

## Grasp variation (per aimed part and approach direction)

`generated` counts candidates by the part they aim at; `success` counts successes by the part the fingers actually hold. Finger-group columns split the successes.

| object | condition | part | approach | generated | feasible | success | pinch (thumb+1) | 3-finger | 4-5 finger | no-thumb hook | other | palm | closing_axis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bottle | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | body | side | 300 | 254 | 253 | 0 | 0 | 253 | 0 | 0 | sideways:253 | horizontal:247 diagonal:6 |
| bottle | full | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | body | oblique | 2 | 2 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:2 | horizontal:2 |
| bottle | single | body | side | 296 | 254 | 255 | 0 | 0 | 255 | 0 | 0 | sideways:255 | horizontal:251 diagonal:4 |
| bottle | single | body | below | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| bottle | single | neck | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | neck | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | neck | side | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | neck | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | body | top | 23 | 23 | 14 | 0 | 3 | 11 | 0 | 0 | down:14 | horizontal:14 |
| can | full | body | oblique | 13 | 13 | 9 | 0 | 0 | 9 | 0 | 0 | sideways:6 down:3 | horizontal:9 |
| can | full | body | side | 222 | 87 | 90 | 0 | 2 | 88 | 0 | 0 | sideways:90 | horizontal:88 diagonal:2 |
| can | full | body | below | 34 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | top | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | down:1 | horizontal:1 |
| can | full | top | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | side | 6 | 6 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| can | full | top | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | body | top | 63 | 63 | 49 | 0 | 7 | 42 | 0 | 0 | down:46 sideways:3 | horizontal:49 |
| can | single | body | oblique | 12 | 12 | 11 | 0 | 1 | 10 | 0 | 0 | sideways:8 down:3 | horizontal:11 |
| can | single | body | side | 161 | 75 | 86 | 0 | 6 | 80 | 0 | 0 | sideways:86 | horizontal:83 diagonal:3 |
| can | single | body | below | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | top | 9 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | oblique | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | side | 22 | 21 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| can | single | top | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | side | 241 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | below | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | side | 50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | top | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | side | 150 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | below | 54 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | rim | top | 0 | 0 | 5 | 4 | 0 | 1 | 0 | 0 | down:5 | horizontal:5 |
| flat_cup | single | rim | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | rim | side | 0 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | sideways:2 | horizontal:2 |
| flat_cup | single | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | side | 87 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | body | top | 39 | 38 | 17 | 0 | 3 | 14 | 0 | 0 | down:17 | horizontal:17 |
| mug | full | body | oblique | 13 | 12 | 7 | 0 | 0 | 7 | 0 | 0 | sideways:5 down:2 | horizontal:7 |
| mug | full | body | side | 169 | 13 | 10 | 0 | 1 | 9 | 0 | 0 | sideways:10 | horizontal:10 |
| mug | full | body | below | 78 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | top | 1 | 1 | 3 | 0 | 2 | 0 | 0 | 1 | down:3 | horizontal:3 |
| mug | full | handle | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | rim | top | 0 | 0 | 12 | 0 | 1 | 11 | 0 | 0 | down:12 | horizontal:12 |
| mug | full | rim | oblique | 0 | 0 | 3 | 0 | 0 | 3 | 0 | 0 | down:2 sideways:1 | horizontal:3 |
| mug | full | rim | side | 0 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | sideways:2 | horizontal:2 |
| mug | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | body | top | 59 | 58 | 27 | 1 | 0 | 26 | 0 | 0 | down:26 sideways:1 | horizontal:27 |
| mug | single | body | oblique | 19 | 16 | 6 | 1 | 0 | 5 | 0 | 0 | sideways:6 | horizontal:6 |
| mug | single | body | side | 137 | 24 | 13 | 0 | 2 | 11 | 0 | 0 | sideways:13 | horizontal:13 |
| mug | single | body | below | 68 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | handle | top | 3 | 1 | 9 | 2 | 5 | 2 | 0 | 0 | down:9 | horizontal:9 |
| mug | single | handle | oblique | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | handle | side | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | handle | below | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | rim | top | 1 | 1 | 11 | 0 | 0 | 11 | 0 | 0 | down:11 | horizontal:11 |
| mug | single | rim | oblique | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:1 down:1 | horizontal:2 |
| mug | single | rim | side | 1 | 1 | 8 | 0 | 2 | 6 | 0 | 0 | sideways:8 | horizontal:7 diagonal:1 |
| mug | single | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | side | 75 | 4 | 2 | 0 | 0 | 0 | 2 | 0 | sideways:2 | horizontal:2 |
| nist_bolt_m16 | full | head | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | top | 6 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | side | 199 | 10 | 12 | 1 | 4 | 0 | 7 | 0 | sideways:12 | horizontal:12 |
| nist_bolt_m16 | full | shaft | below | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | top | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | oblique | 5 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | side | 31 | 1 | 2 | 1 | 0 | 0 | 1 | 0 | sideways:2 | horizontal:2 |
| nist_bolt_m16 | single | head | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | top | 24 | 23 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | oblique | 12 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | side | 187 | 16 | 14 | 4 | 5 | 0 | 5 | 0 | sideways:14 | horizontal:14 |
| nist_bolt_m16 | single | shaft | below | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | side | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | top | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | side | 298 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | top | 43 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | oblique | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | side | 197 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | below | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | top | 56 | 6 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | oblique | 24 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | side | 207 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | below | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | top | 60 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | oblique | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | side | 112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | below | 95 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | top | 45 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | oblique | 62 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | side | 92 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | below | 101 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | top | 55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | oblique | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | side | 175 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | below | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | top | 51 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | oblique | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | side | 210 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | below | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | body | top | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| pillbottle | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | body | side | 254 | 155 | 179 | 0 | 0 | 179 | 0 | 0 | sideways:179 | horizontal:179 |
| pillbottle | full | body | below | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | top | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | side | 39 | 38 | 13 | 0 | 0 | 13 | 0 | 0 | sideways:13 | horizontal:13 |
| pillbottle | full | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | body | top | 0 | 0 | 8 | 0 | 0 | 8 | 0 | 0 | down:7 sideways:1 | horizontal:8 |
| pillbottle | single | body | oblique | 4 | 1 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:2 | horizontal:2 |
| pillbottle | single | body | side | 215 | 114 | 132 | 0 | 0 | 132 | 0 | 0 | sideways:132 | horizontal:130 diagonal:2 |
| pillbottle | single | body | below | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | cap | top | 14 | 14 | 3 | 0 | 0 | 3 | 0 | 0 | down:3 | horizontal:3 |
| pillbottle | single | cap | oblique | 9 | 9 | 4 | 0 | 0 | 4 | 0 | 0 | sideways:3 down:1 | horizontal:4 |
| pillbottle | single | cap | side | 44 | 43 | 23 | 0 | 2 | 21 | 0 | 0 | sideways:23 | horizontal:23 |
| pillbottle | single | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | top | 56 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | oblique | 30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | side | 110 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | below | 96 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | top | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | side | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | below | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | top | 60 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | oblique | 33 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | side | 104 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | below | 82 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | oblique | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | side | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | below | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | side | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | end | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | top | 74 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | oblique | 11 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | side | 143 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | below | 70 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | top | 77 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | oblique | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | side | 148 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | below | 66 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | top | 63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | oblique | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | side | 137 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | below | 85 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | top | 64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | oblique | 15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | side | 131 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | below | 90 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | oblique | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | side | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | top | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | oblique | 20 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | side | 189 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | below | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | oblique | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | side | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | top | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | oblique | 26 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | side | 154 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | below | 64 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | top | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | oblique | 18 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | side | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | below | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | top | 39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | oblique | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | side | 48 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | below | 74 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | top | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | oblique | 16 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | side | 79 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | below | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | top | 47 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | oblique | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | side | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | below | 70 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | top | 75 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | oblique | 26 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | side | 128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | below | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | top | 61 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | oblique | 21 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | side | 148 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | below | 70 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | body | top | 4 | 4 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| teapot | full | body | oblique | 4 | 4 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| teapot | full | body | side | 27 | 14 | 4 | 0 | 0 | 4 | 0 | 0 | down:3 sideways:1 | vertical:2 diagonal:1 horizontal:1 |
| teapot | full | body | below | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | handle | top | 19 | 18 | 22 | 0 | 5 | 16 | 1 | 0 | down:16 sideways:6 | horizontal:19 diagonal:3 |
| teapot | full | handle | oblique | 18 | 18 | 14 | 0 | 3 | 10 | 1 | 0 | sideways:9 down:5 | horizontal:9 diagonal:5 |
| teapot | full | handle | side | 48 | 40 | 31 | 0 | 6 | 25 | 0 | 0 | sideways:22 down:6 up:3 | horizontal:16 diagonal:13 vertical:2 |
| teapot | full | handle | below | 21 | 3 | 1 | 0 | 1 | 0 | 0 | 0 | up:1 | diagonal:1 |
| teapot | full | lid | top | 4 | 4 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| teapot | full | lid | oblique | 0 | 0 | 3 | 0 | 0 | 3 | 0 | 0 | down:2 sideways:1 | horizontal:1 diagonal:1 vertical:1 |
| teapot | full | lid | side | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | lid | below | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | spout | top | 21 | 18 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | spout | oblique | 45 | 39 | 4 | 0 | 1 | 3 | 0 | 0 | sideways:2 down:2 | diagonal:3 horizontal:1 |
| teapot | full | spout | side | 65 | 43 | 3 | 0 | 2 | 1 | 0 | 0 | sideways:3 | diagonal:2 horizontal:1 |
| teapot | full | spout | below | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | body | top | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | body | oblique | 3 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | down:1 | horizontal:1 |
| teapot | single | body | side | 9 | 8 | 2 | 0 | 1 | 1 | 0 | 0 | down:2 | vertical:2 |
| teapot | single | body | below | 4 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | handle | top | 10 | 9 | 13 | 0 | 1 | 12 | 0 | 0 | down:11 sideways:2 | horizontal:11 diagonal:2 |
| teapot | single | handle | oblique | 8 | 8 | 7 | 0 | 1 | 6 | 0 | 0 | sideways:4 down:3 | horizontal:6 diagonal:1 |
| teapot | single | handle | side | 3 | 3 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | diagonal:1 |
| teapot | single | handle | below | 2 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | up:1 | diagonal:1 |
| teapot | single | lid | top | 4 | 4 | 2 | 0 | 0 | 2 | 0 | 0 | down:1 sideways:1 | horizontal:2 |
| teapot | single | lid | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | lid | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | lid | below | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | spout | top | 63 | 58 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | spout | oblique | 53 | 48 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | spout | side | 115 | 97 | 15 | 0 | 4 | 10 | 1 | 0 | down:8 sideways:4 up:3 | vertical:9 horizontal:3 diagonal:3 |
| teapot | single | spout | below | 18 | 3 | 3 | 0 | 1 | 2 | 0 | 0 | sideways:2 up:1 | horizontal:2 diagonal:1 |

## Missing grasp types

Combinations (object, part, approach) with no success under any condition.

| object | part | approach | generated | collision-free | reason |
|---|---|---|---|---|---|
| bottle | body | top | 0 | 0 | never generated |
| bottle | neck | top | 0 | 0 | never generated |
| bottle | neck | oblique | 0 | 0 | never generated |
| bottle | neck | side | 1 | 1 | generated, none holds |
| can | top | oblique | 8 | 8 | generated, none holds |
| flat_cup | bottom | top | 8 | 8 | generated, none holds |
| flat_cup | bottom | oblique | 1 | 0 | generated, all collide |
| flat_cup | bottom | side | 391 | 3 | generated, none holds |
| flat_cup | wall | top | 0 | 0 | never generated |
| flat_cup | wall | oblique | 0 | 0 | never generated |
| flat_cup | wall | side | 137 | 1 | generated, none holds |
| flat_cup | rim | oblique | 0 | 0 | never generated |
| mug | handle | oblique | 2 | 1 | generated, none holds |
| mug | handle | side | 3 | 0 | generated, all collide |
| nist_bolt_m16 | head | top | 1 | 1 | generated, none holds |
| nist_bolt_m16 | head | oblique | 6 | 1 | generated, none holds |
| nist_bolt_m16 | shaft | top | 30 | 29 | generated, none holds |
| nist_bolt_m16 | shaft | oblique | 12 | 5 | generated, none holds |
| nist_gear_medium | body | top | 2 | 1 | generated, none holds |
| nist_gear_medium | body | oblique | 0 | 0 | never generated |
| nist_gear_medium | body | side | 598 | 0 | generated, all collide |
| nist_nut_m16 | body | top | 99 | 7 | generated, none holds |
| nist_nut_m16 | body | oblique | 47 | 2 | generated, none holds |
| nist_nut_m16 | body | side | 404 | 2 | generated, none holds |
| nist_peg_round | body | top | 105 | 2 | generated, none holds |
| nist_peg_round | body | oblique | 95 | 0 | generated, all collide |
| nist_peg_round | body | side | 204 | 0 | generated, all collide |
| nist_peg_square | body | top | 106 | 2 | generated, none holds |
| nist_peg_square | body | oblique | 32 | 0 | generated, all collide |
| nist_peg_square | body | side | 385 | 0 | generated, all collide |
| screwdriver | handle | top | 116 | 9 | generated, none holds |
| screwdriver | handle | oblique | 63 | 1 | generated, none holds |
| screwdriver | handle | side | 214 | 0 | generated, all collide |
| screwdriver | shaft | top | 1 | 0 | generated, all collide |
| screwdriver | shaft | oblique | 5 | 0 | generated, all collide |
| screwdriver | shaft | side | 12 | 0 | generated, all collide |
| stemfie_beam | end | top | 0 | 0 | never generated |
| stemfie_beam | end | oblique | 1 | 0 | generated, all collide |
| stemfie_beam | end | side | 2 | 0 | generated, all collide |
| stemfie_beam | middle | top | 151 | 5 | generated, none holds |
| stemfie_beam | middle | oblique | 19 | 1 | generated, none holds |
| stemfie_beam | middle | side | 291 | 0 | generated, all collide |
| stemfie_nut | body | top | 127 | 0 | generated, all collide |
| stemfie_nut | body | oblique | 30 | 0 | generated, all collide |
| stemfie_nut | body | side | 268 | 1 | generated, none holds |
| stemfie_screw_long | head | top | 0 | 0 | never generated |
| stemfie_screw_long | head | oblique | 4 | 0 | generated, all collide |
| stemfie_screw_long | head | side | 26 | 0 | generated, all collide |
| stemfie_screw_long | shaft | top | 77 | 0 | generated, all collide |
| stemfie_screw_long | shaft | oblique | 46 | 3 | generated, none holds |
| stemfie_screw_long | shaft | side | 343 | 0 | generated, all collide |
| stemfie_screw_short | head | top | 31 | 0 | generated, all collide |
| stemfie_screw_short | head | oblique | 34 | 2 | generated, none holds |
| stemfie_screw_short | head | side | 150 | 0 | generated, all collide |
| stemfie_screw_short | shaft | top | 86 | 0 | generated, all collide |
| stemfie_screw_short | shaft | oblique | 21 | 0 | generated, all collide |
| stemfie_screw_short | shaft | side | 94 | 0 | generated, all collide |
| stemfie_washer | body | top | 136 | 0 | generated, all collide |
| stemfie_washer | body | oblique | 47 | 3 | generated, none holds |
| stemfie_washer | body | side | 276 | 0 | generated, all collide |
| teapot | lid | side | 4 | 4 | generated, none holds |
| teapot | spout | top | 84 | 76 | generated, none holds |
