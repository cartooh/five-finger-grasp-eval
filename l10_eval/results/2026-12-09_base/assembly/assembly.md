# Analysis 5: assembly parts


## B. Screwdriver standing on its handle: grasp and twist resistance

Torque about the screwdriver axis ramps 0 -> 1.0 N*m in 4 s; slip = rotation > 15 deg or loss of the tool.

| mode | poses tried | static collision | simulated | success | shake ok | twist held: median / max N*m | reached 1.0 N*m without slip |
|---|---|---|---|---|---|---|---|
| power (all fingers) | 96 | 36 | 60 | 56 | 56 | 0.64 / 0.81 | 0 |
| pinch (thumb+index) | 96 | 76 | 20 | 20 | 20 | 0.14 / 0.21 | 0 |
# Analysis 5: assembly parts

## A. Thumb + index pinch search

| object | poses tried | static table collision | static object collision | simulated | success | no_contact | dropped | successes by approach | by unused-finger pose | shake ok |
|---|---|---|---|---|---|---|---|---|---|---|
| stemfie_screw_short | 384 | 384 | 0 | 0 | 0 | 0 | 0 | {} | {} | 0 |
| stemfie_screw_long | 768 | 768 | 0 | 0 | 0 | 0 | 0 | {} | {} | 0 |
| nist_bolt_m16 | 192 | 180 | 0 | 12 | 0 | 3 | 9 | {} | {} | 0 |
# Analysis 5: assembly parts

## A. Thumb + index pinch search

| object | height mm | poses tried | static table collision | static object collision | simulated | success | no_contact | dropped | successes by approach | by unused-finger pose | shake ok | lowest pinch-line height reached, collision-free poses mm |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stemfie_screw_short | 5 | 384 | 288 | 0 | 96 | 0 | 96 | 0 | {} | {} | 0 | 23.9 |
| stemfie_screw_long | 5 | 768 | 576 | 0 | 192 | 0 | 192 | 0 | {} | {} | 0 | 23.8 |
| nist_bolt_m16 | 41 | 192 | 96 | 10 | 86 | 11 | 42 | 33 | {'oblique': 3, 'top': 8} | {'curled': 7, 'open': 4} | 10 | 23.9 |
