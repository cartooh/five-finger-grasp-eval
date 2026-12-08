# Ranking weight chosen on a tuning split, reported on a held-out split

Tuning: objects mug, pillbottle, flat_cup, stemfie_screw_short, stemfie_nut, stemfie_beam, nist_peg_square, nist_nut_m16, screwdriver; seed 0; 18 scenes.
Report: the other objects; the other seeds; 32 scenes.

## Tuning split

| w | top-1 | top-10 | top-100 | grasp types |
|---|---|---|---|---|
| 0.0 | 6/18 | 76% | 86% | 81 |
| 0.05 | 6/18 | 76% | 86% | 82 |
| 0.1 | 6/18 | 74% | 86% | 82 |
| 0.2 | 5/18 | 73% | 85% | 85 |
| 0.3 | 5/18 | 72% | 85% | 84 |
| 0.5 | 6/18 | 72% | 85% | 85 |
| 1.0 | 6/18 | 70% | 84% | 86 |

Chosen: w = 1.0.

## Held-out split

| rule | top-1 [95% CI] | top-10 | top-100 | grasp types |
|---|---|---|---|---|
| confidence only | 6/32 = 19% [9-35] | 19% | 20% | 86 |
| screening -> confidence | 11/32 = 34% [20-52] | 58% | 62% | 111 |
| screening -> confidence + 1.0 x downward | 8/32 = 25% [13-42] | 37% | 58% | 130 |
| screening -> confidence + 1.0 x downward (not chosen; for reference) | 8/32 = 25% [13-42] | 37% | 58% | 130 |
