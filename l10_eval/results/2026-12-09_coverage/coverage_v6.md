# 網羅表 / Coverage table: hand `v6`

判定: **成立** = 持ち上げ・揺すり・傾き 30° 未満をすべて満たし、狙った型と部位で保持した例が 1 本以上 (生成候補または探索)。**持ち上げのみ** = 持ち上がるが、揺すりで落ちるか 30° 以上傾く例しかない。**未確認** = 試した姿勢で成功 0 (試行数を併記)。**不可能** = 計算で示せたもの (理由を併記)。
成功率は「閉じるところまで進んだ姿勢」に対する割合で、[ ] は Wilson の 95% 信頼区間。順位の 3 つ組は 上位1/10/100 本に入った成功数 (全シーン合計)。
把持の型は閉じた後の接触から判定するので、机や物体に衝突した候補は型の数に入らない (接近方向ごとの生成数は `generation_v6.csv`)。

セル数 767: 成立 384、持ち上げのみ 67、未確認 314、不可能 2。 成立・持ち上げのみのうち上位100(確信度)に成功が入らないもの: 順位が原因 88、生成が原因 266。


## mug (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20215/84/1/84 = 1% [0-6] (+0; 1) |   | [画像](examples/v6__mug__lying__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 11 (3%) | 11/11 = 100% [74-100] | 100%/100%/100% | 0/0/3 → 1/3/11 | 2464/60/36/60 = 60% [47-71] (+56; 91) | top:9 oblique:2 ; palm down/thumb level:5 palm sideways/thumb level:4 palm down/thumb down:2 | [画像](examples/v6__mug__lying__body__multi_tip.jpg) 2026-12-09_placements-v6/trials/mug@lying_seed0_full_diffusion__all_ab25541.json rank 21 |
| body | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2148/60/4/60 = 7% [3-16] (+7; 10) |   | [画像](examples/v6__mug__lying__body__tripod.jpg)  |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1436/60/8/60 = 13% [7-24] (+22; 23) |   | [画像](examples/v6__mug__lying__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2736/120/3/120 = 2% [1-7] (+0; 3) |   | [画像](examples/v6__mug__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2654/60/3/60 = 5% [2-14] (+2; 3) |   | [画像](examples/v6__mug__lying__body__lateral.jpg)  |
| body | 縁を外から挟む | **成立** |  | 2 (0%) | 1/2 = 50% [9-91] | 0%/100%/100% | 0/0/1 → 0/1/1 | 1107/60/25/60 = 42% [30-54] (+94; 78) | top:1 ; palm sideways/thumb up:1 | [画像](examples/v6__mug__lying__body__rim_outside.jpg) 2026-12-09_placements-v6/trials/mug@lying_seed0_full_diffusion__all_ab25541.json rank 55 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 9) |   |  |
| body | その他 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+11; 4) |   |  |
| body+handle | 4-5指つまみ(掌なし) | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 5) |   |  |
| body+handle | 3指つまみ | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| body+handle | 親指+人差し指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 0) |   |  |
| body+handle | 親指+中指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+6; 6) |   |  |
| body+handle | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle+rim | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle+rim | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 5) |   |  |
| body+handle+rim | 3指つまみ | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 2) |   |  |
| body+handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+7; 7) |   |  |
| body+rim | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/100% | 0/0/0 → 0/0/1 | 0/0/- (+5; 4) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/mug@lying_seed0_full_diffusion__all_ab25541.json rank 344 |
| body+rim | 4-5指つまみ(掌なし) | **成立** |  | 32 (8%) | 32/32 = 100% [89-100] | 97%/100%/100% | 0/0/4 → 0/3/30 | 0/0/- (+89; 87) | top:13 oblique:12 side:7 ; palm sideways/thumb level:17 palm down/thumb level:15 | 2026-12-09_placements-v6/trials/mug@lying_seed0_full_diffusion__all_ab25541.json rank 51 |
| body+rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 5) |   |  |
| body+rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+13; 4) |   |  |
| body+rim | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+rim | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body+rim | 縁を外から挟む | **成立** | 順位 | 3 (1%) | 3/3 = 100% [44-100] | 100%/33%/100% | 0/0/0 → 0/0/3 | 0/0/- (+116; 94) | top:2 side:1 ; palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_placements-v6/trials/mug@lying_seed0_full_diffusion__all_ab25541.json rank 120 |
| body+rim | 引っ掛け(指2本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+rim | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 2) |   |  |
| body+rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 4) |   |  |
| handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20664/60/1/60 = 2% [0-9] (+0; 1) |   | [画像](examples/v6__mug__lying__handle__power.jpg)  |
| handle | 4-5指つまみ(掌なし) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 13667/60/5/60 = 8% [4-18] (+0; 4) |   | [画像](examples/v6__mug__lying__handle__multi_tip.jpg)  |
| handle | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 8874/60/4/60 = 7% [3-16] (+0; 2) |   | [画像](examples/v6__mug__lying__handle__tripod.jpg)  |
| handle | 親指+人差し指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5052/120/3/120 = 2% [1-7] (+2; 0) |   | [画像](examples/v6__mug__lying__handle__pinch_ti.jpg)  |
| handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5126/60/2/60 = 3% [1-11] (+0; 1) |   | [画像](examples/v6__mug__lying__handle__pinch_tm.jpg)  |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21737/118/0/118 = 0% [0-3] (+0; 0) |   |  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/57/0/57 = 0% [0-6] (+0; 0) |   |  |
| handle | 引っ掛け(指2本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/8/0/8 = 0% [0-32] (+1; 0) |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 穴に指+親指(胴や側面を押さえる) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 31009/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| handle | 穴に指+親指で取っ手を上から押さえる | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 31536/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 3) |   |  |
| rim | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20227/108/2/108 = 2% [1-7] (+0; 2) |   | [画像](examples/v6__mug__lying__rim__power.jpg)  |
| rim | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1805/60/17/60 = 28% [19-41] (+1; 15) |   | [画像](examples/v6__mug__lying__rim__multi_tip.jpg)  |
| rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 936/60/1/60 = 2% [0-9] (+0; 1) |   | [画像](examples/v6__mug__lying__rim__tripod.jpg)  |
| rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 869/60/3/60 = 5% [2-14] (+3; 3) |   | [画像](examples/v6__mug__lying__rim__pinch_ti.jpg)  |
| rim | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1547/120/3/120 = 2% [1-7] (+0; 2) |   | [画像](examples/v6__mug__lying__rim__pinch_tm.jpg)  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1486/120/0/120 = 0% [0-3] (+2; 0) |   |  |
| rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 581/60/8/60 = 13% [7-24] (+5; 10) |   | [画像](examples/v6__mug__lying__rim__rim_outside.jpg)  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |

