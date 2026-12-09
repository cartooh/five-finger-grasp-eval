# 網羅表 / Coverage table: hand `l20lite`

判定: **成立** = 持ち上げ・揺すり・傾き 30° 未満をすべて満たし、狙った型と部位で保持した例が 1 本以上 (生成候補または探索)。**持ち上げのみ** = 持ち上がるが、揺すりで落ちるか 30° 以上傾く例しかない。**未確認** = 試した姿勢で成功 0 (試行数を併記)。**不可能** = 計算で示せたもの (理由を併記)。
最後の列の「質量×2 / 摩擦×0.5 / 指の衝突」は、探索の代表例を条件を 1 つ変えて再生した結果 (○ = 厳しい条件のまま成立、× = 外れる)。代表例のあるセルだけで、記号が無いセルは確かめていない。判定には使っていない。
成功率は「閉じるところまで進んだ姿勢」に対する割合で、[ ] は Wilson の 95% 信頼区間。順位の 3 つ組は 上位1/10/100 本に入った成功数 (全シーン合計)。
把持の型は閉じた後の接触から判定するので、机や物体に衝突した候補は型の数に入らない (接近方向ごとの生成数は `generation_l20lite.csv`)。

セル数 712: 成立 350、持ち上げのみ 45、未確認 315、不可能 2。 成立・持ち上げのみのうち上位100(確信度)に成功が入らないもの: 順位が原因 63、生成が原因 256。


