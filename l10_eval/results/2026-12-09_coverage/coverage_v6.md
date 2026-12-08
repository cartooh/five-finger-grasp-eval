# 網羅表 / Coverage table: hand `v6`

判定: **成立** = 持ち上げ成功が 1 本以上 (生成候補または探索)。**未確認** = 試した姿勢で成功 0 (試行数を併記)。**不可能** = 計算で示せたもの (理由を併記)。
成功率は「閉じるところまで進んだ姿勢」に対する割合で、[ ] は Wilson の 95% 信頼区間。順位の 3 つ組は 上位1/10/100 本に入った成功数 (全シーン合計)。
把持の型は閉じた後の接触から判定するので、机や物体に衝突した候補は型の数に入らない (接近方向ごとの生成数は `generation_v6.csv`)。

セル数 442: 成立 141、未確認 299、不可能 2。 成立のうち上位100(確信度)に成功が入らないもの: 順位が原因 60、生成が原因 2。


## mug (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 152 (6%) | 229/241 = 95% [91-97] | 97%/100%/99% | 0/3/47 → 1/20/139 | 0/0/- | top:92 side:87 oblique:50 ; palm sideways/thumb level:132 palm down/thumb level:97 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 2 |
| body | 3指つまみ | **成立** |  | 3 (0%) | 2/6 = 33% [10-70] | 100%/50%/100% | 0/0/1 → 0/0/1 | 0/0/- | oblique:1 top:1 ; palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed1_single_diffusion__all_5cb45ba.json rank 63 |
| body | 親指+人差し指 | **成立** |  | 10 (0%) | 8/11 = 73% [43-90] | 62%/88%/88% | 0/0/1 → 0/1/8 | 0/0/- | side:5 oblique:2 top:1 ; palm sideways/thumb level:6 palm sideways/thumb up:1 palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 268 |
| body | 親指+中指 | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed2_full_moe_topandside__all_0c009d1.json rank 84 |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 縁を外から挟む | **成立** |  | 11 (0%) | 2/14 = 14% [4-40] | 0%/50%/50% | 0/1/1 → 0/1/2 | 0/0/- | oblique:1 top:1 ; palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed1_single_diffusion__all_5cb45ba.json rank 325 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 穴に指+親指で押さえる | **成立** |  | 18 (1%) | 20/21 = 95% [77-99] | 100%/100%/100% | 0/0/5 → 0/3/14 | 0/0/- | top:15 side:3 oblique:2 ; palm down/thumb level:14 palm sideways/thumb level:6 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 33 |
| body | その他 | **未確認** | 探索不足 | 17 (1%) | 0/24 = 0% [0-14] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 30 (1%) | 35/38 = 92% [79-97] | 97%/100%/100% | 0/1/5 → 0/2/25 | 0/0/- | top:21 side:9 oblique:5 ; palm down/thumb level:24 palm sideways/thumb level:11 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 145 |
| body+handle | 3指つまみ | **成立** |  | 26 (1%) | 24/29 = 83% [65-92] | 88%/88%/100% | 0/1/5 → 0/2/22 | 0/0/- | top:15 side:7 oblique:2 ; palm down/thumb level:14 palm sideways/thumb level:10 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 95 |
| body+handle | 親指+人差し指 | **成立** |  | 8 (0%) | 7/10 = 70% [40-89] | 71%/57%/100% | 0/0/1 → 0/0/5 | 0/0/- | side:4 top:3 ; palm sideways/thumb level:4 palm down/thumb level:3 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 321 |
| body+handle | 親指+中指 | **成立** |  | 1 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 1/1/1 → 1/1/1 | 0/0/- | top:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/mug_seed2_single_diffusion__all_5cb45ba.json rank 0 |
| body+handle | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- | oblique:1 side:1 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 100 |
| body+handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 穴に指+親指で押さえる | **成立** |  | 11 (0%) | 11/12 = 92% [65-99] | 91%/91%/100% | 0/0/2 → 0/0/8 | 0/0/- | top:9 oblique:2 ; palm down/thumb level:10 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 174 |
| body+handle | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle+rim | 4-5指つまみ(掌なし) | **成立** |  | 12 (0%) | 8/14 = 57% [33-79] | 88%/100%/100% | 0/0/1 → 0/0/5 | 0/0/- | side:5 top:3 ; palm sideways/thumb level:4 palm down/thumb level:3 palm sideways/thumb down:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 339 |
| body+handle+rim | 3指つまみ | **成立** | 順位 | 8 (0%) | 2/8 = 25% [7-59] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:2 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 378 |
| body+handle+rim | 親指+人差し指 | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 0%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed2_single_moe_topandside__all_0c009d1.json rank 6 |
| body+handle+rim | 穴に指+親指で押さえる | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- | top:2 ; palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 193 |
| body+rim | 4-5指つまみ(掌なし) | **成立** |  | 126 (5%) | 111/154 = 72% [65-79] | 93%/99%/100% | 0/3/29 → 2/14/80 | 0/0/- | top:55 side:28 oblique:28 ; palm down/thumb level:58 palm sideways/thumb level:47 palm down/thumb down:3 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 26 |
| body+rim | 3指つまみ | **成立** |  | 6 (0%) | 3/8 = 38% [14-69] | 100%/67%/100% | 0/0/1 → 0/0/3 | 0/0/- | side:2 top:1 ; palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 143 |
| body+rim | 親指+人差し指 | **成立** |  | 8 (0%) | 4/8 = 50% [22-78] | 75%/100%/100% | 0/0/1 → 0/1/4 | 0/0/- | side:3 oblique:1 ; palm sideways/thumb level:4 | 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 49 |
| body+rim | 親指+中指 | **成立** |  | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/100% | 0/0/1 → 0/0/1 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 55 |
| body+rim | 縁を外から挟む | **成立** |  | 36 (2%) | 24/38 = 63% [47-77] | 79%/88%/100% | 0/0/8 → 0/1/21 | 0/0/- | side:19 top:4 oblique:1 ; palm sideways/thumb level:19 palm down/thumb level:4 palm sideways/thumb down:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 222 |
| body+rim | 穴に指+親指で押さえる | **成立** |  | 5 (0%) | 5/5 = 100% [57-100] | 100%/100%/100% | 0/0/1 → 0/0/3 | 0/0/- | top:4 oblique:1 ; palm down/thumb level:3 palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 35 |
| handle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 4-5指つまみ(掌なし) | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/50% | 0/0/0 → 0/0/2 | 0/0/- | top:1 side:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 226 |
| handle | 3指つまみ | **成立** |  | 16 (1%) | 19/20 = 95% [76-99] | 89%/89%/53% | 0/0/3 → 0/2/15 | 0/0/- | top:10 side:6 oblique:3 ; palm down/thumb level:10 palm sideways/thumb level:9 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 40 |
| handle | 親指+人差し指 | **成立** |  | 11 (0%) | 8/14 = 57% [33-79] | 50%/75%/38% | 0/0/0 → 0/0/5 | 0/0/- | top:6 side:1 oblique:1 ; palm down/thumb level:6 palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 156 |
| handle | 親指+中指 | **成立** |  | 4 (0%) | 3/5 = 60% [23-88] | 100%/100%/0% | 0/0/2 → 0/1/3 | 0/0/- | top:3 ; palm down/thumb level:3 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 221 |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 6/5/0/5 = 0% [0-43] |   |  |
| handle | 引っ掛け(指2本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2/0/- |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 穴に指+親指で押さえる | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/0% | 0/0/0 → 0/0/1 | 3/0/- | top:1 side:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 279 |
| handle | その他 | **未確認** | 探索不足 | 6 (0%) | 0/6 = 0% [0-39] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   | 取っ手の穴に四指を通す握り込み: 四指の幅は 75 mm (指腹の間隔 58.2 mm + 指の太さ 17 mm)、穴は約 28 x 43 mm (objects.yaml handle_hole と取っ手の断面の実測)。入らない |
| handle+rim | 4-5指つまみ(掌なし) | **成立** | 順位 | 11 (0%) | 4/11 = 36% [15-65] | 75%/100%/0% | 0/0/0 → 0/0/3 | 0/0/- | oblique:2 top:1 side:1 ; palm down/thumb level:2 palm down/thumb down:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 299 |
| handle+rim | 3指つまみ | **成立** | 順位 | 5 (0%) | 2/5 = 40% [12-77] | 100%/100%/50% | 0/0/0 → 0/0/1 | 0/0/- | oblique:1 side:1 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed2_full_diffusion__all_5cb45ba.json rank 213 |
| handle+rim | 穴に指+親指で押さえる | **成立** |  | 10 (0%) | 4/11 = 36% [15-65] | 100%/100%/0% | 0/0/0 → 0/0/2 | 0/0/- | top:4 ; palm down/thumb level:4 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 271 |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 28 (1%) | 28/39 = 72% [56-83] | 89%/100%/0% | 0/0/9 → 0/3/10 | 0/0/- | top:26 oblique:2 ; palm down/thumb level:28 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 36 |
| rim | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+中指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/0% | 0/0/0 → 0/0/1 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 213 |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 縁を外から挟む | **成立** |  | 6 (0%) | 5/6 = 83% [44-97] | 40%/60%/0% | 0/0/2 → 0/0/4 | 0/0/- | top:4 side:1 ; palm down/thumb level:4 palm sideways/thumb up:1 | 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 188 |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 4 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 穴に指+親指で押さえる | **成立** |  | 6 (0%) | 4/8 = 50% [22-78] | 100%/75%/0% | 0/0/3 → 0/0/2 | 0/0/- | top:3 oblique:1 ; palm down/thumb level:3 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 78 |
| rim | その他 | **未確認** | 探索不足 | 5 (0%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## bottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 42 (2%) | 39/42 = 93% [81-98] | 82%/100%/79% | 0/0/4 → 0/0/7 | 0/0/- | side:38 oblique:1 ; palm sideways/thumb level:38 palm sideways/thumb down:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 94 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 1052 (44%) | 1545/1600 = 97% [96-97] | 98%/100%/95% | 6/60/507 → 6/60/580 | 0/0/- | side:1400 oblique:102 top:30 below:13 ; palm sideways/thumb level:1422 palm down/thumb level:49 palm sideways/thumb down:37 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 29 (1%) | 11/29 = 38% [23-56] | 73%/100%/18% | 0/0/0 → 0/0/0 | 0/0/- | top:8 side:3 ; palm down/thumb level:8 palm sideways/thumb level:2 palm sideways/thumb down:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 156 |
| body | 親指+人差し指 | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 0%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:1 ; palm sideways/thumb up:1 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 207 |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 38 (2%) | 28/38 = 74% [58-85] | 96%/96%/50% | 0/0/0 → 0/0/0 | 0/0/- | side:19 oblique:9 ; palm sideways/thumb level:24 palm sideways/thumb down:4 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 232 |
| body+cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 28 (1%) | 15/28 = 54% [36-70] | 60%/100%/73% | 0/0/0 → 0/0/0 | 0/0/- | top:8 side:6 oblique:1 ; palm down/thumb level:8 palm sideways/thumb level:4 palm sideways/thumb up:2 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 344 |
| body+cap | 3指つまみ | **成立** | 順位 | 24 (1%) | 12/24 = 50% [31-69] | 83%/100%/58% | 0/0/0 → 0/0/0 | 0/0/- | side:6 top:5 oblique:1 ; palm down/thumb level:5 palm sideways/thumb level:5 palm sideways/thumb down:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 342 |
| body+cap | 親指+人差し指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+cap+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 4 (0%) | 4/4 = 100% [51-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:4 ; palm sideways/thumb level:2 palm sideways/thumb down:1 palm sideways/thumb up:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 206 |
| body+cap+neck | 4-5指つまみ(掌なし) | **成立** | 順位 | 9 (0%) | 7/9 = 78% [45-94] | 86%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:7 ; palm sideways/thumb level:5 palm sideways/thumb up:2 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 175 |
| body+cap+neck | 3指つまみ | **成立** | 順位 | 8 (0%) | 6/8 = 75% [41-93] | 83%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:3 top:3 ; palm down/thumb level:3 palm sideways/thumb level:2 palm sideways/thumb up:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 293 |
| body+cap+neck | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 297 |
| body+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 14 (1%) | 13/14 = 93% [69-99] | 100%/100%/85% | 0/0/0 → 0/0/0 | 0/0/- | side:13 ; palm sideways/thumb level:13 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 206 |
| body+neck | 4-5指つまみ(掌なし) | **成立** | 順位 | 29 (1%) | 22/29 = 76% [58-88] | 91%/100%/82% | 0/0/0 → 0/0/1 | 0/0/- | side:18 oblique:4 ; palm sideways/thumb level:11 palm sideways/thumb up:7 palm down/thumb down:4 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 164 |
| body+neck | 3指つまみ | **成立** | 順位 | 12 (0%) | 9/12 = 75% [47-91] | 67%/78%/67% | 0/0/0 → 0/0/1 | 0/0/- | side:6 top:2 oblique:1 ; palm sideways/thumb level:3 palm down/thumb level:2 palm sideways/thumb up:2 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 205 |
| body+neck | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed2_full_diffusion__all_5cb45ba.json rank 328 |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 25 (1%) | 20/25 = 80% [61-91] | 85%/100%/25% | 0/0/0 → 0/0/0 | 0/0/- | side:17 oblique:3 ; palm sideways/thumb level:17 palm sideways/thumb down:2 palm down/thumb down:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 227 |
| cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 7 (0%) | 2/7 = 29% [8-64] | 100%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- | side:2 ; palm sideways/thumb level:1 palm sideways/thumb up:1 | 2026-12-09_base/trials/bottle_seed2_full_diffusion__all_5cb45ba.json rank 176 |
| cap | 3指つまみ | **成立** | 順位 | 11 (0%) | 7/11 = 64% [35-85] | 43%/100%/100% | 0/0/0 → 0/0/0 | 1/0/- | side:4 top:3 ; palm sideways/thumb level:3 palm down/thumb level:3 palm sideways/thumb down:1 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 267 |
| cap | 親指+人差し指 | **成立** | 順位 | 8 (0%) | 1/8 = 12% [2-47] | 0%/100%/100% | 0/0/0 → 0/0/0 | 2/1/0/1 = 0% [0-79] | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/bottle_seed1_full_diffusion__all_5cb45ba.json rank 344 |
| cap | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1/1/0/1 = 0% [0-79] |   |  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 引っ掛け(指1本) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | その他 | **未確認** | 探索不足 | 11 (0%) | 0/11 = 0% [0-26] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed2_full_diffusion__all_5cb45ba.json rank 220 |
| cap+neck | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap+neck | 3指つまみ | **成立** | 順位 | 18 (1%) | 14/18 = 78% [55-91] | 43%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:11 side:3 ; palm down/thumb level:11 palm sideways/thumb level:3 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 354 |
| cap+neck | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed2_single_diffusion__all_5cb45ba.json rank 270 |
| neck | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| neck | その他 | **未確認** | 探索不足 | 13 (1%) | 0/13 = 0% [0-23] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## pillbottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:1 oblique:1 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/pillbottle_seed0_single_diffusion__all_5cb45ba.json rank 248 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 692 (29%) | 1143/1162 = 98% [97-99] | 100%/100%/83% | 3/38/300 → 5/53/395 | 0/0/- | side:1004 oblique:74 top:65 ; palm sideways/thumb level:1033 palm down/thumb level:74 palm sideways/thumb down:26 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 19 (1%) | 3/19 = 16% [6-38] | 33%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- | top:3 ; palm down/thumb level:3 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 334 |
| body | 親指+人差し指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 12 (0%) | 0/12 = 0% [0-24] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** |  | 17 (1%) | 17/17 = 100% [82-100] | 100%/100%/100% | 0/0/1 → 0/0/2 | 0/0/- | side:9 oblique:8 ; palm sideways/thumb level:16 palm sideways/thumb down:1 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 159 |
| body+cap | 4-5指つまみ(掌なし) | **成立** |  | 250 (10%) | 263/277 = 95% [92-97] | 96%/100%/100% | 1/3/54 → 1/7/109 | 0/0/- | side:125 top:112 oblique:26 ; palm sideways/thumb level:126 palm down/thumb level:114 palm sideways/thumb up:10 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 4 |
| body+cap | 3指つまみ | **成立** |  | 49 (2%) | 26/51 = 51% [38-64] | 88%/100%/100% | 0/0/3 → 0/0/9 | 0/0/- | side:14 top:12 ; palm sideways/thumb level:12 palm down/thumb level:11 palm down/thumb down:2 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 130 |
| body+cap | 親指+人差し指 | **未確認** | 探索不足 | 11 (0%) | 0/11 = 0% [0-26] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 3 (0%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/pillbottle_seed1_full_diffusion__all_5cb45ba.json rank 105 |
| cap | 4-5指つまみ(掌なし) | **成立** |  | 20 (1%) | 18/22 = 82% [61-93] | 94%/100%/100% | 0/0/7 → 0/0/11 | 0/0/- | side:15 top:2 oblique:1 ; palm sideways/thumb level:15 palm down/thumb level:2 palm down/thumb down:1 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 121 |
| cap | 3指つまみ | **成立** | 順位 | 8 (0%) | 2/8 = 25% [7-59] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:2 ; palm down/thumb down:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/pillbottle_seed0_single_diffusion__all_5cb45ba.json rank 304 |
| cap | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| cap | その他 | **未確認** | 探索不足 | 72 (3%) | 0/74 = 0% [0-5] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## can (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 123 (5%) | 211/211 = 100% [98-100] | 100%/100%/99% | 1/10/61 → 2/24/81 | 0/0/- | side:208 oblique:3 ; palm sideways/thumb level:203 palm sideways/thumb up:5 palm sideways/thumb down:2 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 375 (16%) | 547/556 = 98% [97-99] | 99%/100%/84% | 3/14/148 → 4/30/287 | 0/0/- | side:275 top:194 oblique:78 ; palm sideways/thumb level:327 palm down/thumb level:211 palm sideways/thumb up:4 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 4 |
| body | 3指つまみ | **成立** |  | 90 (4%) | 82/115 = 71% [62-79] | 84%/100%/63% | 0/0/24 → 0/0/49 | 0/0/- | top:63 side:18 oblique:1 ; palm down/thumb level:62 palm sideways/thumb level:14 palm sideways/thumb down:5 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 48 |
| body | 親指+人差し指 | **未確認** | 探索不足 | 22 (1%) | 0/33 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 51 (2%) | 0/65 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+top | 握り込み(掌+親指+3指以上) | **成立** |  | 49 (2%) | 44/51 = 86% [74-93] | 100%/100%/100% | 0/0/15 → 0/1/25 | 0/0/- | side:36 oblique:8 ; palm sideways/thumb level:34 palm sideways/thumb down:5 palm down/thumb down:4 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 26 |
| body+top | 4-5指つまみ(掌なし) | **成立** |  | 37 (2%) | 28/38 = 74% [58-85] | 96%/100%/100% | 0/0/4 → 0/0/10 | 0/0/- | top:17 side:10 oblique:1 ; palm down/thumb level:14 palm sideways/thumb level:8 palm sideways/thumb down:5 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 90 |
| body+top | 3指つまみ | **成立** |  | 51 (2%) | 26/52 = 50% [37-63] | 65%/92%/100% | 0/0/10 → 0/0/15 | 0/0/- | side:18 top:5 oblique:3 ; palm sideways/thumb level:16 palm down/thumb level:5 palm sideways/thumb down:4 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 118 |
| body+top | 親指+人差し指 | **未確認** | 探索不足 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+top | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 3指つまみ | **成立** | 順位 | 6 (0%) | 2/6 = 33% [10-70] | 50%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- | side:2 ; palm down/thumb down:2 | 2026-12-09_base/trials/can_seed0_single_diffusion__all_5cb45ba.json rank 274 |
| top | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| top | その他 | **未確認** | 探索不足 | 46 (2%) | 0/47 = 0% [0-8] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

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
| bottom | その他 | **未確認** | 探索不足 | 6 (0%) | 0/17 = 0% [0-18] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| bottom+rim | 4-5指つまみ(掌なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/0% | 0/0/0 → 0/0/1 | 0/0/- | oblique:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/flat_cup_seed1_single_diffusion__all_5cb45ba.json rank 317 |
| bottom+rim+wall | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 57 (2%) | 68/74 = 92% [83-96] | 99%/100%/0% | 0/0/3 → 3/19/37 | 0/0/- | top:63 oblique:4 side:1 ; palm down/thumb level:66 palm sideways/thumb level:2 | 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 167 |
| rim | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 縁を外から挟む | **成立** | 順位 | 17 (1%) | 3/17 = 18% [6-41] | 67%/0%/0% | 0/0/0 → 0/0/2 | 0/0/- | side:2 top:1 ; palm down/thumb level:1 palm sideways/thumb level:1 palm down/thumb down:1 | 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 335 |
| rim | 引っ掛け(指2本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 10 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim | その他 | **未確認** | 探索不足 | 19 (1%) | 0/19 = 0% [0-17] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim+wall | 4-5指つまみ(掌なし) | **成立** |  | 19 (1%) | 25/27 = 93% [77-98] | 100%/100%/24% | 0/0/2 → 0/9/14 | 0/0/- | top:16 side:5 oblique:4 ; palm down/thumb level:16 palm sideways/thumb level:9 | 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 166 |
| rim+wall | 3指つまみ | **成立** |  | 3 (0%) | 3/4 = 75% [30-95] | 100%/33%/33% | 0/0/1 → 0/1/2 | 0/0/- | side:2 oblique:1 ; palm sideways/thumb level:2 palm down/thumb down:1 | 2026-12-09_base/trials/flat_cup_seed1_single_diffusion__all_5cb45ba.json rank 77 |
| rim+wall | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 3/3 = 100% [44-100] | 33%/0%/0% | 0/0/0 → 0/1/3 | 0/0/- | side:3 ; palm sideways/thumb level:3 | 2026-12-09_base/trials/flat_cup_seed0_single_diffusion__all_5cb45ba.json rank 141 |
| rim+wall | 親指+中指 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim+wall | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim+wall | 縁を外から挟む | **成立** |  | 37 (2%) | 9/38 = 24% [13-39] | 89%/89%/33% | 0/0/1 → 0/3/6 | 0/0/- | side:8 oblique:1 ; palm sideways/thumb level:8 palm down/thumb down:1 | 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 338 |
| rim+wall | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim+wall | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| rim+wall | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | oblique:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/flat_cup_seed2_single_diffusion__all_5cb45ba.json rank 287 |
| wall | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 4/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/flat_cup_seed0_single_diffusion__all_5cb45ba.json rank 339 |
| wall | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 1/0/- |   |  |
| wall | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | 縁を外から挟む | **成立** | 順位 | 4 (0%) | 3/4 = 75% [30-95] | 100%/67%/100% | 0/0/0 → 0/0/3 | 3/2/2/2 = 100% [34-100] | side:1 oblique:1 top:1 ; palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 325 |
| wall | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| wall | その他 | **未確認** | 探索不足 | 9 (0%) | 0/9 = 0% [0-30] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## teapot (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/100% | 0/0/0 → 0/0/1 | 0/0/- | oblique:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 113 |
| body | 4-5指つまみ(掌なし) | **成立** | 順位 | 17 (1%) | 2/22 = 9% [3-28] | 100%/50%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:2 ; palm sideways/thumb up:1 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 284 |
| body | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 引っ掛け(指1本) | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 穴に指+親指で押さえる | **成立** |  | 0 (0%) | 2/2 = 100% [34-100] | 100%/50%/50% | 0/0/0 → 0/0/0 | 0/0/- | top:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/teapot_seed1_single_moe_topandside__all_0c009d1.json rank 5 |
| body | その他 | **未確認** | 探索不足 | 14 (1%) | 0/14 = 0% [0-22] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 握り込み(掌+親指+3指以上) | **成立** |  | 11 (0%) | 16/17 = 94% [73-99] | 100%/38%/81% | 0/0/2 → 0/0/3 | 0/0/- | top:6 oblique:6 side:4 ; palm down/thumb level:9 palm sideways/thumb level:4 palm down/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 35 |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 35 (1%) | 43/53 = 81% [69-89] | 98%/84%/81% | 0/0/11 → 0/0/16 | 0/0/- | top:24 oblique:11 side:8 ; palm down/thumb level:25 palm sideways/thumb level:11 palm down/thumb down:6 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 42 |
| body+handle | 3指つまみ | **成立** |  | 28 (1%) | 28/33 = 85% [69-93] | 93%/43%/82% | 0/0/7 → 0/0/14 | 0/0/- | top:17 side:8 oblique:3 ; palm down/thumb level:15 palm sideways/thumb level:7 palm down/thumb down:5 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 189 |
| body+handle | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 50%/50%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:1 top:1 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 211 |
| body+handle | 親指+薬指/小指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle | 引っ掛け(3本以上) | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 100%/0%/0% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_single_moe_topandside__all_0c009d1.json rank 27 |
| body+handle | 指と掌で挟む(親指なし) | **成立** |  | 4 (0%) | 5/6 = 83% [44-97] | 100%/40%/80% | 0/0/1 → 0/1/2 | 0/0/- | side:3 oblique:1 top:1 ; palm down/thumb down:3 palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 19 |
| body+handle | 穴に指+親指で押さえる | **成立** |  | 22 (1%) | 26/32 = 81% [65-91] | 100%/19%/96% | 0/0/5 → 0/1/7 | 0/0/- | top:18 oblique:6 side:2 ; palm down/thumb level:19 palm down/thumb down:4 palm sideways/thumb level:3 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 154 |
| body+handle+lid | 握り込み(掌+親指+3指以上) | **成立** |  | 2 (0%) | 3/3 = 100% [44-100] | 100%/67%/100% | 0/0/0 → 0/0/1 | 0/0/- | top:1 side:1 oblique:1 ; palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 107 |
| body+handle+lid | 4-5指つまみ(掌なし) | **成立** |  | 12 (0%) | 9/14 = 64% [39-84] | 100%/67%/100% | 0/0/3 → 0/0/3 | 0/0/- | top:6 side:3 ; palm down/thumb level:4 palm sideways/thumb level:3 palm down/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 184 |
| body+handle+lid | 3指つまみ | **成立** |  | 8 (0%) | 6/9 = 67% [35-88] | 83%/50%/100% | 0/0/2 → 0/0/4 | 0/0/- | top:4 oblique:2 ; palm sideways/thumb up:3 palm down/thumb down:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 69 |
| body+handle+lid | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+handle+lid | 穴に指+親指で押さえる | **成立** | 順位 | 4 (0%) | 3/4 = 75% [30-95] | 33%/67%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:3 ; palm sideways/thumb level:1 palm sideways/thumb up:1 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 173 |
| body+lid | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 242 |
| body+lid | 4-5指つまみ(掌なし) | **成立** |  | 30 (1%) | 4/37 = 11% [4-25] | 100%/100%/50% | 0/0/2 → 0/0/2 | 0/0/- | top:4 ; palm down/thumb level:4 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 62 |
| body+lid | 3指つまみ | **成立** | 順位 | 9 (0%) | 4/9 = 44% [19-73] | 100%/50%/100% | 0/0/0 → 0/0/1 | 0/0/- | top:3 side:1 ; palm down/thumb level:2 palm sideways/thumb level:2 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 107 |
| body+lid | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 9 (0%) | 0/14 = 0% [0-22] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+lid+spout | 3指つまみ | **成立** |  | 3 (0%) | 1/4 = 25% [5-70] | 0%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- | side:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 95 |
| body+lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 握り込み(掌+親指+3指以上) | **成立** |  | 1 (0%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | below:1 ; palm up/thumb up:1 | 2026-12-09_base/trials/teapot_seed2_single_moe_topandside__all_0c009d1.json rank 92 |
| body+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 49 (2%) | 0/88 = 0% [0-4] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 3指つまみ | **成立** |  | 33 (1%) | 10/60 = 17% [9-28] | 30%/90%/100% | 0/0/4 → 0/0/5 | 0/0/- | side:8 below:2 ; palm sideways/thumb level:5 palm up/thumb up:3 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 37 |
| body+spout | 親指+人差し指 | **未確認** | 探索不足 | 3 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 親指+薬指/小指 | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 2 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 6 (0%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body+spout | 指と掌で挟む(親指なし) | **成立** |  | 2 (0%) | 2/2 = 100% [34-100] | 0%/100%/100% | 0/1/1 → 1/1/2 | 0/0/- | below:1 side:1 ; palm up/thumb up:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 3 |
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 24 (1%) | 27/27 = 100% [88-100] | 93%/74%/89% | 0/0/8 → 0/1/9 | 0/0/- | side:18 top:5 oblique:4 ; palm sideways/thumb level:14 palm sideways/thumb up:5 palm down/thumb level:4 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 40 |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 61 (3%) | 87/115 = 76% [67-83] | 99%/75%/85% | 0/3/18 → 1/5/33 | 0/0/- | top:37 side:35 oblique:15 ; palm sideways/thumb level:42 palm down/thumb level:28 palm sideways/thumb down:8 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 16 |
| handle | 3指つまみ | **成立** |  | 39 (2%) | 38/76 = 50% [39-61] | 92%/55%/84% | 0/0/12 → 0/2/14 | 0/0/- | side:15 top:14 oblique:8 below:1 ; palm sideways/thumb level:12 palm down/thumb level:11 palm sideways/thumb up:8 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 49 |
| handle | 親指+人差し指 | **成立** |  | 12 (0%) | 9/23 = 39% [22-59] | 89%/22%/78% | 0/0/4 → 0/0/5 | 0/0/- | oblique:5 side:2 top:2 ; palm sideways/thumb level:4 palm down/thumb level:3 palm down/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 118 |
| handle | 親指+中指 | **成立** | 順位 | 4 (0%) | 1/6 = 17% [3-56] | 0%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- | oblique:1 ; palm sideways/thumb up:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 148 |
| handle | 親指+薬指/小指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- | top:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 250 |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- | oblique:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 150 |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指2本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** |  | 1 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- | top:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/teapot_seed1_single_moe_topandside__all_0c009d1.json rank 9 |
| handle | 穴に指+親指で押さえる | **成立** |  | 18 (1%) | 20/28 = 71% [53-85] | 90%/80%/70% | 0/0/5 → 0/0/5 | 2/0/- | side:8 top:7 oblique:4 below:1 ; palm down/thumb level:7 palm sideways/thumb level:7 palm sideways/thumb up:4 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 76 |
| handle | その他 | **未確認** | 探索不足 | 19 (1%) | 0/66 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   | 取っ手の穴に四指を通す握り込み: 四指の幅 75 mm に対し穴の高さは約 50 mm。入らない |
| handle+lid | 握り込み(掌+親指+3指以上) | **成立** |  | 10 (0%) | 13/13 = 100% [77-100] | 92%/46%/100% | 0/0/6 → 0/1/7 | 0/0/- | side:8 oblique:5 ; palm sideways/thumb level:10 palm down/thumb down:2 palm sideways/thumb up:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 84 |
| handle+lid | 4-5指つまみ(掌なし) | **成立** |  | 13 (1%) | 9/17 = 53% [31-74] | 100%/78%/89% | 0/0/3 → 0/0/4 | 0/0/- | top:4 side:4 oblique:1 ; palm sideways/thumb level:4 palm down/thumb level:4 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 34 |
| handle+lid | 3指つまみ | **成立** |  | 21 (1%) | 22/29 = 76% [58-88] | 86%/41%/91% | 0/0/11 → 0/1/13 | 0/0/- | top:12 oblique:7 side:3 ; palm sideways/thumb level:9 palm down/thumb level:8 palm sideways/thumb up:3 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 27 |
| handle+lid | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 50%/100%/50% | 0/0/0 → 0/0/0 | 0/0/- | side:2 ; palm down/thumb down:1 palm sideways/thumb up:1 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 193 |
| handle+lid | 親指+薬指/小指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- | oblique:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 176 |
| handle+lid | 穴に指+親指で押さえる | **成立** |  | 8 (0%) | 6/10 = 60% [31-83] | 100%/67%/67% | 0/0/2 → 0/0/2 | 0/0/- | oblique:3 side:2 top:1 ; palm down/thumb down:3 palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 146 |
| lid | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 4-5指つまみ(掌なし) | **成立** | 順位 | 11 (0%) | 2/15 = 13% [4-38] | 100%/50%/50% | 0/0/0 → 0/0/0 | 0/0/- | top:2 ; palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 165 |
| lid | 3指つまみ | **未確認** | 探索不足 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 引っ掛け(指2本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid | その他 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 19 (1%) | 0/21 = 0% [0-15] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 3指つまみ | **成立** |  | 11 (0%) | 5/17 = 29% [13-53] | 20%/60%/80% | 0/0/2 → 0/1/2 | 0/0/- | side:5 ; palm down/thumb down:3 palm sideways/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 59 |
| lid+spout | 親指+人差し指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| lid+spout | 指と掌で挟む(親指なし) | **成立** |  | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/100% | 0/0/1 → 0/0/1 | 0/0/- | side:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 64 |
| spout | 握り込み(掌+親指+3指以上) | **成立** |  | 10 (0%) | 8/13 = 62% [36-82] | 100%/100%/75% | 0/0/3 → 0/1/3 | 0/0/- | side:6 below:2 ; palm down/thumb down:5 palm sideways/thumb level:2 palm sideways/thumb down:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 17 |
| spout | 4-5指つまみ(掌なし) | **成立** |  | 67 (3%) | 6/94 = 6% [3-13] | 33%/83%/83% | 0/0/2 → 0/0/2 | 0/0/- | oblique:4 side:2 ; palm sideways/thumb up:5 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 64 |
| spout | 3指つまみ | **成立** |  | 131 (5%) | 28/173 = 16% [11-22] | 36%/89%/89% | 1/5/13 → 1/5/15 | 0/0/- | side:20 oblique:4 below:2 top:2 ; palm down/thumb down:11 palm sideways/thumb level:7 palm down/thumb level:3 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 108 |
| spout | 親指+人差し指 | **未確認** | 探索不足 | 44 (2%) | 0/59 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 親指+中指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 親指+薬指/小指 | **未確認** | 探索不足 | 3 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 横つまみ(親指腹と人差し指の側面) | **成立** |  | 12 (0%) | 4/16 = 25% [10-49] | 0%/50%/100% | 0/0/1 → 0/0/2 | 0/0/- | side:4 ; palm sideways/thumb up:2 palm up/thumb up:1 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 24 |
| spout | 引っ掛け(指1本) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| spout | その他 | **未確認** | 探索不足 | 50 (2%) | 0/78 = 0% [0-5] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## stemfie_screw_short (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 192/48/0/48 = 0% [0-7] |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | その他 | **未確認** | 探索不足 | 8 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 192/48/0/48 = 0% [0-7] |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | その他 | **未確認** | 探索不足 | 3 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## stemfie_screw_long (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 192/48/0/48 = 0% [0-7] |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 576/144/0/144 = 0% [0-3] |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | その他 | **未確認** | 探索不足 | 9 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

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
| body | その他 | **未確認** | 探索不足 | 6 (0%) | 0/19 = 0% [0-17] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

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
| body | その他 | **未確認** | 探索不足 | 9 (0%) | 0/19 = 0% [0-17] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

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
| end | 引っ掛け(指1本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| end | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| middle | その他 | **未確認** | 探索不足 | 16 (1%) | 0/37 = 0% [0-9] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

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
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 27 (1%) | 0/38 = 0% [0-9] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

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
| body | その他 | **未確認** | 探索不足 | 10 (0%) | 0/43 = 0% [0-8] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_bolt_m16 (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head | その他 | **未確認** | 探索不足 | 34 (1%) | 0/35 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head+shaft | 3指つまみ | **成立** |  | 12 (0%) | 15/16 = 94% [72-99] | 100%/100%/100% | 1/1/6 → 1/5/11 | 0/0/- | side:15 ; palm sideways/thumb level:15 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| head+shaft | 親指+人差し指 | **成立** | 順位 | 8 (0%) | 4/8 = 50% [22-78] | 50%/100%/100% | 0/0/0 → 0/0/4 | 0/0/- | top:2 side:2 ; palm down/thumb level:2 palm sideways/thumb level:2 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 161 |
| head+shaft | 親指+中指 | **成立** | 順位 | 3 (0%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 232 |
| head+shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| head+shaft | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **成立** |  | 50 (2%) | 67/68 = 99% [92-100] | 97%/100%/84% | 0/1/20 → 4/22/49 | 0/0/- | side:63 top:3 oblique:1 ; palm sideways/thumb level:64 palm down/thumb level:3 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 12 |
| shaft | 親指+人差し指 | **成立** |  | 22 (1%) | 22/24 = 92% [74-98] | 95%/100%/100% | 0/0/2 → 1/2/20 | 192/86/9/86 = 10% [6-19] | side:17 top:5 ; palm sideways/thumb level:16 palm down/thumb level:5 palm sideways/thumb down:1 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 180 |
| shaft | 親指+中指 | **成立** | 順位 | 9 (0%) | 3/9 = 33% [12-65] | 67%/100%/100% | 0/0/0 → 0/0/3 | 0/0/- | top:3 ; palm down/thumb level:3 | 2026-12-09_base/trials/nist_bolt_m16_seed1_full_diffusion__all_5cb45ba.json rank 132 |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** |  | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/1 → 0/1/2 | 0/0/- | side:2 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/nist_bolt_m16_seed2_full_diffusion__all_5cb45ba.json rank 319 |
| shaft | 引っ掛け(指1本) | **未確認** | 探索不足 | 26 (1%) | 0/28 = 0% [0-12] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **成立** |  | 5 (0%) | 3/7 = 43% [16-75] | 33%/100%/100% | 0/0/1 → 0/1/2 | 0/0/- | side:3 ; palm sideways/thumb level:3 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 69 |
| shaft | その他 | **未確認** | 探索不足 | 220 (9%) | 0/238 = 0% [0-2] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_nut_m16 (flat)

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
| body | その他 | **未確認** | 探索不足 | 32 (1%) | 0/46 = 0% [0-8] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## nist_gear_medium (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/nist_gear_medium_seed2_full_diffusion__all_5cb45ba.json rank 315 |
| body | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/nist_gear_medium_seed2_single_diffusion__all_5cb45ba.json rank 338 |
| body | 親指+中指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| body | その他 | **未確認** | 探索不足 | 74 (3%) | 0/74 = 0% [0-5] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## screwdriver (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| handle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 4-5指つまみ(掌なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 0/0/- | oblique:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/screwdriver_seed0_single_diffusion__all_5cb45ba.json rank 169 |
| handle | 3指つまみ | **成立** | 順位 | 5 (0%) | 5/5 = 100% [57-100] | 100%/80%/100% | 0/0/0 → 0/3/5 | 0/0/- | oblique:5 ; palm sideways/thumb level:3 palm down/thumb level:2 | 2026-12-09_base/trials/screwdriver_seed0_full_diffusion__all_5cb45ba.json rank 172 |
| handle | 親指+人差し指 | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- | side:2 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/screwdriver_seed0_full_diffusion__all_5cb45ba.json rank 325 |
| handle | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(指2本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | 穴に指+親指で押さえる | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle | その他 | **未確認** | 探索不足 | 41 (2%) | 0/104 = 0% [0-4] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| handle+shaft | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/screwdriver_seed2_single_diffusion__all_5cb45ba.json rank 394 |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |
| shaft | その他 | **未確認** | 探索不足 | 10 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- |   |  |

## screwdriver (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 96/60/56/60 = 93% [84-97] |   | assembly/screwdriver_twist.json |
| handle | 親指+人差し指 | **成立** | 生成 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 96/20/20/20 = 100% [84-100] |   | assembly/screwdriver_twist.json |

## 足りない持ち方の一覧 (原因別)

| 原因 | 物体 (置き方) | 部位 | 型 | 根拠 |
|---|---|---|---|---|
| 手の機構 | mug (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅は 75 mm (指腹の間隔 58.2 mm + 指の太さ 17 mm)、穴は約 28 x 43 mm (objects.yaml handle_hole と取っ手の断面の実測)。入らない |
| 手の機構 | teapot (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅 75 mm に対し穴の高さは約 50 mm。入らない |
| 順位 | mug (upright) | body+handle | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | body+handle+rim | 3指つまみ | 生成候補で成功 2/8 = 25% [7-59]、上位100(確信度)に 0 |
| 順位 | mug (upright) | body+handle+rim | 穴に指+親指で押さえる | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle | 4-5指つまみ(掌なし) | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle | 穴に指+親指で押さえる | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 4-5指つまみ(掌なし) | 生成候補で成功 4/11 = 36% [15-65]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 3指つまみ | 生成候補で成功 2/5 = 40% [12-77]、上位100(確信度)に 0 |
| 順位 | mug (upright) | rim | 親指+中指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body | 3指つまみ | 生成候補で成功 11/29 = 38% [23-56]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body | 親指+人差し指 | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 28/38 = 74% [58-85]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 4-5指つまみ(掌なし) | 生成候補で成功 15/28 = 54% [36-70]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 3指つまみ | 生成候補で成功 12/24 = 50% [31-69]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap+neck | 握り込み(掌+親指+3指以上) | 生成候補で成功 4/4 = 100% [51-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap+neck | 4-5指つまみ(掌なし) | 生成候補で成功 7/9 = 78% [45-94]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap+neck | 3指つまみ | 生成候補で成功 6/8 = 75% [41-93]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap+neck | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+neck | 握り込み(掌+親指+3指以上) | 生成候補で成功 13/14 = 93% [69-99]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+neck | 4-5指つまみ(掌なし) | 生成候補で成功 22/29 = 76% [58-88]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+neck | 3指つまみ | 生成候補で成功 9/12 = 75% [47-91]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+neck | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 20/25 = 80% [61-91]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 4-5指つまみ(掌なし) | 生成候補で成功 2/7 = 29% [8-64]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 3指つまみ | 生成候補で成功 7/11 = 64% [35-85]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 親指+人差し指 | 生成候補で成功 1/8 = 12% [2-47]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap+neck | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap+neck | 3指つまみ | 生成候補で成功 14/18 = 78% [55-91]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | neck | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body | 握り込み(掌+親指+3指以上) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body | 3指つまみ | 生成候補で成功 3/19 = 16% [6-38]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | cap | 3指つまみ | 生成候補で成功 2/8 = 25% [7-59]、上位100(確信度)に 0 |
| 順位 | can (standing) | top | 3指つまみ | 生成候補で成功 2/6 = 33% [10-70]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | bottom+rim | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | rim | 縁を外から挟む | 生成候補で成功 3/17 = 18% [6-41]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | rim+wall | 親指+人差し指 | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 縁を外から挟む | 生成候補で成功 3/4 = 75% [30-95]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body | 4-5指つまみ(掌なし) | 生成候補で成功 2/22 = 9% [3-28]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+handle | 親指+人差し指 | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+handle+lid | 穴に指+親指で押さえる | 生成候補で成功 3/4 = 75% [30-95]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+lid | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+lid | 3指つまみ | 生成候補で成功 4/9 = 44% [19-73]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 親指+中指 | 生成候補で成功 1/6 = 17% [3-56]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 親指+薬指/小指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle+lid | 親指+人差し指 | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle+lid | 親指+薬指/小指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | lid | 4-5指つまみ(掌なし) | 生成候補で成功 2/15 = 13% [4-38]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | head+shaft | 親指+人差し指 | 生成候補で成功 4/8 = 50% [22-78]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | head+shaft | 親指+中指 | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | shaft | 親指+中指 | 生成候補で成功 3/9 = 33% [12-65]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 3指つまみ | 生成候補で成功 5/5 = 100% [57-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 親指+人差し指 | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | shaft | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 生成 | screwdriver (standing) | handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 56/60 = 93% [84-97] |
| 生成 | screwdriver (standing) | handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 20/20 = 100% [84-100] |
| 探索不足 | mug (upright) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | その他 | 閉じるまで進んだ姿勢 24 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+handle | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 6 (探索の試行 6)、成功 0 |
| 探索不足 | mug (upright) | handle | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 0 (探索の試行 2)、成功 0 |
| 探索不足 | mug (upright) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | その他 | 閉じるまで進んだ姿勢 6 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | その他 | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body+cap | 親指+人差し指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 1)、成功 0 |
| 探索不足 | bottle (standing) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | その他 | 閉じるまで進んだ姿勢 11 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap+neck | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap+neck | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | その他 | 閉じるまで進んだ姿勢 13 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | その他 | 閉じるまで進んだ姿勢 12 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body+cap | 親指+人差し指 | 閉じるまで進んだ姿勢 11 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | その他 | 閉じるまで進んだ姿勢 74 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 33 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | その他 | 閉じるまで進んだ姿勢 65 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body+top | 親指+人差し指 | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body+top | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | その他 | 閉じるまで進んだ姿勢 47 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | その他 | 閉じるまで進んだ姿勢 17 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom+rim+wall | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | その他 | 閉じるまで進んだ姿勢 19 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | 親指+中指 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 1)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | その他 | 閉じるまで進んだ姿勢 9 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | その他 | 閉じるまで進んだ姿勢 14 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle+lid | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 14 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 88 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 親指+人差し指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 親指+薬指/小指 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 8 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | その他 | 閉じるまで進んだ姿勢 66 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 3指つまみ | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 21 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 親指+人差し指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+人差し指 | 閉じるまで進んだ姿勢 59 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+中指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+薬指/小指 | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | その他 | 閉じるまで進んだ姿勢 78 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 48 (探索の試行 192)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | その他 | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 48 (探索の試行 192)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | その他 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 48 (探索の試行 192)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 144 (探索の試行 576)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | その他 | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | その他 | 閉じるまで進んだ姿勢 19 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | その他 | 閉じるまで進んだ姿勢 19 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | その他 | 閉じるまで進んだ姿勢 37 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | その他 | 閉じるまで進んだ姿勢 38 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | その他 | 閉じるまで進んだ姿勢 43 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | その他 | 閉じるまで進んだ姿勢 35 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head+shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head+shaft | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 28 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | その他 | 閉じるまで進んだ姿勢 238 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | その他 | 閉じるまで進んだ姿勢 46 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | その他 | 閉じるまで進んだ姿勢 74 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 穴に指+親指で押さえる | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | その他 | 閉じるまで進んだ姿勢 104 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle+shaft | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | その他 | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
