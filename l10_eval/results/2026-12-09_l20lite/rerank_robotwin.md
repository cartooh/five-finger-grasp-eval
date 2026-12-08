# Ranking rules compared offline (diffusion, tag `all`)

Objects: bottle, can, mug, pillbottle. 24 scenes (seeds x clouds). Outcomes are read from the trials of all generated candidates; nothing is re-simulated.

| rule | top-1 | top-10 | top-100 | candidates in top-100 per scene | grasp types (sum over object x cloud) | top-approach share of top-100 | top-approach successes in top-100 |
|---|---|---|---|---|---|---|---|
| confidence | 13/24 (54%) | 59% | 54% | 100 | 52 | 9% | 195 |
| screen | 24/24 (100%) | 97% | 91% | 98 | 77 | 25% | 500 |

## Per object (seeds and clouds pooled): top-1, top-10, top-100, top-approach candidates / successes in the top-100

| object | confidence | screen |
|---|---|---|
| bottle | 6/6, 98%, 81%, 0/0 | 6/6, 100%, 97%, 0/0 |
| can | 2/6, 35%, 46%, 97/79 | 6/6, 95%, 86%, 228/193 |
| mug | 1/6, 28%, 26%, 106/95 | 6/6, 95%, 88%, 246/222 |
| pillbottle | 4/6, 75%, 61%, 23/21 | 6/6, 97%, 92%, 102/85 |