## mug (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20941/135/8/135 = 6% [3-11] (+3; 11) |   | [画像](examples/l20lite__mug__lying__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 6 (2%) | 5/6 = 83% [44-97] | 100%/100%/100% | 0/0/4 → 1/3/5 | 3050/60/34/60 = 57% [44-68] (+81; 113) | top:5 ; palm sideways/thumb level:2 palm down/thumb level:2 palm sideways/thumb up:1 | [画像](examples/l20lite__mug__lying__body__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/mug@lying_seed0_full_diffusion__all_d68d543.json rank 20 |
| body | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2387/60/14/60 = 23% [14-35] (+27; 38) |   | [画像](examples/l20lite__mug__lying__body__tripod.jpg)  |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2313/60/6/60 = 10% [5-20] (+4; 9) |   | [画像](examples/l20lite__mug__lying__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2043/60/18/60 = 30% [20-43] (+3; 18) |   | [画像](examples/l20lite__mug__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4234/120/0/120 = 0% [0-3] (+9; 8) |   |  |
| body | 縁を外から挟む | **成立** |  | 2 (0%) | 2/2 = 100% [34-100] | 50%/100%/100% | 0/0/1 → 0/1/1 | 1202/60/18/60 = 30% [20-43] (+78; 62) | top:2 ; palm sideways/thumb up:1 palm sideways/thumb level:1 | [画像](examples/l20lite__mug__lying__body__rim_outside.jpg) 2026-12-09_meshfit-l20lite/trials/mug@lying_seed0_full_diffusion__all_d68d543.json rank 59 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+20; 18) |   |  |
| body+handle | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+7; 7) |   |  |
| body+handle | 3指つまみ | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+7; 7) |   |  |
| body+handle+rim | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+6; 6) |   |  |
| body+handle+rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body+rim | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 3) |   |  |
| body+rim | 4-5指つまみ(掌なし) | **成立** |  | 39 (10%) | 38/39 = 97% [87-100] | 100%/100%/100% | 0/0/5 → 0/4/37 | 0/0/- (+80; 75) | top:18 oblique:14 side:6 ; palm down/thumb level:21 palm sideways/thumb level:17 | 2026-12-09_meshfit-l20lite/trials/mug@lying_seed0_full_diffusion__all_d68d543.json rank 22 |
| body+rim | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+17; 13) | oblique:1 ; palm down/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug@lying_seed0_full_diffusion__all_d68d543.json rank 176 |
| body+rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+8; 3) |   |  |
| body+rim | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body+rim | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| body+rim | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+11; 8) |   |  |
| body+rim | 縁を外から挟む | **成立** |  | 2 (0%) | 2/2 = 100% [34-100] | 50%/100%/100% | 0/0/2 → 0/1/2 | 0/0/- (+55; 31) | top:1 oblique:1 ; palm down/thumb level:1 palm down/thumb down:1 | 2026-12-09_meshfit-l20lite/trials/mug@lying_seed0_full_diffusion__all_d68d543.json rank 44 |
| body+rim | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body+rim | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+15; 13) |   |  |
| handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 22399/120/1/120 = 1% [0-5] (+0; 1) |   | [画像](examples/l20lite__mug__lying__handle__power.jpg)  |
| handle | 4-5指つまみ(掌なし) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 20000/29/1/29 = 3% [1-17] (+1; 2) |   | [画像](examples/l20lite__mug__lying__handle__multi_tip.jpg)  |
| handle | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 6927/120/7/120 = 6% [3-12] (+3; 4) |   | [画像](examples/l20lite__mug__lying__handle__tripod.jpg)  |
| handle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4489/120/2/120 = 2% [0-6] (+3; 1) |   | [画像](examples/l20lite__mug__lying__handle__pinch_ti.jpg)  |
| handle | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4581/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/58/1/58 = 2% [0-9] (+0; 1) |   | [画像](examples/l20lite__mug__lying__handle__lateral.jpg)  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/74/0/74 = 0% [0-5] (+0; 0) |   |  |
| handle | 引っ掛け(指2本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/5/0/5 = 0% [0-43] (+0; 0) |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 穴に指+親指(胴や側面を押さえる) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 39512/111/0/111 = 0% [0-3] (+0; 0) |   |  |
| handle | 穴に指+親指で取っ手を上から押さえる | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 36079/115/0/115 = 0% [0-3] (+0; 0) |   |  |
| handle+rim | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle+rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| rim | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 17276/180/8/180 = 4% [2-9] (+2; 10) |   | [画像](examples/l20lite__mug__lying__rim__power.jpg)  |
| rim | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1212/60/5/60 = 8% [4-18] (+5; 8) |   | [画像](examples/l20lite__mug__lying__rim__multi_tip.jpg)  |
| rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 906/60/5/60 = 8% [4-18] (+4; 4) |   | [画像](examples/l20lite__mug__lying__rim__tripod.jpg)  |
| rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 746/120/7/120 = 6% [3-12] (+7; 2) |   | [画像](examples/l20lite__mug__lying__rim__pinch_ti.jpg)  |
| rim | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 878/60/8/60 = 13% [7-24] (+3; 1) |   | [画像](examples/l20lite__mug__lying__rim__pinch_tm.jpg)  |
| rim | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/0% | 0/0/0 → 0/0/0 | 1686/120/0/120 = 0% [0-3] (+8; 2) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug@lying_seed0_full_diffusion__all_d68d543.json rank 324 |
| rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 550/60/4/60 = 7% [3-16] (+11; 6) |   | [画像](examples/l20lite__mug__lying__rim__rim_outside.jpg)  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## mug (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 17658/180/5/180 = 3% [1-6] (+0; 4) |   | [画像](examples/l20lite__mug__upright__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 178 (7%) | 269/270 = 100% [98-100] | 99%/100%/99% | 1/11/62 → 3/31/167 | 1642/60/32/60 = 53% [41-65] (+101; 133) | top:120 side:102 oblique:47 ; palm sideways/thumb level:139 palm down/thumb level:130 | [画像](examples/l20lite__mug__upright__body__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 7 |
| body | 3指つまみ | **成立** | 順位 | 9 (0%) | 8/9 = 89% [56-98] | 100%/100%/100% | 0/0/0 → 0/0/7 | 896/60/14/60 = 23% [14-35] (+61; 70) | side:7 oblique:1 ; palm sideways/thumb level:8 | [画像](examples/l20lite__mug__upright__body__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 245 |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 603/60/13/60 = 22% [13-34] (+17; 20) |   | [画像](examples/l20lite__mug__upright__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 810/60/30/60 = 50% [38-62] (+6; 17) |   | [画像](examples/l20lite__mug__upright__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1949/60/3/60 = 5% [2-14] (+21; 21) |   | [画像](examples/l20lite__mug__upright__body__lateral.jpg)  |
| body | 縁を外から挟む | **成立** |  | 11 (0%) | 15/18 = 83% [61-94] | 93%/100%/100% | 0/0/4 → 0/0/9 | 643/60/28/60 = 47% [35-59] (+55; 74) | top:9 side:5 oblique:1 ; palm down/thumb level:9 palm sideways/thumb level:6 | [画像](examples/l20lite__mug__upright__body__rim_outside.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 90 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 32 (1%) | 37/37 = 100% [91-100] | 100%/100%/100% | 0/2/9 → 0/4/25 | 0/0/- (+13; 13) | top:28 side:5 oblique:4 ; palm down/thumb level:29 palm sideways/thumb level:8 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 55 |
| body | 穴に指+親指で取っ手を上から押さえる | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body | その他 | **未確認** | 探索不足 | 0 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 47 (2%) | 55/60 = 92% [82-96] | 100%/96%/100% | 0/2/14 → 1/6/39 | 0/0/- (+15; 15) | top:34 side:11 oblique:10 ; palm down/thumb level:39 palm sideways/thumb level:16 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 34 |
| body+handle | 3指つまみ | **成立** |  | 11 (0%) | 13/17 = 76% [53-90] | 100%/77%/100% | 0/0/2 → 0/0/7 | 0/0/- (+19; 16) | top:12 oblique:1 ; palm down/thumb level:12 palm down/thumb down:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 80 |
| body+handle | 親指+人差し指 | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 2) |   |  |
| body+handle | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 16 (1%) | 18/18 = 100% [82-100] | 100%/83%/100% | 0/0/5 → 0/1/14 | 0/0/- (+11; 11) | top:13 side:5 ; palm down/thumb level:11 palm sideways/thumb level:7 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 298 |
| body+handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 1 (0%) | 2/2 = 100% [34-100] | 100%/50%/100% | 0/0/1 → 0/0/0 | 0/0/- (+1; 1) | top:2 ; palm down/thumb level:2 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 77 |
| body+handle+rim | 4-5指つまみ(掌なし) | **成立** |  | 4 (0%) | 2/4 = 50% [15-85] | 100%/100%/100% | 0/0/1 → 0/0/2 | 0/0/- (+1; 1) | side:1 top:1 ; palm sideways/thumb level:1 palm down/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed1_single_diffusion__all_d68d543.json rank 288 |
| body+handle+rim | 3指つまみ | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 2) |   |  |
| body+handle+rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle+rim | 指と掌で挟む(親指なし) | **持ち上げのみ** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/0%/100% | 0/0/0 → 0/0/1 | 0/0/- (+0; 0) | top:1 ; palm down/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 261 |
| body+handle+rim | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- (+3; 3) | top:2 ; palm down/thumb level:2 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 262 |
| body+handle+rim | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:1 ; palm down/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_moe_topandside__all_30029df.json rank 46 |
| body+rim | 4-5指つまみ(掌なし) | **成立** |  | 130 (5%) | 136/146 = 93% [88-96] | 94%/100%/100% | 0/2/32 → 2/10/110 | 0/0/- (+48; 41) | top:72 oblique:40 side:24 ; palm down/thumb level:71 palm sideways/thumb level:58 palm sideways/thumb up:5 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 33 |
| body+rim | 3指つまみ | **成立** |  | 9 (0%) | 6/9 = 67% [35-88] | 83%/100%/100% | 0/0/1 → 0/0/6 | 0/0/- (+11; 10) | side:5 oblique:1 ; palm sideways/thumb level:4 palm sideways/thumb down:1 palm down/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 365 |
| body+rim | 親指+人差し指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+22; 9) |   |  |
| body+rim | 親指+中指 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 0) |   |  |
| body+rim | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 1) |   |  |
| body+rim | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+15; 6) |   |  |
| body+rim | 縁を外から挟む | **成立** |  | 42 (2%) | 43/46 = 93% [82-98] | 86%/95%/100% | 0/0/10 → 0/3/32 | 0/0/- (+53; 40) | side:26 top:9 oblique:8 ; palm sideways/thumb level:29 palm down/thumb level:9 palm sideways/thumb down:3 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 174 |
| body+rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+rim | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 14 (1%) | 16/16 = 100% [81-100] | 100%/100%/100% | 0/0/3 → 0/0/10 | 0/0/- (+5; 5) | top:9 oblique:5 side:2 ; palm down/thumb level:8 palm sideways/thumb level:8 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_diffusion__all_d68d543.json rank 79 |
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 5 (0%) | 12/12 = 100% [76-100] | 100%/8%/42% | 0/0/1 → 0/0/4 | 11074/60/5/60 = 8% [4-18] (+1; 4) | top:7 oblique:3 side:2 ; palm down/thumb level:7 palm sideways/thumb level:5 | [画像](examples/l20lite__mug__upright__handle__power.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_diffusion__all_d68d543.json rank 88 |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 19 (1%) | 22/22 = 100% [85-100] | 100%/82%/36% | 0/0/4 → 0/1/17 | 620/60/4/60 = 7% [3-16] (+8; 10) | top:15 side:4 oblique:3 ; palm down/thumb level:16 palm sideways/thumb level:5 palm down/thumb down:1 | [画像](examples/l20lite__mug__upright__handle__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 218 |
| handle | 3指つまみ | **成立** |  | 25 (1%) | 26/27 = 96% [82-99] | 92%/62%/50% | 0/0/5 → 0/1/23 | 452/60/7/60 = 12% [6-22] (+68; 54) | top:10 side:9 oblique:7 ; palm sideways/thumb level:15 palm down/thumb level:11 | [画像](examples/l20lite__mug__upright__handle__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 53 |
| handle | 親指+人差し指 | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 50%/100%/0% | 0/0/0 → 0/0/2 | 460/60/6/60 = 10% [5-20] (+47; 24) | side:2 ; palm sideways/thumb level:2 | [画像](examples/l20lite__mug__upright__handle__pinch_ti.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_full_diffusion__all_d68d543.json rank 257 |
| handle | 親指+中指 | **成立** |  | 0 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/0/0 | 659/60/3/60 = 5% [2-14] (+7; 3) | top:1 ; palm down/thumb level:1 | [画像](examples/l20lite__mug__upright__handle__pinch_tm.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_moe_topandside__all_30029df.json rank 87 |
| handle | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1312/120/3/120 = 2% [1-7] (+14; 4) |   | [画像](examples/l20lite__mug__upright__handle__lateral.jpg)  |
| handle | 引っ掛け(指1本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 8079/120/5/120 = 4% [2-9] (+0; 0) |   | [画像](examples/l20lite__mug__upright__handle__hook1.jpg)  |
| handle | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/77/0/77 = 0% [0-5] (+2; 1) |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 4) |   |  |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 4 (0%) | 4/5 = 80% [38-96] | 100%/75%/25% | 0/0/0 → 0/0/2 | 18002/120/0/120 = 0% [0-3] (+30; 26) | top:3 side:1 ; palm sideways/thumb level:2 palm down/thumb level:2 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_diffusion__all_d68d543.json rank 238 |
| handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 2 (0%) | 4/4 = 100% [51-100] | 100%/25%/25% | 0/0/0 → 0/0/1 | 16978/120/1/120 = 1% [0-5] (+5; 0) | top:2 side:1 oblique:1 ; palm sideways/thumb level:2 palm down/thumb level:2 | [画像](examples/l20lite__mug__upright__handle__through_thumb_top.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_diffusion__all_d68d543.json rank 169 |
| handle | その他 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   | 取っ手の穴に四指を通す握り込み: 四指の幅は 81 mm (指腹の間隔 65.6 mm + 指の太さ 16 mm)、穴は約 28 x 43 mm。入らない |
| handle+rim | 4-5指つまみ(掌なし) | **成立** | 順位 | 9 (0%) | 1/9 = 11% [2-44] | 100%/100%/0% | 0/0/0 → 0/0/1 | 0/0/- (+0; 0) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_diffusion__all_d68d543.json rank 348 |
| handle+rim | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+2; 2) | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed1_single_diffusion__all_d68d543.json rank 310 |
| handle+rim | 穴に指+親指(胴や側面を押さえる) | **持ち上げのみ** | 順位 | 5 (0%) | 1/5 = 20% [4-62] | 0%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+0; 0) | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug_seed2_full_diffusion__all_d68d543.json rank 328 |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2432/180/0/180 = 0% [0-2] (+0; 0) |   |  |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 6 (0%) | 2/6 = 33% [10-70] | 100%/100%/0% | 0/0/1 → 0/0/1 | 376/60/10/60 = 17% [9-28] (+3; 12) | top:2 ; palm down/thumb level:2 | [画像](examples/l20lite__mug__upright__rim__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed2_full_diffusion__all_d68d543.json rank 87 |
| rim | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/1 | 317/120/7/120 = 6% [3-12] (+2; 1) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__mug__upright__rim__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/mug_seed0_single_diffusion__all_d68d543.json rank 347 |
| rim | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 164/60/1/60 = 2% [0-9] (+1; 1) |   | [画像](examples/l20lite__mug__upright__rim__pinch_ti.jpg)  |
| rim | 親指+中指 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 362/120/2/120 = 2% [0-6] (+1; 0) |   | [画像](examples/l20lite__mug__upright__rim__pinch_tm.jpg)  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 580/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 233/60/6/60 = 10% [5-20] (+25; 9) |   | [画像](examples/l20lite__mug__upright__rim__rim_outside.jpg)  |
| rim | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | その他 | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## mug (upside_down)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20621/156/2/156 = 1% [0-5] (+0; 2) |   | [画像](examples/l20lite__mug__upside_down__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 64 (16%) | 64/64 = 100% [94-100] | 97%/100%/100% | 0/5/25 → 1/8/59 | 1856/60/44/60 = 73% [61-83] (+168; 201) | top:30 side:17 oblique:17 ; palm sideways/thumb level:34 palm down/thumb level:29 palm down/thumb down:1 | [画像](examples/l20lite__mug__upside_down__body__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 3 |
| body | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1650/60/2/60 = 3% [1-11] (+8; 10) |   | [画像](examples/l20lite__mug__upside_down__body__tripod.jpg)  |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1631/60/1/60 = 2% [0-9] (+3; 4) |   | [画像](examples/l20lite__mug__upside_down__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1298/60/1/60 = 2% [0-9] (+2; 3) |   | [画像](examples/l20lite__mug__upside_down__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1811/60/3/60 = 5% [2-14] (+1; 3) |   | [画像](examples/l20lite__mug__upside_down__body__lateral.jpg)  |
| body | 縁を外から挟む | **成立** |  | 13 (3%) | 11/13 = 85% [58-96] | 91%/100%/100% | 0/0/6 → 0/1/10 | 820/60/39/60 = 65% [52-76] (+424; 415) | top:6 side:4 oblique:1 ; palm down/thumb level:7 palm sideways/thumb level:4 | [画像](examples/l20lite__mug__upside_down__body__rim_outside.jpg) 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 14 |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 8 (2%) | 5/8 = 62% [31-86] | 100%/100%/100% | 0/0/1 → 0/1/4 | 0/0/- (+22; 21) | top:4 oblique:1 ; palm down/thumb level:4 palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 18 |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 4 (1%) | 2/4 = 50% [15-85] | 100%/100%/100% | 0/0/1 → 0/0/2 | 0/0/- (+20; 19) | top:2 ; palm down/thumb level:2 | 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 77 |
| body+handle | 3指つまみ | **成立** | 順位 | 3 (1%) | 3/3 = 100% [44-100] | 100%/100%/100% | 0/0/0 → 0/0/3 | 0/0/- (+19; 16) | side:2 top:1 ; palm down/thumb level:1 palm sideways/thumb down:1 palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 115 |
| body+handle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 6) |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+21; 20) | top:1 oblique:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 310 |
| body+handle | 穴に指+親指で取っ手を上から押さえる | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 5) |   |  |
| handle | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/1 | 13627/60/9/60 = 15% [8-26] (+2; 10) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__mug__upside_down__handle__power.jpg) 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 157 |
| handle | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 931/60/1/60 = 2% [0-9] (+5; 5) |   | [画像](examples/l20lite__mug__upside_down__handle__multi_tip.jpg)  |
| handle | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/0%/0% | 0/0/0 → 0/0/2 | 544/60/6/60 = 10% [5-20] (+69; 58) | top:2 ; palm down/thumb level:2 | [画像](examples/l20lite__mug__upside_down__handle__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 119 |
| handle | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/1 | 644/120/9/120 = 8% [4-14] (+40; 18) | top:1 ; palm down/thumb level:1 | [画像](examples/l20lite__mug__upside_down__handle__pinch_ti.jpg) 2026-12-09_meshfit-l20lite/trials/mug@upside_down_seed0_full_diffusion__all_d68d543.json rank 239 |
| handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 534/60/2/60 = 3% [1-11] (+8; 4) |   | [画像](examples/l20lite__mug__upside_down__handle__pinch_tm.jpg)  |
| handle | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1557/120/2/120 = 2% [0-6] (+13; 4) |   | [画像](examples/l20lite__mug__upside_down__handle__lateral.jpg)  |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 7037/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| handle | 引っ掛け(指2本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/69/0/69 = 0% [0-5] (+2; 0) |   |  |
| handle | 引っ掛け(3本以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 2) |   |  |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21050/120/1/120 = 1% [0-5] (+18; 14) |   | [画像](examples/l20lite__mug__upside_down__handle__through_thumb.jpg)  |
| handle | 穴に指+親指で取っ手を上から押さえる | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 18296/120/3/120 = 2% [1-7] (+5; 2) |   | [画像](examples/l20lite__mug__upside_down__handle__through_thumb_top.jpg)  |
| handle | その他 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 2) |   |  |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 41115/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| rim | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 29279/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 26172/63/1/63 = 2% [0-8] (+0; 1) |   | [画像](examples/l20lite__mug__upside_down__rim__tripod.jpg)  |
| rim | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 26953/85/0/85 = 0% [0-4] (+0; 0) |   |  |
| rim | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 30391/75/0/75 = 0% [0-5] (+0; 0) |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/27/0/27 = 0% [0-12] (+0; 0) |   |  |
| rim | 縁を外から挟む | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 24080/89/1/89 = 1% [0-6] (+0; 0) |   | [画像](examples/l20lite__mug__upside_down__rim__rim_outside.jpg)  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## bottle (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/13/1/13 = 8% [1-33] (+1; 2) |   | [画像](examples/l20lite__bottle__lying__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 25 (6%) | 19/25 = 76% [57-89] | 95%/100%/100% | 0/1/8 → 1/10/18 | 1505/60/43/60 = 72% [59-81] (+33; 52) | top:14 oblique:5 ; palm sideways/thumb level:11 palm down/thumb level:8 | [画像](examples/l20lite__bottle__lying__body__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/bottle@lying_seed0_full_diffusion__all_d68d543.json rank 3 |
| body | 3指つまみ | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 976/60/4/60 = 7% [3-16] (+1; 1) |   | [画像](examples/l20lite__bottle__lying__body__tripod.jpg)  |
| body | 親指+人差し指 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 1041/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1163/120/1/120 = 1% [0-5] (+0; 1) |   | [画像](examples/l20lite__bottle__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1186/60/5/60 = 8% [4-18] (+0; 2) |   | [画像](examples/l20lite__bottle__lying__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+neck | 4-5指つまみ(掌なし) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 1) |   |  |
| cap | 握り込み(掌+親指+3指以上) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20825/163/2/163 = 1% [0-4] (+2; 0) |   | [画像](examples/l20lite__bottle__lying__cap__power.jpg)  |
| cap | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1269/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1143/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1062/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1088/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1935/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap+neck | 4-5指つまみ(掌なし) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| cap+neck | 3指つまみ | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| neck | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20894/132/0/132 = 0% [0-3] (+0; 0) |   |  |
| neck | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1428/60/1/60 = 2% [0-9] (+1; 2) |   | [画像](examples/l20lite__bottle__lying__neck__multi_tip.jpg)  |
| neck | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1231/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 819/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 974/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| neck | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2151/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| neck | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## bottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 3 (0%) | 3/3 = 100% [44-100] | 67%/100%/100% | 0/0/1 → 0/0/1 | 6188/60/2/60 = 3% [1-11] (+1; 2) | side:3 ; palm sideways/thumb level:3 | [画像](examples/l20lite__bottle__standing__body__power.jpg) 2026-12-09_meshfit-l20lite/trials/bottle_seed1_full_diffusion__all_d68d543.json rank 144 |
| body | 4-5指つまみ(掌なし) | **成立** |  | 1037 (43%) | 1515/1569 = 97% [96-97] | 98%/100%/96% | 6/59/481 → 6/60/573 | 438/60/54/60 = 90% [80-95] (+74; 119) | side:1369 oblique:94 top:39 below:13 ; palm sideways/thumb level:1389 palm down/thumb level:53 palm sideways/thumb down:34 | [画像](examples/l20lite__bottle__standing__body__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 7 (0%) | 1/7 = 14% [3-51] | 100%/100%/100% | 0/0/0 → 0/0/0 | 346/60/41/60 = 68% [56-79] (+3; 35) | top:1 ; palm down/thumb level:1 | [画像](examples/l20lite__bottle__standing__body__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/bottle_seed0_single_diffusion__all_d68d543.json rank 387 |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 292/60/24/60 = 40% [29-53] (+1; 7) |   | [画像](examples/l20lite__bottle__standing__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 457/60/17/60 = 28% [19-41] (+0; 4) |   | [画像](examples/l20lite__bottle__standing__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 326/60/26/60 = 43% [32-56] (+3; 24) |   | [画像](examples/l20lite__bottle__standing__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 23 (1%) | 0/26 = 0% [0-13] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 9 (0%) | 6/9 = 67% [35-88] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+4; 2) | side:5 oblique:1 ; palm sideways/thumb level:6 | 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 190 |
| body+cap | 4-5指つまみ(掌なし) | **持ち上げのみ** | 順位 | 20 (1%) | 1/20 = 5% [1-24] | 0%/100%/0% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:1 ; palm sideways/thumb up:1 | 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 333 |
| body+cap | 3指つまみ | **未確認** | 探索不足 | 9 (0%) | 0/9 = 0% [0-30] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+cap+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 3 (0%) | 3/3 = 100% [44-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:3 ; palm sideways/thumb level:2 palm sideways/thumb down:1 | 2026-12-09_meshfit-l20lite/trials/bottle_seed1_full_diffusion__all_d68d543.json rank 247 |
| body+cap+neck | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap+neck | 3指つまみ | **持ち上げのみ** | 生成 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/bottle_seed2_full_diffusion__all_d68d543.json rank 182 |
| body+neck | 4-5指つまみ(掌なし) | **成立** |  | 60 (2%) | 36/60 = 60% [47-71] | 81%/100%/100% | 0/0/2 → 0/0/3 | 0/0/- (+8; 7) | side:22 oblique:13 top:1 ; palm sideways/thumb level:23 palm sideways/thumb up:6 palm down/thumb level:5 | 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 165 |
| body+neck | 3指つまみ | **持ち上げのみ** | 順位 | 11 (0%) | 1/11 = 9% [2-38] | 0%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | oblique:1 ; palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/bottle_seed1_full_diffusion__all_d68d543.json rank 260 |
| body+neck | 親指+人差し指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 15 (1%) | 12/15 = 80% [55-93] | 75%/100%/0% | 0/0/0 → 0/0/0 | 587/60/16/60 = 27% [17-39] (+5; 16) | side:11 oblique:1 ; palm sideways/thumb level:11 palm sideways/thumb down:1 | [画像](examples/l20lite__bottle__standing__cap__power.jpg) 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 222 |
| cap | 4-5指つまみ(掌なし) | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 184/60/6/60 = 10% [5-20] (+0; 3) |   | [画像](examples/l20lite__bottle__standing__cap__multi_tip.jpg)  |
| cap | 3指つまみ | **成立** | 順位 | 12 (0%) | 6/12 = 50% [25-75] | 83%/100%/0% | 0/0/0 → 0/0/0 | 278/120/25/120 = 21% [15-29] (+5; 1) | side:5 top:1 ; palm sideways/thumb level:5 palm down/thumb level:1 | [画像](examples/l20lite__bottle__standing__cap__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 356 |
| cap | 親指+人差し指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 238/120/3/120 = 2% [1-7] (+3; 0) |   | [画像](examples/l20lite__bottle__standing__cap__pinch_ti.jpg)  |
| cap | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 179/60/8/60 = 13% [7-24] (+0; 2) |   | [画像](examples/l20lite__bottle__standing__cap__pinch_tm.jpg)  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 307/120/10/120 = 8% [5-15] (+2; 5) |   | [画像](examples/l20lite__bottle__standing__cap__lateral.jpg)  |
| cap | 引っ掛け(指1本) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap+neck | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 20 (1%) | 20/20 = 100% [84-100] | 95%/100%/70% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | side:18 oblique:2 ; palm sideways/thumb level:17 palm sideways/thumb down:3 | 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 152 |
| cap+neck | 4-5指つまみ(掌なし) | **成立** | 順位 | 19 (1%) | 15/19 = 79% [57-91] | 73%/93%/100% | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) | top:10 side:3 oblique:2 ; palm down/thumb level:10 palm sideways/thumb level:5 | 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 337 |
| cap+neck | 3指つまみ | **成立** |  | 85 (4%) | 80/85 = 94% [87-97] | 54%/100%/91% | 0/0/1 → 0/0/1 | 0/0/- (+28; 14) | side:39 top:38 oblique:3 ; palm sideways/thumb level:39 palm down/thumb level:32 palm sideways/thumb down:8 | 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 193 |
| cap+neck | 親指+人差し指 | **持ち上げのみ** | 生成 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 0) |   |  |
| cap+neck | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 0) |   |  |
| cap+neck | その他 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| neck | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1954/60/12/60 = 20% [12-32] (+0; 11) |   | [画像](examples/l20lite__bottle__standing__neck__power.jpg)  |
| neck | 4-5指つまみ(掌なし) | **成立** |  | 21 (1%) | 21/21 = 100% [85-100] | 76%/100%/86% | 0/0/2 → 0/0/3 | 273/60/11/60 = 18% [11-30] (+4; 12) | side:18 oblique:2 top:1 ; palm sideways/thumb level:19 palm sideways/thumb up:1 palm down/thumb level:1 | [画像](examples/l20lite__bottle__standing__neck__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 252 |
| neck | 3指つまみ | **成立** | 順位 | 6 (0%) | 6/6 = 100% [61-100] | 17%/100%/100% | 0/0/0 → 0/0/0 | 227/60/10/60 = 17% [9-28] (+4; 8) | top:6 ; palm down/thumb level:6 | [画像](examples/l20lite__bottle__standing__neck__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/bottle_seed0_full_diffusion__all_d68d543.json rank 319 |
| neck | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 244/120/27/120 = 22% [16-31] (+0; 1) |   | [画像](examples/l20lite__bottle__standing__neck__pinch_ti.jpg)  |
| neck | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 208/120/19/120 = 16% [10-23] (+1; 1) |   | [画像](examples/l20lite__bottle__standing__neck__pinch_tm.jpg)  |
| neck | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| neck | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 306/60/4/60 = 7% [3-16] (+3; 2) |   | [画像](examples/l20lite__bottle__standing__neck__lateral.jpg)  |
| neck | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| neck | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## pillbottle (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20321/64/1/64 = 2% [0-8] (+0; 1) |   | [画像](examples/l20lite__pillbottle__lying__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 23 (6%) | 23/23 = 100% [86-100] | 100%/100%/100% | 1/4/15 → 1/10/21 | 2457/60/57/60 = 95% [86-98] (+58; 111) | top:19 oblique:2 side:2 ; palm down/thumb level:12 palm sideways/thumb level:9 palm sideways/thumb up:2 | [画像](examples/l20lite__pillbottle__lying__body__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/pillbottle@lying_seed0_full_diffusion__all_d68d543.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 3 (1%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/0/2 | 1380/60/38/60 = 63% [51-74] (+5; 40) | top:1 side:1 ; palm sideways/thumb level:2 | [画像](examples/l20lite__pillbottle__lying__body__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/pillbottle@lying_seed0_full_diffusion__all_d68d543.json rank 161 |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1147/60/39/60 = 65% [52-76] (+4; 33) |   | [画像](examples/l20lite__pillbottle__lying__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1288/60/52/60 = 87% [76-93] (+1; 44) |   | [画像](examples/l20lite__pillbottle__lying__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1396/60/35/60 = 58% [46-70] (+6; 37) |   | [画像](examples/l20lite__pillbottle__lying__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 4-5指つまみ(掌なし) | **成立** | 順位 | 3 (1%) | 3/3 = 100% [44-100] | 100%/67%/100% | 0/0/0 → 0/0/3 | 0/0/- (+31; 31) | oblique:2 top:1 ; palm sideways/thumb level:3 | 2026-12-09_meshfit-l20lite/trials/pillbottle@lying_seed0_full_diffusion__all_d68d543.json rank 118 |
| body+cap | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 50%/100%/100% | 0/0/0 → 0/0/2 | 0/0/- (+7; 6) | top:1 side:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/pillbottle@lying_seed0_full_diffusion__all_d68d543.json rank 102 |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20893/92/2/92 = 2% [1-8] (+0; 1) |   | [画像](examples/l20lite__pillbottle__lying__cap__power.jpg)  |
| cap | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1417/60/15/60 = 25% [16-37] (+31; 39) |   | [画像](examples/l20lite__pillbottle__lying__cap__multi_tip.jpg)  |
| cap | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1168/60/22/60 = 37% [26-49] (+8; 25) |   | [画像](examples/l20lite__pillbottle__lying__cap__tripod.jpg)  |
| cap | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1190/60/12/60 = 20% [12-32] (+1; 10) |   | [画像](examples/l20lite__pillbottle__lying__cap__pinch_ti.jpg)  |
| cap | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1265/60/7/60 = 12% [6-22] (+0; 4) |   | [画像](examples/l20lite__pillbottle__lying__cap__pinch_tm.jpg)  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2622/60/10/60 = 17% [9-28] (+6; 12) |   | [画像](examples/l20lite__pillbottle__lying__cap__lateral.jpg)  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## pillbottle (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 14243/60/1/60 = 2% [0-9] (+0; 1) |   | [画像](examples/l20lite__pillbottle__standing__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 658 (27%) | 1105/1116 = 99% [98-99] | 100%/100%/100% | 3/40/289 → 5/52/372 | 688/60/56/60 = 93% [84-97] (+53; 108) | side:972 top:77 oblique:56 ; palm sideways/thumb level:980 palm down/thumb level:83 palm sideways/thumb down:26 | [画像](examples/l20lite__pillbottle__standing__body__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 0 |
| body | 3指つまみ | **成立** | 順位 | 11 (0%) | 5/11 = 45% [21-72] | 60%/100%/100% | 0/0/0 → 0/0/2 | 677/60/52/60 = 87% [76-93] (+2; 54) | top:5 ; palm down/thumb level:4 palm down/thumb down:1 | [画像](examples/l20lite__pillbottle__standing__body__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 157 |
| body | 親指+人差し指 | **成立** | 生成 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 465/60/49/60 = 82% [70-89] (+2; 50) |   | [画像](examples/l20lite__pillbottle__standing__body__pinch_ti.jpg)  |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 665/60/54/60 = 90% [80-95] (+0; 53) |   | [画像](examples/l20lite__pillbottle__standing__body__pinch_tm.jpg)  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 344/60/47/60 = 78% [66-87] (+7; 54) |   | [画像](examples/l20lite__pillbottle__standing__body__lateral.jpg)  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 21 (1%) | 0/21 = 0% [0-15] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 8 (0%) | 6/8 = 75% [41-93] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | oblique:5 side:1 ; palm sideways/thumb level:6 | 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 371 |
| body+cap | 4-5指つまみ(掌なし) | **成立** |  | 244 (10%) | 260/270 = 96% [93-98] | 99%/100%/100% | 1/5/56 → 1/5/115 | 0/0/- (+33; 30) | side:130 top:82 oblique:48 ; palm sideways/thumb level:151 palm down/thumb level:89 palm sideways/thumb down:8 | 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 1 |
| body+cap | 3指つまみ | **成立** |  | 36 (2%) | 20/37 = 54% [38-69] | 60%/95%/100% | 0/0/4 → 0/0/11 | 0/0/- (+6; 4) | side:9 top:9 oblique:2 ; palm sideways/thumb level:11 palm down/thumb level:8 palm sideways/thumb down:1 | 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 187 |
| body+cap | 親指+人差し指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| cap | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/0% | 0/0/0 → 0/0/0 | 2444/60/4/60 = 7% [3-16] (+2; 5) | oblique:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__pillbottle__standing__cap__power.jpg) 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 289 |
| cap | 4-5指つまみ(掌なし) | **成立** |  | 84 (4%) | 84/87 = 97% [90-99] | 99%/100%/43% | 0/0/14 → 0/1/41 | 359/60/27/60 = 45% [33-58] (+10; 36) | top:54 side:20 oblique:10 ; palm down/thumb level:57 palm sideways/thumb level:23 palm sideways/thumb up:2 | [画像](examples/l20lite__pillbottle__standing__cap__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 104 |
| cap | 3指つまみ | **成立** |  | 31 (1%) | 35/35 = 100% [90-100] | 97%/100%/71% | 0/0/4 → 0/0/13 | 465/60/20/60 = 33% [23-46] (+12; 29) | side:18 top:17 ; palm down/thumb level:17 palm sideways/thumb level:13 palm down/thumb down:3 | [画像](examples/l20lite__pillbottle__standing__cap__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/pillbottle_seed0_full_diffusion__all_d68d543.json rank 121 |
| cap | 親指+人差し指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 242/60/24/60 = 40% [29-53] (+13; 36) |   | [画像](examples/l20lite__pillbottle__standing__cap__pinch_ti.jpg)  |
| cap | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 283/60/25/60 = 42% [30-54] (+2; 23) |   | [画像](examples/l20lite__pillbottle__standing__cap__pinch_tm.jpg)  |
| cap | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 340/60/9/60 = 15% [8-26] (+14; 19) |   | [画像](examples/l20lite__pillbottle__standing__cap__lateral.jpg)  |
| cap | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| cap | その他 | **未確認** | 探索不足 | 16 (1%) | 0/17 = 0% [0-18] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## can (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21082/124/12/124 = 10% [6-16] (+0; 7) |   | [画像](examples/l20lite__can__lying__body__power.jpg)  |
| body | 4-5指つまみ(掌なし) | **成立** |  | 8 (2%) | 8/8 = 100% [68-100] | 100%/100%/88% | 0/0/3 → 1/4/8 | 1117/60/41/60 = 68% [56-79] (+51; 86) | top:8 ; palm down/thumb level:8 | [画像](examples/l20lite__can__lying__body__multi_tip.jpg) 2026-12-09_placements-l20lite/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 51 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 3指つまみ | **成立** | 順位 | 3 (1%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/1/1 | 673/60/31/60 = 52% [39-64] (+11; 34) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__can__lying__body__tripod.jpg) 2026-12-09_placements-l20lite/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 145 / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 668/60/21/60 = 35% [24-48] (+6; 16) |   | [画像](examples/l20lite__can__lying__body__pinch_ti.jpg)  / 質量×2:× 摩擦×0.5:○ 指の衝突:○ |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 771/60/22/60 = 37% [26-49] (+0; 10) |   | [画像](examples/l20lite__can__lying__body__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1304/60/9/60 = 15% [8-26] (+10; 17) |   | [画像](examples/l20lite__can__lying__body__lateral.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+top | 4-5指つまみ(掌なし) | **成立** | 順位 | 7 (2%) | 6/7 = 86% [49-97] | 100%/100%/100% | 0/0/0 → 0/1/5 | 0/0/- (+58; 54) | top:5 oblique:1 ; palm down/thumb level:5 palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 143 |
| body+top | 3指つまみ | **成立** | 順位 | 5 (1%) | 5/5 = 100% [57-100] | 80%/100%/100% | 0/0/0 → 0/1/3 | 0/0/- (+9; 4) | top:4 side:1 ; palm down/thumb level:4 palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/can@lying_seed0_full_diffusion__all_ab25541.json rank 151 |
| top | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21350/137/2/137 = 1% [0-5] (+0; 1) |   | [画像](examples/l20lite__can__lying__top__power.jpg)  |
| top | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 816/60/16/60 = 27% [17-39] (+0; 13) |   | [画像](examples/l20lite__can__lying__top__multi_tip.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| top | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 741/60/11/60 = 18% [11-30] (+0; 7) |   | [画像](examples/l20lite__can__lying__top__tripod.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| top | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 556/60/15/60 = 25% [16-37] (+0; 10) |   | [画像](examples/l20lite__can__lying__top__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| top | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 598/60/13/60 = 22% [13-34] (+0; 6) |   | [画像](examples/l20lite__can__lying__top__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| top | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| top | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2715/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| top | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## can (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **成立** |  | 66 (3%) | 125/125 = 100% [97-100] | 100%/100%/100% | 0/4/32 → 1/11/45 | 1380/60/17/60 = 28% [19-41] (+2; 17) | side:119 oblique:6 ; palm sideways/thumb level:122 palm sideways/thumb up:3 | [画像](examples/l20lite__can__standing__body__power.jpg) 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 1 / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| body | 4-5指つまみ(掌なし) | **成立** |  | 462 (19%) | 660/664 = 99% [98-100] | 99%/100%/84% | 2/15/188 → 5/40/353 | 271/60/48/60 = 80% [68-88] (+51; 94) | side:332 top:238 oblique:90 ; palm sideways/thumb level:387 palm down/thumb level:253 palm sideways/thumb up:8 | [画像](examples/l20lite__can__standing__body__multi_tip.jpg) 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 0 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 3指つまみ | **成立** |  | 107 (4%) | 116/149 = 78% [71-84] | 96%/99%/69% | 0/0/29 → 0/3/68 | 199/60/48/60 = 80% [68-88] (+19; 65) | top:91 side:22 oblique:3 ; palm down/thumb level:90 palm sideways/thumb level:21 palm sideways/thumb down:3 | [画像](examples/l20lite__can__standing__body__tripod.jpg) 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 44 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 親指+人差し指 | **成立** | 生成 | 11 (0%) | 0/13 = 0% [0-23] | -/-/- | 0/0/0 → 0/0/0 | 178/60/42/60 = 70% [57-80] (+13; 49) |   | [画像](examples/l20lite__can__standing__body__pinch_ti.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 195/60/53/60 = 88% [78-94] (+4; 48) |   | [画像](examples/l20lite__can__standing__body__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 280/60/23/60 = 38% [27-51] (+19; 39) |   | [画像](examples/l20lite__can__standing__body__lateral.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 20 (1%) | 0/21 = 0% [0-15] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+top | 握り込み(掌+親指+3指以上) | **成立** |  | 50 (2%) | 54/58 = 93% [84-97] | 98%/100%/100% | 0/2/18 → 0/3/31 | 0/0/- (+0; 0) | side:47 oblique:7 ; palm sideways/thumb level:49 palm sideways/thumb down:3 palm down/thumb down:2 | 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 25 |
| body+top | 4-5指つまみ(掌なし) | **成立** |  | 37 (2%) | 22/40 = 55% [40-69] | 95%/91%/100% | 0/0/6 → 0/0/8 | 0/0/- (+4; 3) | side:10 top:9 oblique:3 ; palm sideways/thumb level:9 palm down/thumb level:8 palm sideways/thumb down:4 | 2026-12-09_l20lite/trials/can_seed0_single_diffusion__all_0c1d453.json rank 86 |
| body+top | 3指つまみ | **成立** |  | 64 (3%) | 33/65 = 51% [39-63] | 52%/97%/100% | 0/0/6 → 0/0/13 | 0/0/- (+9; 4) | side:23 oblique:7 top:3 ; palm sideways/thumb level:20 palm sideways/thumb down:6 palm down/thumb level:4 | 2026-12-09_l20lite/trials/can_seed0_full_diffusion__all_0c1d453.json rank 237 |
| body+top | 親指+人差し指 | **持ち上げのみ** | 生成 | 8 (0%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+top | 親指+中指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+top | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+top | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 1) |   |  |
| top | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1838/60/14/60 = 23% [14-35] (+0; 13) |   | [画像](examples/l20lite__can__standing__top__power.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| top | 4-5指つまみ(掌なし) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 650/60/4/60 = 7% [3-16] (+0; 3) |   | [画像](examples/l20lite__can__standing__top__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| top | 3指つまみ | **成立** | 順位 | 3 (0%) | 1/3 = 33% [6-79] | 0%/100%/0% | 0/0/0 → 0/0/0 | 687/60/7/60 = 12% [6-22] (+2; 4) | side:1 ; palm down/thumb down:1 | [画像](examples/l20lite__can__standing__top__tripod.jpg) 2026-12-09_l20lite/trials/can_seed2_single_diffusion__all_0c1d453.json rank 341 / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| top | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 420/60/11/60 = 18% [11-30] (+4; 3) |   | [画像](examples/l20lite__can__standing__top__pinch_ti.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| top | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 660/60/18/60 = 30% [20-43] (+1; 11) |   | [画像](examples/l20lite__can__standing__top__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| top | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| top | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 725/60/4/60 = 7% [3-16] (+2; 2) |   | [画像](examples/l20lite__can__standing__top__lateral.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| top | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| top | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## flat_cup (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| bottom | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20974/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| bottom | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| bottom | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom+rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom+rim+wall | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/flat_cup_seed2_single_diffusion__all_0c1d453.json rank 290 |
| bottom+wall | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+0; 0) | top:1 ; palm sideways/thumb level:1 | 2026-12-09_l20lite/trials/flat_cup_seed2_full_diffusion__all_0c1d453.json rank 321 |
| rim | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 13035/60/7/60 = 12% [6-22] (+2; 4) |   | [画像](examples/l20lite__flat_cup__upright__rim__power.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| rim | 4-5指つまみ(掌なし) | **成立** |  | 37 (2%) | 48/57 = 84% [73-91] | 100%/100%/0% | 0/1/4 → 1/12/17 | 414/60/2/60 = 3% [1-11] (+20; 20) | top:40 oblique:6 side:2 ; palm down/thumb level:40 palm sideways/thumb level:8 | [画像](examples/l20lite__flat_cup__upright__rim__multi_tip.jpg) 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 171 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| rim | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 187/60/5/60 = 8% [4-18] (+0; 3) |   | [画像](examples/l20lite__flat_cup__upright__rim__tripod.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| rim | 親指+人差し指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 302/120/3/120 = 2% [1-7] (+1; 0) |   | [画像](examples/l20lite__flat_cup__upright__rim__pinch_ti.jpg)  |
| rim | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 418/120/12/120 = 10% [6-17] (+1; 2) |   | [画像](examples/l20lite__flat_cup__upright__rim__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1114/120/0/120 = 0% [0-3] (+1; 0) |   |  |
| rim | 縁を外から挟む | **成立** | 順位 | 9 (0%) | 1/9 = 11% [2-44] | 100%/100%/0% | 0/0/0 → 0/1/1 | 428/120/3/120 = 2% [1-7] (+27; 23) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__flat_cup__upright__rim__rim_outside.jpg) 2026-12-09_l20lite/trials/flat_cup_seed1_single_diffusion__all_0c1d453.json rank 122 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| rim | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 引っ掛け(3本以上) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | その他 | **未確認** | 探索不足 | 8 (0%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim+wall | 握り込み(掌+親指+3指以上) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| rim+wall | 4-5指つまみ(掌なし) | **成立** |  | 57 (2%) | 86/93 = 92% [85-96] | 100%/99%/33% | 1/2/6 → 5/26/42 | 0/0/- (+54; 50) | top:76 oblique:9 side:1 ; palm down/thumb level:78 palm sideways/thumb level:8 | 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 160 |
| rim+wall | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+15; 9) |   |  |
| rim+wall | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+36; 15) |   |  |
| rim+wall | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+11; 3) |   |  |
| rim+wall | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 0) |   |  |
| rim+wall | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+41; 10) |   |  |
| rim+wall | 縁を外から挟む | **成立** |  | 32 (1%) | 36/41 = 88% [74-95] | 94%/94%/36% | 0/0/1 → 0/12/21 | 0/0/- (+30; 23) | side:30 oblique:4 top:2 ; palm sideways/thumb level:31 palm down/thumb level:5 | 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 197 |
| wall | 握り込み(掌+親指+3指以上) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20631/131/2/131 = 2% [0-5] (+0; 0) |   | [画像](examples/l20lite__flat_cup__upright__wall__power.jpg)  |
| wall | 4-5指つまみ(掌なし) | **成立** | 順位 | 3 (0%) | 3/3 = 100% [44-100] | 100%/100%/0% | 0/0/0 → 0/2/2 | 806/60/23/60 = 38% [27-51] (+28; 50) | oblique:2 side:1 ; palm sideways/thumb level:3 | [画像](examples/l20lite__flat_cup__upright__wall__multi_tip.jpg) 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 164 / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| wall | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/1/2 | 446/60/16/60 = 27% [17-39] (+31; 45) | top:1 oblique:1 ; palm sideways/thumb level:1 palm down/thumb level:1 | [画像](examples/l20lite__flat_cup__upright__wall__tripod.jpg) 2026-12-09_l20lite/trials/flat_cup_seed1_single_diffusion__all_0c1d453.json rank 149 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| wall | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 321/60/22/60 = 37% [26-49] (+23; 35) |   | [画像](examples/l20lite__flat_cup__upright__wall__pinch_ti.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| wall | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 524/60/33/60 = 55% [42-67] (+6; 23) |   | [画像](examples/l20lite__flat_cup__upright__wall__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| wall | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2992/120/1/120 = 1% [0-5] (+11; 11) |   | [画像](examples/l20lite__flat_cup__upright__wall__lateral.jpg)  |
| wall | 縁を外から挟む | **成立** |  | 4 (0%) | 4/4 = 100% [51-100] | 100%/100%/75% | 0/0/1 → 0/1/4 | 400/60/16/60 = 27% [17-39] (+18; 31) | side:3 top:1 ; palm sideways/thumb level:4 | [画像](examples/l20lite__flat_cup__upright__wall__rim_outside.jpg) 2026-12-09_l20lite/trials/flat_cup_seed0_full_diffusion__all_0c1d453.json rank 324 / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| wall | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | その他 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## flat_cup (upside_down)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| bottom | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 23863/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| bottom | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/4/0/4 = 0% [0-49] (+0; 0) |   |  |
| bottom | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/15/0/15 = 0% [0-20] (+0; 0) |   |  |
| bottom | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/18/0/18 = 0% [0-18] (+0; 0) |   |  |
| bottom | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/5/0/5 = 0% [0-43] (+0; 0) |   |  |
| bottom | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/11/0/11 = 0% [0-26] (+0; 0) |   |  |
| bottom | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| bottom | その他 | **未確認** | 探索不足 | 5 (1%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 41226/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| rim | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 24856/63/8/63 = 13% [7-23] (+0; 8) |   | [画像](examples/l20lite__flat_cup__upside_down__rim__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| rim | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 24006/63/0/63 = 0% [0-6] (+0; 0) |   |  |
| rim | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 24192/68/0/68 = 0% [0-5] (+0; 0) |   |  |
| rim | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 23156/70/0/70 = 0% [0-5] (+0; 0) |   |  |
| rim | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/52/0/52 = 0% [0-7] (+0; 0) |   |  |
| rim | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/13/1/13 = 8% [1-33] (+0; 1) |   | [画像](examples/l20lite__flat_cup__upside_down__rim__rim_outside.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| rim | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| rim+wall | 4-5指つまみ(掌なし) | **成立** | 順位 | 8 (2%) | 8/8 = 100% [68-100] | 100%/100%/38% | 0/0/0 → 0/2/8 | 0/0/- (+11; 11) | top:8 ; palm down/thumb level:8 | 2026-12-09_placements-l20lite/trials/flat_cup@upside_down_seed0_full_diffusion__all_ab25541.json rank 125 |
| rim+wall | 縁を外から挟む | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 9) |   |  |
| wall | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20699/124/0/124 = 0% [0-3] (+0; 0) |   |  |
| wall | 4-5指つまみ(掌なし) | **成立** | 順位 | 16 (4%) | 16/16 = 100% [81-100] | 100%/100%/38% | 0/0/0 → 0/4/14 | 1678/60/40/60 = 67% [54-77] (+134; 166) | top:12 oblique:3 side:1 ; palm down/thumb level:12 palm sideways/thumb level:4 | [画像](examples/l20lite__flat_cup__upside_down__wall__multi_tip.jpg) 2026-12-09_placements-l20lite/trials/flat_cup@upside_down_seed0_full_diffusion__all_ab25541.json rank 126 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| wall | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1707/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| wall | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1461/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| wall | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1822/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| wall | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3745/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| wall | 縁を外から挟む | **成立** | 順位 | 3 (1%) | 1/3 = 33% [6-79] | 100%/100%/0% | 0/0/0 → 0/0/1 | 610/60/49/60 = 82% [70-89] (+512; 527) | top:1 ; palm down/thumb level:1 | [画像](examples/l20lite__flat_cup__upside_down__wall__rim_outside.jpg) 2026-12-09_placements-l20lite/trials/flat_cup@upside_down_seed0_full_diffusion__all_ab25541.json rank 246 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| wall | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| wall | その他 | **未確認** | 探索不足 | 3 (1%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## teapot (upright)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 22173/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 19 (1%) | 0/24 = 0% [0-14] | -/-/- | 0/0/0 → 0/0/0 | 29489/105/0/105 = 0% [0-4] (+0; 0) |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 26437/111/0/111 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 27289/108/0/108 = 0% [0-3] (+0; 0) |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 27970/105/0/105 = 0% [0-4] (+0; 0) |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/13/0/13 = 0% [0-23] (+0; 0) |   |  |
| body | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 15 (1%) | 0/15 = 0% [0-20] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle | 握り込み(掌+親指+3指以上) | **持ち上げのみ** |  | 1 (0%) | 3/3 = 100% [44-100] | 100%/0%/100% | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) | top:2 side:1 ; palm down/thumb level:2 palm sideways/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/teapot_seed2_full_diffusion__all_d68d543.json rank 243 |
| body+handle | 4-5指つまみ(掌なし) | **成立** |  | 36 (2%) | 28/51 = 55% [41-68] | 100%/82%/100% | 0/0/5 → 0/0/7 | 0/0/- (+5; 4) | side:17 oblique:8 top:3 ; palm sideways/thumb level:18 palm down/thumb level:5 palm sideways/thumb down:2 | 2026-12-09_meshfit-l20lite/trials/teapot_seed0_full_diffusion__all_d68d543.json rank 76 |
| body+handle | 3指つまみ | **持ち上げのみ** | 生成 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body+handle | 親指+薬指/小指 | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle | 引っ掛け(指1本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle | 引っ掛け(指2本) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 0) |   |  |
| body+handle | 引っ掛け(3本以上) | **持ち上げのみ** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| body+handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 9 (0%) | 6/11 = 55% [28-79] | 100%/67%/100% | 0/0/2 → 0/0/2 | 0/0/- (+0; 0) | side:3 top:2 oblique:1 ; palm sideways/thumb level:3 palm down/thumb level:2 palm down/thumb down:1 | 2026-12-09_meshfit-l20lite/trials/teapot_seed1_full_diffusion__all_d68d543.json rank 93 |
| body+handle | 穴に指+親指で取っ手を上から押さえる | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle+lid | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 3 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle+lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+handle+lid | 穴に指+親指(胴や側面を押さえる) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 22 (1%) | 0/28 = 0% [0-12] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 13 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid+spout | 3指つまみ | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 90 (4%) | 0/140 = 0% [0-3] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 3指つまみ | **未確認** | 探索不足 | 35 (1%) | 0/66 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 親指+中指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 85 (4%) | 122/122 = 100% [97-100] | 97%/39%/80% | 0/0/27 → 0/1/37 | 3147/60/30/60 = 50% [38-62] (+7; 36) | top:54 side:44 oblique:23 below:1 ; palm down/thumb level:55 palm sideways/thumb level:45 palm down/thumb down:17 | [画像](examples/l20lite__teapot__upright__handle__power.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed0_full_diffusion__all_d68d543.json rank 39 |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 117 (5%) | 154/173 = 89% [83-93] | 95%/52%/91% | 0/1/43 → 1/3/64 | 535/60/3/60 = 5% [2-14] (+14; 10) | top:68 side:49 oblique:37 ; palm sideways/thumb level:69 palm down/thumb level:55 palm down/thumb down:17 | [画像](examples/l20lite__teapot__upright__handle__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed0_full_diffusion__all_d68d543.json rank 19 |
| handle | 3指つまみ | **成立** |  | 59 (2%) | 53/110 = 48% [39-57] | 91%/13%/92% | 0/0/18 → 0/3/23 | 415/60/5/60 = 8% [4-18] (+55; 36) | top:27 oblique:15 side:9 below:2 ; palm down/thumb level:20 palm sideways/thumb level:13 palm down/thumb down:9 | [画像](examples/l20lite__teapot__upright__handle__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed0_full_diffusion__all_d68d543.json rank 28 |
| handle | 親指+人差し指 | **成立** |  | 6 (0%) | 5/13 = 38% [18-64] | 60%/0%/100% | 0/0/0 → 0/0/2 | 543/120/3/120 = 2% [1-7] (+32; 21) | side:2 top:2 oblique:1 ; palm down/thumb level:2 palm sideways/thumb level:1 palm sideways/thumb up:1 | [画像](examples/l20lite__teapot__upright__handle__pinch_ti.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed1_full_diffusion__all_d68d543.json rank 131 |
| handle | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 552/120/5/120 = 4% [2-9] (+4; 1) |   | [画像](examples/l20lite__teapot__upright__handle__pinch_tm.jpg)  |
| handle | 親指+薬指/小指 | **持ち上げのみ** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** |  | 2 (0%) | 1/6 = 17% [3-56] | 100%/0%/100% | 0/0/1 → 0/0/1 | 682/60/3/60 = 5% [2-14] (+2; 1) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__teapot__upright__handle__lateral.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed1_full_diffusion__all_d68d543.json rank 84 |
| handle | 引っ掛け(指1本) | **持ち上げのみ** | 生成 | 0 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 5380/120/8/120 = 7% [3-13] (+8; 0) |   | [画像](examples/l20lite__teapot__upright__handle__hook1.jpg)  |
| handle | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20806/120/5/120 = 4% [2-9] (+4; 3) |   | [画像](examples/l20lite__teapot__upright__handle__hook2.jpg)  |
| handle | 引っ掛け(3本以上) | **成立** | 生成 | 0 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| handle | 指と掌で挟む(親指なし) | **成立** |  | 2 (0%) | 3/4 = 75% [30-95] | 67%/33%/100% | 0/0/0 → 0/0/0 | 0/0/- (+4; 3) | side:2 top:1 ; palm sideways/thumb level:1 palm sideways/thumb down:1 palm down/thumb level:1 | 2026-12-09_meshfit-l20lite/trials/teapot_seed2_single_diffusion__all_d68d543.json rank 115 |
| handle | 穴に指+親指(胴や側面を押さえる) | **成立** |  | 33 (1%) | 47/53 = 89% [77-95] | 91%/51%/81% | 0/3/11 → 0/4/13 | 5458/60/2/60 = 3% [1-11] (+12; 11) | side:19 top:19 oblique:7 below:2 ; palm down/thumb level:18 palm sideways/thumb level:12 palm down/thumb down:6 | [画像](examples/l20lite__teapot__upright__handle__through_thumb.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed0_full_diffusion__all_d68d543.json rank 42 |
| handle | 穴に指+親指で取っ手を上から押さえる | **成立** |  | 10 (0%) | 12/16 = 75% [51-90] | 100%/25%/83% | 0/0/2 → 0/0/3 | 3788/60/1/60 = 2% [0-9] (+5; 4) | top:8 oblique:3 side:1 ; palm down/thumb level:9 palm sideways/thumb level:1 palm up/thumb up:1 | [画像](examples/l20lite__teapot__upright__handle__through_thumb_top.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed0_single_diffusion__all_d68d543.json rank 52 |
| handle | その他 | **未確認** | 探索不足 | 16 (1%) | 0/52 = 0% [0-7] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | through_4f | **不可能** | 手の機構 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   | 取っ手の穴に四指を通す握り込み: 四指の幅 81 mm に対し穴の高さは約 50 mm。入らない |
| handle+lid | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle+lid | 3指つまみ | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle+lid | 穴に指+親指(胴や側面を押さえる) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21929/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 5 (0%) | 0/8 = 0% [0-32] | -/-/- | 0/0/0 → 0/0/0 | 10984/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 3指つまみ | **未確認** | 探索不足 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 6427/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4533/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4905/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 15219/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| lid | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 18 (1%) | 0/24 = 0% [0-14] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 3指つまみ | **未確認** | 探索不足 | 11 (0%) | 0/15 = 0% [0-20] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 引っ掛け(3本以上) | **未確認** | 探索不足 | 1 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| lid+spout | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| spout | 握り込み(掌+親指+3指以上) | **成立** |  | 15 (1%) | 14/21 = 67% [45-83] | 64%/86%/86% | 0/1/5 → 0/1/6 | 2179/60/8/60 = 13% [7-24] (+1; 4) | side:10 below:4 ; palm down/thumb down:6 palm up/thumb up:3 palm sideways/thumb level:3 | [画像](examples/l20lite__teapot__upright__spout__power.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed1_single_diffusion__all_d68d543.json rank 8 |
| spout | 4-5指つまみ(掌なし) | **成立** |  | 54 (2%) | 8/77 = 10% [5-19] | 50%/75%/100% | 0/2/5 → 0/2/6 | 796/120/4/120 = 3% [1-8] (+5; 3) | side:6 oblique:2 ; palm sideways/thumb up:4 palm sideways/thumb down:1 palm up/thumb up:1 | [画像](examples/l20lite__teapot__upright__spout__multi_tip.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed0_full_diffusion__all_d68d543.json rank 82 |
| spout | 3指つまみ | **成立** |  | 129 (5%) | 35/180 = 19% [14-26] | 29%/80%/89% | 1/3/14 → 1/5/15 | 481/120/2/120 = 2% [0-6] (+8; 1) | side:25 below:4 oblique:3 top:3 ; palm sideways/thumb level:14 palm down/thumb down:9 palm sideways/thumb down:5 | [画像](examples/l20lite__teapot__upright__spout__tripod.jpg) 2026-12-09_meshfit-l20lite/trials/teapot_seed0_full_diffusion__all_d68d543.json rank 3 |
| spout | 親指+人差し指 | **未確認** | 探索不足 | 32 (1%) | 0/39 = 0% [0-9] | -/-/- | 0/0/0 → 0/0/0 | 470/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| spout | 親指+中指 | **持ち上げのみ** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 544/120/2/120 = 2% [0-6] (+0; 0) |   | [画像](examples/l20lite__teapot__upright__spout__pinch_tm.jpg)  |
| spout | 親指+薬指/小指 | **未確認** | 探索不足 | 2 (0%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| spout | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1199/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| spout | 引っ掛け(指1本) | **未確認** | 探索不足 | 7 (0%) | 0/11 = 0% [0-26] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| spout | 指と掌で挟む(親指なし) | **持ち上げのみ** |  | 11 (0%) | 1/13 = 8% [1-33] | 0%/100%/100% | 0/0/1 → 0/0/1 | 0/0/- (+0; 0) | side:1 ; palm up/thumb up:1 | 2026-12-09_meshfit-l20lite/trials/teapot_seed1_single_diffusion__all_d68d543.json rank 67 |
| spout | その他 | **未確認** | 探索不足 | 37 (2%) | 0/58 = 0% [0-6] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_screw_short (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40074/65/0/65 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20290/66/0/66 = 0% [0-6] (+0; 0) |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20114/76/0/76 = 0% [0-5] (+0; 0) |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 19009/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20138/105/0/105 = 0% [0-4] (+0; 0) |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21462/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40067/65/0/65 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20514/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20190/78/0/78 = 0% [0-5] (+0; 0) |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20126/99/0/99 = 0% [0-4] (+0; 0) |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20157/96/0/96 = 0% [0-4] (+0; 0) |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21129/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_screw_short (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40127/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20376/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20118/92/0/92 = 0% [0-4] (+0; 0) |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 13354/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20107/111/0/111 = 0% [0-3] (+0; 0) |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20922/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40094/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 8478/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2597/120/0/120 = 0% [0-3] (+3; 3) |   |  |
| shaft | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1713/60/5/60 = 8% [4-18] (+63; 57) |   | [画像](examples/l20lite__stemfie_screw_short__standing__shaft__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2378/60/4/60 = 7% [3-16] (+22; 18) |   | [画像](examples/l20lite__stemfie_screw_short__standing__shaft__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5238/120/0/120 = 0% [0-3] (+28; 24) |   |  |
| shaft | 引っ掛け(指2本) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+13; 9) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **未確認** | 探索不足 | 3 (1%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_screw_long (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40076/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20329/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| head | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20126/72/0/72 = 0% [0-5] (+0; 0) |   |  |
| head | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20111/100/0/100 = 0% [0-4] (+0; 0) |   |  |
| head | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20127/98/0/98 = 0% [0-4] (+0; 0) |   |  |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21548/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40077/65/0/65 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20656/63/0/63 = 0% [0-6] (+0; 0) |   |  |
| shaft | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20270/64/0/64 = 0% [0-6] (+0; 0) |   |  |
| shaft | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20132/92/0/92 = 0% [0-4] (+0; 0) |   |  |
| shaft | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20186/89/0/89 = 0% [0-4] (+0; 0) |   |  |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21505/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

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
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40062/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20293/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20088/63/0/63 = 0% [0-6] (+0; 0) |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20069/85/0/85 = 0% [0-4] (+0; 0) |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20119/72/0/72 = 0% [0-5] (+0; 0) |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21388/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 0 (0%) | 0/14 = 0% [0-22] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_washer (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40067/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20585/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20252/62/0/62 = 0% [0-6] (+0; 0) |   |  |
| body | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20148/70/0/70 = 0% [0-5] (+0; 0) |   |  |
| body | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20242/69/0/69 = 0% [0-5] (+0; 0) |   |  |
| body | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21803/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 0 (0%) | 0/11 = 0% [0-26] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## stemfie_beam (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| end | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40144/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| end | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 6911/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| end | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1595/60/1/60 = 2% [0-9] (+1; 2) |   | [画像](examples/l20lite__stemfie_beam__lying__end__tripod.jpg)  |
| end | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1018/60/10/60 = 17% [9-28] (+11; 15) |   | [画像](examples/l20lite__stemfie_beam__lying__end__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| end | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1345/60/8/60 = 13% [7-24] (+5; 8) |   | [画像](examples/l20lite__stemfie_beam__lying__end__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:× |
| end | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| end | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21528/116/0/116 = 0% [0-3] (+4; 2) |   |  |
| end | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| end+middle | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 4) |   |  |
| end+middle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 3) |   |  |
| end+middle | 親指+中指 | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 0) |   |  |
| end+middle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| middle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40194/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| middle | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 7290/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| middle | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2468/60/5/60 = 8% [4-18] (+3; 6) |   | [画像](examples/l20lite__stemfie_beam__lying__middle__tripod.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| middle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1372/60/12/60 = 20% [12-32] (+6; 15) |   | [画像](examples/l20lite__stemfie_beam__lying__middle__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| middle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1738/60/12/60 = 20% [12-32] (+2; 9) |   | [画像](examples/l20lite__stemfie_beam__lying__middle__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| middle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21646/85/0/85 = 0% [0-4] (+10; 8) |   |  |
| middle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | その他 | **未確認** | 探索不足 | 0 (0%) | 0/19 = 0% [0-17] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_peg_round (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40135/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 10103/120/0/120 = 0% [0-3] (+1; 1) |   |  |
| body | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2554/60/3/60 = 5% [2-14] (+9; 7) |   | [画像](examples/l20lite__nist_peg_round__lying__body__tripod.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1916/60/16/60 = 27% [17-39] (+13; 18) |   | [画像](examples/l20lite__nist_peg_round__lying__body__pinch_ti.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 1753/60/24/60 = 40% [29-53] (+10; 28) |   | [画像](examples/l20lite__nist_peg_round__lying__body__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 2) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 19666/120/0/120 = 0% [0-3] (+3; 3) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 1 (0%) | 0/9 = 0% [0-30] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_peg_square (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40137/60/0/60 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 10270/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2237/60/1/60 = 2% [0-9] (+0; 1) |   | [画像](examples/l20lite__nist_peg_square__lying__body__tripod.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1123/60/12/60 = 20% [12-32] (+4; 6) |   | [画像](examples/l20lite__nist_peg_square__lying__body__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1774/60/12/60 = 20% [12-32] (+1; 9) |   | [画像](examples/l20lite__nist_peg_square__lying__body__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 21853/96/0/96 = 0% [0-4] (+1; 1) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_bolt_m16 (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40155/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3527/60/3/60 = 5% [2-14] (+0; 2) |   | [画像](examples/l20lite__nist_bolt_m16__lying__head__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| head | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1355/60/2/60 = 3% [1-11] (+3; 3) |   | [画像](examples/l20lite__nist_bolt_m16__lying__head__tripod.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| head | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 957/60/24/60 = 40% [29-53] (+20; 40) |   | [画像](examples/l20lite__nist_bolt_m16__lying__head__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| head | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 863/60/34/60 = 57% [44-68] (+8; 33) |   | [画像](examples/l20lite__nist_bolt_m16__lying__head__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| head | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5181/120/0/120 = 0% [0-3] (+2; 1) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head+shaft | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+3; 3) |   |  |
| head+shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+27; 17) |   |  |
| head+shaft | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/0 → 0/1/1 | 0/0/- (+20; 13) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/nist_bolt_m16@lying_seed0_full_diffusion__all_ab25541.json rank 297 |
| head+shaft | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+12; 7) |   |  |
| head+shaft | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+4; 3) |   |  |
| head+shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 3) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40165/62/0/62 = 0% [0-6] (+0; 0) |   |  |
| shaft | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4064/60/5/60 = 8% [4-18] (+0; 4) |   | [画像](examples/l20lite__nist_bolt_m16__lying__shaft__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1814/60/11/60 = 18% [11-30] (+4; 13) |   | [画像](examples/l20lite__nist_bolt_m16__lying__shaft__tripod.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| shaft | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1290/60/18/60 = 30% [20-43] (+4; 20) |   | [画像](examples/l20lite__nist_bolt_m16__lying__shaft__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 1416/60/27/60 = 45% [33-58] (+0; 22) |   | [画像](examples/l20lite__nist_bolt_m16__lying__shaft__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 10952/120/0/120 = 0% [0-3] (+4; 4) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **未確認** | 探索不足 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_bolt_m16 (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| head | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40127/61/0/61 = 0% [0-6] (+0; 0) |   |  |
| head | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2526/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| head | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 639/60/14/60 = 23% [14-35] (+3; 15) |   | [画像](examples/l20lite__nist_bolt_m16__standing__head__tripod.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| head | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 387/60/39/60 = 65% [52-76] (+6; 43) |   | [画像](examples/l20lite__nist_bolt_m16__standing__head__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| head | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 445/60/28/60 = 47% [35-59] (+11; 36) |   | [画像](examples/l20lite__nist_bolt_m16__standing__head__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| head | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 9454/120/0/120 = 0% [0-3] (+1; 1) |   |  |
| head | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head | その他 | **未確認** | 探索不足 | 20 (1%) | 0/20 = 0% [0-16] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| head+shaft | 3指つまみ | **成立** |  | 12 (0%) | 18/18 = 100% [82-100] | 94%/100%/100% | 1/1/6 → 1/7/12 | 0/0/- (+54; 49) | side:18 ; palm sideways/thumb level:18 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 0 |
| head+shaft | 親指+人差し指 | **成立** | 生成 | 4 (0%) | 0/4 = 0% [0-49] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+34; 25) |   |  |
| head+shaft | 親指+中指 | **成立** | 生成 | 2 (0%) | 0/2 = 0% [0-66] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+46; 33) |   |  |
| head+shaft | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+6; 5) |   |  |
| head+shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+2; 2) |   |  |
| head+shaft | 指と掌で挟む(親指なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+9; 9) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 29858/163/2/163 = 1% [0-4] (+0; 1) |   | [画像](examples/l20lite__nist_bolt_m16__standing__shaft__power.jpg)  |
| shaft | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 481/120/1/120 = 1% [0-5] (+0; 1) |   | [画像](examples/l20lite__nist_bolt_m16__standing__shaft__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 3指つまみ | **成立** |  | 44 (2%) | 55/55 = 100% [93-100] | 100%/89%/89% | 0/0/14 → 1/10/44 | 296/60/11/60 = 18% [11-30] (+51; 49) | side:49 oblique:3 top:3 ; palm sideways/thumb level:51 palm down/thumb level:4 | [画像](examples/l20lite__nist_bolt_m16__standing__shaft__tripod.jpg) 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 26 / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| shaft | 親指+人差し指 | **成立** |  | 31 (1%) | 27/37 = 73% [57-85] | 100%/70%/74% | 0/0/5 → 0/5/22 | 250/60/36/60 = 60% [47-71] (+104; 118) | side:20 oblique:4 top:3 ; palm sideways/thumb level:21 palm down/thumb level:3 palm sideways/thumb down:3 | [画像](examples/l20lite__nist_bolt_m16__standing__shaft__pinch_ti.jpg) 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 207 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+中指 | **成立** | 順位 | 18 (1%) | 9/20 = 45% [26-66] | 100%/100%/100% | 0/0/0 → 0/0/9 | 406/60/32/60 = 53% [41-65] (+72; 82) | top:8 oblique:1 ; palm down/thumb level:9 | [画像](examples/l20lite__nist_bolt_m16__standing__shaft__pinch_tm.jpg) 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_single_diffusion__all_0c1d453.json rank 184 / 質量×2:○ 摩擦×0.5:○ 指の衝突:× |
| shaft | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+12; 11) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/0/2 | 1044/120/0/120 = 0% [0-3] (+17; 9) | top:2 ; palm down/thumb level:2 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed2_full_diffusion__all_0c1d453.json rank 339 |
| shaft | 引っ掛け(指1本) | **未確認** | 探索不足 | 16 (1%) | 0/20 = 0% [0-16] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **成立** |  | 8 (0%) | 9/10 = 90% [60-98] | 78%/89%/100% | 0/0/2 → 1/2/7 | 0/0/- (+4; 3) | side:9 ; palm sideways/thumb level:9 | 2026-12-09_l20lite/trials/nist_bolt_m16_seed0_full_diffusion__all_0c1d453.json rank 168 |
| shaft | その他 | **未確認** | 探索不足 | 227 (9%) | 0/264 = 0% [0-1] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_nut_m16 (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40147/62/0/62 = 0% [0-6] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3445/120/0/120 = 0% [0-3] (+0; 0) |   |  |
| body | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1042/60/2/60 = 3% [1-11] (+15; 11) |   | [画像](examples/l20lite__nist_nut_m16__flat__body__tripod.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 親指+人差し指 | **成立** |  | 1 (0%) | 1/1 = 100% [21-100] | 0%/100%/100% | 0/0/1 → 0/1/1 | 530/60/18/60 = 30% [20-43] (+14; 22) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__nist_nut_m16__flat__body__pinch_ti.jpg) 2026-12-09_l20lite/trials/nist_nut_m16_seed2_single_diffusion__all_0c1d453.json rank 72 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 810/60/22/60 = 37% [26-49] (+11; 19) |   | [画像](examples/l20lite__nist_nut_m16__flat__body__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+5; 2) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 18220/120/0/120 = 0% [0-3] (+2; 1) |   |  |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 5 (0%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## nist_gear_medium (flat)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| body | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40200/80/0/80 = 0% [0-5] (+0; 0) |   |  |
| body | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 2229/60/6/60 = 10% [5-20] (+5; 11) |   | [画像](examples/l20lite__nist_gear_medium__flat__body__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| body | 3指つまみ | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 906/60/6/60 = 10% [5-20] (+25; 24) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__nist_gear_medium__flat__body__tripod.jpg) 2026-12-09_l20lite/trials/nist_gear_medium_seed2_single_diffusion__all_0c1d453.json rank 339 / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+人差し指 | **成立** | 順位 | 3 (0%) | 2/3 = 67% [21-94] | 100%/100%/100% | 0/0/0 → 0/2/2 | 541/60/19/60 = 32% [21-44] (+8; 19) | side:2 ; palm sideways/thumb level:2 | [画像](examples/l20lite__nist_gear_medium__flat__body__pinch_ti.jpg) 2026-12-09_l20lite/trials/nist_gear_medium_seed0_single_diffusion__all_0c1d453.json rank 358 / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+中指 | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 468/60/15/60 = 25% [16-37] (+2; 15) |   | [画像](examples/l20lite__nist_gear_medium__flat__body__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| body | 親指+薬指/小指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| body | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 8754/60/6/60 = 10% [5-20] (+5; 6) |   | [画像](examples/l20lite__nist_gear_medium__flat__body__lateral.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:× |
| body | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| body | その他 | **未確認** | 探索不足 | 35 (1%) | 0/35 = 0% [0-10] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## screwdriver (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| handle | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20144/61/0/61 = 0% [0-6] (+2; 2) |   |  |
| handle | 4-5指つまみ(掌なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 2108/60/14/60 = 23% [14-35] (+11; 24) | top:1 ; palm down/thumb level:1 | [画像](examples/l20lite__screwdriver__lying__handle__multi_tip.jpg) 2026-12-09_l20lite/trials/screwdriver_seed0_single_diffusion__all_0c1d453.json rank 274 / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| handle | 3指つまみ | **成立** | 順位 | 2 (0%) | 2/2 = 100% [34-100] | 100%/100%/100% | 0/0/0 → 0/2/2 | 1050/60/19/60 = 32% [21-44] (+17; 31) | top:1 oblique:1 ; palm down/thumb level:1 palm sideways/thumb level:1 | [画像](examples/l20lite__screwdriver__lying__handle__tripod.jpg) 2026-12-09_l20lite/trials/screwdriver_seed2_full_diffusion__all_0c1d453.json rank 392 / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| handle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 942/60/32/60 = 53% [41-65] (+21; 50) |   | [画像](examples/l20lite__screwdriver__lying__handle__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1293/60/26/60 = 43% [32-56] (+1; 26) |   | [画像](examples/l20lite__screwdriver__lying__handle__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 5265/60/1/60 = 2% [0-9] (+5; 4) |   | [画像](examples/l20lite__screwdriver__lying__handle__lateral.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| handle | 引っ掛け(指1本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | その他 | **未確認** | 探索不足 | 16 (1%) | 0/16 = 0% [0-19] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle+shaft | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| handle+shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| handle+shaft | 親指+人差し指 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 握り込み(掌+親指+3指以上) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20277/60/1/60 = 2% [0-9] (+0; 1) |   | [画像](examples/l20lite__screwdriver__lying__shaft__power.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| shaft | 4-5指つまみ(掌なし) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 3897/60/4/60 = 7% [3-16] (+0; 4) |   | [画像](examples/l20lite__screwdriver__lying__shaft__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 3指つまみ | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1373/60/5/60 = 8% [4-18] (+6; 8) |   | [画像](examples/l20lite__screwdriver__lying__shaft__tripod.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+人差し指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/1/1 | 835/60/5/60 = 8% [4-18] (+14; 7) | side:1 ; palm sideways/thumb level:1 | [画像](examples/l20lite__screwdriver__lying__shaft__pinch_ti.jpg) 2026-12-09_l20lite/trials/screwdriver_seed2_full_diffusion__all_0c1d453.json rank 395 / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 1310/60/8/60 = 13% [7-24] (+0; 5) |   | [画像](examples/l20lite__screwdriver__lying__shaft__pinch_tm.jpg)  / 質量×2:× 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 4998/120/0/120 = 0% [0-3] (+20; 6) |   |  |
| shaft | 引っ掛け(指2本) | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| shaft | その他 | **持ち上げのみ** | 生成 | 5 (0%) | 0/5 = 0% [0-43] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |

## screwdriver (standing)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| handle | 握り込み(掌+親指+3指以上) | **成立** |  | 76 (19%) | 76/76 = 100% [95-100] | 100%/99%/97% | 1/7/51 → 1/9/68 | 769/60/54/60 = 90% [80-95] (+6; 59) | side:72 oblique:4 ; palm sideways/thumb level:69 palm sideways/thumb down:5 palm sideways/thumb up:1 | [画像](examples/l20lite__screwdriver__standing__handle__power.jpg) 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 0 / 質量×2:○ 摩擦×0.5:○ 指の衝突:× |
| handle | 4-5指つまみ(掌なし) | **成立** |  | 9 (2%) | 9/9 = 100% [70-100] | 100%/100%/100% | 0/0/4 → 0/1/5 | 358/60/20/60 = 33% [23-46] (+2; 20) | side:5 oblique:3 top:1 ; palm sideways/thumb level:6 palm down/thumb level:2 palm down/thumb down:1 | [画像](examples/l20lite__screwdriver__standing__handle__multi_tip.jpg) 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 10 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| handle | 3指つまみ | **成立** | 順位 | 5 (1%) | 5/5 = 100% [57-100] | 80%/100%/100% | 0/0/0 → 0/0/0 | 188/60/20/60 = 33% [23-46] (+27; 44) | top:3 oblique:1 side:1 ; palm down/thumb level:3 palm sideways/thumb level:1 palm up/thumb up:1 | [画像](examples/l20lite__screwdriver__standing__handle__tripod.jpg) 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 191 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| handle | 親指+人差し指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 247/60/36/60 = 60% [47-71] (+38; 72) |   | [画像](examples/l20lite__screwdriver__standing__handle__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| handle | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 277/60/48/60 = 80% [68-88] (+2; 48) |   | [画像](examples/l20lite__screwdriver__standing__handle__pinch_tm.jpg)  / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| handle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle | 横つまみ(親指腹と人差し指の側面) | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 367/60/10/60 = 17% [9-28] (+23; 28) |   | [画像](examples/l20lite__screwdriver__standing__handle__lateral.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| handle | 指と掌で挟む(親指なし) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/0% | 0/0/0 → 0/0/1 | 0/0/- (+1; 1) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 117 |
| handle | その他 | **未確認** | 探索不足 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| handle+shaft | 握り込み(掌+親指+3指以上) | **成立** |  | 13 (3%) | 13/13 = 100% [77-100] | 100%/100%/100% | 0/0/5 → 0/0/11 | 0/0/- (+0; 0) | side:11 oblique:1 below:1 ; palm sideways/thumb level:12 palm up/thumb up:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 21 |
| handle+shaft | 3指つまみ | **成立** |  | 7 (2%) | 5/7 = 71% [36-92] | 100%/100%/100% | 0/0/2 → 0/0/4 | 0/0/- (+7; 6) | side:5 ; palm sideways/thumb level:4 palm down/thumb down:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 65 |
| handle+shaft | 親指+人差し指 | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 0%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+3; 1) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 142 |
| handle+shaft | 親指+中指 | **成立** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) |   |  |
| handle+shaft | 親指+薬指/小指 | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 194 |
| handle+shaft | 横つまみ(親指腹と人差し指の側面) | **持ち上げのみ** | 生成 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+1; 0) |   |  |
| handle+shaft | 指と掌で挟む(親指なし) | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 100%/100%/100% | 0/0/0 → 0/0/1 | 0/0/- (+1; 1) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 101 |
| shaft | 握り込み(掌+親指+3指以上) | **成立** | 順位 | 1 (0%) | 1/1 = 100% [21-100] | 100%/100%/100% | 0/0/0 → 0/0/0 | 246/60/4/60 = 7% [3-16] (+1; 5) | side:1 ; palm down/thumb down:1 | [画像](examples/l20lite__screwdriver__standing__shaft__power.jpg) 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 345 / 質量×2:○ 摩擦×0.5:○ 指の衝突:○ |
| shaft | 4-5指つまみ(掌なし) | **成立** | 生成 | 1 (0%) | 0/1 = 0% [0-79] | -/-/- | 0/0/0 → 0/0/0 | 189/60/3/60 = 5% [2-14] (+0; 1) |   | [画像](examples/l20lite__screwdriver__standing__shaft__multi_tip.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 3指つまみ | **成立** | 順位 | 8 (2%) | 3/8 = 38% [14-69] | 100%/67%/100% | 0/0/0 → 0/0/0 | 125/60/8/60 = 13% [7-24] (+16; 17) | top:3 ; palm down/thumb level:3 | [画像](examples/l20lite__screwdriver__standing__shaft__tripod.jpg) 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 358 / 質量×2:○ 摩擦×0.5:○ 指の衝突:× |
| shaft | 親指+人差し指 | **成立** | 生成 | 3 (1%) | 0/3 = 0% [0-56] | -/-/- | 0/0/0 → 0/0/0 | 94/60/15/60 = 25% [16-37] (+47; 46) |   | [画像](examples/l20lite__screwdriver__standing__shaft__pinch_ti.jpg)  / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+中指 | **成立** | 順位 | 2 (0%) | 1/2 = 50% [9-91] | 100%/0%/100% | 0/0/0 → 0/0/0 | 133/60/19/60 = 32% [21-44] (+19; 23) | top:1 ; palm down/thumb level:1 | [画像](examples/l20lite__screwdriver__standing__shaft__pinch_tm.jpg) 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 379 / 質量×2:○ 摩擦×0.5:× 指の衝突:○ |
| shaft | 親指+薬指/小指 | **成立** | 順位 | 3 (1%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/0 | 0/0/- (+2; 1) | side:1 ; palm sideways/thumb level:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 171 |
| shaft | 横つまみ(親指腹と人差し指の側面) | **成立** | 順位 | 3 (1%) | 1/3 = 33% [6-79] | 100%/100%/100% | 0/0/0 → 0/0/0 | 203/120/0/120 = 0% [0-3] (+20; 4) | oblique:1 ; palm down/thumb level:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 349 |
| shaft | 指と掌で挟む(親指なし) | **成立** | 順位 | 15 (4%) | 8/15 = 53% [30-75] | 38%/88%/100% | 0/0/0 → 0/0/0 | 0/0/- (+1; 1) | side:4 top:3 oblique:1 ; palm sideways/thumb level:2 palm sideways/thumb up:2 palm down/thumb level:2 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 211 |
| shaft | その他 | **成立** | 順位 | 39 (10%) | 4/39 = 10% [4-24] | 25%/75%/100% | 0/0/0 → 0/0/0 | 0/0/- (+10; 5) | side:4 ; palm down/thumb down:2 palm sideways/thumb level:1 palm sideways/thumb down:1 | 2026-12-09_placements-l20lite/trials/screwdriver@standing_seed0_full_diffusion__all_ab25541.json rank 286 |

## stemfie_brace (lying)

| 部位 | 型 | 判定 | 足りない原因 | 生成(拡散): 本数 (全候補比) | 生成候補の保持率 | 揺すり/傾き/狙い部位 | 成功が入る順位: 確信度 → 選別後 | 探索: 試行/シミュ/保持率 (+別セル探索での成功数; 揺すり・傾きも可の数) | 成功した接近・手首 | 理由・代表例 |
|---|---|---|---|---|---|---|---|---|---|---|
| end | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| end | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/1/0/1 = 0% [0-79] (+0; 0) |   |  |
| end | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/2/0/2 = 0% [0-66] (+0; 0) |   |  |
| end | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/26/0/26 = 0% [0-13] (+0; 0) |   |  |
| end | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/22/0/22 = 0% [0-15] (+0; 0) |   |  |
| end | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| end | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/0/- (+0; 0) |   |  |
| end | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | 握り込み(掌+親指+3指以上) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 40000/0/- (+0; 0) |   |  |
| middle | 4-5指つまみ(掌なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/0/- (+0; 0) |   |  |
| middle | 3指つまみ | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/7/0/7 = 0% [0-35] (+0; 0) |   |  |
| middle | 親指+人差し指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/27/0/27 = 0% [0-12] (+0; 0) |   |  |
| middle | 親指+中指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/14/0/14 = 0% [0-22] (+0; 0) |   |  |
| middle | 親指+薬指/小指 | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |
| middle | 横つまみ(親指腹と人差し指の側面) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 20000/0/- (+0; 0) |   |  |
| middle | 指と掌で挟む(親指なし) | **未確認** | 探索不足 | 0 (0%) | - | -/-/- | 0/0/0 → 0/0/0 | 0/0/- (+0; 0) |   |  |

## 持ち上げのみ (揺すりで落ちる、または 30° 以上傾く)

| 物体 (置き方) | 部位 | 型 | 生成候補の保持率 | 探索の保持率 |
|---|---|---|---|---|
| mug (lying) | body | 親指+薬指/小指 | - | - (+1) |
| mug (lying) | body+handle | 3指つまみ | 0/1 = 0% [0-79] | - (+1) |
| mug (upright) | body+handle | 横つまみ(親指腹と人差し指の側面) | - | - (+1) |
| mug (upright) | body+handle+rim | 指と掌で挟む(親指なし) | 1/1 = 100% [21-100] | - (+0) |
| mug (upright) | body+rim | 親指+中指 | 0/1 = 0% [0-79] | - (+5) |
| mug (upright) | handle | 親指+薬指/小指 | - | - (+1) |
| mug (upright) | handle | 引っ掛け(指1本) | - | 5/120 = 4% [2-9] (+0) |
| mug (upright) | handle+rim | 穴に指+親指(胴や側面を押さえる) | 1/5 = 20% [4-62] | - (+0) |
| mug (upright) | rim | 親指+中指 | 0/1 = 0% [0-79] | 2/120 = 2% [0-6] (+1) |
| mug (upside_down) | handle | 親指+薬指/小指 | - | - (+1) |
| mug (upside_down) | handle | 引っ掛け(指2本) | - | 0/69 = 0% [0-5] (+2) |
| mug (upside_down) | rim | 縁を外から挟む | - | 1/89 = 1% [0-6] (+0) |
| bottle (lying) | body | 親指+人差し指 | 0/1 = 0% [0-79] | 0/120 = 0% [0-3] (+1) |
| bottle (lying) | body+cap | 握り込み(掌+親指+3指以上) | - | - (+1) |
| bottle (lying) | cap | 握り込み(掌+親指+3指以上) | - | 2/163 = 1% [0-4] (+2) |
| bottle (lying) | cap+neck | 4-5指つまみ(掌なし) | - | - (+1) |
| bottle (lying) | cap+neck | 3指つまみ | - | - (+1) |
| bottle (standing) | body+cap | 4-5指つまみ(掌なし) | 1/20 = 5% [1-24] | - (+0) |
| bottle (standing) | body+cap | 横つまみ(親指腹と人差し指の側面) | - | - (+1) |
| bottle (standing) | body+cap+neck | 3指つまみ | 0/5 = 0% [0-43] | - (+1) |
| bottle (standing) | body+neck | 3指つまみ | 1/11 = 9% [2-38] | - (+0) |
| bottle (standing) | cap | 親指+人差し指 | - | 3/120 = 2% [1-7] (+3) |
| bottle (standing) | cap+neck | 親指+人差し指 | 0/4 = 0% [0-49] | - (+5) |
| bottle (standing) | cap+neck | 横つまみ(親指腹と人差し指の側面) | - | - (+5) |
| bottle (standing) | cap+neck | その他 | - | - (+1) |
| can (standing) | body+top | 親指+人差し指 | 0/8 = 0% [0-32] | - (+1) |
| can (standing) | body+top | 親指+中指 | - | - (+1) |
| can (standing) | body+top | 親指+薬指/小指 | - | - (+1) |
| flat_cup (upright) | rim | 親指+人差し指 | - | 3/120 = 2% [1-7] (+1) |
| flat_cup (upright) | rim | 横つまみ(親指腹と人差し指の側面) | - | 0/120 = 0% [0-3] (+1) |
| flat_cup (upright) | rim+wall | 握り込み(掌+親指+3指以上) | - | - (+1) |
| flat_cup (upright) | rim+wall | 親指+薬指/小指 | - | - (+2) |
| flat_cup (upright) | wall | 握り込み(掌+親指+3指以上) | - | 2/131 = 2% [0-5] (+0) |
| teapot (upright) | body+handle | 握り込み(掌+親指+3指以上) | 3/3 = 100% [44-100] | - (+0) |
| teapot (upright) | body+handle | 3指つまみ | 0/4 = 0% [0-49] | - (+1) |
| teapot (upright) | body+handle | 引っ掛け(指1本) | - | - (+1) |
| teapot (upright) | body+handle | 引っ掛け(指2本) | - | - (+2) |
| teapot (upright) | body+handle | 引っ掛け(3本以上) | 0/2 = 0% [0-66] | - (+1) |
| teapot (upright) | handle | 親指+薬指/小指 | 0/2 = 0% [0-66] | - (+2) |
| teapot (upright) | handle | 引っ掛け(指1本) | 0/1 = 0% [0-79] | 8/120 = 7% [3-13] (+8) |
| teapot (upright) | spout | 親指+中指 | 0/1 = 0% [0-79] | 2/120 = 2% [0-6] (+0) |
| teapot (upright) | spout | 指と掌で挟む(親指なし) | 1/13 = 8% [1-33] | - (+0) |
| stemfie_beam (lying) | end+middle | 親指+中指 | - | - (+2) |
| screwdriver (lying) | shaft | その他 | 0/5 = 0% [0-43] | - (+1) |
| screwdriver (standing) | handle+shaft | 横つまみ(親指腹と人差し指の側面) | - | - (+1) |

## 足りない持ち方の一覧 (原因別)

| 原因 | 物体 (置き方) | 部位 | 型 | 根拠 |
|---|---|---|---|---|
| 手の機構 | mug (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅は 81 mm (指腹の間隔 65.6 mm + 指の太さ 16 mm)、穴は約 28 x 43 mm。入らない |
| 手の機構 | teapot (upright) | handle | through_4f | 取っ手の穴に四指を通す握り込み: 四指の幅 81 mm に対し穴の高さは約 50 mm。入らない |
| 順位 | mug (lying) | body+rim | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (lying) | rim | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | body | 3指つまみ | 生成候補で成功 8/9 = 89% [56-98]、上位100(確信度)に 0 |
| 順位 | mug (upright) | body+handle+rim | 指と掌で挟む(親指なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle | 親指+人差し指 | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 4-5指つまみ(掌なし) | 生成候補で成功 1/9 = 11% [2-44]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upright) | handle+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 1/5 = 20% [4-62]、上位100(確信度)に 0 |
| 順位 | mug (upright) | rim | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | body+handle | 3指つまみ | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | body+handle | 穴に指+親指(胴や側面を押さえる) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | handle | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | handle | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | mug (upside_down) | handle | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body | 3指つまみ | 生成候補で成功 1/7 = 14% [3-51]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 6/9 = 67% [35-88]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap | 4-5指つまみ(掌なし) | 生成候補で成功 1/20 = 5% [1-24]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+cap+neck | 握り込み(掌+親指+3指以上) | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+neck | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | body+neck | 3指つまみ | 生成候補で成功 1/11 = 9% [2-38]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 12/15 = 80% [55-93]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap | 3指つまみ | 生成候補で成功 6/12 = 50% [25-75]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap+neck | 握り込み(掌+親指+3指以上) | 生成候補で成功 20/20 = 100% [84-100]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | cap+neck | 4-5指つまみ(掌なし) | 生成候補で成功 15/19 = 79% [57-91]、上位100(確信度)に 0 |
| 順位 | bottle (standing) | neck | 3指つまみ | 生成候補で成功 6/6 = 100% [61-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (lying) | body | 3指つまみ | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | pillbottle (lying) | body+cap | 4-5指つまみ(掌なし) | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (lying) | body+cap | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body | 3指つまみ | 生成候補で成功 5/11 = 45% [21-72]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | body+cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 6/8 = 75% [41-93]、上位100(確信度)に 0 |
| 順位 | pillbottle (standing) | cap | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | can (lying) | body | 3指つまみ | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | can (lying) | body+top | 4-5指つまみ(掌なし) | 生成候補で成功 6/7 = 86% [49-97]、上位100(確信度)に 0 |
| 順位 | can (lying) | body+top | 3指つまみ | 生成候補で成功 5/5 = 100% [57-100]、上位100(確信度)に 0 |
| 順位 | can (standing) | top | 3指つまみ | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | bottom+rim+wall | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | bottom+wall | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | rim | 縁を外から挟む | 生成候補で成功 1/9 = 11% [2-44]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 4-5指つまみ(掌なし) | 生成候補で成功 3/3 = 100% [44-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upright) | wall | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upside_down) | rim+wall | 4-5指つまみ(掌なし) | 生成候補で成功 8/8 = 100% [68-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upside_down) | wall | 4-5指つまみ(掌なし) | 生成候補で成功 16/16 = 100% [81-100]、上位100(確信度)に 0 |
| 順位 | flat_cup (upside_down) | wall | 縁を外から挟む | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (lying) | head+shaft | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | shaft | 親指+中指 | 生成候補で成功 9/20 = 45% [26-66]、上位100(確信度)に 0 |
| 順位 | nist_bolt_m16 (standing) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 3指つまみ | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | nist_gear_medium (flat) | body | 親指+人差し指 | 生成候補で成功 2/3 = 67% [21-94]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 4-5指つまみ(掌なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | handle | 3指つまみ | 生成候補で成功 2/2 = 100% [34-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (lying) | shaft | 親指+人差し指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle | 3指つまみ | 生成候補で成功 5/5 = 100% [57-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle | 指と掌で挟む(親指なし) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | 親指+人差し指 | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | 親指+薬指/小指 | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | handle+shaft | 指と掌で挟む(親指なし) | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 握り込み(掌+親指+3指以上) | 生成候補で成功 1/1 = 100% [21-100]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 3指つまみ | 生成候補で成功 3/8 = 38% [14-69]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 親指+中指 | 生成候補で成功 1/2 = 50% [9-91]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 親指+薬指/小指 | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補で成功 1/3 = 33% [6-79]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | 指と掌で挟む(親指なし) | 生成候補で成功 8/15 = 53% [30-75]、上位100(確信度)に 0 |
| 順位 | screwdriver (standing) | shaft | その他 | 生成候補で成功 4/39 = 10% [4-24]、上位100(確信度)に 0 |
| 生成 | mug (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 8/135 = 6% [3-11] |
| 生成 | mug (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 14/60 = 23% [14-35] |
| 生成 | mug (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 6/60 = 10% [5-20] |
| 生成 | mug (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 18/60 = 30% [20-43] |
| 生成 | mug (lying) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | mug (lying) | body | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle | 3指つまみ | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (lying) | body+handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle+rim | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+handle+rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | body+rim | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | mug (lying) | handle | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 1)、探索で 1/29 = 3% [1-17] |
| 生成 | mug (lying) | handle | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 7/120 = 6% [3-12] |
| 生成 | mug (lying) | handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (lying) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/58 = 2% [0-9] |
| 生成 | mug (lying) | handle+rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | rim | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 8/180 = 4% [2-9] |
| 生成 | mug (lying) | rim | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | mug (lying) | rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | mug (lying) | rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 7/120 = 6% [3-12] |
| 生成 | mug (lying) | rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 8/60 = 13% [7-24] |
| 生成 | mug (lying) | rim | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (lying) | rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | mug (upright) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/180 = 3% [1-6] |
| 生成 | mug (upright) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 13/60 = 22% [13-34] |
| 生成 | mug (upright) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 30/60 = 50% [38-62] |
| 生成 | mug (upright) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | mug (upright) | body | 穴に指+親指で取っ手を上から押さえる | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body+handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body+handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 2)、探索で - |
| 生成 | mug (upright) | body+handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body+handle | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body+handle+rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 2)、探索で - |
| 生成 | mug (upright) | body+handle+rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body+rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (upright) | body+rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | mug (upright) | body+rim | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | body+rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 3)、探索で - |
| 生成 | mug (upright) | handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | mug (upright) | handle | 引っ掛け(指1本) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/120 = 4% [2-9] |
| 生成 | mug (upright) | handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/77 = 0% [0-5] |
| 生成 | mug (upright) | handle | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upright) | rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (upright) | rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (upright) | rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で 6/60 = 10% [5-20] |
| 生成 | mug (upside_down) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/156 = 1% [0-5] |
| 生成 | mug (upside_down) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | mug (upside_down) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (upside_down) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (upside_down) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | mug (upside_down) | body+handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+handle | 穴に指+親指で取っ手を上から押さえる | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | body+rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | handle | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | mug (upside_down) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | mug (upside_down) | handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/120 = 2% [0-6] |
| 生成 | mug (upside_down) | handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/69 = 0% [0-5] |
| 生成 | mug (upside_down) | handle | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | handle | 穴に指+親指(胴や側面を押さえる) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | mug (upside_down) | handle | 穴に指+親指で取っ手を上から押さえる | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | mug (upside_down) | handle | その他 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | mug (upside_down) | rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/63 = 2% [0-8] |
| 生成 | mug (upside_down) | rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で 1/89 = 1% [0-6] |
| 生成 | bottle (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/13 = 8% [1-33] |
| 生成 | bottle (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 1)、探索で 4/60 = 7% [3-16] |
| 生成 | bottle (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で 0/120 = 0% [0-3] |
| 生成 | bottle (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | bottle (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | bottle (lying) | body+cap | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (lying) | body+neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | bottle (lying) | cap | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/163 = 1% [0-4] |
| 生成 | bottle (lying) | cap+neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (lying) | cap+neck | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (lying) | neck | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | bottle (standing) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 24/60 = 40% [29-53] |
| 生成 | bottle (standing) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 17/60 = 28% [19-41] |
| 生成 | bottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 26/60 = 43% [32-56] |
| 生成 | bottle (standing) | body+cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | body+cap+neck | 3指つまみ | 生成候補の成功 0 (閉じた候補 5)、探索で - |
| 生成 | bottle (standing) | body+neck | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で - |
| 生成 | bottle (standing) | cap | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 2)、探索で 6/60 = 10% [5-20] |
| 生成 | bottle (standing) | cap | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | bottle (standing) | cap | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 8/60 = 13% [7-24] |
| 生成 | bottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 10/120 = 8% [5-15] |
| 生成 | bottle (standing) | cap+neck | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 4)、探索で - |
| 生成 | bottle (standing) | cap+neck | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | cap+neck | その他 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | bottle (standing) | neck | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 12/60 = 20% [12-32] |
| 生成 | bottle (standing) | neck | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 27/120 = 22% [16-31] |
| 生成 | bottle (standing) | neck | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 19/120 = 16% [10-23] |
| 生成 | bottle (standing) | neck | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | pillbottle (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/64 = 2% [0-8] |
| 生成 | pillbottle (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 39/60 = 65% [52-76] |
| 生成 | pillbottle (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 52/60 = 87% [76-93] |
| 生成 | pillbottle (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 35/60 = 58% [46-70] |
| 生成 | pillbottle (lying) | cap | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/92 = 2% [1-8] |
| 生成 | pillbottle (lying) | cap | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 15/60 = 25% [16-37] |
| 生成 | pillbottle (lying) | cap | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 22/60 = 37% [26-49] |
| 生成 | pillbottle (lying) | cap | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 12/60 = 20% [12-32] |
| 生成 | pillbottle (lying) | cap | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 7/60 = 12% [6-22] |
| 生成 | pillbottle (lying) | cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 10/60 = 17% [9-28] |
| 生成 | pillbottle (standing) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | pillbottle (standing) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 5)、探索で 49/60 = 82% [70-89] |
| 生成 | pillbottle (standing) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 54/60 = 90% [80-95] |
| 生成 | pillbottle (standing) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 47/60 = 78% [66-87] |
| 生成 | pillbottle (standing) | body+cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | pillbottle (standing) | cap | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 1)、探索で 24/60 = 40% [29-53] |
| 生成 | pillbottle (standing) | cap | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 25/60 = 42% [30-54] |
| 生成 | pillbottle (standing) | cap | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 1)、探索で 9/60 = 15% [8-26] |
| 生成 | can (lying) | body | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 12/124 = 10% [6-16] |
| 生成 | can (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 21/60 = 35% [24-48] |
| 生成 | can (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 22/60 = 37% [26-49] |
| 生成 | can (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 9/60 = 15% [8-26] |
| 生成 | can (lying) | top | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/137 = 1% [0-5] |
| 生成 | can (lying) | top | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 16/60 = 27% [17-39] |
| 生成 | can (lying) | top | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 11/60 = 18% [11-30] |
| 生成 | can (lying) | top | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 15/60 = 25% [16-37] |
| 生成 | can (lying) | top | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 13/60 = 22% [13-34] |
| 生成 | can (standing) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 13)、探索で 42/60 = 70% [57-80] |
| 生成 | can (standing) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 53/60 = 88% [78-94] |
| 生成 | can (standing) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 23/60 = 38% [27-51] |
| 生成 | can (standing) | body+top | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 8)、探索で - |
| 生成 | can (standing) | body+top | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (standing) | body+top | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (standing) | body+top | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | can (standing) | top | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 14/60 = 23% [14-35] |
| 生成 | can (standing) | top | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 1)、探索で 4/60 = 7% [3-16] |
| 生成 | can (standing) | top | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 11/60 = 18% [11-30] |
| 生成 | can (standing) | top | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 18/60 = 30% [20-43] |
| 生成 | can (standing) | top | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | flat_cup (upright) | rim | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 7/60 = 12% [6-22] |
| 生成 | flat_cup (upright) | rim | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | flat_cup (upright) | rim | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 3/120 = 2% [1-7] |
| 生成 | flat_cup (upright) | rim | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 12/120 = 10% [6-17] |
| 生成 | flat_cup (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | flat_cup (upright) | rim+wall | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | rim+wall | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | rim+wall | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | rim+wall | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | rim+wall | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | rim+wall | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | flat_cup (upright) | wall | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/131 = 2% [0-5] |
| 生成 | flat_cup (upright) | wall | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 22/60 = 37% [26-49] |
| 生成 | flat_cup (upright) | wall | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 33/60 = 55% [42-67] |
| 生成 | flat_cup (upright) | wall | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | flat_cup (upside_down) | rim | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 8/63 = 13% [7-23] |
| 生成 | flat_cup (upside_down) | rim | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で 1/13 = 8% [1-33] |
| 生成 | flat_cup (upside_down) | rim+wall | 縁を外から挟む | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | body+handle | 3指つまみ | 生成候補の成功 0 (閉じた候補 4)、探索で - |
| 生成 | teapot (upright) | body+handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | body+handle | 引っ掛け(指1本) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | body+handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | teapot (upright) | body+handle | 引っ掛け(3本以上) | 生成候補の成功 0 (閉じた候補 2)、探索で - |
| 生成 | teapot (upright) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 5/120 = 4% [2-9] |
| 生成 | teapot (upright) | handle | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 2)、探索で - |
| 生成 | teapot (upright) | handle | 引っ掛け(指1本) | 生成候補の成功 0 (閉じた候補 1)、探索で 8/120 = 7% [3-13] |
| 生成 | teapot (upright) | handle | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/120 = 4% [2-9] |
| 生成 | teapot (upright) | handle | 引っ掛け(3本以上) | 生成候補の成功 0 (閉じた候補 3)、探索で - |
| 生成 | teapot (upright) | spout | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 2/120 = 2% [0-6] |
| 生成 | stemfie_screw_short (standing) | shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | stemfie_screw_short (standing) | shaft | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | stemfie_screw_short (standing) | shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | stemfie_screw_short (standing) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | stemfie_screw_short (standing) | shaft | 引っ掛け(指2本) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | stemfie_beam (lying) | end | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 10/60 = 17% [9-28] |
| 生成 | stemfie_beam (lying) | end | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 8/60 = 13% [7-24] |
| 生成 | stemfie_beam (lying) | end | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/116 = 0% [0-3] |
| 生成 | stemfie_beam (lying) | end+middle | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end+middle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end+middle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | end+middle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | stemfie_beam (lying) | middle | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | stemfie_beam (lying) | middle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 12/60 = 20% [12-32] |
| 生成 | stemfie_beam (lying) | middle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 12/60 = 20% [12-32] |
| 生成 | stemfie_beam (lying) | middle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/85 = 0% [0-4] |
| 生成 | nist_peg_round (lying) | body | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | nist_peg_round (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | nist_peg_round (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 16/60 = 27% [17-39] |
| 生成 | nist_peg_round (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 24/60 = 40% [29-53] |
| 生成 | nist_peg_round (lying) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_peg_round (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | nist_peg_square (lying) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | nist_peg_square (lying) | body | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 12/60 = 20% [12-32] |
| 生成 | nist_peg_square (lying) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 12/60 = 20% [12-32] |
| 生成 | nist_peg_square (lying) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_peg_square (lying) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/96 = 0% [0-4] |
| 生成 | nist_bolt_m16 (lying) | head | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 3/60 = 5% [2-14] |
| 生成 | nist_bolt_m16 (lying) | head | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | nist_bolt_m16 (lying) | head | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 24/60 = 40% [29-53] |
| 生成 | nist_bolt_m16 (lying) | head | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 34/60 = 57% [44-68] |
| 生成 | nist_bolt_m16 (lying) | head | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | head+shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (lying) | shaft | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | nist_bolt_m16 (lying) | shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 11/60 = 18% [11-30] |
| 生成 | nist_bolt_m16 (lying) | shaft | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 18/60 = 30% [20-43] |
| 生成 | nist_bolt_m16 (lying) | shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 27/60 = 45% [33-58] |
| 生成 | nist_bolt_m16 (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | nist_bolt_m16 (standing) | head | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 14/60 = 23% [14-35] |
| 生成 | nist_bolt_m16 (standing) | head | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 39/60 = 65% [52-76] |
| 生成 | nist_bolt_m16 (standing) | head | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 28/60 = 47% [35-59] |
| 生成 | nist_bolt_m16 (standing) | head | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 4)、探索で - |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 2)、探索で - |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (standing) | head+shaft | 指と掌で挟む(親指なし) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_bolt_m16 (standing) | shaft | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 2/163 = 1% [0-4] |
| 生成 | nist_bolt_m16 (standing) | shaft | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/120 = 1% [0-5] |
| 生成 | nist_bolt_m16 (standing) | shaft | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_nut_m16 (flat) | body | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 2/60 = 3% [1-11] |
| 生成 | nist_nut_m16 (flat) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 22/60 = 37% [26-49] |
| 生成 | nist_nut_m16 (flat) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_nut_m16 (flat) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | nist_gear_medium (flat) | body | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 6/60 = 10% [5-20] |
| 生成 | nist_gear_medium (flat) | body | 親指+中指 | 生成候補の成功 0 (閉じた候補 1)、探索で 15/60 = 25% [16-37] |
| 生成 | nist_gear_medium (flat) | body | 親指+薬指/小指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | nist_gear_medium (flat) | body | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 6/60 = 10% [5-20] |
| 生成 | screwdriver (lying) | handle | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/61 = 0% [0-6] |
| 生成 | screwdriver (lying) | handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 32/60 = 53% [41-65] |
| 生成 | screwdriver (lying) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 26/60 = 43% [32-56] |
| 生成 | screwdriver (lying) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | screwdriver (lying) | handle+shaft | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (lying) | handle+shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (lying) | shaft | 握り込み(掌+親指+3指以上) | 生成候補の成功 0 (閉じた候補 0)、探索で 1/60 = 2% [0-9] |
| 生成 | screwdriver (lying) | shaft | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 0)、探索で 4/60 = 7% [3-16] |
| 生成 | screwdriver (lying) | shaft | 3指つまみ | 生成候補の成功 0 (閉じた候補 0)、探索で 5/60 = 8% [4-18] |
| 生成 | screwdriver (lying) | shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 8/60 = 13% [7-24] |
| 生成 | screwdriver (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 0/120 = 0% [0-3] |
| 生成 | screwdriver (lying) | shaft | その他 | 生成候補の成功 0 (閉じた候補 5)、探索で - |
| 生成 | screwdriver (standing) | handle | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 0)、探索で 36/60 = 60% [47-71] |
| 生成 | screwdriver (standing) | handle | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で 48/60 = 80% [68-88] |
| 生成 | screwdriver (standing) | handle | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で 10/60 = 17% [9-28] |
| 生成 | screwdriver (standing) | handle+shaft | 親指+中指 | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (standing) | handle+shaft | 横つまみ(親指腹と人差し指の側面) | 生成候補の成功 0 (閉じた候補 0)、探索で - |
| 生成 | screwdriver (standing) | shaft | 4-5指つまみ(掌なし) | 生成候補の成功 0 (閉じた候補 1)、探索で 3/60 = 5% [2-14] |
| 生成 | screwdriver (standing) | shaft | 親指+人差し指 | 生成候補の成功 0 (閉じた候補 3)、探索で 15/60 = 25% [16-37] |
| 探索不足 | mug (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 4581)、成功 0 |
| 探索不足 | mug (lying) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 74 (探索の試行 40000)、成功 0 |
| 探索不足 | mug (lying) | handle | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 5 (探索の試行 40000)、成功 0 |
| 探索不足 | mug (lying) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | handle | 穴に指+親指(胴や側面を押さえる) | 閉じるまで進んだ姿勢 111 (探索の試行 39512)、成功 0 |
| 探索不足 | mug (lying) | handle | 穴に指+親指で取っ手を上から押さえる | 閉じるまで進んだ姿勢 115 (探索の試行 36079)、成功 0 |
| 探索不足 | mug (lying) | handle+rim | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (lying) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | body+rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | handle | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 180 (探索の試行 2432)、成功 0 |
| 探索不足 | mug (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 580)、成功 0 |
| 探索不足 | mug (upright) | rim | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upright) | rim | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 120 (探索の試行 7037)、成功 0 |
| 探索不足 | mug (upside_down) | handle | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 41115)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 29279)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 親指+人差し指 | 閉じるまで進んだ姿勢 85 (探索の試行 26953)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 親指+中指 | 閉じるまで進んだ姿勢 75 (探索の試行 30391)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 27 (探索の試行 40000)、成功 0 |
| 探索不足 | mug (upside_down) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | cap | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 1269)、成功 0 |
| 探索不足 | bottle (lying) | cap | 3指つまみ | 閉じるまで進んだ姿勢 120 (探索の試行 1143)、成功 0 |
| 探索不足 | bottle (lying) | cap | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 1062)、成功 0 |
| 探索不足 | bottle (lying) | cap | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 1088)、成功 0 |
| 探索不足 | bottle (lying) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | cap | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 1935)、成功 0 |
| 探索不足 | bottle (lying) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | neck | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 132 (探索の試行 20894)、成功 0 |
| 探索不足 | bottle (lying) | neck | 3指つまみ | 閉じるまで進んだ姿勢 120 (探索の試行 1231)、成功 0 |
| 探索不足 | bottle (lying) | neck | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 819)、成功 0 |
| 探索不足 | bottle (lying) | neck | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 974)、成功 0 |
| 探索不足 | bottle (lying) | neck | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (lying) | neck | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 2151)、成功 0 |
| 探索不足 | bottle (lying) | neck | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body | その他 | 閉じるまで進んだ姿勢 26 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body+cap | 3指つまみ | 閉じるまで進んだ姿勢 9 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | body+cap+neck | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | cap | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | bottle (standing) | neck | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (lying) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (lying) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body | その他 | 閉じるまで進んだ姿勢 21 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | body+cap | 親指+人差し指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | pillbottle (standing) | cap | その他 | 閉じるまで進んだ姿勢 17 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | body | その他 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | top | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (lying) | top | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 2715)、成功 0 |
| 探索不足 | can (lying) | top | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | body | その他 | 閉じるまで進んだ姿勢 21 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | can (standing) | top | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 120 (探索の試行 20974)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 3指つまみ | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+人差し指 | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+中指 | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | bottom+rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | rim | その他 | 閉じるまで進んだ姿勢 8 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upright) | wall | その他 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 120 (探索の試行 23863)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 4 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 3指つまみ | 閉じるまで進んだ姿勢 15 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 親指+人差し指 | 閉じるまで進んだ姿勢 18 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 親指+中指 | 閉じるまで進んだ姿勢 5 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 11 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | bottom | その他 | 閉じるまで進んだ姿勢 5 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 41226)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 3指つまみ | 閉じるまで進んだ姿勢 63 (探索の試行 24006)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 親指+人差し指 | 閉じるまで進んだ姿勢 68 (探索の試行 24192)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 親指+中指 | 閉じるまで進んだ姿勢 70 (探索の試行 23156)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 52 (探索の試行 40000)、成功 0 |
| 探索不足 | flat_cup (upside_down) | rim | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 124 (探索の試行 20699)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 3指つまみ | 閉じるまで進んだ姿勢 120 (探索の試行 1707)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 1461)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 1822)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 3745)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | flat_cup (upside_down) | wall | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 121 (探索の試行 22173)、成功 0 |
| 探索不足 | teapot (upright) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 129 (探索の試行 29489)、成功 0 |
| 探索不足 | teapot (upright) | body | 3指つまみ | 閉じるまで進んだ姿勢 113 (探索の試行 26437)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 109 (探索の試行 27289)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+中指 | 閉じるまで進んだ姿勢 105 (探索の試行 27970)、成功 0 |
| 探索不足 | teapot (upright) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 13 (探索の試行 40000)、成功 0 |
| 探索不足 | teapot (upright) | body | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body | その他 | 閉じるまで進んだ姿勢 15 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle | 穴に指+親指で取っ手を上から押さえる | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle+lid | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle+lid | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+handle+lid | 穴に指+親指(胴や側面を押さえる) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 28 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 3指つまみ | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+lid+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 140 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 3指つまみ | 閉じるまで進んだ姿勢 66 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 親指+中指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | body+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle | その他 | 閉じるまで進んだ姿勢 52 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle+lid | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle+lid | 3指つまみ | 閉じるまで進んだ姿勢 4 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | handle+lid | 穴に指+親指(胴や側面を押さえる) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 120 (探索の試行 21929)、成功 0 |
| 探索不足 | teapot (upright) | lid | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 128 (探索の試行 10984)、成功 0 |
| 探索不足 | teapot (upright) | lid | 3指つまみ | 閉じるまで進んだ姿勢 124 (探索の試行 6427)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 4533)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+中指 | 閉じるまで進んだ姿勢 120 (探索の試行 4905)、成功 0 |
| 探索不足 | teapot (upright) | lid | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 15219)、成功 0 |
| 探索不足 | teapot (upright) | lid | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 24 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 3指つまみ | 閉じるまで進んだ姿勢 15 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 引っ掛け(3本以上) | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | lid+spout | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+人差し指 | 閉じるまで進んだ姿勢 159 (探索の試行 470)、成功 0 |
| 探索不足 | teapot (upright) | spout | 親指+薬指/小指 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 120 (探索の試行 1199)、成功 0 |
| 探索不足 | teapot (upright) | spout | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 11 (探索の試行 0)、成功 0 |
| 探索不足 | teapot (upright) | spout | その他 | 閉じるまで進んだ姿勢 58 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 65 (探索の試行 40074)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 66 (探索の試行 20290)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 76 (探索の試行 20114)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 19009)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 105 (探索の試行 20138)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 21462)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 65 (探索の試行 40067)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20514)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 78 (探索の試行 20190)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 99 (探索の試行 20126)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 96 (探索の試行 20157)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 61 (探索の試行 21129)、成功 0 |
| 探索不足 | stemfie_screw_short (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40127)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 61 (探索の試行 20376)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 3指つまみ | 閉じるまで進んだ姿勢 92 (探索の試行 20118)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 120 (探索の試行 13354)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 親指+中指 | 閉じるまで進んだ姿勢 111 (探索の試行 20107)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 61 (探索の試行 20922)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 40094)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 8478)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_short (standing) | shaft | その他 | 閉じるまで進んだ姿勢 3 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 40076)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 61 (探索の試行 20329)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 3指つまみ | 閉じるまで進んだ姿勢 72 (探索の試行 20126)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+人差し指 | 閉じるまで進んだ姿勢 100 (探索の試行 20111)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+中指 | 閉じるまで進んだ姿勢 98 (探索の試行 20127)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 61 (探索の試行 21548)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 65 (探索の試行 40077)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 63 (探索の試行 20656)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 3指つまみ | 閉じるまで進んだ姿勢 64 (探索の試行 20270)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 92 (探索の試行 20132)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+中指 | 閉じるまで進んだ姿勢 89 (探索の試行 20186)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 21505)、成功 0 |
| 探索不足 | stemfie_screw_long (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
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
| 探索不足 | stemfie_nut (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40062)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20293)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 63 (探索の試行 20088)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 85 (探索の試行 20069)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 72 (探索の試行 20119)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 21388)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_nut (flat) | body | その他 | 閉じるまで進んだ姿勢 14 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40067)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 60 (探索の試行 20585)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 3指つまみ | 閉じるまで進んだ姿勢 62 (探索の試行 20252)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+人差し指 | 閉じるまで進んだ姿勢 70 (探索の試行 20148)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+中指 | 閉じるまで進んだ姿勢 69 (探索の試行 20242)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 60 (探索の試行 21803)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_washer (flat) | body | その他 | 閉じるまで進んだ姿勢 11 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 40144)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 6911)、成功 0 |
| 探索不足 | stemfie_beam (lying) | end | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 40194)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 7290)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_beam (lying) | middle | その他 | 閉じるまで進んだ姿勢 19 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40135)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_round (lying) | body | その他 | 閉じるまで進んだ姿勢 9 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 60 (探索の試行 40137)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 10270)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_peg_square (lying) | body | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 40155)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 62 (探索の試行 40165)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (lying) | shaft | その他 | 閉じるまで進んだ姿勢 2 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 61 (探索の試行 40127)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 2526)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | head | その他 | 閉じるまで進んだ姿勢 20 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 20 (探索の試行 0)、成功 0 |
| 探索不足 | nist_bolt_m16 (standing) | shaft | その他 | 閉じるまで進んだ姿勢 264 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 62 (探索の試行 40147)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 120 (探索の試行 3445)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_nut_m16 (flat) | body | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 80 (探索の試行 40200)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | nist_gear_medium (flat) | body | その他 | 閉じるまで進んだ姿勢 35 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 引っ掛け(指1本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle | その他 | 閉じるまで進んだ姿勢 16 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | handle+shaft | 親指+人差し指 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 引っ掛け(指2本) | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (lying) | shaft | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (standing) | handle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | screwdriver (standing) | handle | その他 | 閉じるまで進んだ姿勢 1 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 1 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 3指つまみ | 閉じるまで進んだ姿勢 2 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 親指+人差し指 | 閉じるまで進んだ姿勢 26 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 親指+中指 | 閉じるまで進んだ姿勢 22 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | end | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 握り込み(掌+親指+3指以上) | 閉じるまで進んだ姿勢 0 (探索の試行 40000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 4-5指つまみ(掌なし) | 閉じるまで進んだ姿勢 0 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 3指つまみ | 閉じるまで進んだ姿勢 7 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 親指+人差し指 | 閉じるまで進んだ姿勢 27 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 親指+中指 | 閉じるまで進んだ姿勢 14 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 親指+薬指/小指 | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 横つまみ(親指腹と人差し指の側面) | 閉じるまで進んだ姿勢 0 (探索の試行 20000)、成功 0 |
| 探索不足 | stemfie_brace (lying) | middle | 指と掌で挟む(親指なし) | 閉じるまで進んだ姿勢 0 (探索の試行 0)、成功 0 |
