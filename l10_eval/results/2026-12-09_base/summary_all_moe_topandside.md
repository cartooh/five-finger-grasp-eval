# Summary: tag `all`, planner `moe_topandside`

Rates pool the seeds. top-1 is given as successes/seeds.

## Success

| object | condition | seeds | top1 | top10 | top100 | grasp_types | shake_ok | tilt_ok | part_match |
|---|---|---|---|---|---|---|---|---|---|
| bottle | full | 3 | 3/3 | 100% | 93% | 1 | 100% | 100% | 100% |
| bottle | single | 3 | 3/3 | 100% | 87% | 1 | 100% | 100% | 100% |
| can | full | 3 | 1/3 | 53% | 44% | 2 | 99% | 100% | 99% |
| can | single | 3 | 0/3 | 53% | 52% | 5 | 97% | 100% | 97% |
| flat_cup | full | 3 | 0/3 | 0% | 0% | 1 | 100% | 100% | 0% |
| flat_cup | single | 3 | 0/3 | 10% | 9% | 6 | 100% | 96% | 0% |
| mug | full | 3 | 1/3 | 40% | 24% | 10 | 90% | 99% | 79% |
| mug | single | 3 | 0/3 | 37% | 26% | 12 | 92% | 95% | 80% |
| nist_bolt_m16 | full | 3 | 0/3 | 3% | 4% | 4 | 83% | 100% | 58% |
| nist_bolt_m16 | single | 3 | 0/3 | 3% | 4% | 5 | 100% | 100% | 77% |
| nist_gear_medium | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_gear_medium | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_nut_m16 | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_nut_m16 | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_round | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_round | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_square | full | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| nist_peg_square | single | 3 | 0/3 | 0% | 0% | 0 | - | - | - |
| pillbottle | full | 3 | 3/3 | 100% | 84% | 2 | 100% | 100% | 98% |
| pillbottle | single | 3 | 3/3 | 93% | 82% | 4 | 100% | 100% | 94% |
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
| teapot | full | 3 | 2/3 | 63% | 32% | 10 | 91% | 59% | 74% |
| teapot | single | 3 | 0/3 | 13% | 14% | 12 | 76% | 71% | 59% |

## Failure breakdown (share of the top-100 candidates)

| object | condition | top100 | table_collision | object_collision | no_contact | dropped |
|---|---|---|---|---|---|---|
| bottle | full | 93% | 2% | 3% | 0% | 2% |
| bottle | single | 87% | 5% | 7% | 0% | 1% |
| can | full | 44% | 56% | 0% | 0% | 0% |
| can | single | 52% | 36% | 0% | 5% | 6% |
| flat_cup | full | 0% | 96% | 0% | 3% | 0% |
| flat_cup | single | 9% | 91% | 0% | 0% | 0% |
| mug | full | 24% | 71% | 0% | 1% | 4% |
| mug | single | 26% | 67% | 1% | 0% | 6% |
| nist_bolt_m16 | full | 4% | 94% | 0% | 2% | 0% |
| nist_bolt_m16 | single | 4% | 90% | 0% | 5% | 1% |
| nist_gear_medium | full | 0% | 100% | 0% | 0% | 0% |
| nist_gear_medium | single | 0% | 100% | 0% | 0% | 0% |
| nist_nut_m16 | full | 0% | 99% | 0% | 1% | 0% |
| nist_nut_m16 | single | 0% | 96% | 0% | 4% | 0% |
| nist_peg_round | full | 0% | 99% | 0% | 1% | 0% |
| nist_peg_round | single | 0% | 98% | 0% | 2% | 0% |
| nist_peg_square | full | 0% | 91% | 0% | 9% | 0% |
| nist_peg_square | single | 0% | 98% | 0% | 2% | 0% |
| pillbottle | full | 84% | 10% | 5% | 0% | 1% |
| pillbottle | single | 82% | 11% | 6% | 1% | 1% |
| screwdriver | full | 0% | 89% | 0% | 11% | 0% |
| screwdriver | single | 0% | 90% | 0% | 10% | 0% |
| stemfie_beam | full | 0% | 96% | 0% | 4% | 0% |
| stemfie_beam | single | 0% | 97% | 0% | 3% | 0% |
| stemfie_nut | full | 0% | 99% | 0% | 1% | 0% |
| stemfie_nut | single | 0% | 96% | 0% | 4% | 0% |
| stemfie_screw_long | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_long | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_screw_short | full | 0% | 99% | 0% | 1% | 0% |
| stemfie_screw_short | single | 0% | 100% | 0% | 0% | 0% |
| stemfie_washer | full | 0% | 100% | 0% | 0% | 0% |
| stemfie_washer | single | 0% | 97% | 0% | 3% | 0% |
| teapot | full | 32% | 21% | 4% | 11% | 32% |
| teapot | single | 14% | 15% | 5% | 6% | 60% |

