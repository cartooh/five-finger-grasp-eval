# Analysis 1: candidates that sink into the table

All generated candidates (400 per scene and condition), geometry only. `in table` = the open hand at the grasp pose reaches more than 5 mm below the table plane.

| object | condition | height mm | in table | of those: top / oblique / side / below | median depth mm | median wrist height mm | most frequent lowest link | below-approach share | box points touching table |
|---|---|---|---|---|---|---|---|---|---|
| bottle | full | 250 | 31% | 0 / 6 / 142 / 226 | 86 | -56 | hand_base_link | 21% | 16% |
| bottle | single | 254 | 26% | 0 / 3 / 103 / 210 | 78 | -51 | hand_base_link | 19% | 2% |
| can | full | 95 | 67% | 3 / 9 / 559 / 231 | 46 | 34 | hand_base_link | 19% | 51% |
| can | single | 96 | 57% | 3 / 10 / 433 / 234 | 45 | 18 | hand_base_link | 20% | 16% |
| flat_cup | full | 43 | 90% | 74 / 62 / 733 / 211 | 80 | 10 | hand_base_link | 18% | 87% |
| flat_cup | single | 44 | 88% | 53 / 68 / 722 / 208 | 71 | 16 | hand_base_link | 17% | 30% |
| mug | full | 75 | 72% | 6 / 20 / 562 / 276 | 60 | 21 | hand_base_link | 23% | 58% |
| mug | single | 77 | 69% | 5 / 20 / 531 / 268 | 52 | 24 | hand_base_link | 22% | 28% |
| nist_bolt_m16 | full | 41 | 84% | 51 / 53 / 648 / 253 | 71 | 14 | hand_base_link | 21% | 75% |
| nist_bolt_m16 | single | 41 | 83% | 53 / 55 / 636 / 253 | 65 | 17 | hand_base_link | 21% | 55% |
| nist_gear_medium | full | 20 | 97% | 168 / 47 / 719 / 235 | 84 | 9 | hand_base_link | 20% | 91% |
| nist_gear_medium | single | 20 | 96% | 150 / 42 / 735 / 220 | 79 | 14 | hand_base_link | 18% | 83% |
| nist_nut_m16 | full | 13 | 99% | 176 / 71 / 695 / 249 | 85 | 8 | hand_base_link | 21% | 95% |
| nist_nut_m16 | single | 13 | 98% | 172 / 64 / 701 / 239 | 81 | 10 | hand_base_link | 20% | 91% |
| nist_peg_round | full | 16 | 99% | 143 / 124 / 645 / 274 | 82 | 11 | hand_base_link | 23% | 93% |
| nist_peg_round | single | 16 | 99% | 113 / 179 / 588 / 305 | 78 | 12 | hand_base_link | 25% | 85% |
| nist_peg_square | full | 10 | 100% | 183 / 67 / 699 / 246 | 88 | 8 | hand_base_link | 20% | 95% |
| nist_peg_square | single | 10 | 100% | 185 / 54 / 716 / 240 | 85 | 11 | hand_base_link | 20% | 92% |
| pillbottle | full | 152 | 39% | 0 / 3 / 205 / 255 | 76 | -45 | hand_base_link | 22% | 12% |
| pillbottle | single | 153 | 36% | 0 / 4 / 195 / 233 | 66 | -35 | hand_base_link | 20% | 4% |
| screwdriver | full | 30 | 98% | 140 / 126 / 603 / 302 | 78 | 15 | hand_base_link | 25% | 73% |
| screwdriver | single | 36 | 97% | 137 / 127 / 598 / 300 | 74 | 17 | hand_base_link | 25% | 42% |
| stemfie_beam | full | 12 | 99% | 174 / 76 / 696 / 246 | 86 | 7 | hand_base_link | 20% | 94% |
| stemfie_beam | single | 14 | 99% | 176 / 69 / 698 / 246 | 83 | 10 | hand_base_link | 20% | 92% |
| stemfie_nut | full | 3 | 100% | 161 / 107 / 655 / 275 | 91 | 1 | hand_base_link | 23% | 100% |
| stemfie_nut | single | 4 | 100% | 168 / 104 / 650 / 274 | 90 | 4 | hand_base_link | 23% | 98% |
| stemfie_screw_long | full | 5 | 100% | 177 / 86 / 684 / 250 | 91 | 4 | hand_base_link | 21% | 99% |
| stemfie_screw_long | single | 7 | 100% | 174 / 94 / 665 / 261 | 89 | 7 | hand_base_link | 22% | 95% |
| stemfie_screw_short | full | 5 | 99% | 144 / 127 / 642 / 279 | 87 | 2 | hand_base_link | 23% | 99% |
| stemfie_screw_short | single | 5 | 100% | 160 / 105 / 663 / 269 | 89 | 5 | hand_base_link | 22% | 96% |
| stemfie_washer | full | 3 | 100% | 164 / 95 / 666 / 269 | 91 | -1 | hand_base_link | 22% | 100% |
| stemfie_washer | single | 4 | 100% | 165 / 105 / 658 / 269 | 91 | 4 | hand_base_link | 22% | 98% |
| teapot | full | 136 | 58% | 0 / 4 / 497 / 199 | 59 | 27 | hand_base_link | 17% | 72% |
| teapot | single | 138 | 43% | 1 / 2 / 197 / 319 | 77 | -41 | hand_base_link | 28% | 6% |

Geometric check vs simulator static check (`table_collision`): they agree on 99.9% of 17200 simulated candidates.
