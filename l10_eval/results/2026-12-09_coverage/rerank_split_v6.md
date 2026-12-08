# Ranking weight chosen on a tuning split, reported on a held-out split

Tuning: objects mug, pillbottle, flat_cup, stemfie_screw_short, stemfie_nut, stemfie_beam, nist_peg_square, nist_nut_m16, screwdriver; seed 0; 18 scenes.
Report: the other objects; the other seeds; 32 scenes.

## Tuning split

| w | top-1 | top-10 | top-100 | grasp types |
|---|---|---|---|---|
| 0.0 | 4/18 | 53% | 70% | 80 |
| 0.05 | 3/18 | 54% | 70% | 82 |
| 0.1 | 4/18 | 52% | 69% | 82 |
| 0.2 | 2/18 | 50% | 69% | 85 |
| 0.3 | 3/18 | 47% | 68% | 85 |
| 0.5 | 3/18 | 45% | 67% | 85 |
| 1.0 | 4/18 | 43% | 66% | 86 |

Chosen: w = 1.0.

## Held-out split

| rule | top-1 [95% CI] | top-10 | top-100 | grasp types |
|---|---|---|---|---|
| confidence only | 7/32 = 22% [11-39] | 19% | 20% | 78 |
| screening -> confidence | 15/32 = 47% [31-64] | 49% | 58% | 114 |
| screening -> confidence + 1.0 x downward | 8/32 = 25% [13-42] | 28% | 52% | 142 |
| screening -> confidence + 1.0 x downward (not chosen; for reference) | 8/32 = 25% [13-42] | 28% | 52% | 142 |