## Grasp variation (per aimed part and approach direction)

`generated` counts candidates by the part they aim at; `success` counts successes by the part the fingers actually hold. Finger-group columns split the successes.

| object | condition | part | approach | generated | feasible | success | pinch (thumb+1) | 3-finger | 4-5 finger | no-thumb hook | other | palm | closing_axis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bottle | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | full | body | side | 300 | 284 | 279 | 0 | 0 | 279 | 0 | 0 | sideways:279 | horizontal:278 diagonal:1 |
| bottle | full | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| bottle | single | body | side | 300 | 264 | 261 | 0 | 0 | 261 | 0 | 0 | sideways:261 | horizontal:261 |
| bottle | single | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | body | oblique | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| can | full | body | side | 293 | 131 | 132 | 0 | 0 | 132 | 0 | 0 | sideways:132 | horizontal:132 |
| can | full | body | below | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | side | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | full | top | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | body | top | 91 | 91 | 59 | 0 | 13 | 46 | 0 | 0 | down:59 | horizontal:59 |
| can | single | body | oblique | 3 | 3 | 3 | 0 | 0 | 3 | 0 | 0 | down:2 sideways:1 | horizontal:3 |
| can | single | body | side | 185 | 90 | 94 | 0 | 0 | 94 | 0 | 0 | sideways:94 | horizontal:94 |
| can | single | body | below | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | top | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| can | single | top | side | 5 | 5 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | horizontal:1 |
| can | single | top | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | top | 11 | 11 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | side | 258 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | bottom | below | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | top | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| flat_cup | full | rim | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | side | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | full | wall | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | top | 16 | 16 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | side | 144 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | bottom | below | 33 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | rim | top | 0 | 0 | 22 | 5 | 0 | 15 | 0 | 2 | down:22 | horizontal:22 |
| flat_cup | single | rim | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | rim | side | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| flat_cup | single | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | top | 9 | 9 | 2 | 0 | 0 | 2 | 0 | 0 | down:2 | horizontal:2 |
| flat_cup | single | wall | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| flat_cup | single | wall | side | 98 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| flat_cup | single | wall | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | body | top | 62 | 61 | 36 | 0 | 2 | 33 | 1 | 0 | down:36 | horizontal:36 |
| mug | full | body | oblique | 5 | 5 | 3 | 0 | 0 | 3 | 0 | 0 | sideways:2 down:1 | horizontal:3 |
| mug | full | body | side | 192 | 21 | 19 | 0 | 0 | 19 | 0 | 0 | sideways:19 | horizontal:19 |
| mug | full | body | below | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | top | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | down:1 | horizontal:1 |
| mug | full | handle | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | handle | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | full | rim | top | 0 | 0 | 10 | 0 | 0 | 10 | 0 | 0 | down:10 | horizontal:10 |
| mug | full | rim | oblique | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | down:1 sideways:1 | horizontal:2 |
| mug | full | rim | side | 0 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | sideways:2 | horizontal:2 |
| mug | full | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | body | top | 67 | 62 | 36 | 1 | 2 | 32 | 0 | 1 | down:36 | horizontal:36 |
| mug | single | body | oblique | 5 | 5 | 2 | 0 | 0 | 2 | 0 | 0 | down:1 sideways:1 | horizontal:2 |
| mug | single | body | side | 200 | 27 | 24 | 0 | 0 | 24 | 0 | 0 | sideways:24 | horizontal:24 |
| mug | single | body | below | 26 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | handle | top | 2 | 2 | 9 | 3 | 5 | 1 | 0 | 0 | down:9 | horizontal:9 |
| mug | single | handle | oblique | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| mug | single | handle | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | handle | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | rim | top | 0 | 0 | 7 | 0 | 1 | 6 | 0 | 0 | down:7 | horizontal:6 diagonal:1 |
| mug | single | rim | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | rim | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| mug | single | rim | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | head | side | 79 | 3 | 2 | 0 | 0 | 0 | 2 | 0 | sideways:2 | horizontal:2 |
| nist_bolt_m16 | full | head | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | top | 5 | 5 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | full | shaft | side | 208 | 9 | 10 | 1 | 3 | 0 | 6 | 0 | sideways:10 | horizontal:10 |
| nist_bolt_m16 | full | shaft | below | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | oblique | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | head | side | 43 | 1 | 2 | 1 | 0 | 0 | 1 | 0 | sideways:2 | horizontal:2 |
| nist_bolt_m16 | single | head | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | top | 12 | 12 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | oblique | 8 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_bolt_m16 | single | shaft | side | 198 | 13 | 11 | 3 | 4 | 0 | 4 | 0 | sideways:11 | horizontal:11 |
| nist_bolt_m16 | single | shaft | below | 35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | side | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | full | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | side | 300 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_gear_medium | single | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | top | 38 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | oblique | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | side | 218 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | full | body | below | 28 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | top | 48 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | oblique | 17 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | side | 232 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_nut_m16 | single | body | below | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | top | 85 | 4 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | oblique | 25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | side | 112 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | full | body | below | 78 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | top | 76 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | oblique | 51 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | side | 95 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_round | single | body | below | 78 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | top | 89 | 26 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | oblique | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | side | 167 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | full | body | below | 31 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | top | 46 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | oblique | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | side | 222 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| nist_peg_square | single | body | below | 21 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | body | side | 290 | 246 | 249 | 0 | 0 | 249 | 0 | 0 | sideways:249 | horizontal:249 |
| pillbottle | full | body | below | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | full | cap | side | 8 | 8 | 3 | 0 | 0 | 3 | 0 | 0 | sideways:3 | horizontal:3 |
| pillbottle | full | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | body | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | body | oblique | 1 | 0 | 2 | 0 | 0 | 2 | 0 | 0 | sideways:1 down:1 | horizontal:2 |
| pillbottle | single | body | side | 268 | 219 | 228 | 0 | 0 | 228 | 0 | 0 | sideways:228 | horizontal:227 diagonal:1 |
| pillbottle | single | body | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | cap | top | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | cap | oblique | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| pillbottle | single | cap | side | 27 | 26 | 15 | 0 | 2 | 13 | 0 | 0 | sideways:15 | horizontal:13 diagonal:2 |
| pillbottle | single | cap | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | top | 87 | 32 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | oblique | 18 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | side | 118 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | handle | below | 62 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | top | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | side | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | full | shaft | below | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | top | 93 | 31 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | oblique | 19 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | side | 128 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | handle | below | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | top | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | oblique | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | side | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| screwdriver | single | shaft | below | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | top | 77 | 12 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | oblique | 8 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | side | 179 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | full | middle | below | 36 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | side | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | end | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | top | 81 | 9 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | oblique | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | side | 173 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_beam | single | middle | below | 38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | top | 73 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | oblique | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | side | 144 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | full | body | below | 72 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | top | 89 | 10 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | oblique | 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | side | 125 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_nut | single | body | below | 77 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | oblique | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | side | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | head | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | top | 56 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | oblique | 11 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | side | 190 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | full | shaft | below | 27 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | top | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | oblique | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | side | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | head | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | top | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | oblique | 15 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | side | 163 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_long | single | shaft | below | 37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | top | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | oblique | 15 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | side | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | head | below | 17 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | top | 70 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | oblique | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | side | 45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | full | shaft | below | 58 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | top | 16 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | oblique | 14 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | side | 79 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | head | below | 13 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | top | 71 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | oblique | 7 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | side | 41 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_screw_short | single | shaft | below | 59 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | top | 94 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | oblique | 19 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | side | 124 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | full | body | below | 63 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | top | 89 | 7 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | oblique | 14 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | side | 137 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| stemfie_washer | single | body | below | 60 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | body | top | 5 | 5 | 17 | 0 | 0 | 17 | 0 | 0 | down:17 | horizontal:17 |
| teapot | full | body | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | body | side | 6 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | body | below | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | handle | top | 67 | 57 | 39 | 0 | 9 | 29 | 1 | 0 | down:36 sideways:3 | horizontal:39 |
| teapot | full | handle | oblique | 14 | 14 | 13 | 0 | 2 | 11 | 0 | 0 | sideways:7 down:6 | horizontal:9 diagonal:4 |
| teapot | full | handle | side | 160 | 114 | 25 | 0 | 7 | 18 | 0 | 0 | sideways:24 down:1 | diagonal:15 horizontal:10 |
| teapot | full | handle | below | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | lid | top | 9 | 9 | 2 | 0 | 0 | 2 | 0 | 0 | down:2 | horizontal:2 |
| teapot | full | lid | oblique | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | lid | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | lid | below | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | spout | top | 15 | 12 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | spout | oblique | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | full | spout | side | 10 | 7 | 1 | 0 | 1 | 0 | 0 | 0 | sideways:1 | horizontal:1 |
| teapot | full | spout | below | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | body | top | 10 | 9 | 4 | 0 | 0 | 4 | 0 | 0 | down:4 | horizontal:4 |
| teapot | single | body | oblique | 4 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | body | side | 8 | 8 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | vertical:1 |
| teapot | single | body | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | handle | top | 13 | 13 | 13 | 0 | 1 | 8 | 4 | 0 | down:11 sideways:2 | horizontal:12 diagonal:1 |
| teapot | single | handle | oblique | 3 | 2 | 4 | 0 | 0 | 4 | 0 | 0 | down:3 sideways:1 | horizontal:4 |
| teapot | single | handle | side | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | handle | below | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | lid | top | 6 | 6 | 1 | 0 | 0 | 1 | 0 | 0 | down:1 | horizontal:1 |
| teapot | single | lid | oblique | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | lid | side | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | lid | below | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | spout | top | 58 | 56 | 0 | 0 | 0 | 0 | 0 | 0 |  |  |
| teapot | single | spout | oblique | 45 | 41 | 1 | 0 | 0 | 1 | 0 | 0 | sideways:1 | diagonal:1 |
| teapot | single | spout | side | 107 | 90 | 12 | 0 | 5 | 7 | 0 | 0 | sideways:8 up:2 down:2 | diagonal:5 horizontal:4 vertical:3 |
| teapot | single | spout | below | 37 | 9 | 5 | 0 | 1 | 4 | 0 | 0 | sideways:3 up:2 | horizontal:3 diagonal:2 |

