# 網羅表 / Coverage table: hand `l20lite`

判定: **成立** = 持ち上げ成功が 1 本以上 (生成候補または探索)。**未確認** = 試した姿勢で成功 0 (試行数を併記)。**不可能** = 計算で示せたもの (理由を併記)。
成功率は「閉じるところまで進んだ姿勢」に対する割合で、[ ] は Wilson の 95% 信頼区間。順位の 3 つ組は 上位1/10/100 本に入った成功数 (全シーン合計)。
把持の型は閉じた後の接触から判定するので、机や物体に衝突した候補は型の数に入らない (接近方向ごとの生成数は `generation_l20lite.csv`)。

セル数 402: 成立 103、未確認 297、不可能 2。 成立のうち上位100(確信度)に成功が入らないもの: 順位が原因 35、生成が原因 0。


## mug (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 177 (7%) | 267/268 = 100% [98-100] | 99%/100%/99% | 1/11/62 → 3/31/166 | 0/0/- | top:119 side:102 oblique:46 ; palm sideways/thumb level:138 palm down/thumb level:129 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 7 |
| body | 3指つまみ | **成立** |  | 10 (0%) | 10/11 = 91% [62-98] | 100%/100%/100% | 0/0/1 → 0/0/8 | 0/0/- | side:7 top:2 oblique:1 ; palm sideways/thumb level:8 palm down/thumb level:2 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 245 |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 縁を外から挟む | **成立** |  | 10 (0%) | 13/16 = 81% [57-93] | 92%/100%/100% | 0/0/3 → 0/0/8 | 0/0/- | top:7 side:5 oblique:1 ; palm down/thumb level:7 palm sideways/thumb level:6 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 90 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 31 (1%) | 36/36 = 100% [90-100] | 100%/100%/100% | 0/2/9 → 0/4/24 | 0/0/- | top:28 side:5 oblique:3 ; palm down/thumb level:29 palm sideways/thumb level:7 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 55 |
| body | その他 | **未確認** | 探索不足 | 0 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 46 (2%) | 55/60 = 92% [82-96] | 100%/96%/100% | 0/2/14 → 1/6/38 | 0/0/- | top:35 oblique:11 side:9 ; palm down/thumb level:40 palm sideways/thumb level:15 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 34 |
| body+handle | 3指つまみ | **成立** |  | 10 (0%) | 13/16 = 81% [57-93] | 100%/77%/100% | 0/0/2 → 0/0/7 | 0/0/- | top:12 oblique:1 ; palm down/thumb level:12 palm down/thumb down:1 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 80 |
| body+handle | 親指+人差し指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 17 (1%) | 19/19 = 100% [83-100] | 100%/84%/100% | 0/0/5 → 0/1/15 | 0/0/- | top:13 side:5 oblique:1 ; palm down/thumb level:11 palm sideways/thumb level:8 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 298 |
| body+handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 1 (0%) | 2/2 = 100% [34-100] | 100%/50%/100% | 0/0/1 → 0/0/0 | 0/0/- | top:2 ; palm down/thumb level:2 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 77 |
| body+handle+rim | 4-5指つまみ(掌なし) | **成立** |  | 8 (0%) | 6/8 = 75% [41-93] | 100%/100%/100% | 0/0/1 → 0/0/5 | 0/0/- | side:4 top:2 ; palm sideways/thumb level:4 palm down/thumb level:2 | 2026-12-09_l20lite/trials/mug_seed0_single_diffusion__all_0c1d453.json rank 235 |
| body+handle+rim | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle+rim | 指と掌で挟む(親指なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/100% | 0/0/0 → 0/0/1 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 261 |
| body+handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- | top:2 ; palm down/thumb level:2 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 262 |
| body+handle+rim | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed0_single_moe_topandside__all_0c1d453.json rank 46 |
| body+rim | 4-5指つまみ(掌なし) | **成立** |  | 126 (5%) | 132/142 = 93% [88-96] | 94%/100%/100% | 0/2/31 → 2/10/107 | 0/0/- | top:71 oblique:38 side:23 ; palm down/thumb level:68 palm sideways/thumb level:57 palm sideways/thumb up:5 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 33 |
| body+rim | 3指つまみ | **成立** |  | 9 (0%) | 6/9 = 67% [35-88] | 83%/100%/100% | 0/0/1 → 0/0/6 | 0/0/- | side:5 oblique:1 ; palm sideways/thumb level:4 palm sideways/thumb down:1 palm down/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 365 |
| body+rim | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+rim | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+rim | 縁を外から挟む | **成立** |  | 43 (2%) | 43/47 = 91% [80-97] | 86%/95%/100% | 0/0/10 → 0/3/32 | 0/0/- | side:26 top:9 oblique:8 ; palm sideways/thumb level:29 palm down/thumb level:9 palm sideways/thumb down:3 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 174 |
| body+rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+rim | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 14 (1%) | 16/16 = 100% [81-100] | 100%/100%/100% | 0/0/3 → 0/0/10 | 0/0/- | top:9 oblique:5 side:2 ; palm down/thumb level:8 palm sideways/thumb level:8 | 2026-12-09_l20lite/trials/mug_seed0_single_diffusion__all_0c1d453.json rank 79 |
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 5 (0%) | 12/12 = 100% [76-100] | 100%/8%/42% | 0/0/1 → 0/0/4 | 0/0/- | top:7 oblique:3 side:2 ; palm down/thumb level:7 palm sideways/thumb level:5 | 2026-12-09_l20lite/trials/mug_seed0_single_diffusion__all_0c1d453.json rank 88 |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 19 (1%) | 22/22 = 100% [85-100] | 100%/82%/36% | 0/0/4 → 0/1/17 | 0/0/- | top:15 side:4 oblique:3 ; palm down/thumb level:16 palm sideways/thumb level:5 palm down/thumb down:1 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 218 |
| handle | 3指つまみ | **成立** |  | 25 (1%) | 26/27 = 96% [82-99] | 92%/62%/50% | 0/0/5 → 0/1/23 | 0/0/- | top:10 side:9 oblique:7 ; palm sideways/thumb level:15 palm down/thumb level:11 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 53 |
| handle | 親指+人差し指 | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 50%/100%/0% | 0/0/0 → 0/0/2 | 0/0/- | side:2 ; palm sideways/thumb level:2 | 2026-12-09_l20lite/trials/mug_seed0_full_diffusion__all_0c1d453.json rank 257 |
| handle | 親指+中指 | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed0_single_moe_topandside__all_0c1d453.json rank 87 |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指2本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 4 (0%) | 4/5 = 80% [38-96] | 100%/75%/25% | 0/0/0 → 0/0/2 | 0/0/- | top:3 side:1 ; palm sideways/thumb level:2 palm down/thumb level:2 | 2026-12-09_l20lite/trials/mug_seed0_single_diffusion__all_0c1d453.json rank 238 |
| handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 2 (0%) | 4/4 = 100% [51-100] | 100%/25%/25% | 0/0/0 → 0/0/1 | 0/0/- | top:2 side:1 oblique:1 ; palm sideways/thumb level:2 palm down/thumb level:2 | 2026-12-09_l20lite/trials/mug_seed0_single_diffusion__all_0c1d453.json rank 169 |
| handle | その他 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   | 取っ手の穴に四指を通す握り込み: 四指の幅は 81 mm (指腹の間隔 65.6 mm + 指の太さ 16 mm)、穴は約 28 x 43 mm。入らない |
| handle+rim | 4-5指つまみ(掌なし) | **成立** | 順位 | 9 (0%) | 1/9 = 11% [2-44] | 100%/100%/0% | 0/0/0 → 0/0/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed0_single_diffusion__all_0c1d453.json rank 348 |
| handle+rim | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed1_single_diffusion__all_0c1d453.json rank 310 |
| handle+rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 順位 | 5 (0%) | 1/5 = 20% [4-62] | 0%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed2_full_diffusion__all_0c1d453.json rank 328 |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 8 (0%) | 4/8 = 50% [22-78] | 100%/100%/0% | 0/0/2 → 0/0/3 | 0/0/- | top:2 oblique:2 ; palm down/thumb level:4 | 2026-12-09_l20lite/trials/mug_seed2_full_diffusion__all_0c1d453.json rank 87 |
| rim | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/mug_seed0_single_diffusion__all_0c1d453.json rank 347 |
| rim | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 縁を外から挟む | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | その他 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## bottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 4 (0%) | 4/4 = 100% [51-100] | 75%/100%/75% | 0/0/1 → 0/0/1 | 0/0/- | side:4 ; palm sideways/thumb level:4 | 2026-12-09_l20lite/trials/bottle_seed1_full_diffusion__all_0c1d453.json rank 144 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 1035 (43%) | 1516/1567 = 97% [96-98] | 98%/100%/96% | 6/59/482 → 6/60/575 | 0/0/- | side:1370 oblique:94 top:39 below:13 ; palm sideways/thumb level:1391 palm down/thumb level:53 palm sideways/thumb down:34 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 7 (0%) | 1/7 = 14% [3-51] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/bottle_seed0_single_diffusion__all_0c1d453.json rank 387 |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 23 (1%) | 0/26 = 0% [0-13] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 12 (0%) | 9/12 = 75% [47-91] | 33%/100%/78% | 0/0/0 → 0/0/0 | 0/0/- | side:8 oblique:1 ; palm sideways/thumb level:8 palm sideways/thumb down:1 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 190 |
| body+cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 50 (2%) | 17/50 = 34% [22-48] | 71%/100%/65% | 0/0/0 → 0/0/0 | 0/0/- | oblique:8 side:8 top:1 ; palm sideways/thumb level:11 palm down/thumb down:2 palm sideways/thumb up:2 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 274 |
| body+cap | 3指つまみ | **成立** | 順位 | 19 (1%) | 1/19 = 5% [1-25] | 0%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/bottle_seed1_full_diffusion__all_0c1d453.json rank 260 |
| body+cap | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+cap+neck | 4-5指つまみ(掌なし) | **成立** | 順位 | 17 (1%) | 10/17 = 59% [36-78] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:7 oblique:3 ; palm sideways/thumb up:5 palm down/thumb level:3 palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 165 |
| body+cap+neck | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+neck | 4-5指つまみ(掌なし) | **成立** |  | 18 (1%) | 9/18 = 50% [29-71] | 67%/100%/67% | 0/0/1 → 0/0/1 | 0/0/- | side:7 oblique:2 ; palm sideways/thumb level:9 | 2026-12-09_l20lite/trials/bottle_seed1_full_diffusion__all_0c1d453.json rank 257 |
| body+neck | 3指つまみ | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 30 (1%) | 27/30 = 90% [74-97] | 85%/100%/7% | 0/0/0 → 0/0/0 | 0/0/- | side:24 oblique:3 ; palm sideways/thumb level:25 palm sideways/thumb down:2 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 152 |
| cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 24 (1%) | 20/24 = 83% [64-93] | 70%/95%/75% | 0/0/0 → 0/0/0 | 0/0/- | top:11 side:6 oblique:3 ; palm down/thumb level:11 palm sideways/thumb level:8 palm sideways/thumb up:1 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 270 |
| cap | 3指つまみ | **成立** |  | 92 (4%) | 86/92 = 93% [86-97] | 50%/100%/57% | 0/0/1 → 0/0/1 | 0/0/- | top:44 side:39 oblique:3 ; palm sideways/thumb level:39 palm down/thumb level:38 palm sideways/thumb down:8 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 193 |
| cap | 親指+人差し指 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 引っ掛け(指1本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | その他 | **未確認** | 探索不足 | 7 (0%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 5 (0%) | 5/5 = 100% [57-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:5 ; palm sideways/thumb level:3 palm sideways/thumb down:2 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 285 |
| cap+neck | 4-5指つまみ(掌なし) | **成立** |  | 18 (1%) | 16/18 = 89% [67-97] | 81%/100%/88% | 0/0/2 → 0/0/3 | 0/0/- | side:15 oblique:1 ; palm sideways/thumb level:16 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 252 |
| cap+neck | 3指つまみ | **成立** | 順位 | 11 (0%) | 6/11 = 55% [28-79] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:5 top:1 ; palm sideways/thumb level:5 palm down/thumb level:1 | 2026-12-09_l20lite/trials/bottle_seed0_full_diffusion__all_0c1d453.json rank 256 |
| cap+neck | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | その他 | **未確認** | 探索不足 | 10 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## pillbottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 648 (27%) | 641/648 = 99% [98-99] | 100%/100%/74% | 3/40/286 → 5/51/368 | 0/0/- | side:508 top:77 oblique:56 ; palm sideways/thumb level:524 palm down/thumb level:83 palm sideways/thumb down:25 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 11 (0%) | 5/11 = 45% [21-72] | 60%/100%/20% | 0/0/0 → 0/0/2 | 0/0/- | top:5 ; palm down/thumb level:4 palm down/thumb down:1 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 157 |
| body | 親指+人差し指 | **未確認** | 探索不足 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 8 (0%) | 6/8 = 75% [41-93] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | oblique:5 side:1 ; palm sideways/thumb level:6 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 371 |
| body+cap | 4-5指つまみ(掌なし) | **成立** |  | 242 (10%) | 232/242 = 96% [93-98] | 100%/100%/100% | 1/5/55 → 1/6/112 | 0/0/- | side:109 top:82 oblique:41 ; palm sideways/thumb level:123 palm down/thumb level:88 palm sideways/thumb down:9 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 1 |
| body+cap | 3指つまみ | **成立** |  | 34 (1%) | 18/34 = 53% [37-69] | 56%/94%/100% | 0/0/2 → 0/0/9 | 0/0/- | top:9 side:7 oblique:2 ; palm sideways/thumb level:9 palm down/thumb level:8 palm sideways/thumb down:1 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 187 |
| body+cap | 親指+人差し指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 289 |
| cap | 4-5指つまみ(掌なし) | **成立** |  | 96 (4%) | 93/96 = 97% [91-99] | 98%/100%/100% | 0/0/18 → 0/1/48 | 0/0/- | top:54 side:26 oblique:13 ; palm down/thumb level:55 palm sideways/thumb level:30 palm sideways/thumb up:5 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 104 |
| cap | 3指つまみ | **成立** |  | 33 (1%) | 33/33 = 100% [90-100] | 97%/100%/100% | 0/0/6 → 0/0/15 | 0/0/- | top:17 side:16 ; palm down/thumb level:17 palm sideways/thumb level:11 palm down/thumb down:3 | 2026-12-09_l20lite/trials/pillbottle_seed0_full_diffusion__all_0c1d453.json rank 121 |
| cap | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | その他 | **未確認** | 探索不足 | 33 (1%) | 0/33 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## can (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 66 (3%) | 125/125 = 100% [97-100] | 100%/100%/100% | 0/4/32 → 1/11/45 | 0/0/- | side:119 oblique:6 ; palm sideways/thumb level:122 palm sideways/thumb up:3 | 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 1 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 462 (19%) | 660/664 = 99% [98-100] | 99%/100%/84% | 2/15/188 → 5/40/353 | 0/0/- | side:332 top:238 oblique:90 ; palm sideways/thumb level:387 palm down/thumb level:253 palm sideways/thumb up:8 | 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 0 |
| body | 3指つまみ | **成立** |  | 107 (4%) | 116/149 = 78% [71-84] | 96%/99%/69% | 0/0/29 → 0/3/68 | 0/0/- | top:91 side:22 oblique:3 ; palm down/thumb level:90 palm sideways/thumb level:21 palm sideways/thumb down:3 | 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 44 |
| body | 親指+人差し指 | **未確認** | 探索不足 | 11 (0%) | 0/13 = 0% [0-23] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 20 (1%) | 0/21 = 0% [0-15] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+top | 握り込み(掌+親指+3指以上) | **成立** |  | 50 (2%) | 54/58 = 93% [84-97] | 98%/100%/100% | 0/2/18 → 0/3/31 | 0/0/- | side:47 oblique:7 ; palm sideways/thumb level:49 palm sideways/thumb down:3 palm down/thumb down:2 | 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 25 |
| body+top | 4-5指つまみ(掌なし) | **成立** |  | 37 (2%) | 22/40 = 55% [40-69] | 95%/91%/100% | 0/0/6 → 0/0/8 | 0/0/- | side:10 top:9 oblique:3 ; palm sideways/thumb level:9 palm down/thumb level:8 palm sideways/thumb down:4 | 2026-12-09_l20lite/trials/can_seed0_single_diffusion__all_0c1d453.json rank 86 |
| body+top | 3指つまみ | **成立** |  | 64 (3%) | 33/65 = 51% [39-63] | 52%/97%/100% | 0/0/6 → 0/0/13 | 0/0/- | side:23 oblique:7 top:3 ; palm sideways/thumb level:20 palm sideways/thumb down:6 palm down/thumb level:4 | 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 237 |
| body+top | 親指+人差し指 | **未確認** | 探索不足 | 8 (0%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 3指つまみ | **成立** | 順位 | 3 (0%) | 1/3 = 33% [6-79] | 0%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- | side:1 ; palm down/thumb down:1 | 2026-12-09_l20lite/trials/can_seed2_single_diffusion__all_0c1d453.json rank 341 |
| top | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## flat_cup (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| bottom | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom+rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom+rim+wall | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/flat_cup_seed2_single_diffusion__all_0c1d453.json rank 290 |
| bottom+wall | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | top:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/flat_cup_seed2_full_diffusion__all_0c1d453.json rank 321 |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 37 (2%) | 48/57 = 84% [73-91] | 100%/100%/0% | 0/1/4 → 1/12/17 | 0/0/- | top:40 oblique:6 side:2 ; palm down/thumb level:40 palm sideways/thumb level:8 | 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 171 |
| rim | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 縁を外から挟む | **成立** | 順位 | 9 (0%) | 1/9 = 11% [2-44] | 100%/100%/0% | 0/0/0 → 0/1/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/flat_cup_seed1_single_diffusion__all_0c1d453.json rank 122 |
| rim | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | その他 | **未確認** | 探索不足 | 8 (0%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim+wall | 4-5指つまみ(掌なし) | **成立** |  | 57 (2%) | 86/93 = 92% [85-96] | 100%/99%/33% | 1/2/6 → 5/26/42 | 0/0/- | top:76 oblique:9 side:1 ; palm down/thumb level:78 palm sideways/thumb level:8 | 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 160 |
| rim+wall | 縁を外から挟む | **成立** |  | 32 (1%) | 36/41 = 88% [74-95] | 94%/94%/36% | 0/0/1 → 0/12/21 | 0/0/- | side:30 oblique:4 top:2 ; palm sideways/thumb level:31 palm down/thumb level:5 | 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 197 |
| wall | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 4-5指つまみ(掌なし) | **成立** | 順位 | 3 (0%) | 3/3 = 100% [44-100] | 100%/100%/0% | 0/0/0 → 0/2/2 | 0/0/- | oblique:2 side:1 ; palm sideways/thumb level:3 | 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 164 |
| wall | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/1/2 | 0/0/- | top:1 oblique:1 ; palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_l20lite/trials/flat_cup_seed1_single_diffusion__all_0c1d453.json rank 149 |
| wall | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 縁を外から挟む | **成立** |  | 4 (0%) | 4/4 = 100% [51-100] | 100%/100%/75% | 0/0/1 → 0/1/4 | 0/0/- | side:3 top:1 ; palm sideways/thumb level:4 | 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 324 |
| wall | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | その他 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## teapot (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 17 (1%) | 0/17 = 0% [0-18] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 握り込み(掌+親指+3指以上) | **成立** |  | 4 (0%) | 4/4 = 100% [51-100] | 100%/75%/100% | 0/0/2 → 0/0/3 | 0/0/- | top:3 side:1 ; palm down/thumb level:2 palm sideways/thumb level:2 | 2026-12-09_l20lite/trials/teapot_seed1_full_diffusion__all_0c1d453.json rank 65 |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 39 (2%) | 29/39 = 74% [59-85] | 100%/62%/100% | 0/0/12 → 0/0/16 | 0/0/- | side:14 top:8 oblique:7 ; palm sideways/thumb level:17 palm down/thumb level:6 palm down/thumb down:4 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 66 |
| body+handle | 3指つまみ | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 親指+薬指/小指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 10 (0%) | 7/10 = 70% [40-89] | 100%/57%/86% | 0/0/4 → 0/1/4 | 0/0/- | side:4 top:2 oblique:1 ; palm sideways/thumb level:4 palm down/thumb level:2 palm down/thumb down:1 | 2026-12-09_l20lite/trials/teapot_seed1_full_diffusion__all_0c1d453.json rank 19 |
| body+handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 3 (0%) | 2/3 = 67% [21-94] | 100%/50%/50% | 0/0/1 → 0/0/2 | 0/0/- | oblique:1 top:1 ; palm down/thumb level:2 | 2026-12-09_l20lite/trials/teapot_seed0_single_diffusion__all_0c1d453.json rank 52 |
| body+handle+lid | 握り込み(掌+親指+3指以上) | **成立** |  | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/teapot_seed2_single_diffusion__all_0c1d453.json rank 72 |
| body+handle+lid | 4-5指つまみ(掌なし) | **成立** | 順位 | 7 (0%) | 2/7 = 29% [8-64] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | oblique:1 side:1 ; palm sideways/thumb level:1 palm sideways/thumb up:1 | 2026-12-09_l20lite/trials/teapot_seed0_single_diffusion__all_0c1d453.json rank 165 |
| body+handle+lid | 3指つまみ | **成立** |  | 3 (0%) | 1/3 = 33% [6-79] | 100%/0%/100% | 0/0/1 → 0/0/1 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/teapot_seed1_single_diffusion__all_0c1d453.json rank 98 |
| body+handle+lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle+lid | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/1 → 0/0/2 | 0/0/- | side:2 ; palm sideways/thumb level:1 palm down/thumb down:1 | 2026-12-09_l20lite/trials/teapot_seed1_full_diffusion__all_0c1d453.json rank 93 |
| body+lid | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 27 (1%) | 0/27 = 0% [0-12] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 12 (0%) | 0/12 = 0% [0-24] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid+spout | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 62 (3%) | 0/62 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 3指つまみ | **未確認** | 探索不足 | 30 (1%) | 0/30 = 0% [0-11] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 60 (2%) | 60/60 = 100% [94-100] | 95%/40%/67% | 0/0/16 → 0/1/22 | 0/0/- | side:36 oblique:12 top:11 below:1 ; palm sideways/thumb level:35 palm down/thumb level:12 palm down/thumb down:9 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 39 |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 76 (3%) | 71/76 = 93% [86-97] | 99%/51%/77% | 0/1/27 → 1/3/42 | 0/0/- | side:28 top:22 oblique:21 ; palm sideways/thumb level:38 palm down/thumb level:18 palm down/thumb down:7 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 19 |
| handle | 3指つまみ | **成立** |  | 24 (1%) | 18/24 = 75% [55-88] | 94%/17%/61% | 0/0/9 → 0/1/12 | 0/0/- | oblique:7 side:5 top:4 below:2 ; palm down/thumb down:5 palm sideways/thumb up:4 palm sideways/thumb level:4 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 28 |
| handle | 親指+人差し指 | **成立** | 順位 | 6 (0%) | 4/6 = 67% [30-90] | 75%/0%/0% | 0/0/0 → 0/0/2 | 0/0/- | side:2 oblique:1 top:1 ; palm sideways/thumb level:1 palm sideways/thumb up:1 palm down/thumb down:1 | 2026-12-09_l20lite/trials/teapot_seed1_full_diffusion__all_0c1d453.json rank 131 |
| handle | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** |  | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/0% | 0/0/1 → 0/0/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/teapot_seed1_full_diffusion__all_0c1d453.json rank 84 |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指2本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/teapot_seed2_single_diffusion__all_0c1d453.json rank 115 |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 24 (1%) | 22/24 = 92% [74-98] | 95%/50%/68% | 0/2/5 → 0/2/6 | 0/0/- | side:9 top:6 oblique:6 below:1 ; palm sideways/thumb level:10 palm down/thumb level:5 palm down/thumb down:3 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 107 |
| handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 5 (0%) | 3/5 = 60% [23-88] | 100%/0%/33% | 0/0/1 → 0/0/1 | 0/0/- | oblique:1 side:1 top:1 ; palm sideways/thumb level:1 palm up/thumb up:1 palm down/thumb level:1 | 2026-12-09_l20lite/trials/teapot_seed1_single_diffusion__all_0c1d453.json rank 162 |
| handle | その他 | **未確認** | 探索不足 | 14 (1%) | 0/14 = 0% [0-22] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   | 取っ手の穴に四指を通す握り込み: 四指の幅 81 mm に対し穴の高さは約 50 mm。入らない |
| handle+lid | 握り込み(掌+親指+3指以上) | **成立** |  | 21 (1%) | 21/21 = 100% [85-100] | 100%/43%/62% | 0/0/8 → 0/0/11 | 0/0/- | top:12 oblique:6 side:3 ; palm down/thumb level:11 palm down/thumb down:6 palm sideways/thumb level:4 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 155 |
| handle+lid | 4-5指つまみ(掌なし) | **成立** |  | 28 (1%) | 23/28 = 82% [64-92] | 91%/43%/61% | 0/0/9 → 0/0/13 | 0/0/- | top:13 side:5 oblique:5 ; palm down/thumb level:8 palm down/thumb down:7 palm sideways/thumb level:5 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 44 |
| handle+lid | 3指つまみ | **成立** |  | 33 (1%) | 20/33 = 61% [44-75] | 95%/10%/65% | 0/0/8 → 0/2/10 | 0/0/- | top:10 oblique:7 side:3 ; palm sideways/thumb level:8 palm sideways/thumb up:4 palm down/thumb level:4 | 2026-12-09_l20lite/trials/teapot_seed0_single_diffusion__all_0c1d453.json rank 230 |
| handle+lid | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 8 (0%) | 5/8 = 62% [31-86] | 80%/60%/80% | 0/1/3 → 0/1/3 | 0/0/- | side:3 top:2 ; palm down/thumb level:2 palm sideways/thumb down:1 palm down/thumb down:1 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 42 |
| handle+lid | 穴に指+親指で取っ手を上から押さえる | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/teapot_seed2_single_diffusion__all_0c1d453.json rank 110 |
| lid | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 6 (0%) | 0/6 = 0% [0-39] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 3指つまみ | **未確認** | 探索不足 | 7 (0%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 20 (1%) | 0/20 = 0% [0-16] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 3指つまみ | **未確認** | 探索不足 | 12 (0%) | 0/12 = 0% [0-24] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 握り込み(掌+親指+3指以上) | **成立** |  | 16 (1%) | 11/16 = 69% [44-86] | 64%/82%/82% | 0/1/5 → 0/1/6 | 0/0/- | side:10 below:1 ; palm down/thumb down:6 palm sideways/thumb level:2 palm up/thumb up:1 | 2026-12-09_l20lite/trials/teapot_seed1_single_diffusion__all_0c1d453.json rank 8 |
| spout | 4-5指つまみ(掌なし) | **成立** |  | 84 (4%) | 8/84 = 10% [5-18] | 50%/75%/88% | 0/2/5 → 0/2/6 | 0/0/- | side:6 oblique:2 ; palm sideways/thumb up:4 palm sideways/thumb down:1 palm up/thumb up:1 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 82 |
| spout | 3指つまみ | **成立** |  | 134 (6%) | 25/134 = 19% [13-26] | 28%/80%/92% | 1/3/14 → 1/5/15 | 0/0/- | side:17 oblique:3 top:3 below:2 ; palm down/thumb down:8 palm sideways/thumb level:8 palm sideways/thumb down:3 | 2026-12-09_l20lite/trials/teapot_seed0_full_diffusion__all_0c1d453.json rank 3 |
| spout | 親指+人差し指 | **未確認** | 探索不足 | 33 (1%) | 0/33 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 親指+薬指/小指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 引っ掛け(指1本) | **未確認** | 探索不足 | 7 (0%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 指と掌で挟む(親指なし) | **成立** |  | 11 (0%) | 1/11 = 9% [2-38] | 0%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- | side:1 ; palm up/thumb up:1 | 2026-12-09_l20lite/trials/teapot_seed1_single_diffusion__all_0c1d453.json rank 67 |
| spout | その他 | **未確認** | 探索不足 | 38 (2%) | 0/38 = 0% [0-9] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## stemfie_screw_short (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## stemfie_screw_long (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## stemfie_nut (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## stemfie_washer (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## stemfie_beam (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| end | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_peg_round (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 1 (0%) | 0/9 = 0% [0-30] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_peg_square (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_bolt_m16 (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | その他 | **未確認** | 探索不足 | 20 (1%) | 0/20 = 0% [0-16] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head+shaft | 3指つまみ | **成立** |  | 12 (0%) | 18/18 = 100% [82-100] | 94%/100%/100% | 1/1/6 → 1/7/12 | 0/0/- | side:18 ; palm sideways/thumb level:18 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 0 |
| head+shaft | 親指+人差し指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head+shaft | 親指+中指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **成立** |  | 44 (2%) | 55/55 = 100% [93-100] | 100%/89%/89% | 0/0/14 → 1/10/44 | 0/0/- | side:49 oblique:3 top:3 ; palm sideways/thumb level:51 palm down/thumb level:4 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 26 |
| shaft | 親指+人差し指 | **成立** |  | 31 (1%) | 27/37 = 73% [57-85] | 100%/70%/74% | 0/0/5 → 0/5/22 | 0/0/- | side:20 oblique:4 top:3 ; palm sideways/thumb level:21 palm down/thumb level:3 palm sideways/thumb down:3 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 207 |
| shaft | 親指+中指 | **成立** | 順位 | 18 (1%) | 9/20 = 45% [26-66] | 100%/100%/100% | 0/0/0 → 0/0/9 | 0/0/- | top:8 oblique:1 ; palm down/thumb level:9 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_single_diffusion__all_0c1d453.json rank 184 |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- | top:2 ; palm down/thumb level:2 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed2_full_diffusion__all_0c1d453.json rank 339 |
| shaft | 引っ掛け(指1本) | **未確認** | 探索不足 | 16 (1%) | 0/20 = 0% [0-16] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **成立** |  | 8 (0%) | 9/10 = 90% [60-98] | 78%/89%/100% | 0/0/2 → 1/2/7 | 0/0/- | side:9 ; palm sideways/thumb level:9 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 168 |
| shaft | その他 | **未確認** | 探索不足 | 227 (9%) | 0/264 = 0% [0-1] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_nut_m16 (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+人差し指 | **成立** |  | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/1 → 0/1/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/nist_nut_m16_seed2_single_diffusion__all_0c1d453.json rank 72 |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 5 (0%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_gear_medium (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/nist_gear_medium_seed2_single_diffusion__all_0c1d453.json rank 339 |
| body | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/2/2 | 0/0/- | side:2 ; palm sideways/thumb level:2 | 2026-12-09_l20lite/trials/nist_gear_medium_seed0_single_diffusion__all_0c1d453.json rank 358 |
| body | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 35 (1%) | 0/35 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## screwdriver (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| handle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 4-5指つまみ(掌なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_l20lite/trials/screwdriver_seed0_single_diffusion__all_0c1d453.json rank 274 |
| handle | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/2/2 | 0/0/- | top:1 oblique:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/screwdriver_seed2_full_diffusion__all_0c1d453.json rank 392 |
| handle | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle+shaft | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/screwdriver_seed2_full_diffusion__all_0c1d453.json rank 395 |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | その他 | **未確認** | 探索不足 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## 足りない持ち方の一覧 (原因別)

| 原因 | 物体 (置き方) | 部位 | 型 | 根拠 |
|---|---|---|---|---|
| 手の機構 | mug (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅は 81 mm (指腹の間隔 65.6 mm + 指の太さ 16 mm)、穴は約 28 x 43 mm。入らない |
| 手の機構 | teapot (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅 81 mm に対し穴の高さは約 50 mm。入らない |
| 順位 | mug (upright) | body+handle+rim | 指と掌で挟む(親指なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle | 親指+人差し指 | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 4-5指つまみ(掌なし) | 生成候補で成功 1/9 = 11% [2-44]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 1/5 = 20% [4-62]、上位100(確信度)に 0 |
| 順位 | mug (upright) | rim | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body | 3指つまみ | 生成候補で成功 1/7 = 14% [3-51]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 9/12 = 75% [47-91]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 4-5指つまみ(掌なし) | 生成候補で成功 17/50 = 34% [22-48]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 3指つまみ | 生成候補で成功 1/19 = 5% [1-25]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap+neck | 4-5指つまみ(掌なし) | 生成候補で成功 10/17 = 59% [36-78]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 27/30 = 90% [74-97]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 4-5指つまみ(掌なし) | 生成候補で成功 20/24 = 83% [64-93]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap+neck | 握り込み(掌+親指+3指以上) | 生成候補で成功 5/5 = 100% [57-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap+neck | 3指つまみ | 生成候補で成功 6/11 = 55% [28-79]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body | 3指つまみ | 生成候補で成功 5/11 = 45% [21-72]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body+cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 6/8 = 75% [41-93]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | can (standing) | top | 3指つまみ | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | bottom+rim+wall | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | bottom+wall | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | rim | 縁を外から挟む | 生成候補で成功 1/9 = 11% [2-44]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 4-5指つまみ(掌なし) | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+handle+lid | 4-5指つまみ(掌なし) | 生成候補で成功 2/7 = 29% [8-64]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 親指+人差し指 | 生成候補で成功 4/6 = 67% [30-90]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 指と掌で挟む(親指なし) | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle+lid | 穴に指+親指で取っ手を上から押さえる | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | shaft | 親指+中指 | 生成候補で成功 9/20 = 45% [26-66]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 親指+人差し指 | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | shaft | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 探索不足 | mug (upright) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+handle | 親指+人差し指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+handle+rim | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+rim | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+rim | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle+rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 縁を外から挟む | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | その他 | 閉じるまで進んだ姿勢 26 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body+cap | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body+cap+neck | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body+neck | 3指つまみ | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 親指+人差し指 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | その他 | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap+neck | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | その他 | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | その他 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body+cap | 親指+人差し指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | その他 | 閉じるまで進んだ姿勢 33 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 13 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | その他 | 閉じるまで進んだ姿勢 21 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body+top | 親指+人差し指 | 閉じるまで進んだ姿勢 8 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom+rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | その他 | 閉じるまで進んだ姿勢 8 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | その他 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 17 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 穴に指+親指(胴や側面を押さえる) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle | 3指つまみ | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle+lid | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 27 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 12 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 62 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 3指つまみ | 閉じるまで進んだ姿勢 30 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | その他 | 閉じるまで進んだ姿勢 14 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 6 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 3指つまみ | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 20 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 3指つまみ | 閉じるまで進んだ姿勢 12 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+人差し指 | 閉じるまで進んだ姿勢 33 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+薬指/小指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | その他 | 閉じるまで進んだ姿勢 38 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | その他 | 閉じるまで進んだ姿勢 9 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | その他 | 閉じるまで進んだ姿勢 20 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head+shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head+shaft | 親指+中指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 20 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | その他 | 閉じるまで進んだ姿勢 264 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | その他 | 閉じるまで進んだ姿勢 35 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle+shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | その他 | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
