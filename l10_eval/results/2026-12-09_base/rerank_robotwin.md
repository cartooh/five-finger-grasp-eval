# Ranking rules compared offline (diffusion, tag `all`)

Objects: bottle, can, mug, pillbottle. 24 scenes (seeds x clouds). Outcomes are read from the trials of all generated candidates; nothing is re-simulated.

| rule | top-1 | top-10 | top-100 | candidates in top-100 per scene | grasp types (sum over object x cloud) | top-approach share of top-100 | top-approach successes in top-100 |
|---|---|---|---|---|---|---|---|
| confidence | 15/24 (62%) | 56% | 53% | 100 | 53 | 9% | 155 |
| screen | 22/24 (92%) | 95% | 84% | 99 | 79 | 24% | 391 |
| screen+top0.1 | 23/24 (96%) | 88% | 83% | 99 | 80 | 27% | 437 |
| screen+top0.3 | 20/24 (83%) | 78% | 82% | 99 | 82 | 32% | 526 |
| screen+top1.0 | 18/24 (75%) | 69% | 75% | 99 | 98 | 41% | 644 |
| screen+roundrobin | 14/24 (58%) | 76% | 75% | 99 | 91 | 36% | 548 |

## Per object (seeds and clouds pooled): top-1, top-10, top-100, top-approach candidates / successes in the top-100

| object | confidence | screen | screen+top0.1 | screen+top0.3 | screen+top1.0 | screen+roundrobin |
|---|---|---|---|---|---|---|
| bottle | 6/6, 100%, 85%, 0/0 | 6/6, 100%, 98%, 0/0 | 6/6, 100%, 98%, 0/0 | 6/6, 95%, 98%, 0/0 | 4/6, 55%, 82%, 133/59 | 2/6, 68%, 77%, 149/68 |
| can | 4/6, 40%, 44%, 96/64 | 6/6, 92%, 78%, 230/161 | 6/6, 72%, 78%, 252/175 | 6/6, 67%, 77%, 286/203 | 4/6, 65%, 73%, 310/218 | 6/6, 78%, 76%, 230/162 |
| mug | 1/6, 17%, 22%, 103/79 | 4/6, 87%, 70%, 254/174 | 5/6, 87%, 70%, 255/174 | 6/6, 83%, 70%, 256/175 | 6/6, 83%, 70%, 256/175 | 5/6, 85%, 70%, 238/166 |
| pillbottle | 4/6, 68%, 61%, 16/12 | 6/6, 100%, 88%, 84/56 | 6/6, 95%, 86%, 130/88 | 2/6, 68%, 82%, 217/148 | 4/6, 72%, 76%, 281/192 | 1/6, 73%, 78%, 224/152 |
