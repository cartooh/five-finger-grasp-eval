# 版の比較: `v6` と `l20lite`

## 運動学の違い (URDF と設定から計算)

| 量 | v6 | l20lite |
|---|---|---|
| open thumb-index pad distance [mm] | 164.7 | 153.9 |
| index-pinky pad span [mm] | 58.2 | 65.6 |
| thumb roll range [rad] | [-0.785, 0.785] | [0.0, 1.03] |
| thumb yaw range [rad] | [0.0, 1.57] | [0.0, 1.4] |
| usable thumb flexion (CMC pitch) [rad] | 0.467 | 0.52 |
| usable finger flexion (MCP pitch) [rad] | 1.325 | 1.348 |
| PIP / DIP coupling (x MCP) | [1.18, 0.7493] | [1.3, 0.46] |
| thumb MCP / IP coupling (x CMC pitch) | [2.24, 2.38] | [1.38, 1.49] |
| total finger curl at full flexion (MCP+PIP+DIP) [deg] | 222.0 | 213.0 |
| total thumb curl at full flexion [deg] | 150.0 | 115.0 |
| largest opposed thumb-index / thumb-middle aperture (pads within 30 deg) [mm] | [174.0, 183.0] | [141.0, 145.0] |

## 判定の集計

| v6 → l20lite | セル数 |
|---|---|
| 未確認 → 未確認 | 255 |
| 成立 → 成立 | 88 |
| 未確認 → (行なし) | 38 |
| 成立 → 未確認 | 33 |
| 成立 → (行なし) | 20 |
| (行なし) → 未確認 | 9 |
| (行なし) → 成立 | 9 |
| 未確認 → 成立 | 6 |
| 不可能 → 不可能 | 2 |

## 型ごとの変化 (判定が変わったセルのみ)

| 型 | v6 だけ成立 | l20lite だけ成立 |
|---|---|---|
| 指と掌で挟む(親指なし) | 3 | 2 |
| 引っ掛け(指1本) | 0 | 0 |
| 引っ掛け(指2本) | 0 | 0 |
| 引っ掛け(3本以上) | 1 | 0 |
| 横つまみ(親指腹と人差し指の側面) | 2 | 0 |
| 4-5指つまみ(掌なし) | 4 | 2 |
| その他 | 0 | 0 |
| 親指+薬指/小指 | 2 | 0 |
| 親指+人差し指 | 16 | 2 |
| 親指+中指 | 6 | 0 |
| 握り込み(掌+親指+3指以上) | 7 | 1 |
| 縁を外から挟む | 1 | 0 |
| 穴に指+親指で押さえる | 2 | 0 |
| 穴に指+親指で取っ手を上から押さえる | 0 | 6 |
| 3指つまみ | 9 | 2 |

## 判定が変わったセル