## mug (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 9627/180/2/180 = 1% [0-4] (+0; 2) |   | [画像](examples/v6__mug__upright__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 152 (6%) | 229/241 = 95% [91-97] | 97%/100%/99% | 0/3/47 → 1/20/139 | 1348/60/46/60 = 77% [65-86] (+123; 166) | top:92 side:87 oblique:50 ; palm sideways/thumb level:132 palm down/thumb level:97 | [画像](examples/v6__mug__upright__body__multi_tip.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 2 |
| body | 3指つまみ | **成立** |  | 3 (0%) | 2/6 = 33% [10-70] | 100%/50%/100% | 0/0/1 → 0/0/1 | 688/60/8/60 = 13% [7-24] (+6; 11) | oblique:1 top:1 ; palm sideways/thumb level:1 palm down/thumb level:1 | [画像](examples/v6__mug__upright__body__tripod.jpg) 2026-12-09_base/trials/mug_seed1_single_diffusion__all_5cb45ba.json rank 63 |
| body | 親指+人差し指 | **成立** |  | 10 (0%) | 8/11 = 73% [43-90] | 62%/88%/88% | 0/0/1 → 0/1/8 | 667/60/14/60 = 23% [14-35] (+20; 25) | side:5 oblique:2 top:1 ; palm sideways/thumb level:6 palm sideways/thumb up:1 palm down/thumb level:1 | [画像](examples/v6__mug__upright__body__pinch_ti.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 268 |
| body | 親指+中指 | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 1161/60/4/60 = 7% [3-16] (+0; 2) | top:1 ; palm down/thumb level:1 | [画像](examples/v6__mug__upright__body__pinch_tm.jpg) 2026-12-09_base/trials/mug_seed2_full_moe_topandside__all_0c009d1.json rank 84 |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2141/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 縁を外から挟む | **成立** |  | 11 (0%) | 2/14 = 14% [4-40] | 0%/50%/50% | 0/1/1 → 0/1/2 | 502/60/41/60 = 68% [56-79] (+104; 138) | oblique:1 top:1 ; palm sideways/thumb level:1 palm down/thumb level:1 | [画像](examples/v6__mug__upright__body__rim_outside.jpg) 2026-12-09_base/trials/mug_seed1_single_diffusion__all_5cb45ba.json rank 325 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 18 (1%) | 20/21 = 95% [77-99] | 100%/100%/100% | 0/0/5 → 0/3/14 | 0/0/- (+6; 6) | top:15 side:3 oblique:2 ; palm down/thumb level:14 palm sideways/thumb level:6 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 33 |
| body | その他 | **未確認** | 探索不足 | 17 (1%) | 0/24 = 0% [0-14] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 30 (1%) | 35/38 = 92% [79-97] | 97%/100%/100% | 0/1/5 → 0/2/25 | 0/0/- (+15; 14) | top:21 side:9 oblique:5 ; palm down/thumb level:24 palm sideways/thumb level:11 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 145 |
| body+handle | 3指つまみ | **成立** |  | 26 (1%) | 24/29 = 83% [65-92] | 88%/88%/100% | 0/1/5 → 0/2/22 | 0/0/- (+3; 1) | top:15 side:7 oblique:2 ; palm down/thumb level:14 palm sideways/thumb level:10 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 95 |
| body+handle | 親指+人差し指 | **成立** |  | 8 (0%) | 7/10 = 70% [40-89] | 71%/57%/100% | 0/0/1 → 0/0/5 | 0/0/- (+8; 7) | side:4 top:3 ; palm sideways/thumb level:4 palm down/thumb level:3 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 321 |
| body+handle | 親指+中指 | **成立** |  | 1 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 1/1/1 → 1/1/1 | 0/0/- (+0; 0) | top:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/mug_seed2_single_diffusion__all_5cb45ba.json rank 0 |
| body+handle | 親指+薬指/小指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- (+2; 2) | oblique:1 side:1 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 100 |
| body+handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 11 (0%) | 11/12 = 92% [65-99] | 91%/91%/100% | 0/0/2 → 0/0/8 | 0/0/- (+12; 12) | top:9 oblique:2 ; palm down/thumb level:10 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 174 |
| body+handle | その他 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle+rim | 4-5指つまみ(掌なし) | **成立** |  | 12 (0%) | 8/14 = 57% [33-79] | 88%/100%/100% | 0/0/1 → 0/0/5 | 0/0/- (+7; 7) | side:5 top:3 ; palm sideways/thumb level:4 palm down/thumb level:3 palm sideways/thumb down:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 339 |
| body+handle+rim | 3指つまみ | **成立** | 順位 | 8 (0%) | 2/8 = 25% [7-59] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) | side:2 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 378 |
| body+handle+rim | 親指+人差し指 | **持ち上げのみ** |  | 0 (0%) | 1/1 = 100% [21-100] | 0%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed2_single_moe_topandside__all_0c009d1.json rank 6 |
| body+handle+rim | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- (+2; 2) | top:2 ; palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 193 |
| body+rim | 4-5指つまみ(掌なし) | **成立** |  | 126 (5%) | 111/154 = 72% [65-79] | 93%/99%/100% | 0/3/29 → 2/14/80 | 0/0/- (+26; 25) | top:55 side:28 oblique:28 ; palm down/thumb level:58 palm sideways/thumb level:47 palm down/thumb down:3 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 26 |
| body+rim | 3指つまみ | **成立** |  | 6 (0%) | 3/8 = 38% [14-69] | 100%/67%/100% | 0/0/1 → 0/0/3 | 0/0/- (+3; 1) | side:2 top:1 ; palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 143 |
| body+rim | 親指+人差し指 | **成立** |  | 8 (0%) | 4/8 = 50% [22-78] | 75%/100%/100% | 0/0/1 → 0/1/4 | 0/0/- (+11; 2) | side:3 oblique:1 ; palm sideways/thumb level:4 | 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 49 |
| body+rim | 親指+中指 | **持ち上げのみ** |  | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/100% | 0/0/1 → 0/0/1 | 0/0/- (+0; 0) | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 55 |
| body+rim | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+rim | 縁を外から挟む | **成立** |  | 36 (2%) | 24/38 = 63% [47-77] | 79%/88%/100% | 0/0/8 → 0/1/21 | 0/0/- (+105; 67) | side:19 top:4 oblique:1 ; palm sideways/thumb level:19 palm down/thumb level:4 palm sideways/thumb down:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 222 |
| body+rim | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 5 (0%) | 5/5 = 100% [57-100] | 100%/100%/100% | 0/0/1 → 0/0/3 | 0/0/- (+4; 3) | top:4 oblique:1 ; palm down/thumb level:3 palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 35 |
| handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5393/120/2/120 = 2% [0-6] (+1; 2) |   | [画像](examples/v6__mug__upright__handle__power.jpg)  |
| handle | 4-5指つまみ(掌なし) | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/50% | 0/0/0 → 0/0/2 | 598/60/3/60 = 5% [2-14] (+1; 2) | top:1 side:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | [画像](examples/v6__mug__upright__handle__multi_tip.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 226 |
| handle | 3指つまみ | **成立** |  | 16 (1%) | 19/20 = 95% [76-99] | 89%/89%/53% | 0/0/3 → 0/2/15 | 435/60/3/60 = 5% [2-14] (+41; 35) | top:10 side:6 oblique:3 ; palm down/thumb level:10 palm sideways/thumb level:9 | [画像](examples/v6__mug__upright__handle__tripod.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 40 |
| handle | 親指+人差し指 | **成立** |  | 11 (0%) | 8/14 = 57% [33-79] | 50%/75%/38% | 0/0/0 → 0/0/5 | 440/60/6/60 = 10% [5-20] (+30; 16) | top:6 side:1 oblique:1 ; palm down/thumb level:6 palm sideways/thumb level:2 | [画像](examples/v6__mug__upright__handle__pinch_ti.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 156 |
| handle | 親指+中指 | **成立** |  | 4 (0%) | 3/5 = 60% [23-88] | 100%/100%/0% | 0/0/2 → 0/1/3 | 411/60/7/60 = 12% [6-22] (+3; 4) | top:3 ; palm down/thumb level:3 | [画像](examples/v6__mug__upright__handle__pinch_tm.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 221 |
| handle | 親指+薬指/小指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 1) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1131/120/2/120 = 2% [0-6] (+5; 0) |   | [画像](examples/v6__mug__upright__handle__lateral.jpg)  |
| handle | 引っ掛け(指1本) | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 10446/125/7/125 = 6% [3-11] (+1; 0) |   | [画像](examples/v6__mug__upright__handle__hook1.jpg)  |
| handle | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40002/88/1/88 = 1% [0-6] (+17; 13) |   | [画像](examples/v6__mug__upright__handle__hook2.jpg)  |
| handle | 引っ掛け(3本以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+6; 4) |   |  |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/0% | 0/0/0 → 0/0/1 | 8665/60/2/60 = 3% [1-11] (+13; 9) | top:1 side:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | [画像](examples/v6__mug__upright__handle__through_thumb.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 279 |
| handle | 穴に指+親指で取っ手を上から押さえる | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 13870/120/1/120 = 1% [0-5] (+3; 1) |   | [画像](examples/v6__mug__upright__handle__through_thumb_top.jpg)  |
| handle | その他 | **持ち上げのみ** | 生成 | 6 (0%) | 0/6 = 0% [0-39] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 0) |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   | 取っ手の穴に四指を通す握り込み: 四指の幅は 75 mm (指腹の間隔 58.2 mm + 指の太さ 17 mm)、穴は約 28 x 43 mm (objects.yaml handle_hole と取っ手の断面の実測)。入らない |
| handle+rim | 4-5指つまみ(掌なし) | **成立** | 順位 | 11 (0%) | 4/11 = 36% [15-65] | 75%/100%/0% | 0/0/0 → 0/0/3 | 0/0/- (+3; 2) | oblique:2 top:1 side:1 ; palm down/thumb level:2 palm down/thumb down:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 299 |
| handle+rim | 3指つまみ | **成立** | 順位 | 5 (0%) | 2/5 = 40% [12-77] | 100%/100%/50% | 0/0/0 → 0/0/1 | 0/0/- (+3; 2) | oblique:1 side:1 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/mug_seed2_full_diffusion__all_5cb45ba.json rank 213 |
| handle+rim | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 10 (0%) | 4/11 = 36% [15-65] | 100%/100%/0% | 0/0/0 → 0/0/2 | 0/0/- (+4; 4) | top:4 ; palm down/thumb level:4 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 271 |
| rim | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2827/60/1/60 = 2% [0-9] (+0; 1) |   | [画像](examples/v6__mug__upright__rim__power.jpg)  |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 28 (1%) | 28/39 = 72% [56-83] | 89%/100%/0% | 0/0/9 → 0/3/10 | 714/60/12/60 = 20% [12-32] (+1; 12) | top:26 oblique:2 ; palm down/thumb level:28 | [画像](examples/v6__mug__upright__rim__multi_tip.jpg) 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 36 |
| rim | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 540/120/3/120 = 2% [1-7] (+0; 0) |   | [画像](examples/v6__mug__upright__rim__tripod.jpg)  |
| rim | 親指+人差し指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 399/120/2/120 = 2% [0-6] (+0; 0) |   | [画像](examples/v6__mug__upright__rim__pinch_ti.jpg)  |
| rim | 親指+中指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/0% | 0/0/0 → 0/0/1 | 685/120/0/120 = 0% [0-3] (+1; 1) | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 213 |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 445/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| rim | 縁を外から挟む | **成立** |  | 6 (0%) | 5/6 = 83% [44-97] | 40%/60%/0% | 0/0/2 → 0/0/4 | 195/60/16/60 = 27% [17-39] (+33; 14) | top:4 side:1 ; palm down/thumb level:4 palm sideways/thumb up:1 | [画像](examples/v6__mug__upright__rim__rim_outside.jpg) 2026-12-09_base/trials/mug_seed1_full_diffusion__all_5cb45ba.json rank 188 |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 4 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 5 (0%) | 3/7 = 43% [16-75] | 100%/67%/0% | 0/0/2 → 0/0/2 | 0/0/- (+0; 0) | top:2 oblique:1 ; palm down/thumb level:2 palm sideways/thumb level:1 | 2026-12-09_base/trials/mug_seed0_single_diffusion__all_5cb45ba.json rank 97 |
| rim | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/1 → 0/0/0 | 0/0/- (+0; 0) | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/mug_seed0_full_diffusion__all_5cb45ba.json rank 78 |
| rim | その他 | **未確認** | 探索不足 | 5 (0%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## mug (upside_down)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 7673/60/1/60 = 2% [0-9] (+1; 2) |   | [画像](examples/v6__mug__upside_down__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 59 (15%) | 49/59 = 83% [72-91] | 100%/100%/100% | 0/4/24 → 1/7/45 | 1096/60/37/60 = 62% [49-73] (+163; 198) | top:23 oblique:14 side:12 ; palm sideways/thumb level:26 palm down/thumb level:23 | [画像](examples/v6__mug__upside_down__body__multi_tip.jpg) 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 2 |
| body | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/1 | 795/60/2/60 = 3% [1-11] (+5; 7) | oblique:1 ; palm down/thumb level:1 | [画像](examples/v6__mug__upside_down__body__tripod.jpg) 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 133 |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 837/60/3/60 = 5% [2-14] (+4; 7) |   | [画像](examples/v6__mug__upside_down__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1389/120/2/120 = 2% [0-6] (+6; 7) |   | [画像](examples/v6__mug__upside_down__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1668/60/2/60 = 3% [1-11] (+0; 1) |   | [画像](examples/v6__mug__upside_down__body__lateral.jpg)  |
| body | 縁を外から挟む | **成立** |  | 13 (3%) | 7/13 = 54% [29-77] | 86%/100%/100% | 0/0/3 → 0/0/7 | 479/60/42/60 = 70% [57-80] (+523; 508) | side:6 top:1 ; palm sideways/thumb level:6 palm down/thumb level:1 | [画像](examples/v6__mug__upside_down__body__rim_outside.jpg) 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 27 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** | 順位 | 4 (1%) | 3/4 = 75% [30-95] | 100%/100%/100% | 0/0/0 → 0/0/3 | 0/0/- (+9; 9) | top:3 ; palm down/thumb level:2 palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 171 |
| body | その他 | **未確認** | 探索不足 | 6 (2%) | 0/6 = 0% [0-39] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 7 (2%) | 4/7 = 57% [25-84] | 100%/100%/100% | 0/0/1 → 0/0/4 | 0/0/- (+14; 12) | top:3 side:1 ; palm down/thumb level:3 palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 73 |
| body+handle | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+15; 13) |   |  |
| body+handle | 親指+人差し指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+11; 8) |   |  |
| body+handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+7; 5) |   |  |
| body+handle | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 1) |   |  |
| body+handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+6; 6) |   |  |
| body+handle | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** | 順位 | 3 (1%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+11; 10) | top:1 ; palm down/thumb level:1 | 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 326 |
| body+handle | 穴に指+親指で取っ手を上から押さえる | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/100% | 0/0/0 → 0/0/1 | 0/0/- (+1; 0) | top:1 ; palm down/thumb level:1 | 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 121 |
| body+handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 8) |   |  |
| handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 6876/60/2/60 = 3% [1-11] (+0; 2) |   | [画像](examples/v6__mug__upside_down__handle__power.jpg)  |
| handle | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 555/60/1/60 = 2% [0-9] (+4; 5) |   | [画像](examples/v6__mug__upside_down__handle__multi_tip.jpg)  |
| handle | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/0 | 332/60/2/60 = 3% [1-11] (+38; 34) | side:1 ; palm sideways/thumb level:1 | [画像](examples/v6__mug__upside_down__handle__tripod.jpg) 2026-12-09_placements-v6/trials/mug@upside_down_seed0_full_diffusion__all_ab25541.json rank 325 |
| handle | 親指+人差し指 | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 648/120/11/120 = 9% [5-16] (+21; 17) |   | [画像](examples/v6__mug__upside_down__handle__pinch_ti.jpg)  |
| handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 456/60/4/60 = 7% [3-16] (+5; 4) |   | [画像](examples/v6__mug__upside_down__handle__pinch_tm.jpg)  |
| handle | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1355/120/2/120 = 2% [0-6] (+3; 4) |   | [画像](examples/v6__mug__upside_down__handle__lateral.jpg)  |
| handle | 引っ掛け(指1本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 10604/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| handle | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/80/0/80 = 0% [0-5] (+7; 1) |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+8; 4) |   |  |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 10542/60/2/60 = 3% [1-11] (+16; 10) |   | [画像](examples/v6__mug__upside_down__handle__through_thumb.jpg)  |
| handle | 穴に指+親指で取っ手を上から押さえる | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 16528/120/1/120 = 1% [0-5] (+1; 0) |   | [画像](examples/v6__mug__upside_down__handle__through_thumb_top.jpg)  |
| handle+rim | 穴に指+親指(胴や側面を押さえる) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40177/66/0/66 = 0% [0-6] (+0; 0) |   |  |
| rim | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21119/86/0/86 = 0% [0-4] (+0; 0) |   |  |
| rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/57/1/57 = 2% [0-9] (+0; 1) |   | [画像](examples/v6__mug__upside_down__rim__tripod.jpg)  |
| rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 11959/120/1/120 = 1% [0-5] (+0; 1) |   | [画像](examples/v6__mug__upside_down__rim__pinch_ti.jpg)  |
| rim | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 19200/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 32717/66/0/66 = 0% [0-6] (+0; 0) |   |  |
| rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 7738/60/6/60 = 10% [5-20] (+0; 6) |   | [画像](examples/v6__mug__upside_down__rim__rim_outside.jpg)  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## bottle (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20097/99/0/99 = 0% [0-4] (+6; 6) |   |  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 28 (7%) | 23/28 = 82% [64-92] | 96%/100%/100% | 0/2/9 → 1/10/22 | 777/60/38/60 = 63% [51-74] (+120; 139) | top:18 oblique:5 ; palm sideways/thumb level:12 palm down/thumb level:8 palm down/thumb down:3 | [画像](examples/v6__bottle__lying__body__multi_tip.jpg) 2026-12-09_placements-v6/trials/bottle@lying_seed0_full_diffusion__all_ab25541.json rank 3 |
| body | 3指つまみ | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 741/60/6/60 = 10% [5-20] (+9; 6) |   | [画像](examples/v6__bottle__lying__body__tripod.jpg)  |
| body | 親指+人差し指 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 854/120/0/120 = 0% [0-3] (+2; 0) |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 844/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2271/120/3/120 = 2% [1-7] (+0; 2) |   | [画像](examples/v6__bottle__lying__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+16; 10) |   |  |
| body+cap | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+cap+neck | 4-5指つまみ(掌なし) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+neck | 4-5指つまみ(掌なし) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| body+neck | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20487/164/18/164 = 11% [7-17] (+0; 11) |   | [画像](examples/v6__bottle__lying__cap__power.jpg)  |
| cap | 4-5指つまみ(掌なし) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1370/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| cap | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1059/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| cap | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 911/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1132/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2569/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap+neck | 3指つまみ | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| neck | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20353/147/0/147 = 0% [0-3] (+0; 0) |   |  |
| neck | 4-5指つまみ(掌なし) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1425/120/2/120 = 2% [0-6] (+0; 0) |   | [画像](examples/v6__bottle__lying__neck__multi_tip.jpg)  |
| neck | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 769/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 581/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 540/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| neck | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2626/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## bottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 42 (2%) | 39/42 = 93% [81-98] | 82%/100%/79% | 0/0/4 → 0/0/7 | 1373/60/13/60 = 22% [13-34] (+7; 20) | side:38 oblique:1 ; palm sideways/thumb level:38 palm sideways/thumb down:1 | [画像](examples/v6__bottle__standing__body__power.jpg) 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 94 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 1052 (44%) | 1545/1600 = 97% [96-97] | 98%/100%/95% | 6/60/507 → 6/60/580 | 165/60/48/60 = 80% [68-88] (+65; 107) | side:1400 oblique:102 top:30 below:13 ; palm sideways/thumb level:1422 palm down/thumb level:49 palm sideways/thumb down:37 | [画像](examples/v6__bottle__standing__body__multi_tip.jpg) 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 29 (1%) | 11/29 = 38% [23-56] | 73%/100%/18% | 0/0/0 → 0/0/0 | 187/60/37/60 = 62% [49-73] (+27; 48) | top:8 side:3 ; palm down/thumb level:8 palm sideways/thumb level:2 palm sideways/thumb down:1 | [画像](examples/v6__bottle__standing__body__tripod.jpg) 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 156 |
| body | 親指+人差し指 | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 0%/0%/100% | 0/0/0 → 0/0/0 | 186/60/27/60 = 45% [33-58] (+6; 17) | side:1 ; palm sideways/thumb up:1 | [画像](examples/v6__bottle__standing__body__pinch_ti.jpg) 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 207 |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 264/60/19/60 = 32% [21-44] (+0; 8) |   | [画像](examples/v6__bottle__standing__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 275/60/14/60 = 23% [14-35] (+10; 19) |   | [画像](examples/v6__bottle__standing__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 38 (2%) | 28/38 = 74% [58-85] | 96%/96%/50% | 0/0/0 → 0/0/0 | 0/0/- (+9; 6) | side:19 oblique:9 ; palm sideways/thumb level:24 palm sideways/thumb down:4 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 232 |
| body+cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 28 (1%) | 15/28 = 54% [36-70] | 60%/100%/73% | 0/0/0 → 0/0/0 | 0/0/- (+5; 5) | top:8 side:6 oblique:1 ; palm down/thumb level:8 palm sideways/thumb level:4 palm sideways/thumb up:2 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 344 |
| body+cap | 3指つまみ | **成立** | 順位 | 24 (1%) | 12/24 = 50% [31-69] | 83%/100%/58% | 0/0/0 → 0/0/0 | 0/0/- (+9; 2) | side:6 top:5 oblique:1 ; palm down/thumb level:5 palm sideways/thumb level:5 palm sideways/thumb down:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 342 |
| body+cap | 親指+人差し指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 親指+中指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+cap | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+cap | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 0) |   |  |
| body+cap+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 4 (0%) | 4/4 = 100% [51-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:4 ; palm sideways/thumb level:2 palm sideways/thumb down:1 palm sideways/thumb up:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 206 |
| body+cap+neck | 4-5指つまみ(掌なし) | **成立** | 順位 | 9 (0%) | 7/9 = 78% [45-94] | 86%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+3; 2) | side:7 ; palm sideways/thumb level:5 palm sideways/thumb up:2 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 175 |
| body+cap+neck | 3指つまみ | **成立** | 順位 | 8 (0%) | 6/8 = 75% [41-93] | 83%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) | side:3 top:3 ; palm down/thumb level:3 palm sideways/thumb level:2 palm sideways/thumb up:1 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 293 |
| body+cap+neck | 親指+人差し指 | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 297 |
| body+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 14 (1%) | 13/14 = 93% [69-99] | 100%/100%/85% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:13 ; palm sideways/thumb level:13 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 206 |
| body+neck | 4-5指つまみ(掌なし) | **成立** | 順位 | 29 (1%) | 22/29 = 76% [58-88] | 91%/100%/82% | 0/0/0 → 0/0/1 | 0/0/- (+1; 0) | side:18 oblique:4 ; palm sideways/thumb level:11 palm sideways/thumb up:7 palm down/thumb down:4 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 164 |
| body+neck | 3指つまみ | **成立** | 順位 | 12 (0%) | 9/12 = 75% [47-91] | 67%/78%/67% | 0/0/0 → 0/0/1 | 0/0/- (+3; 0) | side:6 top:2 oblique:1 ; palm sideways/thumb level:3 palm down/thumb level:2 palm sideways/thumb up:2 | 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 205 |
| body+neck | 親指+人差し指 | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed2_full_diffusion__all_5cb45ba.json rank 328 |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 25 (1%) | 20/25 = 80% [61-91] | 85%/100%/25% | 0/0/0 → 0/0/0 | 519/60/9/60 = 15% [8-26] (+3; 11) | side:17 oblique:3 ; palm sideways/thumb level:17 palm sideways/thumb down:2 palm down/thumb down:1 | [画像](examples/v6__bottle__standing__cap__power.jpg) 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 227 |
| cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 7 (0%) | 2/7 = 29% [8-64] | 100%/100%/0% | 0/0/0 → 0/0/0 | 150/60/2/60 = 3% [1-11] (+1; 2) | side:2 ; palm sideways/thumb level:1 palm sideways/thumb up:1 | [画像](examples/v6__bottle__standing__cap__multi_tip.jpg) 2026-12-09_base/trials/bottle_seed2_full_diffusion__all_5cb45ba.json rank 176 |
| cap | 3指つまみ | **成立** | 順位 | 11 (0%) | 7/11 = 64% [35-85] | 43%/100%/100% | 0/0/0 → 0/0/0 | 184/60/2/60 = 3% [1-11] (+21; 12) | side:4 top:3 ; palm sideways/thumb level:3 palm down/thumb level:3 palm sideways/thumb down:1 | [画像](examples/v6__bottle__standing__cap__tripod.jpg) 2026-12-09_base/trials/bottle_seed0_single_diffusion__all_5cb45ba.json rank 267 |
| cap | 親指+人差し指 | **成立** | 順位 | 8 (0%) | 1/8 = 12% [2-47] | 0%/100%/100% | 0/0/0 → 0/0/0 | 154/61/8/61 = 13% [7-24] (+8; 2) | top:1 ; palm down/thumb level:1 | [画像](examples/v6__bottle__standing__cap__pinch_ti.jpg) 2026-12-09_base/trials/bottle_seed1_full_diffusion__all_5cb45ba.json rank 344 |
| cap | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 197/61/6/61 = 10% [5-20] (+10; 4) |   | [画像](examples/v6__bottle__standing__cap__pinch_tm.jpg)  |
| cap | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 0) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 387/120/2/120 = 2% [0-6] (+5; 4) |   | [画像](examples/v6__bottle__standing__cap__lateral.jpg)  |
| cap | 引っ掛け(指1本) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | その他 | **未確認** | 探索不足 | 11 (0%) | 0/11 = 0% [0-26] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed2_full_diffusion__all_5cb45ba.json rank 220 |
| cap+neck | 4-5指つまみ(掌なし) | **成立** | 生成 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| cap+neck | 3指つまみ | **成立** | 順位 | 18 (1%) | 14/18 = 78% [55-91] | 43%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:11 side:3 ; palm down/thumb level:11 palm sideways/thumb level:3 | 2026-12-09_base/trials/bottle_seed0_full_diffusion__all_5cb45ba.json rank 354 |
| cap+neck | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap+neck | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| neck | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1209/60/4/60 = 7% [3-16] (+0; 2) |   | [画像](examples/v6__bottle__standing__neck__power.jpg)  |
| neck | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 182/60/7/60 = 12% [6-22] (+0; 4) |   | [画像](examples/v6__bottle__standing__neck__multi_tip.jpg)  |
| neck | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 202/120/9/120 = 8% [4-14] (+0; 0) |   | [画像](examples/v6__bottle__standing__neck__tripod.jpg)  |
| neck | 親指+人差し指 | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/0% | 0/0/0 → 0/0/0 | 219/120/0/120 = 0% [0-3] (+0; 0) | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/bottle_seed2_single_diffusion__all_5cb45ba.json rank 270 |
| neck | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 211/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| neck | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 480/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| neck | その他 | **未確認** | 探索不足 | 13 (1%) | 0/13 = 0% [0-23] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## pillbottle (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20117/114/1/114 = 1% [0-5] (+0; 1) |   | [画像](examples/v6__pillbottle__lying__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 32 (8%) | 29/32 = 91% [76-97] | 100%/100%/86% | 1/5/17 → 1/10/26 | 612/60/50/60 = 83% [72-91] (+114; 164) | top:22 oblique:6 side:1 ; palm down/thumb level:13 palm sideways/thumb level:9 palm down/thumb down:5 | [画像](examples/v6__pillbottle__lying__body__multi_tip.jpg) 2026-12-09_placements-v6/trials/pillbottle@lying_seed0_full_diffusion__all_ab25541.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 607/60/42/60 = 70% [57-80] (+22; 63) | top:1 ; palm sideways/thumb level:1 | [画像](examples/v6__pillbottle__lying__body__tripod.jpg) 2026-12-09_placements-v6/trials/pillbottle@lying_seed0_full_diffusion__all_ab25541.json rank 132 |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 808/60/39/60 = 65% [52-76] (+6; 38) |   | [画像](examples/v6__pillbottle__lying__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 695/60/50/60 = 83% [72-91] (+1; 49) |   | [画像](examples/v6__pillbottle__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1569/60/11/60 = 18% [11-30] (+13; 22) |   | [画像](examples/v6__pillbottle__lying__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 3 (1%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- (+34; 33) | oblique:1 top:1 ; palm sideways/thumb level:2 | 2026-12-09_placements-v6/trials/pillbottle@lying_seed0_full_diffusion__all_ab25541.json rank 116 |
| body+cap | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+6; 6) |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20789/167/4/167 = 2% [1-6] (+0; 4) |   | [画像](examples/v6__pillbottle__lying__cap__power.jpg)  |
| cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 1237/60/16/60 = 27% [17-39] (+30; 41) | top:1 ; palm sideways/thumb level:1 | [画像](examples/v6__pillbottle__lying__cap__multi_tip.jpg) 2026-12-09_placements-v6/trials/pillbottle@lying_seed0_full_diffusion__all_ab25541.json rank 114 |
| cap | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 1228/60/21/60 = 35% [24-48] (+16; 36) | top:1 ; palm down/thumb level:1 | [画像](examples/v6__pillbottle__lying__cap__tripod.jpg) 2026-12-09_placements-v6/trials/pillbottle@lying_seed0_full_diffusion__all_ab25541.json rank 103 |
| cap | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 892/60/17/60 = 28% [19-41] (+3; 16) |   | [画像](examples/v6__pillbottle__lying__cap__pinch_ti.jpg)  |
| cap | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1017/60/15/60 = 25% [16-37] (+2; 12) |   | [画像](examples/v6__pillbottle__lying__cap__pinch_tm.jpg)  |
| cap | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2667/60/2/60 = 3% [1-11] (+6; 7) |   | [画像](examples/v6__pillbottle__lying__cap__lateral.jpg)  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## pillbottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 2046/60/7/60 = 12% [6-22] (+0; 7) | side:1 oblique:1 ; palm sideways/thumb level:2 | [画像](examples/v6__pillbottle__standing__body__power.jpg) 2026-12-09_base/trials/pillbottle_seed0_single_diffusion__all_5cb45ba.json rank 248 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 692 (29%) | 1143/1162 = 98% [97-99] | 100%/100%/83% | 3/38/300 → 5/53/395 | 234/60/49/60 = 82% [70-89] (+59; 108) | side:1004 oblique:74 top:65 ; palm sideways/thumb level:1033 palm down/thumb level:74 palm sideways/thumb down:26 | [画像](examples/v6__pillbottle__standing__body__multi_tip.jpg) 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 19 (1%) | 3/19 = 16% [6-38] | 33%/100%/0% | 0/0/0 → 0/0/0 | 287/60/44/60 = 73% [61-83] (+13; 57) | top:3 ; palm down/thumb level:3 | [画像](examples/v6__pillbottle__standing__body__tripod.jpg) 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 334 |
| body | 親指+人差し指 | **成立** | 生成 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 222/60/55/60 = 92% [82-96] (+12; 67) |   | [画像](examples/v6__pillbottle__standing__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 374/60/57/60 = 95% [86-98] (+2; 59) |   | [画像](examples/v6__pillbottle__standing__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 453/60/35/60 = 58% [46-70] (+11; 39) |   | [画像](examples/v6__pillbottle__standing__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 12 (0%) | 0/12 = 0% [0-24] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** |  | 17 (1%) | 17/17 = 100% [82-100] | 100%/100%/100% | 0/0/1 → 0/0/2 | 0/0/- (+0; 0) | side:9 oblique:8 ; palm sideways/thumb level:16 palm sideways/thumb down:1 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 159 |
| body+cap | 4-5指つまみ(掌なし) | **成立** |  | 250 (10%) | 263/277 = 95% [92-97] | 96%/100%/100% | 1/3/54 → 1/7/109 | 0/0/- (+12; 11) | side:125 top:112 oblique:26 ; palm sideways/thumb level:126 palm down/thumb level:114 palm sideways/thumb up:10 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 4 |
| body+cap | 3指つまみ | **成立** |  | 49 (2%) | 26/51 = 51% [38-64] | 88%/100%/100% | 0/0/3 → 0/0/9 | 0/0/- (+3; 2) | side:14 top:12 ; palm sideways/thumb level:12 palm down/thumb level:11 palm down/thumb down:2 | 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 130 |
| body+cap | 親指+人差し指 | **成立** | 生成 | 11 (0%) | 0/11 = 0% [0-26] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body+cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 3) |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 3 (0%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/1 | 1182/60/20/60 = 33% [23-46] (+0; 18) | side:1 ; palm sideways/thumb level:1 | [画像](examples/v6__pillbottle__standing__cap__power.jpg) 2026-12-09_base/trials/pillbottle_seed1_full_diffusion__all_5cb45ba.json rank 105 |
| cap | 4-5指つまみ(掌なし) | **成立** |  | 20 (1%) | 18/22 = 82% [61-93] | 94%/100%/100% | 0/0/7 → 0/0/11 | 368/60/27/60 = 45% [33-58] (+4; 29) | side:15 top:2 oblique:1 ; palm sideways/thumb level:15 palm down/thumb level:2 palm down/thumb down:1 | [画像](examples/v6__pillbottle__standing__cap__multi_tip.jpg) 2026-12-09_base/trials/pillbottle_seed0_full_diffusion__all_5cb45ba.json rank 121 |
| cap | 3指つまみ | **成立** | 順位 | 8 (0%) | 2/8 = 25% [7-59] | 100%/100%/100% | 0/0/0 → 0/0/0 | 342/60/25/60 = 42% [30-54] (+14; 37) | side:2 ; palm down/thumb down:1 palm sideways/thumb level:1 | [画像](examples/v6__pillbottle__standing__cap__tripod.jpg) 2026-12-09_base/trials/pillbottle_seed0_single_diffusion__all_5cb45ba.json rank 304 |
| cap | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 251/60/28/60 = 47% [35-59] (+8; 32) |   | [画像](examples/v6__pillbottle__standing__cap__pinch_ti.jpg)  |
| cap | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 238/60/29/60 = 48% [36-61] (+5; 29) |   | [画像](examples/v6__pillbottle__standing__cap__pinch_tm.jpg)  |
| cap | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 445/60/14/60 = 23% [14-35] (+19; 28) |   | [画像](examples/v6__pillbottle__standing__cap__lateral.jpg)  |
| cap | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | その他 | **成立** | 生成 | 72 (3%) | 0/74 = 0% [0-5] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 1) |   |  |

## can (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20376/125/12/125 = 10% [6-16] (+0; 4) |   | [画像](examples/v6__can__lying__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 10 (2%) | 9/10 = 90% [60-98] | 100%/100%/78% | 0/0/3 → 1/5/9 | 989/60/21/60 = 35% [24-48] (+31; 49) | top:7 oblique:2 ; palm down/thumb level:7 palm down/thumb down:1 palm sideways/thumb level:1 | [画像](examples/v6__can__lying__body__multi_tip.jpg) 2026-12-09_placements-v6/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 47 |
| body | 3指つまみ | **成立** | 順位 | 4 (1%) | 2/4 = 50% [15-85] | 100%/50%/100% | 0/0/0 → 0/1/2 | 684/60/36/60 = 60% [47-71] (+44; 75) | side:1 top:1 ; palm down/thumb down:1 palm down/thumb level:1 | [画像](examples/v6__can__lying__body__tripod.jpg) 2026-12-09_placements-v6/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 120 |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 557/60/22/60 = 37% [26-49] (+9; 18) |   | [画像](examples/v6__can__lying__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 801/60/27/60 = 45% [33-58] (+2; 13) |   | [画像](examples/v6__can__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 3) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1348/60/5/60 = 8% [4-18] (+13; 13) |   | [画像](examples/v6__can__lying__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **持ち上げのみ** | 生成 | 3 (1%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+top | 4-5指つまみ(掌なし) | **成立** | 順位 | 8 (2%) | 5/8 = 62% [31-86] | 100%/100%/100% | 0/0/0 → 0/1/5 | 0/0/- (+48; 48) | top:5 ; palm down/thumb level:5 | 2026-12-09_placements-v6/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 137 |
| body+top | 3指つまみ | **成立** | 順位 | 5 (1%) | 4/5 = 80% [38-96] | 100%/100%/100% | 0/0/0 → 0/2/3 | 0/0/- (+15; 15) | top:3 side:1 ; palm down/thumb level:3 palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 148 |
| body+top | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| body+top | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+top | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+6; 4) |   |  |
| top | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/49/1/49 = 2% [0-11] (+0; 1) |   | [画像](examples/v6__can__lying__top__power.jpg)  |
| top | 4-5指つまみ(掌なし) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 814/60/25/60 = 42% [30-54] (+0; 24) |   | [画像](examples/v6__can__lying__top__multi_tip.jpg)  |
| top | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 495/60/25/60 = 42% [30-54] (+0; 23) |   | [画像](examples/v6__can__lying__top__tripod.jpg)  |
| top | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 515/60/17/60 = 28% [19-41] (+0; 14) |   | [画像](examples/v6__can__lying__top__pinch_ti.jpg)  |
| top | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 318/60/29/60 = 48% [36-61] (+0; 25) |   | [画像](examples/v6__can__lying__top__pinch_tm.jpg)  |
| top | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| top | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1011/60/4/60 = 7% [3-16] (+0; 3) |   | [画像](examples/v6__can__lying__top__lateral.jpg)  |
| top | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## can (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 123 (5%) | 211/211 = 100% [98-100] | 100%/100%/99% | 1/10/61 → 2/24/81 | 770/60/28/60 = 47% [35-59] (+1; 27) | side:208 oblique:3 ; palm sideways/thumb level:203 palm sideways/thumb up:5 palm sideways/thumb down:2 | [画像](examples/v6__can__standing__body__power.jpg) 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 375 (16%) | 547/556 = 98% [97-99] | 99%/100%/84% | 3/14/148 → 4/30/287 | 213/60/28/60 = 47% [35-59] (+34; 59) | side:275 top:194 oblique:78 ; palm sideways/thumb level:327 palm down/thumb level:211 palm sideways/thumb up:4 | [画像](examples/v6__can__standing__body__multi_tip.jpg) 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 4 |
| body | 3指つまみ | **成立** |  | 90 (4%) | 82/115 = 71% [62-79] | 84%/100%/63% | 0/0/24 → 0/0/49 | 179/60/36/60 = 60% [47-71] (+29; 63) | top:63 side:18 oblique:1 ; palm down/thumb level:62 palm sideways/thumb level:14 palm sideways/thumb down:5 | [画像](examples/v6__can__standing__body__tripod.jpg) 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 48 |
| body | 親指+人差し指 | **成立** | 生成 | 22 (1%) | 0/33 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 203/60/41/60 = 68% [56-79] (+20; 57) |   | [画像](examples/v6__can__standing__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 222/60/50/60 = 83% [72-91] (+9; 53) |   | [画像](examples/v6__can__standing__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 318/60/8/60 = 13% [7-24] (+15; 18) |   | [画像](examples/v6__can__standing__body__lateral.jpg)  |
| body | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 51 (2%) | 0/65 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+top | 握り込み(掌+親指+3指以上) | **成立** |  | 49 (2%) | 44/51 = 86% [74-93] | 100%/100%/100% | 0/0/15 → 0/1/25 | 0/0/- (+0; 0) | side:36 oblique:8 ; palm sideways/thumb level:34 palm sideways/thumb down:5 palm down/thumb down:4 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 26 |
| body+top | 4-5指つまみ(掌なし) | **成立** |  | 37 (2%) | 28/38 = 74% [58-85] | 96%/100%/100% | 0/0/4 → 0/0/10 | 0/0/- (+0; 0) | top:17 side:10 oblique:1 ; palm down/thumb level:14 palm sideways/thumb level:8 palm sideways/thumb down:5 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 90 |
| body+top | 3指つまみ | **成立** |  | 51 (2%) | 26/52 = 50% [37-63] | 65%/92%/100% | 0/0/10 → 0/0/15 | 0/0/- (+18; 12) | side:18 top:5 oblique:3 ; palm sideways/thumb level:16 palm down/thumb level:5 palm sideways/thumb down:4 | 2026-12-09_base/trials/can_seed0_full_diffusion__all_5cb45ba.json rank 118 |
| body+top | 親指+人差し指 | **成立** | 生成 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 2) |   |  |
| body+top | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+top | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| body+top | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| top | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 1274/60/9/60 = 15% [8-26] (+0; 9) |   | [画像](examples/v6__can__standing__top__power.jpg)  |
| top | 4-5指つまみ(掌なし) | **成立** | 生成 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 620/60/3/60 = 5% [2-14] (+0; 3) |   | [画像](examples/v6__can__standing__top__multi_tip.jpg)  |
| top | 3指つまみ | **成立** | 順位 | 6 (0%) | 2/6 = 33% [10-70] | 50%/100%/0% | 0/0/0 → 0/0/0 | 635/60/3/60 = 5% [2-14] (+1; 3) | side:2 ; palm down/thumb down:2 | [画像](examples/v6__can__standing__top__tripod.jpg) 2026-12-09_base/trials/can_seed0_single_diffusion__all_5cb45ba.json rank 274 |
| top | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 509/60/16/60 = 27% [17-39] (+7; 10) |   | [画像](examples/v6__can__standing__top__pinch_ti.jpg)  |
| top | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 516/60/19/60 = 32% [21-44] (+6; 11) |   | [画像](examples/v6__can__standing__top__pinch_tm.jpg)  |
| top | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| top | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1261/120/0/120 = 0% [0-3] (+3; 1) |   |  |
| top | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| top | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| top | その他 | **未確認** | 探索不足 | 46 (2%) | 0/47 = 0% [0-8] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## flat_cup (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| bottom | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20772/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| bottom | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | その他 | **未確認** | 探索不足 | 6 (0%) | 0/17 = 0% [0-18] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom+rim | 4-5指つまみ(掌なし) | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/0% | 0/0/0 → 0/0/1 | 0/0/- (+0; 0) | oblique:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/flat_cup_seed1_single_diffusion__all_5cb45ba.json rank 317 |
| bottom+rim+wall | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 21886/81/2/81 = 2% [1-9] (+0; 1) |   | [画像](examples/v6__flat_cup__upright__rim__power.jpg)  |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 57 (2%) | 68/74 = 92% [83-96] | 99%/100%/0% | 0/0/3 → 3/19/37 | 3150/60/7/60 = 12% [6-22] (+5; 11) | top:63 oblique:4 side:1 ; palm down/thumb level:66 palm sideways/thumb level:2 | [画像](examples/v6__flat_cup__upright__rim__multi_tip.jpg) 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 167 |
| rim | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 994/120/1/120 = 1% [0-5] (+0; 0) |   | [画像](examples/v6__flat_cup__upright__rim__tripod.jpg)  |
| rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 395/60/5/60 = 8% [4-18] (+0; 1) |   | [画像](examples/v6__flat_cup__upright__rim__pinch_ti.jpg)  |
| rim | 親指+中指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3812/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 930/120/1/120 = 1% [0-5] (+0; 0) |   | [画像](examples/v6__flat_cup__upright__rim__lateral.jpg)  |
| rim | 縁を外から挟む | **成立** | 順位 | 17 (1%) | 3/17 = 18% [6-41] | 67%/0%/0% | 0/0/0 → 0/0/2 | 528/60/2/60 = 3% [1-11] (+46; 41) | side:2 top:1 ; palm down/thumb level:1 palm sideways/thumb level:1 palm down/thumb down:1 | [画像](examples/v6__flat_cup__upright__rim__rim_outside.jpg) 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 335 |
| rim | 引っ掛け(指2本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 10 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | その他 | **未確認** | 探索不足 | 19 (1%) | 0/19 = 0% [0-17] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim+wall | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+8; 6) |   |  |
| rim+wall | 4-5指つまみ(掌なし) | **成立** |  | 19 (1%) | 25/27 = 93% [77-98] | 100%/100%/24% | 0/0/2 → 0/9/14 | 0/0/- (+95; 89) | top:16 side:5 oblique:4 ; palm down/thumb level:16 palm sideways/thumb level:9 | 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 166 |
| rim+wall | 3指つまみ | **成立** |  | 3 (0%) | 3/4 = 75% [30-95] | 100%/33%/33% | 0/0/1 → 0/1/2 | 0/0/- (+2; 1) | side:2 oblique:1 ; palm sideways/thumb level:2 palm down/thumb down:1 | 2026-12-09_base/trials/flat_cup_seed1_single_diffusion__all_5cb45ba.json rank 77 |
| rim+wall | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 3/3 = 100% [44-100] | 33%/0%/0% | 0/0/0 → 0/1/3 | 0/0/- (+28; 7) | side:3 ; palm sideways/thumb level:3 | 2026-12-09_base/trials/flat_cup_seed0_single_diffusion__all_5cb45ba.json rank 141 |
| rim+wall | 親指+中指 | **持ち上げのみ** | 生成 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 0) |   |  |
| rim+wall | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim+wall | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| rim+wall | 縁を外から挟む | **成立** |  | 37 (2%) | 9/38 = 24% [13-39] | 89%/89%/33% | 0/0/1 → 0/3/6 | 0/0/- (+117; 102) | side:8 oblique:1 ; palm sideways/thumb level:8 palm down/thumb down:1 | 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 338 |
| rim+wall | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim+wall | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim+wall | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20686/132/4/132 = 3% [1-8] (+4; 8) |   | [画像](examples/v6__flat_cup__upright__wall__power.jpg)  |
| wall | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 905/60/29/60 = 48% [36-61] (+34; 61) |   | [画像](examples/v6__flat_cup__upright__wall__multi_tip.jpg)  |
| wall | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 609/120/0/120 = 0% [0-3] (+5; 1) | oblique:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/flat_cup_seed2_single_diffusion__all_5cb45ba.json rank 287 |
| wall | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 408/60/13/60 = 22% [13-34] (+29; 26) | side:1 ; palm sideways/thumb level:1 | [画像](examples/v6__flat_cup__upright__wall__pinch_ti.jpg) 2026-12-09_base/trials/flat_cup_seed0_single_diffusion__all_5cb45ba.json rank 339 |
| wall | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 639/60/2/60 = 3% [1-11] (+4; 2) |   | [画像](examples/v6__flat_cup__upright__wall__pinch_tm.jpg)  |
| wall | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2065/120/0/120 = 0% [0-3] (+6; 5) |   |  |
| wall | 縁を外から挟む | **成立** | 順位 | 4 (0%) | 3/4 = 75% [30-95] | 100%/67%/100% | 0/0/0 → 0/0/3 | 405/62/27/62 = 44% [32-56] (+59; 78) | side:1 oblique:1 top:1 ; palm sideways/thumb level:2 palm down/thumb level:1 | [画像](examples/v6__flat_cup__upright__wall__rim_outside.jpg) 2026-12-09_base/trials/flat_cup_seed0_full_diffusion__all_5cb45ba.json rank 325 |
| wall | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | その他 | **未確認** | 探索不足 | 9 (0%) | 0/9 = 0% [0-30] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## flat_cup (upside_down)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| bottom | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21394/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| bottom | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/5/0/5 = 0% [0-43] (+0; 0) |   |  |
| bottom | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/9/0/9 = 0% [0-30] (+0; 0) |   |  |
| bottom | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/13/0/13 = 0% [0-23] (+0; 0) |   |  |
| bottom | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/9/0/9 = 0% [0-30] (+0; 0) |   |  |
| bottom | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/14/0/14 = 0% [0-22] (+0; 0) |   |  |
| bottom | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | その他 | **未確認** | 探索不足 | 8 (2%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40721/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| rim | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22811/62/5/62 = 8% [3-18] (+0; 5) |   | [画像](examples/v6__flat_cup__upside_down__rim__multi_tip.jpg)  |
| rim | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22019/71/0/71 = 0% [0-5] (+0; 0) |   |  |
| rim | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22220/72/0/72 = 0% [0-5] (+0; 0) |   |  |
| rim | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22439/70/0/70 = 0% [0-5] (+0; 0) |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 29762/62/0/62 = 0% [0-6] (+0; 0) |   |  |
| rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/28/2/28 = 7% [2-23] (+0; 2) |   | [画像](examples/v6__flat_cup__upside_down__rim__rim_outside.jpg)  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim+wall | 4-5指つまみ(掌なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+7; 7) | top:1 ; palm down/thumb level:1 | 2026-12-09_placements-v6/trials/flat_cup@upside_down_seed0_full_diffusion__all_ab25541.json rank 239 |
| rim+wall | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+14; 14) |   |  |
| wall | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20543/130/7/130 = 5% [3-11] (+2; 9) |   | [画像](examples/v6__flat_cup__upside_down__wall__power.jpg)  |
| wall | 4-5指つまみ(掌なし) | **成立** | 順位 | 20 (5%) | 20/20 = 100% [84-100] | 100%/100%/40% | 0/0/0 → 0/6/17 | 1451/60/42/60 = 70% [57-80] (+138; 172) | top:15 side:3 oblique:2 ; palm down/thumb level:15 palm sideways/thumb level:4 palm down/thumb down:1 | [画像](examples/v6__flat_cup__upside_down__wall__multi_tip.jpg) 2026-12-09_placements-v6/trials/flat_cup@upside_down_seed0_full_diffusion__all_ab25541.json rank 127 |
| wall | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1105/120/0/120 = 0% [0-3] (+1; 1) |   |  |
| wall | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1332/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| wall | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1179/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| wall | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3088/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| wall | 縁を外から挟む | **成立** | 生成 | 5 (1%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 440/60/55/60 = 92% [82-96] (+581; 609) |   | [画像](examples/v6__flat_cup__upside_down__wall__rim_outside.jpg)  |
| wall | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | その他 | **未確認** | 探索不足 | 5 (1%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## teapot (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/100% | 0/0/0 → 0/0/1 | 21104/121/1/121 = 1% [0-5] (+0; 1) | oblique:1 ; palm down/thumb level:1 | [画像](examples/v6__teapot__upright__body__power.jpg) 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 113 |
| body | 4-5指つまみ(掌なし) | **成立** | 順位 | 17 (1%) | 2/22 = 9% [3-28] | 100%/50%/100% | 0/0/0 → 0/0/0 | 14513/120/0/120 = 0% [0-3] (+0; 0) | top:2 ; palm sideways/thumb up:1 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 284 |
| body | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 11678/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 8157/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 11425/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 17446/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 引っ掛け(指1本) | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 0 (0%) | 2/2 = 100% [34-100] | 100%/50%/50% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/teapot_seed1_single_moe_topandside__all_0c009d1.json rank 5 |
| body | その他 | **未確認** | 探索不足 | 14 (1%) | 0/14 = 0% [0-22] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle | 握り込み(掌+親指+3指以上) | **成立** |  | 11 (0%) | 16/17 = 94% [73-99] | 100%/38%/81% | 0/0/2 → 0/0/3 | 0/0/- (+1; 0) | top:6 oblique:6 side:4 ; palm down/thumb level:9 palm sideways/thumb level:4 palm down/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 35 |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 35 (1%) | 43/53 = 81% [69-89] | 98%/84%/81% | 0/0/11 → 0/0/16 | 0/0/- (+1; 1) | top:24 oblique:11 side:8 ; palm down/thumb level:25 palm sideways/thumb level:11 palm down/thumb down:6 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 42 |
| body+handle | 3指つまみ | **成立** |  | 28 (1%) | 28/33 = 85% [69-93] | 93%/43%/82% | 0/0/7 → 0/0/14 | 0/0/- (+0; 0) | top:17 side:8 oblique:3 ; palm down/thumb level:15 palm sideways/thumb level:7 palm down/thumb down:5 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 189 |
| body+handle | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 50%/50%/100% | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) | side:1 top:1 ; palm sideways/thumb level:2 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 211 |
| body+handle | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle | 引っ掛け(3本以上) | **持ち上げのみ** |  | 0 (0%) | 1/1 = 100% [21-100] | 100%/0%/0% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_single_moe_topandside__all_0c009d1.json rank 27 |
| body+handle | 指と掌で挟む(親指なし) | **成立** |  | 4 (0%) | 5/6 = 83% [44-97] | 100%/40%/80% | 0/0/1 → 0/1/2 | 0/0/- (+0; 0) | side:3 oblique:1 top:1 ; palm down/thumb down:3 palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 19 |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 15 (1%) | 19/22 = 86% [67-95] | 100%/21%/100% | 0/0/4 → 0/1/5 | 0/0/- (+2; 0) | top:13 oblique:5 side:1 ; palm down/thumb level:14 palm down/thumb down:4 palm sideways/thumb level:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 154 |
| body+handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 7 (0%) | 7/10 = 70% [40-89] | 100%/14%/86% | 0/0/1 → 0/0/2 | 0/0/- (+0; 0) | top:5 oblique:1 side:1 ; palm down/thumb level:5 palm sideways/thumb level:2 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 172 |
| body+handle | その他 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle+lid | 握り込み(掌+親指+3指以上) | **成立** |  | 2 (0%) | 3/3 = 100% [44-100] | 100%/67%/100% | 0/0/0 → 0/0/1 | 0/0/- (+0; 0) | top:1 side:1 oblique:1 ; palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 107 |
| body+handle+lid | 4-5指つまみ(掌なし) | **成立** |  | 12 (0%) | 9/14 = 64% [39-84] | 100%/67%/100% | 0/0/3 → 0/0/3 | 0/0/- (+0; 0) | top:6 side:3 ; palm down/thumb level:4 palm sideways/thumb level:3 palm down/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 184 |
| body+handle+lid | 3指つまみ | **成立** |  | 8 (0%) | 6/9 = 67% [35-88] | 83%/50%/100% | 0/0/2 → 0/0/4 | 0/0/- (+3; 2) | top:4 oblique:2 ; palm sideways/thumb up:3 palm down/thumb down:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 69 |
| body+handle+lid | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle+lid | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body+handle+lid | 穴に指+親指(胴や側面を押さえる) | **成立** | 順位 | 4 (0%) | 3/4 = 75% [30-95] | 33%/67%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:3 ; palm sideways/thumb level:1 palm sideways/thumb up:1 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 173 |
| body+lid | 握り込み(掌+親指+3指以上) | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 242 |
| body+lid | 4-5指つまみ(掌なし) | **成立** |  | 30 (1%) | 4/37 = 11% [4-25] | 100%/100%/50% | 0/0/2 → 0/0/2 | 0/0/- (+0; 0) | top:4 ; palm down/thumb level:4 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 62 |
| body+lid | 3指つまみ | **成立** | 順位 | 9 (0%) | 4/9 = 44% [19-73] | 100%/50%/100% | 0/0/0 → 0/0/1 | 0/0/- (+0; 0) | top:3 side:1 ; palm down/thumb level:2 palm sideways/thumb level:2 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 107 |
| body+lid | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 9 (0%) | 0/14 = 0% [0-22] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid+spout | 3指つまみ | **持ち上げのみ** |  | 3 (0%) | 1/4 = 25% [5-70] | 0%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- (+0; 0) | side:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 95 |
| body+lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 握り込み(掌+親指+3指以上) | **成立** |  | 1 (0%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | below:1 ; palm up/thumb up:1 | 2026-12-09_base/trials/teapot_seed2_single_moe_topandside__all_0c009d1.json rank 92 |
| body+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 49 (2%) | 0/88 = 0% [0-4] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 3指つまみ | **成立** |  | 33 (1%) | 10/60 = 17% [9-28] | 30%/90%/100% | 0/0/4 → 0/0/5 | 0/0/- (+0; 0) | side:8 below:2 ; palm sideways/thumb level:5 palm up/thumb up:3 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 37 |
| body+spout | 親指+人差し指 | **未確認** | 探索不足 | 3 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 親指+薬指/小指 | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 2 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 6 (0%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 指と掌で挟む(親指なし) | **持ち上げのみ** |  | 2 (0%) | 2/2 = 100% [34-100] | 0%/100%/100% | 0/1/1 → 1/1/2 | 0/0/- (+0; 0) | below:1 side:1 ; palm up/thumb up:1 palm sideways/thumb level:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 3 |
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 24 (1%) | 27/27 = 100% [88-100] | 93%/74%/89% | 0/0/8 → 0/1/9 | 7768/60/6/60 = 10% [5-20] (+9; 15) | side:18 top:5 oblique:4 ; palm sideways/thumb level:14 palm sideways/thumb up:5 palm down/thumb level:4 | [画像](examples/v6__teapot__upright__handle__power.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 40 |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 61 (3%) | 87/115 = 76% [67-83] | 99%/75%/85% | 0/3/18 → 1/5/33 | 1140/60/4/60 = 7% [3-16] (+9; 11) | top:37 side:35 oblique:15 ; palm sideways/thumb level:42 palm down/thumb level:28 palm sideways/thumb down:8 | [画像](examples/v6__teapot__upright__handle__multi_tip.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 16 |
| handle | 3指つまみ | **成立** |  | 39 (2%) | 38/76 = 50% [39-61] | 92%/55%/84% | 0/0/12 → 0/2/14 | 872/60/2/60 = 3% [1-11] (+66; 34) | side:15 top:14 oblique:8 below:1 ; palm sideways/thumb level:12 palm down/thumb level:11 palm sideways/thumb up:8 | [画像](examples/v6__teapot__upright__handle__tripod.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 49 |
| handle | 親指+人差し指 | **成立** |  | 12 (0%) | 9/23 = 39% [22-59] | 89%/22%/78% | 0/0/4 → 0/0/5 | 1748/120/0/120 = 0% [0-3] (+25; 11) | oblique:5 side:2 top:2 ; palm sideways/thumb level:4 palm down/thumb level:3 palm down/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 118 |
| handle | 親指+中指 | **成立** | 順位 | 4 (0%) | 1/6 = 17% [3-56] | 0%/0%/100% | 0/0/0 → 0/0/0 | 1024/60/2/60 = 3% [1-11] (+6; 4) | oblique:1 ; palm sideways/thumb up:1 | [画像](examples/v6__teapot__upright__handle__pinch_tm.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 148 |
| handle | 親指+薬指/小指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- (+9; 2) | top:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 250 |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/100% | 0/0/0 → 0/0/0 | 2200/120/1/120 = 1% [0-5] (+11; 6) | oblique:1 ; palm down/thumb down:1 | [画像](examples/v6__teapot__upright__handle__lateral.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 150 |
| handle | 引っ掛け(指1本) | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 5918/120/26/120 = 22% [15-30] (+8; 0) |   | [画像](examples/v6__teapot__upright__handle__hook1.jpg)  |
| handle | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21067/120/6/120 = 5% [2-10] (+8; 2) |   | [画像](examples/v6__teapot__upright__handle__hook2.jpg)  |
| handle | 引っ掛け(3本以上) | **成立** | 生成 | 0 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 2) |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** |  | 1 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+14; 5) | top:2 ; palm down/thumb level:2 | 2026-12-09_base/trials/teapot_seed1_single_moe_topandside__all_0c009d1.json rank 9 |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 15 (1%) | 19/24 = 79% [60-91] | 95%/84%/68% | 0/0/4 → 0/0/4 | 4709/60/4/60 = 7% [3-16] (+10; 11) | top:7 side:7 oblique:4 below:1 ; palm down/thumb level:7 palm sideways/thumb level:7 palm sideways/thumb up:3 | [画像](examples/v6__teapot__upright__handle__through_thumb.jpg) 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 99 |
| handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 3 (0%) | 1/4 = 25% [5-70] | 0%/0%/100% | 0/0/1 → 0/0/1 | 3470/60/1/60 = 2% [0-9] (+2; 2) | side:1 ; palm sideways/thumb up:1 | [画像](examples/v6__teapot__upright__handle__through_thumb_top.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 76 |
| handle | その他 | **成立** | 生成 | 19 (1%) | 0/66 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+27; 2) |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   | 取っ手の穴に四指を通す握り込み: 四指の幅 75 mm に対し穴の高さは約 50 mm。入らない |
| handle+lid | 握り込み(掌+親指+3指以上) | **成立** |  | 10 (0%) | 13/13 = 100% [77-100] | 92%/46%/100% | 0/0/6 → 0/1/7 | 0/0/- (+0; 0) | side:8 oblique:5 ; palm sideways/thumb level:10 palm down/thumb down:2 palm sideways/thumb up:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 84 |
| handle+lid | 4-5指つまみ(掌なし) | **成立** |  | 13 (1%) | 9/17 = 53% [31-74] | 100%/78%/89% | 0/0/3 → 0/0/4 | 0/0/- (+5; 2) | top:4 side:4 oblique:1 ; palm sideways/thumb level:4 palm down/thumb level:4 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 34 |
| handle+lid | 3指つまみ | **成立** |  | 21 (1%) | 22/29 = 76% [58-88] | 86%/41%/91% | 0/0/11 → 0/1/13 | 0/0/- (+16; 10) | top:12 oblique:7 side:3 ; palm sideways/thumb level:9 palm down/thumb level:8 palm sideways/thumb up:3 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 27 |
| handle+lid | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 50%/100%/50% | 0/0/0 → 0/0/0 | 0/0/- (+4; 3) | side:2 ; palm down/thumb down:1 palm sideways/thumb up:1 | 2026-12-09_base/trials/teapot_seed1_full_diffusion__all_5cb45ba.json rank 193 |
| handle+lid | 親指+薬指/小指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) | oblique:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 176 |
| handle+lid | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 3) |   |  |
| handle+lid | 引っ掛け(指2本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| handle+lid | 指と掌で挟む(親指なし) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| handle+lid | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 8 (0%) | 6/10 = 60% [31-83] | 100%/67%/67% | 0/0/2 → 0/0/2 | 0/0/- (+4; 3) | oblique:3 side:2 top:1 ; palm down/thumb down:3 palm sideways/thumb level:2 palm down/thumb level:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 146 |
| handle+lid | その他 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 1) |   |  |
| lid | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/41/1/41 = 2% [0-13] (+0; 1) |   | [画像](examples/v6__teapot__upright__lid__power.jpg)  |
| lid | 4-5指つまみ(掌なし) | **成立** | 順位 | 11 (0%) | 2/15 = 13% [4-38] | 100%/50%/50% | 0/0/0 → 0/0/0 | 2947/120/1/120 = 1% [0-5] (+0; 1) | top:2 ; palm sideways/thumb level:1 palm down/thumb level:1 | [画像](examples/v6__teapot__upright__lid__multi_tip.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 165 |
| lid | 3指つまみ | **成立** | 生成 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 2285/120/3/120 = 2% [1-7] (+1; 2) |   | [画像](examples/v6__teapot__upright__lid__tripod.jpg)  |
| lid | 親指+人差し指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 1894/120/0/120 = 0% [0-3] (+2; 2) |   |  |
| lid | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1866/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3069/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 引っ掛け(指2本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| lid | その他 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 19 (1%) | 0/21 = 0% [0-15] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 3指つまみ | **持ち上げのみ** |  | 11 (0%) | 5/17 = 29% [13-53] | 20%/60%/80% | 0/0/2 → 0/1/2 | 0/0/- (+0; 0) | side:5 ; palm down/thumb down:3 palm sideways/thumb down:2 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 59 |
| lid+spout | 親指+人差し指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 指と掌で挟む(親指なし) | **持ち上げのみ** |  | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/100% | 0/0/1 → 0/0/1 | 0/0/- (+0; 0) | side:1 ; palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 64 |
| spout | 握り込み(掌+親指+3指以上) | **成立** |  | 10 (0%) | 8/13 = 62% [36-82] | 100%/100%/75% | 0/0/3 → 0/1/3 | 10641/60/2/60 = 3% [1-11] (+0; 2) | side:6 below:2 ; palm down/thumb down:5 palm sideways/thumb level:2 palm sideways/thumb down:1 | [画像](examples/v6__teapot__upright__spout__power.jpg) 2026-12-09_base/trials/teapot_seed1_single_diffusion__all_5cb45ba.json rank 17 |
| spout | 4-5指つまみ(掌なし) | **成立** |  | 67 (3%) | 6/94 = 6% [3-13] | 33%/83%/83% | 0/0/2 → 0/0/2 | 2937/120/0/120 = 0% [0-3] (+1; 0) | oblique:4 side:2 ; palm sideways/thumb up:5 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 64 |
| spout | 3指つまみ | **成立** |  | 131 (5%) | 28/173 = 16% [11-22] | 36%/89%/89% | 1/5/13 → 1/5/15 | 817/60/1/60 = 2% [0-9] (+3; 1) | side:20 oblique:4 below:2 top:2 ; palm down/thumb down:11 palm sideways/thumb level:7 palm down/thumb level:3 | [画像](examples/v6__teapot__upright__spout__tripod.jpg) 2026-12-09_base/trials/teapot_seed0_full_diffusion__all_5cb45ba.json rank 108 |
| spout | 親指+人差し指 | **未確認** | 探索不足 | 44 (2%) | 0/59 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 1610/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| spout | 親指+中指 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 1644/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| spout | 親指+薬指/小指 | **未確認** | 探索不足 | 3 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| spout | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** |  | 12 (0%) | 4/16 = 25% [10-49] | 0%/50%/100% | 0/0/1 → 0/0/2 | 3122/120/0/120 = 0% [0-3] (+0; 0) | side:4 ; palm sideways/thumb up:2 palm up/thumb up:1 palm down/thumb down:1 | 2026-12-09_base/trials/teapot_seed0_single_diffusion__all_5cb45ba.json rank 24 |
| spout | 引っ掛け(指1本) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| spout | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| spout | その他 | **未確認** | 探索不足 | 50 (2%) | 0/78 = 0% [0-5] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_screw_short (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40096/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20635/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20266/79/0/79 = 0% [0-5] (+0; 0) |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20361/167/0/167 = 0% [0-2] (+0; 0) |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20286/102/0/102 = 0% [0-4] (+0; 0) |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21791/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | その他 | **未確認** | 探索不足 | 8 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40075/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20749/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20391/82/0/82 = 0% [0-4] (+0; 0) |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20409/167/0/167 = 0% [0-2] (+0; 0) |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20349/96/0/96 = 0% [0-4] (+0; 0) |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22201/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **未確認** | 探索不足 | 3 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_screw_short (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 41204/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 23513/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 19214/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 13037/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21187/67/0/67 = 0% [0-5] (+0; 0) |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21785/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | その他 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40307/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22011/62/0/62 = 0% [0-6] (+0; 0) |   |  |
| shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5282/120/0/120 = 0% [0-3] (+2; 2) |   |  |
| shaft | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3584/60/1/60 = 2% [0-9] (+42; 35) |   | [画像](examples/v6__stemfie_screw_short__standing__shaft__pinch_ti.jpg)  |
| shaft | 親指+中指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20865/120/0/120 = 0% [0-3] (+2; 0) |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 16169/120/1/120 = 1% [0-5] (+21; 18) |   | [画像](examples/v6__stemfie_screw_short__standing__shaft__lateral.jpg)  |
| shaft | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+30; 30) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **未確認** | 探索不足 | 7 (2%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_screw_long (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40132/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20592/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20202/72/0/72 = 0% [0-5] (+0; 0) |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20384/158/0/158 = 0% [0-2] (+0; 0) |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20274/93/0/93 = 0% [0-4] (+0; 0) |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22038/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40080/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20824/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20395/66/0/66 = 0% [0-6] (+0; 0) |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20830/239/0/239 = 0% [0-2] (+0; 0) |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20349/87/0/87 = 0% [0-4] (+0; 0) |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22300/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **未確認** | 探索不足 | 9 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_screw_long (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (-) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_nut (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20068/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20319/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20153/64/0/64 = 0% [0-6] (+0; 0) |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 15174/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 13587/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 23605/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 6 (0%) | 0/19 = 0% [0-17] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_washer (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20064/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20752/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20397/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20257/87/0/87 = 0% [0-4] (+0; 0) |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20385/83/0/83 = 0% [0-4] (+0; 0) |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 25293/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 9 (0%) | 0/19 = 0% [0-17] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_beam (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| end | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40527/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| end | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 8287/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| end | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1780/120/1/120 = 1% [0-5] (+0; 0) |   | [画像](examples/v6__stemfie_beam__lying__end__tripod.jpg)  |
| end | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1650/120/3/120 = 2% [1-7] (+14; 11) |   | [画像](examples/v6__stemfie_beam__lying__end__pinch_ti.jpg)  |
| end | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1899/60/3/60 = 5% [2-14] (+9; 5) |   | [画像](examples/v6__stemfie_beam__lying__end__pinch_tm.jpg)  |
| end | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| end | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20889/112/0/112 = 0% [0-3] (+0; 0) |   |  |
| end | 引っ掛け(指1本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| end | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| end+middle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 4) |   |  |
| end+middle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 2) |   |  |
| middle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40827/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| middle | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 11122/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| middle | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3131/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| middle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2010/120/2/120 = 2% [0-6] (+14; 13) |   | [画像](examples/v6__stemfie_beam__lying__middle__pinch_ti.jpg)  |
| middle | 親指+中指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2460/120/1/120 = 1% [0-5] (+1; 0) |   | [画像](examples/v6__stemfie_beam__lying__middle__pinch_tm.jpg)  |
| middle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21365/86/0/86 = 0% [0-4] (+4; 2) |   |  |
| middle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | その他 | **未確認** | 探索不足 | 16 (1%) | 0/37 = 0% [0-9] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_peg_round (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40111/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 10070/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2819/120/1/120 = 1% [0-5] (+2; 2) |   | [画像](examples/v6__nist_peg_round__lying__body__tripod.jpg)  |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1479/60/18/60 = 30% [20-43] (+18; 33) |   | [画像](examples/v6__nist_peg_round__lying__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 1860/60/14/60 = 23% [14-35] (+29; 38) |   | [画像](examples/v6__nist_peg_round__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+8; 6) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/29/2/29 = 7% [2-22] (+5; 6) |   | [画像](examples/v6__nist_peg_round__lying__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 27 (1%) | 0/38 = 0% [0-9] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_peg_square (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40269/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 9632/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2418/120/1/120 = 1% [0-5] (+0; 0) |   | [画像](examples/v6__nist_peg_square__lying__body__tripod.jpg)  |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 864/60/5/60 = 8% [4-18] (+3; 7) |   | [画像](examples/v6__nist_peg_square__lying__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1912/60/1/60 = 2% [0-9] (+1; 1) |   | [画像](examples/v6__nist_peg_square__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20751/76/0/76 = 0% [0-5] (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 10 (0%) | 0/43 = 0% [0-8] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_bolt_m16 (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40205/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3157/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| head | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1278/60/2/60 = 3% [1-11] (+4; 3) |   | [画像](examples/v6__nist_bolt_m16__lying__head__tripod.jpg)  |
| head | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1126/60/12/60 = 20% [12-32] (+8; 16) |   | [画像](examples/v6__nist_bolt_m16__lying__head__pinch_ti.jpg)  |
| head | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1247/60/14/60 = 23% [14-35] (+2; 14) |   | [画像](examples/v6__nist_bolt_m16__lying__head__pinch_tm.jpg)  |
| head | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5209/60/2/60 = 3% [1-11] (+2; 2) |   | [画像](examples/v6__nist_bolt_m16__lying__head__lateral.jpg)  |
| head | 引っ掛け(指1本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | その他 | **未確認** | 探索不足 | 4 (1%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head+shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+16; 9) |   |  |
| head+shaft | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 0/0/- (+16; 14) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/nist_bolt_m16@lying_seed0_full_diffusion__all_ab25541.json rank 164 |
| head+shaft | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+48; 39) |   |  |
| head+shaft | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+22; 19) |   |  |
| head+shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 8) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40190/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3336/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1778/60/4/60 = 7% [3-16] (+0; 3) |   | [画像](examples/v6__nist_bolt_m16__lying__shaft__tripod.jpg)  |
| shaft | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 887/60/18/60 = 30% [20-43] (+3; 20) |   | [画像](examples/v6__nist_bolt_m16__lying__shaft__pinch_ti.jpg)  |
| shaft | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1298/60/17/60 = 28% [19-41] (+0; 16) |   | [画像](examples/v6__nist_bolt_m16__lying__shaft__pinch_tm.jpg)  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 14040/120/2/120 = 2% [0-6] (+2; 4) |   | [画像](examples/v6__nist_bolt_m16__lying__shaft__lateral.jpg)  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **未確認** | 探索不足 | 8 (2%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_bolt_m16 (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40134/64/0/64 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1962/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| head | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 669/60/3/60 = 5% [2-14] (+0; 3) |   | [画像](examples/v6__nist_bolt_m16__standing__head__tripod.jpg)  |
| head | 親指+人差し指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 431/60/15/60 = 25% [16-37] (+6; 16) |   | [画像](examples/v6__nist_bolt_m16__standing__head__pinch_ti.jpg)  |
| head | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 629/120/2/120 = 2% [0-6] (+2; 2) |   | [画像](examples/v6__nist_bolt_m16__standing__head__pinch_tm.jpg)  |
| head | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 10979/60/7/60 = 12% [6-22] (+3; 4) |   | [画像](examples/v6__nist_bolt_m16__standing__head__lateral.jpg)  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | その他 | **未確認** | 探索不足 | 34 (1%) | 0/35 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head+shaft | 3指つまみ | **成立** |  | 12 (0%) | 15/16 = 94% [72-99] | 100%/100%/100% | 1/1/6 → 1/5/11 | 0/0/- (+42; 39) | side:15 ; palm sideways/thumb level:15 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 0 |
| head+shaft | 親指+人差し指 | **成立** | 順位 | 8 (0%) | 4/8 = 50% [22-78] | 50%/100%/100% | 0/0/0 → 0/0/4 | 0/0/- (+33; 20) | top:2 side:2 ; palm down/thumb level:2 palm sideways/thumb level:2 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 161 |
| head+shaft | 親指+中指 | **成立** | 順位 | 3 (0%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+14; 10) | top:1 ; palm down/thumb level:1 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 232 |
| head+shaft | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 6) |   |  |
| head+shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 4) |   |  |
| head+shaft | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+32; 30) |   |  |
| head+shaft | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 26672/180/11/180 = 6% [3-11] (+0; 9) |   | [画像](examples/v6__nist_bolt_m16__standing__shaft__power.jpg)  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 398/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| shaft | 3指つまみ | **成立** |  | 50 (2%) | 67/68 = 99% [92-100] | 97%/100%/84% | 0/1/20 → 4/22/49 | 364/120/1/120 = 1% [0-5] (+3; 3) | side:63 top:3 oblique:1 ; palm sideways/thumb level:64 palm down/thumb level:3 | [画像](examples/v6__nist_bolt_m16__standing__shaft__tripod.jpg) 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 12 |
| shaft | 親指+人差し指 | **成立** |  | 22 (1%) | 22/24 = 92% [74-98] | 95%/100%/100% | 0/0/2 → 1/2/20 | 421/146/19/146 = 13% [8-19] (+70; 77) | side:17 top:5 ; palm sideways/thumb level:16 palm down/thumb level:5 palm sideways/thumb down:1 | [画像](examples/v6__nist_bolt_m16__standing__shaft__pinch_ti.jpg) 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 180 |
| shaft | 親指+中指 | **成立** | 順位 | 9 (0%) | 3/9 = 33% [12-65] | 67%/100%/100% | 0/0/0 → 0/0/3 | 239/60/9/60 = 15% [8-26] (+37; 33) | top:3 ; palm down/thumb level:3 | [画像](examples/v6__nist_bolt_m16__standing__shaft__pinch_tm.jpg) 2026-12-09_base/trials/nist_bolt_m16_seed1_full_diffusion__all_5cb45ba.json rank 132 |
| shaft | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+20; 17) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** |  | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/1 → 0/1/2 | 987/60/9/60 = 15% [8-26] (+12; 19) | side:2 ; palm sideways/thumb level:2 | [画像](examples/v6__nist_bolt_m16__standing__shaft__lateral.jpg) 2026-12-09_base/trials/nist_bolt_m16_seed2_full_diffusion__all_5cb45ba.json rank 319 |
| shaft | 引っ掛け(指1本) | **未確認** | 探索不足 | 26 (1%) | 0/28 = 0% [0-12] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **成立** |  | 5 (0%) | 3/7 = 43% [16-75] | 33%/100%/100% | 0/0/1 → 0/1/2 | 0/0/- (+8; 6) | side:3 ; palm sideways/thumb level:3 | 2026-12-09_base/trials/nist_bolt_m16_seed0_full_diffusion__all_5cb45ba.json rank 69 |
| shaft | その他 | **未確認** | 探索不足 | 220 (9%) | 0/238 = 0% [0-2] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_nut_m16 (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40503/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4903/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1110/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 739/60/10/60 = 17% [9-28] (+21; 17) |   | [画像](examples/v6__nist_nut_m16__flat__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1022/60/2/60 = 3% [1-11] (+1; 2) |   | [画像](examples/v6__nist_nut_m16__flat__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20889/115/3/115 = 3% [1-7] (+5; 6) |   | [画像](examples/v6__nist_nut_m16__flat__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 32 (1%) | 0/46 = 0% [0-8] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_gear_medium (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40416/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1982/60/2/60 = 3% [1-11] (+0; 1) |   | [画像](examples/v6__nist_gear_medium__flat__body__multi_tip.jpg)  |
| body | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 899/60/6/60 = 10% [5-20] (+19; 20) | side:1 ; palm sideways/thumb level:1 | [画像](examples/v6__nist_gear_medium__flat__body__tripod.jpg) 2026-12-09_base/trials/nist_gear_medium_seed2_full_diffusion__all_5cb45ba.json rank 315 |
| body | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 628/60/15/60 = 25% [16-37] (+13; 26) | side:1 ; palm sideways/thumb level:1 | [画像](examples/v6__nist_gear_medium__flat__body__pinch_ti.jpg) 2026-12-09_base/trials/nist_gear_medium_seed2_single_diffusion__all_5cb45ba.json rank 338 |
| body | 親指+中指 | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 654/60/17/60 = 28% [19-41] (+6; 22) |   | [画像](examples/v6__nist_gear_medium__flat__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 7) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 7630/60/3/60 = 5% [2-14] (+6; 7) |   | [画像](examples/v6__nist_gear_medium__flat__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 74 (3%) | 0/74 = 0% [0-5] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## screwdriver (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 33682/120/3/120 = 2% [1-7] (+0; 3) |   | [画像](examples/v6__screwdriver__lying__handle__power.jpg)  |
| handle | 4-5指つまみ(掌なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 1702/60/3/60 = 5% [2-14] (+2; 5) | oblique:1 ; palm down/thumb level:1 | [画像](examples/v6__screwdriver__lying__handle__multi_tip.jpg) 2026-12-09_base/trials/screwdriver_seed0_single_diffusion__all_5cb45ba.json rank 169 |
| handle | 3指つまみ | **成立** | 順位 | 5 (0%) | 5/5 = 100% [57-100] | 100%/80%/100% | 0/0/0 → 0/3/5 | 1095/60/7/60 = 12% [6-22] (+20; 19) | oblique:5 ; palm sideways/thumb level:3 palm down/thumb level:2 | [画像](examples/v6__screwdriver__lying__handle__tripod.jpg) 2026-12-09_base/trials/screwdriver_seed0_full_diffusion__all_5cb45ba.json rank 172 |
| handle | 親指+人差し指 | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/2 | 621/60/28/60 = 47% [35-59] (+36; 60) | side:2 ; palm sideways/thumb level:2 | [画像](examples/v6__screwdriver__lying__handle__pinch_ti.jpg) 2026-12-09_base/trials/screwdriver_seed0_full_diffusion__all_5cb45ba.json rank 325 |
| handle | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 788/60/29/60 = 48% [36-61] (+6; 33) |   | [画像](examples/v6__screwdriver__lying__handle__pinch_tm.jpg)  |
| handle | 親指+薬指/小指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 4) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5266/60/4/60 = 7% [3-16] (+15; 18) |   | [画像](examples/v6__screwdriver__lying__handle__lateral.jpg)  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | その他 | **持ち上げのみ** | 生成 | 41 (2%) | 0/104 = 0% [0-4] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| handle+shaft | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| handle+shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| handle+shaft | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 41975/80/0/80 = 0% [0-5] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4605/120/0/120 = 0% [0-3] (+1; 1) |   |  |
| shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2450/120/1/120 = 1% [0-5] (+6; 1) |   | [画像](examples/v6__screwdriver__lying__shaft__tripod.jpg)  |
| shaft | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 1892/120/0/120 = 0% [0-3] (+17; 6) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_base/trials/screwdriver_seed2_single_diffusion__all_5cb45ba.json rank 394 |
| shaft | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2081/60/2/60 = 3% [1-11] (+0; 1) |   | [画像](examples/v6__screwdriver__lying__shaft__pinch_tm.jpg)  |
| shaft | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 6290/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **未確認** | 探索不足 | 10 (0%) | 0/10 = 0% [0-28] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## screwdriver (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 77 (19%) | 77/77 = 100% [95-100] | 100%/100%/100% | 1/7/56 → 1/9/73 | 686/120/98/120 = 82% [74-88] (+2; 100) | side:73 oblique:3 top:1 ; palm sideways/thumb level:71 palm sideways/thumb up:3 palm sideways/thumb down:2 | [画像](examples/v6__screwdriver__standing__handle__power.jpg) 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 0 |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 5 (1%) | 5/5 = 100% [57-100] | 100%/100%/100% | 0/0/1 → 0/0/2 | 401/120/0/120 = 0% [0-3] (+1; 1) | oblique:2 side:2 top:1 ; palm sideways/thumb level:3 palm down/thumb level:1 palm down/thumb down:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 79 |
| handle | 3指つまみ | **成立** |  | 14 (4%) | 13/14 = 93% [69-99] | 100%/100%/92% | 0/0/2 → 0/0/6 | 211/60/5/60 = 8% [4-18] (+43; 43) | side:6 oblique:3 top:3 below:1 ; palm sideways/thumb level:9 palm down/thumb level:3 palm sideways/thumb down:1 | [画像](examples/v6__screwdriver__standing__handle__tripod.jpg) 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 65 |
| handle | 親指+人差し指 | **成立** | 順位 | 4 (1%) | 3/4 = 75% [30-95] | 100%/100%/100% | 0/0/0 → 0/0/0 | 320/80/48/80 = 60% [49-70] (+66; 111) | side:2 oblique:1 ; palm up/thumb up:2 palm sideways/thumb level:1 | [画像](examples/v6__screwdriver__standing__handle__pinch_ti.jpg) 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 124 |
| handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 248/60/36/60 = 60% [47-71] (+10; 43) |   | [画像](examples/v6__screwdriver__standing__handle__pinch_tm.jpg)  |
| handle | 親指+薬指/小指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+17; 16) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 194 |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 251/60/19/60 = 32% [21-44] (+22; 39) |   | [画像](examples/v6__screwdriver__standing__handle__lateral.jpg)  |
| handle | 指と掌で挟む(親指なし) | **成立** |  | 4 (1%) | 4/4 = 100% [51-100] | 100%/100%/50% | 0/0/2 → 0/1/3 | 0/0/- (+1; 1) | side:4 ; palm sideways/thumb level:4 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 13 |
| handle | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle+shaft | 握り込み(掌+親指+3指以上) | **成立** |  | 9 (2%) | 9/9 = 100% [70-100] | 100%/100%/100% | 0/0/2 → 0/0/5 | 0/0/- (+1; 1) | side:8 oblique:1 ; palm sideways/thumb down:4 palm sideways/thumb level:3 palm down/thumb level:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 62 |
| handle+shaft | 3指つまみ | **成立** |  | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- (+8; 5) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 73 |
| handle+shaft | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 3) |   |  |
| handle+shaft | 親指+中指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+1; 1) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 121 |
| handle+shaft | 親指+薬指/小指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+4; 3) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 101 |
| handle+shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:1 ; palm up/thumb up:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 294 |
| handle+shaft | 指と掌で挟む(親指なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+1; 1) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 104 |
| handle+shaft | その他 | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 201 |
| shaft | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 335/60/6/60 = 10% [5-20] (+1; 7) |   | [画像](examples/v6__screwdriver__standing__shaft__power.jpg)  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 399/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| shaft | 3指つまみ | **成立** | 順位 | 11 (3%) | 7/11 = 64% [35-85] | 100%/86%/100% | 0/0/0 → 0/0/0 | 379/120/3/120 = 2% [1-7] (+27; 28) | top:6 side:1 ; palm down/thumb level:6 palm down/thumb down:1 | [画像](examples/v6__screwdriver__standing__shaft__tripod.jpg) 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 346 |
| shaft | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 127/60/4/60 = 7% [3-16] (+60; 51) | top:1 ; palm down/thumb level:1 | [画像](examples/v6__screwdriver__standing__shaft__pinch_ti.jpg) 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 396 |
| shaft | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 200/60/1/60 = 2% [0-9] (+14; 13) |   | [画像](examples/v6__screwdriver__standing__shaft__pinch_tm.jpg)  |
| shaft | 親指+薬指/小指 | **持ち上げのみ** | 順位 | 4 (1%) | 2/4 = 50% [15-85] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) | side:2 ; palm sideways/thumb level:1 palm down/thumb down:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 184 |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 5 (1%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 85/60/3/60 = 5% [2-14] (+9; 6) |   | [画像](examples/v6__screwdriver__standing__shaft__lateral.jpg)  |
| shaft | 引っ掛け(指1本) | **未確認** | 探索不足 | 7 (2%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 引っ掛け(指2本) | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| shaft | 指と掌で挟む(親指なし) | **成立** | 順位 | 13 (3%) | 10/13 = 77% [50-92] | 90%/90%/100% | 0/0/0 → 0/0/0 | 0/0/- (+41; 29) | side:9 oblique:1 ; palm sideways/thumb level:6 palm down/thumb down:2 palm sideways/thumb down:1 | 2026-12-09_placements-v6/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 189 |
| shaft | その他 | **成立** | 生成 | 28 (7%) | 0/28 = 0% [0-12] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 1) |   |  |

## stemfie_brace (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| end | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| end | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/0/- (+0; 0) |   |  |
| end | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/7/0/7 = 0% [0-35] (+0; 0) |   |  |
| end | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 16279/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| end | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 13208/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| end | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| end | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/0/- (+0; 0) |   |  |
| end | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| middle | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/0/- (+0; 0) |   |  |
| middle | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/1/0/1 = 0% [0-79] (+0; 0) |   |  |
| middle | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 16512/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| middle | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 19707/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| middle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/0/- (+0; 0) |   |  |
| middle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | その他 | **未確認** | 探索不足 | 7 (0%) | 0/7 = 0% [0-35] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## 持ち上げのみ (揺すりで落ちる、または 30° 以上傾く)

| 物体 (置き方) | 部位 | 型 | 生成候補の保持率 | 探索の保持率 |
|---|---|---|---|---|
| mug (lying) | body+handle | 親指+人差し指 | - | - (+2) |
| mug (lying) | body+handle | 親指+中指 | - | - (+1) |
| mug (lying) | body+rim | 引っ掛け(指2本) | - | - (+1) |
| mug (lying) | handle | 親指+人差し指 | - | 3/120 = 2% [1-7] (+2) |
| mug (lying) | handle | 引っ掛け(指2本) | - | 0/8 = 0% [0-32] (+1) |
| mug (lying) | handle | 穴に指+親指(胴や側面を押さえる) | - | 0/120 = 0% [0-3] (+1) |
| mug (lying) | rim | 横つまみ(親指腹と人差し指の側面) | - | 0/120 = 0% [0-3] (+2) |
| mug (upright) | body+handle | その他 | 0/1 = 0% [0-79] | - (+1) |
| mug (upright) | body+handle+rim | 親指+人差し指 | 1/1 = 100% [21-100] | - (+0) |
| mug (upright) | body+rim | 親指+中指 | 1/2 = 50% [9-91] | - (+0) |
| mug (upright) | body+rim | 横つまみ(親指腹と人差し指の側面) | - | - (+1) |
| mug (upright) | handle | 横つまみ(親指腹と人差し指の側面) | - | 2/120 = 2% [0-6] (+5) |
| mug (upright) | handle | 引っ掛け(指1本) | 0/1 = 0% [0-79] | 7/125 = 6% [3-11] (+1) |
| mug (upright) | handle | その他 | 0/6 = 0% [0-39] | - (+4) |
| mug (upright) | rim | 3指つまみ | - | 3/120 = 2% [1-7] (+0) |
| mug (upright) | rim | 親指+人差し指 | - | 2/120 = 2% [0-6] (+0) |
| mug (upside_down) | body+handle | 穴に指+親指で取っ手を上から押さえる | 1/1 = 100% [21-100] | - (+1) |
| mug (upside_down) | handle | 親指+薬指/小指 | 0/1 = 0% [0-79] | - (+2) |
| mug (upside_down) | handle | 引っ掛け(指1本) | - | 0/120 = 0% [0-3] (+1) |
| mug (upside_down) | handle | 穴に指+親指で取っ手を上から押さえる | - | 1/120 = 1% [0-5] (+1) |
| mug (upside_down) | handle+rim | 穴に指+親指(胴や側面を押さえる) | - | - (+1) |
| bottle (lying) | body | 親指+人差し指 | 0/1 = 0% [0-79] | 0/120 = 0% [0-3] (+2) |
| bottle (lying) | body+cap+neck | 4-5指つまみ(掌なし) | - | - (+1) |
| bottle (lying) | cap | 4-5指つまみ(掌なし) | - | 0/120 = 0% [0-3] (+1) |
| bottle (lying) | cap | 3指つまみ | - | 0/120 = 0% [0-3] (+1) |
| bottle (lying) | cap+neck | 3指つまみ | 0/1 = 0% [0-79] | - (+1) |
| bottle (lying) | neck | 4-5指つまみ(掌なし) | - | 2/120 = 2% [0-6] (+0) |
| bottle (standing) | body | 親指+薬指/小指 | 0/1 = 0% [0-79] | - (+1) |
| bottle (standing) | body+cap | 親指+中指 | - | - (+1) |
| bottle (standing) | body+cap | 親指+薬指/小指 | - | - (+1) |
| bottle (standing) | body+cap | 横つまみ(親指腹と人差し指の側面) | - | - (+5) |
| bottle (standing) | body+cap+neck | 親指+人差し指 | 1/1 = 100% [21-100] | - (+0) |
| bottle (standing) | body+neck | 親指+人差し指 | 1/1 = 100% [21-100] | - (+0) |
| bottle (standing) | cap | 親指+薬指/小指 | - | - (+2) |
| bottle (standing) | neck | 3指つまみ | - | 9/120 = 8% [4-14] (+0) |
| bottle (standing) | neck | 親指+人差し指 | 1/1 = 100% [21-100] | 0/120 = 0% [0-3] (+0) |
| pillbottle (lying) | cap | 親指+薬指/小指 | - | - (+1) |
| can (lying) | body | その他 | 0/3 = 0% [0-56] | - (+1) |
| flat_cup (upright) | bottom+rim | 4-5指つまみ(掌なし) | 1/1 = 100% [21-100] | - (+0) |
| flat_cup (upright) | rim | 3指つまみ | - | 1/120 = 1% [0-5] (+0) |
| flat_cup (upright) | rim | 親指+中指 | - | 0/120 = 0% [0-3] (+1) |
| flat_cup (upright) | rim | 横つまみ(親指腹と人差し指の側面) | - | 1/120 = 1% [0-5] (+0) |
| flat_cup (upright) | rim+wall | 親指+中指 | 0/3 = 0% [0-56] | - (+4) |
| flat_cup (upright) | rim+wall | 横つまみ(親指腹と人差し指の側面) | - | - (+1) |
| teapot (upright) | body+handle | 親指+薬指/小指 | 0/4 = 0% [0-49] | - (+1) |
| teapot (upright) | body+handle | 引っ掛け(3本以上) | 1/1 = 100% [21-100] | - (+0) |
| teapot (upright) | body+handle | その他 | - | - (+1) |
| teapot (upright) | body+lid | 握り込み(掌+親指+3指以上) | 1/1 = 100% [21-100] | - (+0) |
| teapot (upright) | body+lid+spout | 3指つまみ | 1/4 = 25% [5-70] | - (+0) |
| teapot (upright) | body+spout | 指と掌で挟む(親指なし) | 2/2 = 100% [34-100] | - (+0) |
| teapot (upright) | handle | 引っ掛け(指1本) | 0/1 = 0% [0-79] | 26/120 = 22% [15-30] (+8) |
| teapot (upright) | handle+lid | 引っ掛け(指2本) | - | - (+1) |
| teapot (upright) | handle+lid | 指と掌で挟む(親指なし) | - | - (+1) |
| teapot (upright) | lid+spout | 3指つまみ | 5/17 = 29% [13-53] | - (+0) |
| teapot (upright) | lid+spout | 指と掌で挟む(親指なし) | 1/2 = 50% [9-91] | - (+0) |
| teapot (upright) | spout | 横つまみ(親指腹と人差し指の側面) | 4/16 = 25% [10-49] | 0/120 = 0% [0-3] (+0) |
| stemfie_screw_short (standing) | shaft | 親指+中指 | - | 0/120 = 0% [0-3] (+2) |
| stemfie_beam (lying) | end | 3指つまみ | - | 1/120 = 1% [0-5] (+0) |
| stemfie_beam (lying) | middle | 親指+中指 | - | 1/120 = 1% [0-5] (+1) |
| nist_peg_square (lying) | body | 3指つまみ | - | 1/120 = 1% [0-5] (+0) |
| nist_nut_m16 (flat) | body | 3指つまみ | - | 0/120 = 0% [0-3] (+1) |
| nist_nut_m16 (flat) | body | 親指+薬指/小指 | - | - (+1) |
| screwdriver (lying) | handle | その他 | 0/104 = 0% [0-4] | - (+1) |
| screwdriver (lying) | shaft | 親指+薬指/小指 | - | - (+1) |
| screwdriver (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | - | 0/120 = 0% [0-3] (+1) |
| screwdriver (standing) | handle+shaft | その他 | 1/1 = 100% [21-100] | - (+0) |
| screwdriver (standing) | shaft | 親指+薬指/小指 | 2/4 = 50% [15-85] | - (+1) |

## 足りない持ち方の一覧 (原因別)

| 原因 | 物体 (置き方) | 部位 | 型 | 根拠 |
|---|---|---|---|---|
| 手の機構 | mug (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅は 75 mm (指腹の間隔 58.2 mm + 指の太さ 17 mm)、穴は約 28 x 43 mm (objects.yaml handle_hole と取っ手の断面の実測)。入らない |
| 手の機構 | teapot (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅 75 mm に対し穴の高さは約 50 mm。入らない |
| 順位 | mug (lying) | body+rim | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (lying) | body+rim | 縁を外から挟む | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | body+handle | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | body+handle+rim | 3指つまみ | 生成候補で成功 2/8 = 25% [7-59]、上位100(確信度)に 0 |
| 順位 | mug (upright) | body+handle+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle | 4-5指つまみ(掌なし) | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 4-5指つまみ(掌なし) | 生成候補で成功 4/11 = 36% [15-65]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 3指つまみ | 生成候補で成功 2/5 = 40% [12-77]、上位100(確信度)に 0 |
| 順位 | mug (upright) | rim | 親指+中指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | body | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | body | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 3/4 = 75% [30-95]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | body+handle | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | body+handle | 穴に指+親指で取っ手を上から押さえる | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | handle | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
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
| 順位 | pillbottle (lying) | body | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (lying) | body+cap | 4-5指つまみ(掌なし) | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | pillbottle (lying) | cap | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (lying) | cap | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body | 握り込み(掌+親指+3指以上) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body | 3指つまみ | 生成候補で成功 3/19 = 16% [6-38]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | cap | 3指つまみ | 生成候補で成功 2/8 = 25% [7-59]、上位100(確信度)に 0 |
| 順位 | can (lying) | body | 3指つまみ | 生成候補で成功 2/4 = 50% [15-85]、上位100(確信度)に 0 |
| 順位 | can (lying) | body+top | 4-5指つまみ(掌なし) | 生成候補で成功 5/8 = 62% [31-86]、上位100(確信度)に 0 |
| 順位 | can (lying) | body+top | 3指つまみ | 生成候補で成功 4/5 = 80% [38-96]、上位100(確信度)に 0 |
| 順位 | can (standing) | top | 3指つまみ | 生成候補で成功 2/6 = 33% [10-70]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | bottom+rim | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | rim | 縁を外から挟む | 生成候補で成功 3/17 = 18% [6-41]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | rim+wall | 親指+人差し指 | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 縁を外から挟む | 生成候補で成功 3/4 = 75% [30-95]、上位100(確信度)に 0 |
| 順位 | flat_cup (upside_down) | rim+wall | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upside_down) | wall | 4-5指つまみ(掌なし) | 生成候補で成功 20/20 = 100% [84-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body | 4-5指つまみ(掌なし) | 生成候補で成功 2/22 = 9% [3-28]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+handle | 親指+人差し指 | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+handle+lid | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 3/4 = 75% [30-95]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+lid | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | body+lid | 3指つまみ | 生成候補で成功 4/9 = 44% [19-73]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 親指+中指 | 生成候補で成功 1/6 = 17% [3-56]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 親指+薬指/小指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle+lid | 親指+人差し指 | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | handle+lid | 親指+薬指/小指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | teapot (upright) | lid | 4-5指つまみ(掌なし) | 生成候補で成功 2/15 = 13% [4-38]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (lying) | head+shaft | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | head+shaft | 親指+人差し指 | 生成候補で成功 4/8 = 50% [22-78]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | head+shaft | 親指+中指 | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | shaft | 親指+中指 | 生成候補で成功 3/9 = 33% [12-65]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 3指つまみ | 生成候補で成功 5/5 = 100% [57-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 親指+人差し指 | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | shaft | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle | 親指+人差し指 | 生成候補で成功 3/4 = 75% [30-95]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle | 親指+薬指/小指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | 親指+中指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | 親指+薬指/小指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | 指と掌で挟む(親指なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | その他 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 3指つまみ | 生成候補で成功 7/11 = 64% [35-85]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 親指+薬指/小指 | 生成候補で成功 2/4 = 50% [15-85]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 指と掌で挟む(親指なし) | 生成候補で成功 10/13 = 77% [50-92]、上位100(確信度)に 0 |
| 生成 | mug (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/84 = 1% [0-6] |
| 生成 | mug (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | mug (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 8/60 = 13% [7-24] |
| 生成 | mug (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | mug (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | mug (lying) | body | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body | その他 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (lying) | body+handle | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 2)、探索で - |
| 生成 | mug (lying) | body+handle | 3指つまみ | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (lying) | body+handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle+rim | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle+rim | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle+rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (lying) | body+handle+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (lying) | handle | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 1)、探索で 5/60 = 8% [4-18] |
| 生成 | mug (lying) | handle | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | mug (lying) | handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | mug (lying) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | mug (lying) | handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/8 = 0% [0-32] |
| 生成 | mug (lying) | handle | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | mug (lying) | handle+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | rim | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/108 = 2% [1-7] |
| 生成 | mug (lying) | rim | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 17/60 = 28% [19-41] |
| 生成 | mug (lying) | rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (lying) | rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | mug (lying) | rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | mug (lying) | rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | mug (lying) | rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で 8/60 = 13% [7-24] |
| 生成 | mug (lying) | rim | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/180 = 1% [0-4] |
| 生成 | mug (upright) | body+handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (upright) | body+handle | その他 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (upright) | body+handle+rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body+rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (upright) | handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (upright) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (upright) | handle | 引っ掛け(指1本) | 生成候補の成功 0 (閉じた候補 1)、探索で 7/125 = 6% [3-11] |
| 生成 | mug (upright) | handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/88 = 1% [0-6] |
| 生成 | mug (upright) | handle | 引っ掛け(3本以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | handle | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | handle | 穴に指+親指で取っ手を上から押さえる | 生成候補の成功 0 (閉じた候補 1)、探索で 1/120 = 1% [0-5] |
| 生成 | mug (upright) | handle | その他 | 生成候補の成功 0 (閉じた候補 6)、探索で - |
| 生成 | mug (upright) | handle+rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | rim | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (upright) | rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | mug (upright) | rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (upside_down) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (upside_down) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | mug (upside_down) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (upside_down) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | mug (upside_down) | body+handle | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (upside_down) | body+handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+handle+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | mug (upside_down) | handle | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (upside_down) | handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 2)、探索で 11/120 = 9% [5-16] |
| 生成 | mug (upside_down) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | mug (upside_down) | handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (upside_down) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (upside_down) | handle | 引っ掛け(指1本) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | mug (upside_down) | handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/80 = 0% [0-5] |
| 生成 | mug (upside_down) | handle | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | handle | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | mug (upside_down) | handle | 穴に指+親指で取っ手を上から押さえる | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | mug (upside_down) | handle+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/57 = 2% [0-9] |
| 生成 | mug (upside_down) | rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | mug (upside_down) | rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で 6/60 = 10% [5-20] |
| 生成 | bottle (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/99 = 0% [0-4] |
| 生成 | bottle (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 1)、探索で 6/60 = 10% [5-20] |
| 生成 | bottle (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で 0/120 = 0% [0-3] |
| 生成 | bottle (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | bottle (lying) | body+cap | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (lying) | body+cap | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (lying) | body+cap+neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (lying) | body+neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | bottle (lying) | body+neck | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (lying) | cap | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 18/164 = 11% [7-17] |
| 生成 | bottle (lying) | cap | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | bottle (lying) | cap | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | bottle (lying) | cap+neck | 3指つまみ | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | bottle (lying) | neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | bottle (standing) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 19/60 = 32% [21-44] |
| 生成 | bottle (standing) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | bottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 14/60 = 23% [14-35] |
| 生成 | bottle (standing) | body+cap | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | body+cap | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | body+cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | cap | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 6/61 = 10% [5-20] |
| 生成 | bottle (standing) | cap | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | bottle (standing) | cap+neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 3)、探索で - |
| 生成 | bottle (standing) | cap+neck | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | neck | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | bottle (standing) | neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 7/60 = 12% [6-22] |
| 生成 | bottle (standing) | neck | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 9/120 = 8% [4-14] |
| 生成 | pillbottle (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/114 = 1% [0-5] |
| 生成 | pillbottle (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 39/60 = 65% [52-76] |
| 生成 | pillbottle (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 50/60 = 83% [72-91] |
| 生成 | pillbottle (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 11/60 = 18% [11-30] |
| 生成 | pillbottle (lying) | body+cap | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | pillbottle (lying) | cap | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/167 = 2% [1-6] |
| 生成 | pillbottle (lying) | cap | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 17/60 = 28% [19-41] |
| 生成 | pillbottle (lying) | cap | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 15/60 = 25% [16-37] |
| 生成 | pillbottle (lying) | cap | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | pillbottle (lying) | cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | pillbottle (standing) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 4)、探索で 55/60 = 92% [82-96] |
| 生成 | pillbottle (standing) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 57/60 = 95% [86-98] |
| 生成 | pillbottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 35/60 = 58% [46-70] |
| 生成 | pillbottle (standing) | body+cap | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 11)、探索で - |
| 生成 | pillbottle (standing) | body+cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | pillbottle (standing) | cap | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 28/60 = 47% [35-59] |
| 生成 | pillbottle (standing) | cap | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 29/60 = 48% [36-61] |
| 生成 | pillbottle (standing) | cap | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | pillbottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 14/60 = 23% [14-35] |
| 生成 | pillbottle (standing) | cap | その他 | 生成候補の成功 0 (閉じた候補 74)、探索で - |
| 生成 | can (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 12/125 = 10% [6-16] |
| 生成 | can (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 22/60 = 37% [26-49] |
| 生成 | can (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 27/60 = 45% [33-58] |
| 生成 | can (lying) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | can (lying) | body | その他 | 生成候補の成功 0 (閉じた候補 3)、探索で - |
| 生成 | can (lying) | body+top | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (lying) | body+top | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (lying) | body+top | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (lying) | top | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/49 = 2% [0-11] |
| 生成 | can (lying) | top | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 1)、探索で 25/60 = 42% [30-54] |
| 生成 | can (lying) | top | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 25/60 = 42% [30-54] |
| 生成 | can (lying) | top | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 17/60 = 28% [19-41] |
| 生成 | can (lying) | top | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 29/60 = 48% [36-61] |
| 生成 | can (lying) | top | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | can (standing) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 33)、探索で 41/60 = 68% [56-79] |
| 生成 | can (standing) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 50/60 = 83% [72-91] |
| 生成 | can (standing) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 8/60 = 13% [7-24] |
| 生成 | can (standing) | body+top | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 5)、探索で - |
| 生成 | can (standing) | body+top | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (standing) | body+top | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (standing) | top | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 2)、探索で 9/60 = 15% [8-26] |
| 生成 | can (standing) | top | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 3)、探索で 3/60 = 5% [2-14] |
| 生成 | can (standing) | top | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 16/60 = 27% [17-39] |
| 生成 | can (standing) | top | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 19/60 = 32% [21-44] |
| 生成 | can (standing) | top | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (standing) | top | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | flat_cup (upright) | rim | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 1)、探索で 2/81 = 2% [1-9] |
| 生成 | flat_cup (upright) | rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | flat_cup (upright) | rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | flat_cup (upright) | rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | flat_cup (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | flat_cup (upright) | rim+wall | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | rim+wall | 親指+中指 | 生成候補の成功 0 (閉じた候補 3)、探索で - |
| 生成 | flat_cup (upright) | rim+wall | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | wall | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/132 = 3% [1-8] |
| 生成 | flat_cup (upright) | wall | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 29/60 = 48% [36-61] |
| 生成 | flat_cup (upright) | wall | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 2/60 = 3% [1-11] |
| 生成 | flat_cup (upright) | wall | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | flat_cup (upside_down) | rim | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/62 = 8% [3-18] |
| 生成 | flat_cup (upside_down) | rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で 2/28 = 7% [2-23] |
| 生成 | flat_cup (upside_down) | rim+wall | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upside_down) | wall | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 7/130 = 5% [3-11] |
| 生成 | flat_cup (upside_down) | wall | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | flat_cup (upside_down) | wall | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 5)、探索で 55/60 = 92% [82-96] |
| 生成 | teapot (upright) | body+handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 4)、探索で - |
| 生成 | teapot (upright) | body+handle | その他 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | body+handle+lid | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | handle | 引っ掛け(指1本) | 生成候補の成功 0 (閉じた候補 1)、探索で 26/120 = 22% [15-30] |
| 生成 | teapot (upright) | handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で 6/120 = 5% [2-10] |
| 生成 | teapot (upright) | handle | 引っ掛け(3本以上) | 生成候補の成功 0 (閉じた候補 3)、探索で - |
| 生成 | teapot (upright) | handle | その他 | 生成候補の成功 0 (閉じた候補 66)、探索で - |
| 生成 | teapot (upright) | handle+lid | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | handle+lid | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | handle+lid | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | handle+lid | その他 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | lid | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/41 = 2% [0-13] |
| 生成 | teapot (upright) | lid | 3指つまみ | 生成候補の成功 0 (閉じた候補 5)、探索で 3/120 = 2% [1-7] |
| 生成 | teapot (upright) | lid | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で 0/120 = 0% [0-3] |
| 生成 | teapot (upright) | lid | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_screw_short (standing) | shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | stemfie_screw_short (standing) | shaft | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | stemfie_screw_short (standing) | shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | stemfie_screw_short (standing) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | stemfie_screw_short (standing) | shaft | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | stemfie_beam (lying) | end | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | stemfie_beam (lying) | end | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | stemfie_beam (lying) | end | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end+middle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end+middle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | middle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | stemfie_beam (lying) | middle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | stemfie_beam (lying) | middle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/86 = 0% [0-4] |
| 生成 | nist_peg_round (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | nist_peg_round (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 18/60 = 30% [20-43] |
| 生成 | nist_peg_round (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 14/60 = 23% [14-35] |
| 生成 | nist_peg_round (lying) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_peg_round (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/29 = 7% [2-22] |
| 生成 | nist_peg_square (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | nist_peg_square (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | nist_peg_square (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | nist_bolt_m16 (lying) | head | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | nist_bolt_m16 (lying) | head | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 12/60 = 20% [12-32] |
| 生成 | nist_bolt_m16 (lying) | head | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 14/60 = 23% [14-35] |
| 生成 | nist_bolt_m16 (lying) | head | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | nist_bolt_m16 (lying) | shaft | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 18/60 = 30% [20-43] |
| 生成 | nist_bolt_m16 (lying) | shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 17/60 = 28% [19-41] |
| 生成 | nist_bolt_m16 (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | nist_bolt_m16 (standing) | head | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | nist_bolt_m16 (standing) | head | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で 15/60 = 25% [16-37] |
| 生成 | nist_bolt_m16 (standing) | head | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | nist_bolt_m16 (standing) | head | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (standing) | head | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 7/60 = 12% [6-22] |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (standing) | shaft | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 11/180 = 6% [3-11] |
| 生成 | nist_bolt_m16 (standing) | shaft | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_nut_m16 (flat) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | nist_nut_m16 (flat) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 10/60 = 17% [9-28] |
| 生成 | nist_nut_m16 (flat) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | nist_nut_m16 (flat) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_nut_m16 (flat) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/115 = 3% [1-7] |
| 生成 | nist_gear_medium (flat) | body | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | nist_gear_medium (flat) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 2)、探索で 17/60 = 28% [19-41] |
| 生成 | nist_gear_medium (flat) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_gear_medium (flat) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | screwdriver (lying) | handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | screwdriver (lying) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 29/60 = 48% [36-61] |
| 生成 | screwdriver (lying) | handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | screwdriver (lying) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | screwdriver (lying) | handle | その他 | 生成候補の成功 0 (閉じた候補 104)、探索で - |
| 生成 | screwdriver (lying) | handle+shaft | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (lying) | handle+shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (lying) | shaft | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | screwdriver (lying) | shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | screwdriver (lying) | shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | screwdriver (lying) | shaft | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | screwdriver (standing) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 36/60 = 60% [47-71] |
| 生成 | screwdriver (standing) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 19/60 = 32% [21-44] |
| 生成 | screwdriver (standing) | handle+shaft | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (standing) | shaft | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 1)、探索で 6/60 = 10% [5-20] |
| 生成 | screwdriver (standing) | shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | screwdriver (standing) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 5)、探索で 3/60 = 5% [2-14] |
| 生成 | screwdriver (standing) | shaft | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 2)、探索で - |
| 生成 | screwdriver (standing) | shaft | その他 | 生成候補の成功 0 (閉じた候補 28)、探索で - |
| 探索不足 | mug (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | body+handle | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 118 (探索の試行 21737)、成功 0 |
| 探索不足 | mug (lying) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 57 (探索の試行 40000)、成功 0 |
| 探索不足 | mug (lying) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 穴に指+親指で取っ手を上から押さえる | 閉じるまで進んだ姿勢 120 (探索の試行 31536)、成功 0 |
| 探索不足 | mug (lying) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 2141)、成功 0 |
| 探索不足 | mug (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | その他 | 閉じるまで進んだ姿勢 24 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 445)、成功 0 |
| 探索不足 | mug (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | その他 | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | body | その他 | 閉じるまで進んだ姿勢 6 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 66 (探索の試行 40177)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 86 (探索の試行 21119)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 19200)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 66 (探索の試行 32717)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | body | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 844)、成功 0 |
| 探索不足 | bottle (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | cap | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 911)、成功 0 |
| 探索不足 | bottle (lying) | cap | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 1132)、成功 0 |
| 探索不足 | bottle (lying) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | cap | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 2569)、成功 0 |
| 探索不足 | bottle (lying) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | neck | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 147 (探索の試行 20353)、成功 0 |
| 探索不足 | bottle (lying) | neck | 3指つまみ | 閉じるまで進んだ姿勢 120 (探索の試行 769)、成功 0 |
| 探索不足 | bottle (lying) | neck | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 581)、成功 0 |
| 探索不足 | bottle (lying) | neck | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 540)、成功 0 |
| 探索不足 | bottle (lying) | neck | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | neck | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 2626)、成功 0 |
| 探索不足 | bottle (lying) | neck | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body+cap | 親指+人差し指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | その他 | 閉じるまで進んだ姿勢 11 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap+neck | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 211)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 480)、成功 0 |
| 探索不足 | bottle (standing) | neck | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | その他 | 閉じるまで進んだ姿勢 13 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (lying) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | その他 | 閉じるまで進んだ姿勢 12 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | top | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | top | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | その他 | 閉じるまで進んだ姿勢 65 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body+top | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | その他 | 閉じるまで進んだ姿勢 47 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 120 (探索の試行 20772)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | その他 | 閉じるまで進んだ姿勢 17 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom+rim+wall | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | その他 | 閉じるまで進んだ姿勢 19 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim+wall | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | その他 | 閉じるまで進んだ姿勢 9 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 120 (探索の試行 21394)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 5 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 3指つまみ | 閉じるまで進んだ姿勢 9 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 親指+人差し指 | 閉じるまで進んだ姿勢 13 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 親指+中指 | 閉じるまで進んだ姿勢 9 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 14 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | その他 | 閉じるまで進んだ姿勢 8 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40721)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 3指つまみ | 閉じるまで進んだ姿勢 71 (探索の試行 22019)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 親指+人差し指 | 閉じるまで進んだ姿勢 72 (探索の試行 22220)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 親指+中指 | 閉じるまで進んだ姿勢 70 (探索の試行 22439)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 62 (探索の試行 29762)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 1332)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 1179)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 3088)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | その他 | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 3指つまみ | 閉じるまで進んだ姿勢 122 (探索の試行 11678)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 121 (探索の試行 8157)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 11425)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 17446)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | その他 | 閉じるまで進んだ姿勢 14 (探索の試行 0)、成功 0 |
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
| 探索不足 | teapot (upright) | lid | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 1866)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 3069)、成功 0 |
| 探索不足 | teapot (upright) | lid | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 21 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 親指+人差し指 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+人差し指 | 閉じるまで進んだ姿勢 179 (探索の試行 1610)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+中指 | 閉じるまで進んだ姿勢 122 (探索の試行 1644)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+薬指/小指 | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | その他 | 閉じるまで進んだ姿勢 78 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40096)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20635)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 79 (探索の試行 20266)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 167 (探索の試行 20361)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 102 (探索の試行 20286)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 21791)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | その他 | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40075)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 61 (探索の試行 20749)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 82 (探索の試行 20391)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 167 (探索の試行 20409)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 96 (探索の試行 20349)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 22201)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | その他 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 41204)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 23513)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 3指つまみ | 閉じるまで進んだ姿勢 120 (探索の試行 19214)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 13037)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 親指+中指 | 閉じるまで進んだ姿勢 67 (探索の試行 21187)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 21785)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | その他 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40307)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 62 (探索の試行 22011)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | その他 | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40132)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20592)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 72 (探索の試行 20202)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 158 (探索の試行 20384)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 93 (探索の試行 20274)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 22038)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40080)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20824)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 66 (探索の試行 20395)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 239 (探索の試行 20830)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 87 (探索の試行 20349)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 22300)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | その他 | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | head | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | head | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (standing) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 20068)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20319)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 64 (探索の試行 20153)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 15174)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 13587)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 23605)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | その他 | 閉じるまで進んだ姿勢 19 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 20064)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20752)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 61 (探索の試行 20397)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 87 (探索の試行 20257)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 83 (探索の試行 20385)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 25293)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | その他 | 閉じるまで進んだ姿勢 19 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40527)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 8287)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 112 (探索の試行 20889)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40827)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 11122)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 3指つまみ | 閉じるまで進んだ姿勢 120 (探索の試行 3131)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | その他 | 閉じるまで進んだ姿勢 37 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40111)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 10070)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | その他 | 閉じるまで進んだ姿勢 38 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40269)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 9632)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 76 (探索の試行 20751)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | その他 | 閉じるまで進んだ姿勢 43 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40205)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 3157)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | head | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | head | その他 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40190)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 3336)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | その他 | 閉じるまで進んだ姿勢 8 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 64 (探索の試行 40134)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 1962)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | その他 | 閉じるまで進んだ姿勢 35 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head+shaft | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 398)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 28 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | その他 | 閉じるまで進んだ姿勢 238 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40503)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 4903)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | その他 | 閉じるまで進んだ姿勢 46 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 40416)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | その他 | 閉じるまで進んだ姿勢 74 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle+shaft | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 80 (探索の試行 41975)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | その他 | 閉じるまで進んだ姿勢 10 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (standing) | handle | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (standing) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 399)、成功 0 |
| 探索不足 | screwdriver (standing) | shaft | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 3指つまみ | 閉じるまで進んだ姿勢 7 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 親指+人差し指 | 閉じるまで進んだ姿勢 60 (探索の試行 16279)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 親指+中指 | 閉じるまで進んだ姿勢 60 (探索の試行 13208)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 3指つまみ | 閉じるまで進んだ姿勢 1 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 親指+人差し指 | 閉じるまで進んだ姿勢 60 (探索の試行 16512)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 親指+中指 | 閉じるまで進んだ姿勢 60 (探索の試行 19707)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | その他 | 閉じるまで進んだ姿勢 7 (探索の試行 0)、成功 0 |