## Missing grasp types

Combinations (object, part, approach) with no success under any condition.

| object | part | approach | generated | collision-free | reason |
|---|---|---|---|---|---|
| bottle | body | top | 0 | 0 | never generated |
| bottle | body | oblique | 0 | 0 | never generated |
| can | top | top | 1 | 1 | generated, none holds |
| can | top | oblique | 1 | 1 | generated, none holds |
| flat_cup | bottom | top | 27 | 27 | generated, none holds |
| flat_cup | bottom | oblique | 0 | 0 | never generated |
| flat_cup | bottom | side | 402 | 2 | generated, none holds |
| flat_cup | rim | oblique | 0 | 0 | never generated |
| flat_cup | wall | oblique | 0 | 0 | never generated |
| mug | handle | side | 0 | 0 | never generated |
| nist_bolt_m16 | head | top | 0 | 0 | never generated |
| nist_bolt_m16 | head | oblique | 3 | 1 | generated, none holds |
| nist_bolt_m16 | shaft | top | 17 | 17 | generated, none holds |
| nist_bolt_m16 | shaft | oblique | 8 | 3 | generated, none holds |
| nist_gear_medium | body | top | 0 | 0 | never generated |
| nist_gear_medium | body | oblique | 0 | 0 | never generated |
| nist_gear_medium | body | side | 600 | 0 | generated, all collide |
| nist_nut_m16 | body | top | 86 | 10 | generated, none holds |
| nist_nut_m16 | body | oblique | 33 | 2 | generated, none holds |
| nist_nut_m16 | body | side | 450 | 2 | generated, none holds |
| nist_peg_round | body | top | 161 | 11 | generated, none holds |
| nist_peg_round | body | oblique | 76 | 0 | generated, all collide |
| nist_peg_round | body | side | 207 | 0 | generated, all collide |
| nist_peg_square | body | top | 135 | 33 | generated, none holds |
| nist_peg_square | body | oblique | 24 | 0 | generated, all collide |
| nist_peg_square | body | side | 389 | 0 | generated, all collide |
| pillbottle | body | top | 0 | 0 | never generated |
| pillbottle | cap | top | 1 | 1 | generated, none holds |
| pillbottle | cap | oblique | 3 | 3 | generated, none holds |
| screwdriver | handle | top | 180 | 63 | generated, none holds |
| screwdriver | handle | oblique | 37 | 0 | generated, all collide |
| screwdriver | handle | side | 246 | 0 | generated, all collide |
| screwdriver | shaft | top | 20 | 0 | generated, all collide |
| screwdriver | shaft | oblique | 2 | 0 | generated, all collide |
| screwdriver | shaft | side | 13 | 0 | generated, all collide |
| stemfie_beam | middle | top | 158 | 21 | generated, none holds |
| stemfie_beam | middle | oblique | 13 | 0 | generated, all collide |
| stemfie_beam | middle | side | 352 | 0 | generated, all collide |
| stemfie_beam | end | top | 0 | 0 | never generated |
| stemfie_beam | end | oblique | 0 | 0 | never generated |
| stemfie_beam | end | side | 3 | 0 | generated, all collide |
| stemfie_nut | body | top | 162 | 12 | generated, none holds |
| stemfie_nut | body | oblique | 20 | 0 | generated, all collide |
| stemfie_nut | body | side | 269 | 1 | generated, none holds |
| stemfie_screw_long | head | top | 0 | 0 | never generated |
| stemfie_screw_long | head | oblique | 3 | 0 | generated, all collide |
| stemfie_screw_long | head | side | 27 | 0 | generated, all collide |
| stemfie_screw_long | shaft | top | 127 | 0 | generated, all collide |
| stemfie_screw_long | shaft | oblique | 26 | 1 | generated, none holds |
| stemfie_screw_long | shaft | side | 353 | 0 | generated, all collide |
| stemfie_screw_short | head | top | 30 | 0 | generated, all collide |
| stemfie_screw_short | head | oblique | 29 | 2 | generated, none holds |
| stemfie_screw_short | head | side | 150 | 0 | generated, all collide |
| stemfie_screw_short | shaft | top | 141 | 1 | generated, none holds |
| stemfie_screw_short | shaft | oblique | 17 | 0 | generated, all collide |
| stemfie_screw_short | shaft | side | 86 | 0 | generated, all collide |
| stemfie_washer | body | top | 183 | 7 | generated, none holds |
| stemfie_washer | body | oblique | 33 | 3 | generated, none holds |
| stemfie_washer | body | side | 261 | 0 | generated, all collide |
| teapot | body | oblique | 4 | 3 | generated, none holds |
| teapot | lid | oblique | 1 | 1 | generated, none holds |
| teapot | lid | side | 0 | 0 | never generated |
| teapot | spout | top | 73 | 68 | generated, none holds |