| 物体 (置き方) | 部位 | 型 | v6 | l20lite | v6: 保持率 (生成 / 探索) | l20lite: 保持率 (生成 / 探索) |
|---|---|---|---|---|---|---|
| bottle (standing) | body | 親指+人差し指 | 成立 | 未確認 | 1/2 = 50% [9-91] / - | - / - |
| bottle (standing) | body+cap+neck | 親指+人差し指 | 成立 | (行なし) | 1/1 = 100% [21-100] / - | - / - |
| bottle (standing) | body+cap+neck | 握り込み(掌+親指+3指以上) | 成立 | (行なし) | 4/4 = 100% [51-100] / - | - / - |
| bottle (standing) | body+cap+neck | 3指つまみ | 成立 | 未確認 | 6/8 = 75% [41-93] / - | 0/2 = 0% [0-66] / - |
| bottle (standing) | body+neck | 親指+人差し指 | 成立 | (行なし) | 1/1 = 100% [21-100] / - | - / - |
| bottle (standing) | body+neck | 握り込み(掌+親指+3指以上) | 成立 | (行なし) | 13/14 = 93% [69-99] / - | - / - |
| bottle (standing) | body+neck | 3指つまみ | 成立 | 未確認 | 9/12 = 75% [47-91] / - | 0/4 = 0% [0-49] / - |
| bottle (standing) | cap | 親指+人差し指 | 成立 | 未確認 | 1/8 = 12% [2-47] / 0/1 = 0% [0-79] | 0/3 = 0% [0-56] / - |
| bottle (standing) | cap+neck | 4-5指つまみ(掌なし) | 未確認 | 成立 | 0/3 = 0% [0-56] / - | 16/18 = 89% [67-97] / - |
| bottle (standing) | neck | 親指+人差し指 | 成立 | 未確認 | 1/1 = 100% [21-100] / - | - / - |
| can (standing) | body | 引っ掛け(指1本) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| can (standing) | body+top | 親指+中指 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| can (standing) | top | 引っ掛け(3本以上) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| flat_cup (upright) | bottom+rim | 引っ掛け(3本以上) | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| flat_cup (upright) | bottom+rim | 4-5指つまみ(掌なし) | 成立 | (行なし) | 1/1 = 100% [21-100] / - | - / - |
| flat_cup (upright) | bottom+rim+wall | 引っ掛け(3本以上) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| flat_cup (upright) | bottom+rim+wall | 親指+人差し指 | (行なし) | 成立 | - / - | 1/1 = 100% [21-100] / - |
| flat_cup (upright) | bottom+wall | 3指つまみ | (行なし) | 成立 | - / - | 1/1 = 100% [21-100] / - |
| flat_cup (upright) | rim+wall | 引っ掛け(指2本) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| flat_cup (upright) | rim+wall | 引っ掛け(3本以上) | 未確認 | (行なし) | 0/2 = 0% [0-66] / - | - / - |
| flat_cup (upright) | rim+wall | その他 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| flat_cup (upright) | rim+wall | 親指+薬指/小指 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| flat_cup (upright) | rim+wall | 親指+人差し指 | 成立 | (行なし) | 3/3 = 100% [44-100] / - | - / - |
| flat_cup (upright) | rim+wall | 親指+中指 | 未確認 | (行なし) | 0/3 = 0% [0-56] / - | - / - |
| flat_cup (upright) | rim+wall | 3指つまみ | 成立 | (行なし) | 3/4 = 75% [30-95] / - | - / - |
| flat_cup (upright) | wall | 4-5指つまみ(掌なし) | 未確認 | 成立 | - / - | 3/3 = 100% [44-100] / - |
| flat_cup (upright) | wall | 親指+人差し指 | 成立 | 未確認 | 1/1 = 100% [21-100] / - | - / - |
| mug (upright) | body | 親指+人差し指 | 成立 | 未確認 | 8/11 = 73% [43-90] / - | - / - |
| mug (upright) | body | 親指+中指 | 成立 | 未確認 | 1/1 = 100% [21-100] / - | - / - |
| mug (upright) | body+handle | 指と掌で挟む(親指なし) | 未確認 | (行なし) | 0/2 = 0% [0-66] / - | - / - |
| mug (upright) | body+handle | 横つまみ(親指腹と人差し指の側面) | 成立 | (行なし) | 2/2 = 100% [34-100] / - | - / - |
| mug (upright) | body+handle | その他 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| mug (upright) | body+handle | 親指+薬指/小指 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| mug (upright) | body+handle | 親指+人差し指 | 成立 | 未確認 | 7/10 = 70% [40-89] / - | 0/2 = 0% [0-66] / - |
| mug (upright) | body+handle | 親指+中指 | 成立 | (行なし) | 2/2 = 100% [34-100] / - | - / - |
| mug (upright) | body+handle | 穴に指+親指で取っ手を上から押さえる | (行なし) | 成立 | - / - | 2/2 = 100% [34-100] / - |
| mug (upright) | body+handle+rim | 指と掌で挟む(親指なし) | (行なし) | 成立 | - / - | 1/1 = 100% [21-100] / - |
| mug (upright) | body+handle+rim | 親指+人差し指 | 成立 | (行なし) | 1/1 = 100% [21-100] / - | - / - |
| mug (upright) | body+handle+rim | 穴に指+親指で取っ手を上から押さえる | (行なし) | 成立 | - / - | 1/1 = 100% [21-100] / - |
| mug (upright) | body+handle+rim | 3指つまみ | 成立 | 未確認 | 2/8 = 25% [7-59] / - | 0/2 = 0% [0-66] / - |
| mug (upright) | body+rim | 引っ掛け(3本以上) | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| mug (upright) | body+rim | 横つまみ(親指腹と人差し指の側面) | (行なし) | 未確認 | - / - | 0/2 = 0% [0-66] / - |
| mug (upright) | body+rim | 親指+人差し指 | 成立 | 未確認 | 4/8 = 50% [22-78] / - | 0/1 = 0% [0-79] / - |
| mug (upright) | body+rim | 親指+中指 | 成立 | 未確認 | 1/2 = 50% [9-91] / - | 0/1 = 0% [0-79] / - |
| mug (upright) | handle | 握り込み(掌+親指+3指以上) | 未確認 | 成立 | - / - | 12/12 = 100% [76-100] / - |
| mug (upright) | handle | 穴に指+親指で取っ手を上から押さえる | (行なし) | 成立 | - / - | 4/4 = 100% [51-100] / - |
| mug (upright) | handle+rim | 横つまみ(親指腹と人差し指の側面) | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| mug (upright) | rim | 引っ掛け(指1本) | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| mug (upright) | rim | 親指+中指 | 成立 | 未確認 | 1/1 = 100% [21-100] / - | 0/1 = 0% [0-79] / - |
| mug (upright) | rim | 縁を外から挟む | 成立 | 未確認 | 5/6 = 83% [44-97] / - | - / - |
| mug (upright) | rim | 穴に指+親指で押さえる | 成立 | (行なし) | 4/8 = 50% [22-78] / - | - / - |
| mug (upright) | rim | 3指つまみ | 未確認 | 成立 | - / - | 1/1 = 100% [21-100] / - |
| nist_bolt_m16 (standing) | head+shaft | 横つまみ(親指腹と人差し指の側面) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| nist_bolt_m16 (standing) | head+shaft | その他 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| nist_bolt_m16 (standing) | head+shaft | 親指+人差し指 | 成立 | 未確認 | 4/8 = 50% [22-78] / - | 0/4 = 0% [0-49] / - |
| nist_bolt_m16 (standing) | head+shaft | 親指+中指 | 成立 | 未確認 | 1/3 = 33% [6-79] / - | 0/2 = 0% [0-66] / - |
| nist_nut_m16 (flat) | body | 親指+人差し指 | 未確認 | 成立 | - / - | 1/1 = 100% [21-100] / - |
| pillbottle (standing) | body | 握り込み(掌+親指+3指以上) | 成立 | 未確認 | 2/2 = 100% [34-100] / - | - / - |
| pillbottle (standing) | cap | 引っ掛け(指1本) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| pillbottle (standing) | cap | 引っ掛け(3本以上) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| screwdriver (lying) | handle | 引っ掛け(指2本) | 未確認 | (行なし) | - / - | - / - |
| screwdriver (lying) | handle | 引っ掛け(3本以上) | 未確認 | (行なし) | - / - | - / - |
| screwdriver (lying) | handle | 親指+人差し指 | 成立 | 未確認 | 2/2 = 100% [34-100] / - | - / - |
| screwdriver (lying) | handle | 穴に指+親指で押さえる | 未確認 | (行なし) | - / - | - / - |
| screwdriver (lying) | handle+shaft | 引っ掛け(指2本) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| screwdriver (lying) | handle+shaft | 親指+人差し指 | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| screwdriver (lying) | shaft | 引っ掛け(指2本) | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| screwdriver (standing) | handle | 親指+人差し指 | 成立 | (行なし) | - / 20/20 = 100% [84-100] | - / - |
| screwdriver (standing) | handle | 握り込み(掌+親指+3指以上) | 成立 | (行なし) | - / 56/60 = 93% [84-97] | - / - |
| stemfie_beam (lying) | end | 引っ掛け(指1本) | 未確認 | (行なし) | 0/2 = 0% [0-66] / - | - / - |
| stemfie_beam (lying) | middle | その他 | 未確認 | (行なし) | 0/37 = 0% [0-9] / - | - / - |
| stemfie_nut (flat) | body | その他 | 未確認 | (行なし) | 0/19 = 0% [0-17] / - | - / - |
| stemfie_screw_long (lying) | shaft | その他 | 未確認 | (行なし) | 0/10 = 0% [0-28] / - | - / - |
| stemfie_screw_short (lying) | head | その他 | 未確認 | (行なし) | 0/10 = 0% [0-28] / - | - / - |
| stemfie_screw_short (lying) | shaft | その他 | 未確認 | (行なし) | 0/4 = 0% [0-49] / - | - / - |
| stemfie_washer (flat) | body | その他 | 未確認 | (行なし) | 0/19 = 0% [0-17] / - | - / - |
| teapot (upright) | body | 引っ掛け(指1本) | 未確認 | (行なし) | 0/3 = 0% [0-56] / - | - / - |
| teapot (upright) | body | 引っ掛け(指2本) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | body | 4-5指つまみ(掌なし) | 成立 | 未確認 | 2/22 = 9% [3-28] / - | 0/17 = 0% [0-18] / - |
| teapot (upright) | body | 握り込み(掌+親指+3指以上) | 成立 | 未確認 | 1/1 = 100% [21-100] / - | - / - |
| teapot (upright) | body | 穴に指+親指で押さえる | 成立 | 未確認 | 2/2 = 100% [34-100] / - | 0/1 = 0% [0-79] / - |
| teapot (upright) | body+handle | 指と掌で挟む(親指なし) | 成立 | (行なし) | 5/6 = 83% [44-97] / - | - / - |
| teapot (upright) | body+handle | 引っ掛け(3本以上) | 成立 | (行なし) | 1/1 = 100% [21-100] / - | - / - |
| teapot (upright) | body+handle | 親指+人差し指 | 成立 | (行なし) | 2/3 = 67% [21-94] / - | - / - |
| teapot (upright) | body+handle | 穴に指+親指で取っ手を上から押さえる | (行なし) | 成立 | - / - | 2/3 = 67% [21-94] / - |
| teapot (upright) | body+handle | 3指つまみ | 成立 | 未確認 | 28/33 = 85% [69-93] / - | 0/3 = 0% [0-56] / - |
| teapot (upright) | body+handle+lid | 引っ掛け(3本以上) | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| teapot (upright) | body+handle+lid | 親指+人差し指 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | body+lid | 4-5指つまみ(掌なし) | 成立 | 未確認 | 4/37 = 11% [4-25] / - | 0/27 = 0% [0-12] / - |
| teapot (upright) | body+lid | その他 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | body+lid | 親指+薬指/小指 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | body+lid | 親指+人差し指 | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | body+lid | 握り込み(掌+親指+3指以上) | 成立 | (行なし) | 1/1 = 100% [21-100] / - | - / - |
| teapot (upright) | body+lid | 3指つまみ | 成立 | 未確認 | 4/9 = 44% [19-73] / - | 0/2 = 0% [0-66] / - |
| teapot (upright) | body+lid+spout | 3指つまみ | 成立 | 未確認 | 1/4 = 25% [5-70] / - | 0/2 = 0% [0-66] / - |
| teapot (upright) | body+spout | 指と掌で挟む(親指なし) | 成立 | (行なし) | 2/2 = 100% [34-100] / - | - / - |
| teapot (upright) | body+spout | 親指+薬指/小指 | 未確認 | (行なし) | 0/3 = 0% [0-56] / - | - / - |
| teapot (upright) | body+spout | 親指+人差し指 | 未確認 | (行なし) | 0/4 = 0% [0-49] / - | - / - |
| teapot (upright) | body+spout | 親指+中指 | (行なし) | 未確認 | - / - | 0/1 = 0% [0-79] / - |
| teapot (upright) | body+spout | 握り込み(掌+親指+3指以上) | 成立 | 未確認 | 1/3 = 33% [6-79] / - | 0/2 = 0% [0-66] / - |
| teapot (upright) | body+spout | 3指つまみ | 成立 | 未確認 | 10/60 = 17% [9-28] / - | 0/30 = 0% [0-11] / - |
| teapot (upright) | handle | 親指+薬指/小指 | 成立 | 未確認 | 1/1 = 100% [21-100] / - | 0/2 = 0% [0-66] / - |
| teapot (upright) | handle | 親指+中指 | 成立 | 未確認 | 1/6 = 17% [3-56] / - | 0/1 = 0% [0-79] / - |
| teapot (upright) | handle | 穴に指+親指で取っ手を上から押さえる | (行なし) | 成立 | - / - | 3/5 = 60% [23-88] / - |
| teapot (upright) | handle+lid | 親指+薬指/小指 | 成立 | (行なし) | 1/1 = 100% [21-100] / - | - / - |
| teapot (upright) | handle+lid | 親指+人差し指 | 成立 | (行なし) | 2/3 = 67% [21-94] / - | - / - |
| teapot (upright) | handle+lid | 穴に指+親指で取っ手を上から押さえる | (行なし) | 成立 | - / - | 1/1 = 100% [21-100] / - |
| teapot (upright) | lid | 引っ掛け(3本以上) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | lid | 4-5指つまみ(掌なし) | 成立 | 未確認 | 2/15 = 13% [4-38] / - | 0/6 = 0% [0-39] / - |
| teapot (upright) | lid+spout | 指と掌で挟む(親指なし) | 成立 | 未確認 | 1/2 = 50% [9-91] / - | 0/1 = 0% [0-79] / - |
| teapot (upright) | lid+spout | 引っ掛け(指2本) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | lid+spout | 3指つまみ | 成立 | 未確認 | 5/17 = 29% [13-53] / - | 0/12 = 0% [0-24] / - |
| teapot (upright) | spout | 指と掌で挟む(親指なし) | 未確認 | 成立 | 0/5 = 0% [0-43] / - | 1/11 = 9% [2-38] / - |
| teapot (upright) | spout | 引っ掛け(指2本) | 未確認 | (行なし) | 0/1 = 0% [0-79] / - | - / - |
| teapot (upright) | spout | 横つまみ(親指腹と人差し指の側面) | 成立 | 未確認 | 4/16 = 25% [10-49] / - | - / - |
