## v6: 生成候補の再シミュレーション

比べたファイル 52、試行 13600。ラベル以外の項目が 1 つでも違う試行: **0**。 片方にしか無い項目: {'pressed_mm': 6077}。元の実行より後にコードに加わった試行パラメータ (既定値): ['trial.approach_dir=None', 'trial.hook=False', 'trial.press_depth=0.008', 'trial.press_force=0.0', 'trial.press_speed=0.02', 'trial.torque_axis=None', 'trial.torque_max=1.0', 'trial.torque_slip_deg=15.0', 'trial.torque_time=4.0']。 元の記録に `holding_parts` が無いファイルでは、再実行の記録からも `holding_parts` を外して同じ方法 (閉じ終わりの接触部位) で部位を求めた (5620 試行)。閉じるところまで進んだ試行: 6077、うち成功 4456。


### 型の移り変わり (成功した試行のみ): 変化 52 / 4456

| 物体 | 元 | 新 |  | 件数 |
|---|---|---|---|---:|
| mug | pinch_tm | rim_outside | **変化** | 2 |
| mug | through_thumb | multi_tip | **変化** | 29 |
| mug | through_thumb | rim_outside | **変化** | 1 |
| mug | through_thumb | pinch_tm | **変化** | 1 |
| mug | through_thumb | tripod | **変化** | 1 |
| mug | through_thumb_top | tripod | **変化** | 1 |
| mug | tripod | rim_outside | **変化** | 1 |
| teapot | through_thumb | power | **変化** | 4 |
| teapot | through_thumb | multi_tip | **変化** | 4 |
| teapot | through_thumb | through_thumb_top | **変化** | 4 |
| teapot | through_thumb | tripod | **変化** | 2 |
| teapot | through_thumb_top | power | **変化** | 2 |

変わらなかった件数: bottle 1783、mug 665、pillbottle 1509、teapot 447

### 部位の移り変わり (成功した試行のみ): 変化 225 / 4456

| 物体 | 元 | 新 |  | 件数 |
|---|---|---|---|---:|
| bottle | body | body+neck | **変化** | 8 |
| bottle | body+cap | body+neck | **変化** | 18 |
| bottle | body+cap | body+cap+neck | **変化** | 8 |
| bottle | body+cap | body | **変化** | 2 |
| bottle | body+cap+neck | body+neck | **変化** | 14 |
| bottle | cap | cap+neck | **変化** | 13 |
| bottle | cap | neck | **変化** | 2 |
| bottle | cap+neck | neck | **変化** | 5 |
| mug | body+handle | body | **変化** | 1 |
| mug | body+handle+rim | body+rim | **変化** | 1 |
| pillbottle | body+cap | body | **変化** | 25 |
| pillbottle | cap | body+cap | **変化** | 5 |
| teapot | body | body+handle | **変化** | 3 |
| teapot | body+handle | handle | **変化** | 36 |
| teapot | body+handle+lid | body+handle | **変化** | 13 |
| teapot | body+handle+lid | handle | **変化** | 7 |
| teapot | body+handle+lid | handle+lid | **変化** | 1 |
| teapot | body+lid | body+handle | **変化** | 7 |
| teapot | body+lid | handle | **変化** | 2 |
| teapot | handle | body+handle | **変化** | 4 |
| teapot | handle+lid | handle | **変化** | 47 |
| teapot | handle+lid | body+handle | **変化** | 1 |
| teapot | lid | handle | **変化** | 2 |

変わらなかった件数: bottle 1713、mug 699、pillbottle 1479、teapot 340

### 型の移り変わり (閉じるところまで進んだ全試行): 変化 64 / 6077

| 物体 | 元 | 新 |  | 件数 |
|---|---|---|---|---:|
| mug | pinch_tm | rim_outside | **変化** | 2 |
| mug | through_thumb | multi_tip | **変化** | 34 |
| mug | through_thumb | tripod | **変化** | 4 |
| mug | through_thumb | rim_outside | **変化** | 1 |
| mug | through_thumb | pinch_tm | **変化** | 1 |
| mug | through_thumb_top | tripod | **変化** | 1 |
| mug | through_thumb_top | pinch_other | **変化** | 1 |
| mug | tripod | rim_outside | **変化** | 1 |
| teapot | through_thumb | multi_tip | **変化** | 5 |
| teapot | through_thumb | power | **変化** | 4 |
| teapot | through_thumb | through_thumb_top | **変化** | 4 |
| teapot | through_thumb | tripod | **変化** | 3 |
| teapot | through_thumb_top | power | **変化** | 2 |
| teapot | through_thumb_top | tripod | **変化** | 1 |

変わらなかった件数: bottle 1996、mug 912、pillbottle 1702、teapot 1403

### 部位の移り変わり (閉じるところまで進んだ全試行): 変化 426 / 6077

| 物体 | 元 | 新 |  | 件数 |
|---|---|---|---|---:|
| bottle | body | body+neck | **変化** | 8 |
| bottle | body+cap | body+neck | **変化** | 28 |
| bottle | body+cap | body+cap+neck | **変化** | 15 |
| bottle | body+cap | body | **変化** | 2 |
| bottle | body+cap+neck | body+neck | **変化** | 17 |
| bottle | cap | cap+neck | **変化** | 26 |
| bottle | cap | neck | **変化** | 14 |
| bottle | cap+neck | neck | **変化** | 10 |
| mug | body+handle | body | **変化** | 1 |
| mug | body+handle | body+rim | **変化** | 1 |
| mug | body+handle+rim | body+rim | **変化** | 1 |
| pillbottle | body+cap | body | **変化** | 25 |
| pillbottle | cap | body | **変化** | 43 |
| pillbottle | cap | body+cap | **変化** | 6 |
| teapot | body | handle | **変化** | 3 |
| teapot | body | body+handle | **変化** | 3 |
| teapot | body+handle | handle | **変化** | 37 |
| teapot | body+handle+lid | body+handle | **変化** | 20 |
| teapot | body+handle+lid | handle | **変化** | 8 |
| teapot | body+handle+lid | handle+lid | **変化** | 1 |
| teapot | body+lid | body+handle | **変化** | 25 |
| teapot | body+lid | handle | **変化** | 2 |
| teapot | body+lid | body+handle+lid | **変化** | 2 |
| teapot | body+lid+spout | body+lid | **変化** | 1 |
| teapot | body+spout | body | **変化** | 3 |
| teapot | handle | body+handle | **変化** | 9 |
| teapot | handle+lid | handle | **変化** | 63 |
| teapot | handle+lid | body+handle | **変化** | 2 |
| teapot | lid | handle | **変化** | 5 |
| teapot | lid | handle+lid | **変化** | 1 |
| teapot | lid+spout | body+lid+spout | **変化** | 4 |
| teapot | lid+spout | body+lid | **変化** | 1 |
| teapot | spout | body+spout | **変化** | 39 |

変わらなかった件数: bottle 1876、mug 954、pillbottle 1628、teapot 1193

### 型の変化の内訳 (閉じた全試行)

| 物体 | 内訳 | 件数 |
|---|---|---:|
| mug | 穴の箱・縁の直径の値だけで同じ変化になる | 44 |
| teapot | 穴の箱・縁の直径の値だけで同じ変化になる | 15 |
| teapot | 部位ラベルの変化が関わる | 4 |
| mug | 部位ラベルの変化が関わる | 1 |

### 取っ手の穴: 箱による判定と、指の中心線による参照 (親指が保持に加わる試行)

| 物体 | 結果 | 元の設定 | 新しい設定 | 保持指の中心線が開口を通るか | 件数 |
|---|---|---|---|---|---:|
| mug | 失敗 | - | - | 通る | 7 |
| mug | 失敗 | 穴の型 | - | 通る | 7 |
| mug | 失敗 | 穴の型 | 穴の型 | 通る | 5 |
| mug | 失敗 | 穴の型 | 穴の型 | 通らない | 4 |
| mug | 失敗 | 穴の型 | - | 通らない | 2 |
| mug | 成功 | - | - | 通る | 73 |
| mug | 成功 | 穴の型 | - | 通る | 18 |
| mug | 成功 | 穴の型 | - | 通らない | 15 |
| mug | 成功 | 穴の型 | 穴の型 | 通らない | 12 |
| mug | 成功 | 穴の型 | 穴の型 | 通る | 8 |
| teapot | 失敗 | - | - | 通る | 36 |
| teapot | 失敗 | 穴の型 | 穴の型 | 通る | 11 |
| teapot | 失敗 | 穴の型 | 穴の型 | 通らない | 5 |
| teapot | 失敗 | 穴の型 | - | 通る | 2 |
| teapot | 失敗 | 穴の型 | - | 通らない | 1 |
| teapot | 成功 | - | - | 通る | 197 |
| teapot | 成功 | 穴の型 | 穴の型 | 通る | 37 |
| teapot | 成功 | 穴の型 | - | 通る | 12 |
| teapot | 成功 | 穴の型 | 穴の型 | 通らない | 8 |

### 網羅表のセルの判定が変わるもの (生成候補のみ; 対象 bottle, mug, pillbottle, teapot)

セル数: 元 342、新 335。判定が変わるセル 45: (セルなし) → feasible 1、(セルなし) → lift_only 1、(セルなし) → unconfirmed 3、feasible → (セルなし) 4、feasible → lift_only 2、feasible → unconfirmed 15、lift_only → (セルなし) 3、lift_only → feasible 3、lift_only → unconfirmed 3、unconfirmed → (セルなし) 5、unconfirmed → feasible 5

| 物体 (置き方) | 部位 | 型 | 元の判定 | 新しい判定 | 元: 生成候補の保持率; 探索 | 新: 生成候補の保持率; 探索 |
|---|---|---|---|---|---|---|
| bottle (lying) | cap+neck | tripod | unconfirmed | (セルなし) | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+0) |
| bottle (standing) | body+cap+neck | multi_tip | feasible | unconfirmed | 7/9 = 78% [45-94]; 探索 - (+0) | 0/3 = 0% [0-56]; 探索 - (+0) |
| bottle (standing) | body+cap+neck | pinch_ti | lift_only | (セルなし) | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| bottle (standing) | cap | multi_tip | feasible | unconfirmed | 2/7 = 29% [8-64]; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| bottle (standing) | cap | other | unconfirmed | (セルなし) | 0/11 = 0% [0-26]; 探索 - (+0) | -; 探索 - (+0) |
| bottle (standing) | cap | pinch_ti | lift_only | unconfirmed | 1/8 = 12% [2-47]; 探索 - (+0) | -; 探索 - (+0) |
| bottle (standing) | cap+neck | multi_tip | unconfirmed | feasible | 0/3 = 0% [0-56]; 探索 - (+0) | 1/7 = 14% [3-51]; 探索 - (+0) |
| bottle (standing) | neck | multi_tip | unconfirmed | feasible | -; 探索 - (+0) | 1/2 = 50% [9-91]; 探索 - (+0) |
| bottle (standing) | neck | power | unconfirmed | feasible | -; 探索 - (+0) | 1/1 = 100% [21-100]; 探索 - (+0) |
| bottle (standing) | neck | tripod | unconfirmed | feasible | -; 探索 - (+0) | 4/7 = 57% [25-84]; 探索 - (+0) |
| mug (upright) | body | pinch_tm | feasible | unconfirmed | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| mug (upright) | body | rim_outside | lift_only | feasible | 2/14 = 14% [4-40]; 探索 - (+0) | 3/15 = 20% [7-45]; 探索 - (+0) |
| mug (upright) | body+rim | pinch_tm | lift_only | unconfirmed | 1/2 = 50% [9-91]; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| mug (upright) | handle | through_thumb | feasible | unconfirmed | 2/2 = 100% [34-100]; 探索 - (+0) | -; 探索 - (+0) |
| mug (upright) | handle+rim | through_thumb | feasible | unconfirmed | 4/11 = 36% [15-65]; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| mug (upright) | rim | tripod | unconfirmed | feasible | -; 探索 - (+0) | 1/1 = 100% [21-100]; 探索 - (+0) |
| mug (upside_down) | body | tripod | lift_only | unconfirmed | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| mug (upside_down) | body+handle | through_thumb | feasible | unconfirmed | 1/3 = 33% [6-79]; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| mug (upside_down) | body+handle | through_thumb_top | lift_only | (セルなし) | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| mug (upside_down) | body+handle | tripod | (セルなし) | lift_only | -; 探索 - (+0) | 1/1 = 100% [21-100]; 探索 - (+0) |
| pillbottle (lying) | body+cap | tripod | (セルなし) | feasible | -; 探索 - (+0) | 1/1 = 100% [21-100]; 探索 - (+0) |
| pillbottle (lying) | cap | multi_tip | feasible | unconfirmed | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| pillbottle (lying) | cap | tripod | feasible | unconfirmed | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| pillbottle (standing) | cap | power | feasible | unconfirmed | 1/3 = 33% [6-79]; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| teapot (upright) | body | multi_tip | feasible | unconfirmed | 2/22 = 9% [3-28]; 探索 - (+0) | 0/23 = 0% [0-14]; 探索 - (+0) |
| teapot (upright) | body | through_thumb | feasible | lift_only | 2/2 = 100% [34-100]; 探索 - (+0) | 1/1 = 100% [21-100]; 探索 - (+0) |
| teapot (upright) | body+handle | other | (セルなし) | unconfirmed | -; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| teapot (upright) | body+handle | pinch_ti | lift_only | feasible | 2/3 = 67% [21-94]; 探索 - (+0) | 4/7 = 57% [25-84]; 探索 - (+0) |
| teapot (upright) | body+handle+lid | hook3p | (セルなし) | unconfirmed | -; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| teapot (upright) | body+handle+lid | multi_tip | feasible | unconfirmed | 9/14 = 64% [39-84]; 探索 - (+0) | 0/3 = 0% [0-56]; 探索 - (+0) |
| teapot (upright) | body+handle+lid | pinch_ti | unconfirmed | (セルなし) | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+handle+lid | power | feasible | (セルなし) | 3/3 = 100% [44-100]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+handle+lid | through_thumb | feasible | (セルなし) | 3/4 = 75% [30-95]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+handle+lid | tripod | feasible | (セルなし) | 6/9 = 67% [35-88]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+lid | multi_tip | feasible | unconfirmed | 4/37 = 11% [4-25]; 探索 - (+0) | 0/21 = 0% [0-15]; 探索 - (+0) |
| teapot (upright) | body+lid | other | unconfirmed | (セルなし) | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+lid | pinch_other | unconfirmed | (セルなし) | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+lid | power | lift_only | (セルなし) | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+lid | tripod | feasible | unconfirmed | 4/9 = 44% [19-73]; 探索 - (+0) | 0/2 = 0% [0-66]; 探索 - (+0) |
| teapot (upright) | body+spout | pinch_tm | (セルなし) | unconfirmed | -; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| teapot (upright) | handle | through_thumb_top | lift_only | feasible | 1/4 = 25% [5-70]; 探索 - (+0) | 4/6 = 67% [30-90]; 探索 - (+0) |
| teapot (upright) | handle+lid | multi_tip | feasible | unconfirmed | 9/17 = 53% [31-74]; 探索 - (+0) | 0/2 = 0% [0-66]; 探索 - (+0) |
| teapot (upright) | handle+lid | pinch_ti | feasible | (セルなし) | 2/3 = 67% [21-94]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | handle+lid | through_thumb | feasible | lift_only | 6/10 = 60% [31-83]; 探索 - (+0) | 2/3 = 67% [21-94]; 探索 - (+0) |
| teapot (upright) | lid | multi_tip | feasible | unconfirmed | 2/15 = 13% [4-38]; 探索 - (+0) | 0/12 = 0% [0-24]; 探索 - (+0) |

### 網羅表のセルの判定が変わるもの (生成候補 + 姿勢探索 (1・2 回目); 対象 bottle, mug, pillbottle, teapot)

セル数: 元 385、新 369。判定が変わるセル 101: (セルなし) → feasible 4、(セルなし) → lift_only 8、(セルなし) → unconfirmed 2、feasible → (セルなし) 17、feasible → lift_only 11、feasible → unconfirmed 17、lift_only → (セルなし) 9、lift_only → feasible 11、lift_only → unconfirmed 9、unconfirmed → (セルなし) 4、unconfirmed → feasible 7、unconfirmed → lift_only 2

| 物体 (置き方) | 部位 | 型 | 元の判定 | 新しい判定 | 元: 生成候補の保持率; 探索 | 新: 生成候補の保持率; 探索 |
|---|---|---|---|---|---|---|
| bottle (lying) | body+cap | multi_tip | feasible | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| bottle (lying) | body+neck | multi_tip | feasible | lift_only | 0/1 = 0% [0-79]; 探索 - (+2) | 0/1 = 0% [0-79]; 探索 - (+2) |
| bottle (lying) | body+neck | tripod | feasible | lift_only | -; 探索 - (+1) | -; 探索 - (+1) |
| bottle (lying) | cap | power | lift_only | unconfirmed | -; 探索 1/104 = 1% [0-5] (+0) | -; 探索 0/108 = 0% [0-3] (+0) |
| bottle (lying) | cap | tripod | lift_only | unconfirmed | -; 探索 0/120 = 0% [0-3] (+1) | -; 探索 0/120 = 0% [0-3] (+0) |
| bottle (lying) | cap+neck | multi_tip | (セルなし) | feasible | -; 探索 - (+0) | -; 探索 - (+2) |
| bottle (lying) | cap+neck | tripod | unconfirmed | lift_only | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+1) |
| bottle (lying) | neck | multi_tip | lift_only | feasible | -; 探索 2/120 = 2% [0-6] (+0) | -; 探索 3/120 = 2% [1-7] (+0) |
| bottle (standing) | body+cap | lateral | lift_only | (セルなし) | -; 探索 - (+5) | -; 探索 - (+0) |
| bottle (standing) | body+cap | pinch_other | lift_only | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| bottle (standing) | body+cap | pinch_tm | lift_only | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| bottle (standing) | body+cap+neck | multi_tip | feasible | unconfirmed | 7/9 = 78% [45-94]; 探索 - (+3) | 0/3 = 0% [0-56]; 探索 - (+0) |
| bottle (standing) | body+cap+neck | pinch_ti | lift_only | (セルなし) | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| bottle (standing) | body+neck | pinch_other | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+1) |
| bottle (standing) | cap | other | unconfirmed | (セルなし) | 0/11 = 0% [0-26]; 探索 - (+0) | -; 探索 - (+0) |
| bottle (standing) | cap | pinch_other | lift_only | unconfirmed | -; 探索 - (+2) | -; 探索 - (+0) |
| bottle (standing) | cap | pinch_ti | feasible | lift_only | 1/8 = 12% [2-47]; 探索 8/60 = 13% [7-24] (+8) | -; 探索 7/120 = 6% [3-12] (+2) |
| bottle (standing) | cap+neck | pinch_other | (セルなし) | feasible | -; 探索 - (+0) | -; 探索 - (+1) |
| bottle (standing) | cap+neck | pinch_ti | unconfirmed | feasible | 0/1 = 0% [0-79]; 探索 - (+0) | 0/7 = 0% [0-35]; 探索 - (+12) |
| bottle (standing) | cap+neck | pinch_tm | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+1) |
| bottle (standing) | neck | lateral | unconfirmed | feasible | -; 探索 0/120 = 0% [0-3] (+0) | -; 探索 1/60 = 2% [0-9] (+1) |
| bottle (standing) | neck | pinch_other | unconfirmed | feasible | -; 探索 - (+0) | -; 探索 - (+5) |
| bottle (standing) | neck | pinch_ti | lift_only | feasible | 1/1 = 100% [21-100]; 探索 0/120 = 0% [0-3] (+0) | 2/3 = 67% [21-94]; 探索 3/60 = 5% [2-14] (+2) |
| bottle (standing) | neck | pinch_tm | unconfirmed | feasible | -; 探索 0/120 = 0% [0-3] (+0) | -; 探索 3/60 = 5% [2-14] (+0) |
| bottle (standing) | neck | tripod | lift_only | feasible | -; 探索 9/120 = 8% [4-14] (+0) | 4/7 = 57% [25-84]; 探索 7/60 = 12% [6-22] (+3) |
| mug (lying) | body | pinch_tm | feasible | lift_only | -; 探索 3/120 = 2% [1-7] (+0) | -; 探索 1/120 = 1% [0-5] (+1) |
| mug (lying) | body | power | feasible | unconfirmed | -; 探索 1/84 = 1% [0-6] (+0) | -; 探索 0/87 = 0% [0-4] (+0) |
| mug (lying) | body+handle | pinch_tm | lift_only | feasible | -; 探索 - (+1) | -; 探索 - (+1) |
| mug (lying) | body+handle+rim | pinch_ti | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+1) |
| mug (lying) | body+handle+rim | power | feasible | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| mug (lying) | body+rim | finger_palm | feasible | (セルなし) | -; 探索 - (+3) | -; 探索 - (+0) |
| mug (lying) | body+rim | pinch_tm | feasible | lift_only | -; 探索 - (+1) | -; 探索 - (+1) |
| mug (lying) | handle | hook2 | lift_only | unconfirmed | -; 探索 0/8 = 0% [0-32] (+1) | -; 探索 0/1 = 0% [0-79] (+0) |
| mug (lying) | handle | pinch_ti | lift_only | feasible | -; 探索 3/120 = 2% [1-7] (+2) | -; 探索 6/120 = 5% [2-10] (+0) |
| mug (lying) | handle | power | feasible | unconfirmed | -; 探索 1/60 = 2% [0-9] (+0) | -; 探索 0/60 = 0% [0-6] (+0) |
| mug (lying) | handle | through_thumb | lift_only | unconfirmed | -; 探索 0/120 = 0% [0-3] (+1) | -; 探索 0/63 = 0% [0-6] (+0) |
| mug (lying) | handle+rim | lateral | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+1) |
| mug (lying) | handle+rim | pinch_tm | (セルなし) | feasible | -; 探索 - (+0) | -; 探索 - (+1) |
| mug (lying) | handle+rim | through_thumb | feasible | (セルなし) | -; 探索 - (+3) | -; 探索 - (+0) |
| mug (upright) | body | lateral | unconfirmed | feasible | -; 探索 0/120 = 0% [0-3] (+0) | -; 探索 2/60 = 3% [1-11] (+2) |
| mug (upright) | body | power | unconfirmed | feasible | -; 探索 0/120 = 0% [0-3] (+0) | -; 探索 3/60 = 5% [2-14] (+0) |
| mug (upright) | body+handle | other | lift_only | unconfirmed | 0/1 = 0% [0-79]; 探索 - (+1) | 0/1 = 0% [0-79]; 探索 - (+0) |
| mug (upright) | body+handle+rim | lateral | feasible | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| mug (upright) | body+rim | pinch_tm | lift_only | unconfirmed | 1/2 = 50% [9-91]; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| mug (upright) | handle | hook1 | lift_only | feasible | 0/1 = 0% [0-79]; 探索 7/120 = 6% [3-12] (+1) | 0/1 = 0% [0-79]; 探索 9/120 = 8% [4-14] (+5) |
| mug (upright) | handle | hook3p | feasible | unconfirmed | -; 探索 - (+2) | -; 探索 - (+0) |
| mug (upright) | handle | lateral | lift_only | feasible | -; 探索 2/120 = 2% [0-6] (+5) | -; 探索 1/120 = 1% [0-5] (+10) |
| mug (upright) | handle | through_thumb_top | feasible | unconfirmed | 0/1 = 0% [0-79]; 探索 1/120 = 1% [0-5] (+3) | -; 探索 0/120 = 0% [0-3] (+0) |
| mug (upright) | handle+rim | lateral | feasible | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| mug (upright) | handle+rim | pinch_ti | (セルなし) | feasible | -; 探索 - (+0) | -; 探索 - (+1) |
| mug (upright) | handle+rim | through_thumb | feasible | unconfirmed | 4/11 = 36% [15-65]; 探索 - (+2) | 0/1 = 0% [0-79]; 探索 - (+0) |
| mug (upright) | rim | pinch_tm | feasible | lift_only | 1/1 = 100% [21-100]; 探索 0/120 = 0% [0-3] (+1) | 1/1 = 100% [21-100]; 探索 0/120 = 0% [0-3] (+0) |
| mug (upright) | rim | tripod | lift_only | feasible | -; 探索 3/120 = 2% [1-7] (+0) | 1/1 = 100% [21-100]; 探索 2/60 = 3% [1-11] (+0) |
| mug (upside_down) | body | lateral | feasible | unconfirmed | -; 探索 2/60 = 3% [1-11] (+0) | -; 探索 0/120 = 0% [0-3] (+0) |
| mug (upside_down) | body+handle | hook2 | feasible | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| mug (upside_down) | body+handle | other | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+3) |
| mug (upside_down) | body+handle | pinch_other | feasible | lift_only | -; 探索 - (+3) | -; 探索 - (+1) |
| mug (upside_down) | body+handle | pinch_tm | feasible | (セルなし) | -; 探索 - (+7) | -; 探索 - (+0) |
| mug (upside_down) | body+handle | through_thumb_top | lift_only | (セルなし) | 1/1 = 100% [21-100]; 探索 - (+1) | -; 探索 - (+0) |
| mug (upside_down) | body+handle+rim | through_thumb | feasible | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| mug (upside_down) | handle | hook1 | lift_only | feasible | -; 探索 0/120 = 0% [0-3] (+1) | -; 探索 0/120 = 0% [0-3] (+4) |
| mug (upside_down) | handle | pinch_other | lift_only | feasible | 0/1 = 0% [0-79]; 探索 - (+2) | 0/1 = 0% [0-79]; 探索 - (+4) |
| mug (upside_down) | handle+rim | through_thumb | lift_only | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| mug (upside_down) | handle+rim | tripod | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+1) |
| pillbottle (lying) | body+cap | lateral | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+1) |
| pillbottle (lying) | cap | pinch_other | lift_only | feasible | -; 探索 - (+1) | -; 探索 - (+3) |
| pillbottle (lying) | cap | power | unconfirmed | feasible | -; 探索 0/107 = 0% [0-3] (+0) | -; 探索 1/60 = 2% [0-9] (+0) |
| pillbottle (standing) | body+cap | lateral | feasible | (セルなし) | -; 探索 - (+3) | -; 探索 - (+0) |
| pillbottle (standing) | cap | pinch_other | feasible | lift_only | -; 探索 - (+2) | -; 探索 - (+1) |
| teapot (upright) | body | multi_tip | feasible | unconfirmed | 2/22 = 9% [3-28]; 探索 0/120 = 0% [0-3] (+0) | 0/23 = 0% [0-14]; 探索 0/120 = 0% [0-3] (+0) |
| teapot (upright) | body | through_thumb | feasible | lift_only | 2/2 = 100% [34-100]; 探索 - (+0) | 1/1 = 100% [21-100]; 探索 - (+0) |
| teapot (upright) | body | tripod | unconfirmed | lift_only | 0/2 = 0% [0-66]; 探索 0/120 = 0% [0-3] (+0) | 0/2 = 0% [0-66]; 探索 1/120 = 1% [0-5] (+0) |
| teapot (upright) | body+handle | hook2 | (セルなし) | lift_only | -; 探索 - (+0) | -; 探索 - (+1) |
| teapot (upright) | body+handle | other | lift_only | unconfirmed | -; 探索 - (+1) | 0/1 = 0% [0-79]; 探索 - (+0) |
| teapot (upright) | body+handle | pinch_other | lift_only | unconfirmed | 0/4 = 0% [0-49]; 探索 - (+1) | 0/5 = 0% [0-43]; 探索 - (+0) |
| teapot (upright) | body+handle+lid | hook3p | (セルなし) | unconfirmed | -; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| teapot (upright) | body+handle+lid | lateral | feasible | (セルなし) | -; 探索 - (+2) | -; 探索 - (+0) |
| teapot (upright) | body+handle+lid | multi_tip | feasible | unconfirmed | 9/14 = 64% [39-84]; 探索 - (+0) | 0/3 = 0% [0-56]; 探索 - (+0) |
| teapot (upright) | body+handle+lid | pinch_ti | unconfirmed | (セルなし) | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+handle+lid | power | feasible | (セルなし) | 3/3 = 100% [44-100]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+handle+lid | through_thumb | feasible | (セルなし) | 3/4 = 75% [30-95]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+handle+lid | tripod | feasible | (セルなし) | 6/9 = 67% [35-88]; 探索 - (+3) | -; 探索 - (+0) |
| teapot (upright) | body+lid | multi_tip | feasible | unconfirmed | 4/37 = 11% [4-25]; 探索 - (+0) | 0/21 = 0% [0-15]; 探索 - (+0) |
| teapot (upright) | body+lid | other | unconfirmed | (セルなし) | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+lid | pinch_other | unconfirmed | (セルなし) | 0/1 = 0% [0-79]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+lid | power | lift_only | (セルなし) | 1/1 = 100% [21-100]; 探索 - (+0) | -; 探索 - (+0) |
| teapot (upright) | body+lid | tripod | feasible | unconfirmed | 4/9 = 44% [19-73]; 探索 - (+0) | 0/2 = 0% [0-66]; 探索 - (+0) |
| teapot (upright) | body+spout | pinch_tm | (セルなし) | unconfirmed | -; 探索 - (+0) | 0/1 = 0% [0-79]; 探索 - (+0) |
| teapot (upright) | handle+lid | finger_palm | lift_only | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| teapot (upright) | handle+lid | hook2 | lift_only | (セルなし) | -; 探索 - (+1) | -; 探索 - (+0) |
| teapot (upright) | handle+lid | lateral | feasible | (セルなし) | -; 探索 - (+3) | -; 探索 - (+0) |
| teapot (upright) | handle+lid | multi_tip | feasible | unconfirmed | 9/17 = 53% [31-74]; 探索 - (+5) | 0/2 = 0% [0-66]; 探索 - (+0) |
| teapot (upright) | handle+lid | other | feasible | (セルなし) | -; 探索 - (+3) | -; 探索 - (+0) |
| teapot (upright) | handle+lid | pinch_other | feasible | lift_only | 1/1 = 100% [21-100]; 探索 - (+1) | 1/1 = 100% [21-100]; 探索 - (+0) |
| teapot (upright) | handle+lid | pinch_ti | feasible | (セルなし) | 2/3 = 67% [21-94]; 探索 - (+4) | -; 探索 - (+0) |
| teapot (upright) | handle+lid | through_thumb | feasible | lift_only | 6/10 = 60% [31-83]; 探索 - (+3) | 2/3 = 67% [21-94]; 探索 - (+0) |
| teapot (upright) | lid | finger_palm | feasible | unconfirmed | -; 探索 - (+1) | -; 探索 - (+0) |
| teapot (upright) | lid | multi_tip | feasible | unconfirmed | 2/15 = 13% [4-38]; 探索 1/120 = 1% [0-5] (+0) | 0/12 = 0% [0-24]; 探索 0/120 = 0% [0-3] (+0) |
| teapot (upright) | lid | pinch_ti | feasible | unconfirmed | 0/1 = 0% [0-79]; 探索 0/120 = 0% [0-3] (+2) | 0/1 = 0% [0-79]; 探索 0/120 = 0% [0-3] (+0) |
| teapot (upright) | lid | power | feasible | unconfirmed | -; 探索 1/41 = 2% [0-13] (+0) | -; 探索 0/60 = 0% [0-6] (+0) |
| teapot (upright) | lid | tripod | feasible | unconfirmed | 0/5 = 0% [0-43]; 探索 3/120 = 2% [1-7] (+1) | 0/4 = 0% [0-49]; 探索 0/120 = 0% [0-3] (+0) |

### 姿勢探索 1 回目: 元と新で直接探索したセルの比較

新しい設定で探索したセル 160、元にもあるセル 160、うち試行数・成功数がすべて同じ 15。 元だけにあるセル (対象物体): 0、新だけにあるセル: 0。

| 物体 (置き方) | 部位 | 型 | 元: 試行/シミュ/持ち上げ/該当/厳密 | 新: 試行/シミュ/持ち上げ/該当/厳密 |
|---|---|---|---|---|
| bottle (standing) | cap | lateral | 262/60/2/1/0 | 186/60/2/1/1 |
| bottle (standing) | cap | pinch_ti | 152/60/8/8/1 | 161/60/5/4/0 |
| bottle (standing) | cap | pinch_tm | 196/60/6/6/3 | 155/60/2/2/0 |
| bottle (standing) | neck | lateral | 256/60/6/0/0 | 265/60/3/1/1 |
| bottle (standing) | neck | pinch_ti | 122/60/1/0/0 | 113/60/6/3/1 |
| bottle (standing) | neck | pinch_tm | 124/60/3/0/0 | 146/60/5/3/1 |
| bottle (standing) | neck | tripod | 111/60/9/5/0 | 151/60/13/7/2 |
| mug (lying) | body | lateral | 2654/60/22/3/2 | 2446/60/26/4/0 |
| mug (lying) | body | pinch_tm | 2072/60/16/0/0 | 2241/60/20/1/0 |
| mug (lying) | handle | pinch_tm | 5126/60/7/2/1 | 3873/60/6/2/0 |
| mug (lying) | rim | lateral | 1056/60/3/0/0 | 1148/60/1/1/0 |
| mug (upright) | body | lateral | 1625/60/8/0/0 | 1658/60/6/2/1 |
| mug (upright) | body | power | 9309/60/56/0/0 | 12478/60/59/3/3 |
| mug (upright) | handle | lateral | 776/60/6/1/0 | 839/60/3/0/0 |
| mug (upright) | handle | through_thumb | 8662/60/25/2/1 | 11603/60/39/0/0 |
| mug (upright) | rim | tripod | 354/60/15/1/0 | 300/60/18/2/1 |
| mug (upside_down) | body | lateral | 1668/60/10/2/1 | 1449/60/7/0/0 |
| mug (upside_down) | body | pinch_tm | 979/60/47/0/0 | 1142/60/51/1/0 |
| mug (upside_down) | body | power | 7673/60/59/1/1 | 7867/60/55/0/0 |
| mug (upside_down) | handle | lateral | 943/60/0/0/0 | 793/60/7/2/0 |
| mug (upside_down) | handle | multi_tip | 555/60/21/1/1 | 663/60/11/0/0 |
| mug (upside_down) | handle | pinch_ti | 467/60/6/3/0 | 461/60/2/0/0 |
| mug (upside_down) | rim | pinch_ti | 10136/60/55/0/0 | 12754/60/56/1/1 |
| pillbottle (lying) | body | power | 20000/54/54/0/0 | 20000/57/57/2/2 |
| pillbottle (lying) | cap | power | 20000/47/46/0/0 | 17760/60/50/1/1 |
| teapot (upright) | body | tripod | 9713/60/1/0/0 | 14006/60/1/1/0 |
| teapot (upright) | handle | multi_tip | 1140/60/12/4/4 | 532/60/8/1/0 |
| teapot (upright) | handle | pinch_ti | 898/60/2/0/0 | 342/60/5/1/0 |
| teapot (upright) | handle | through_thumb_top | 3470/60/42/1/1 | 3578/60/44/1/0 |
| teapot (upright) | handle | tripod | 872/60/6/2/2 | 376/60/3/0/0 |
| teapot (upright) | lid | power | 20000/41/32/1/1 | 20000/0/0/0/0 |
| teapot (upright) | lid | tripod | 2010/60/4/2/0 | 7050/60/0/0/0 |
| teapot (upright) | spout | tripod | 817/60/1/1/1 | 257/60/0/0/0 |

### 姿勢探索 2 回目: 元と新で直接探索したセルの比較

新しい設定で探索したセル 78、元にもあるセル 65、うち試行数・成功数がすべて同じ 5。 元だけにあるセル (対象物体): 9、新だけにあるセル: 13。

| 物体 (置き方) | 部位 | 型 | 元: 試行/シミュ/持ち上げ/該当/厳密 | 新: 試行/シミュ/持ち上げ/該当/厳密 |
|---|---|---|---|---|
| bottle (lying) | cap | power | 173/60/2/1/0 | 212/60/0/0/0 |
| bottle (lying) | neck | multi_tip | 266/60/3/1/0 | 338/60/4/2/2 |
| mug (lying) | body | pinch_tm | 664/60/19/3/3 | 563/60/18/0/0 |
| mug (lying) | body | power | 215/60/54/1/1 | 210/60/46/0/0 |
| mug (lying) | handle | pinch_ti | 566/60/9/2/0 | 584/60/10/4/3 |
| mug (lying) | handle | power | 664/60/43/1/1 | 610/60/52/0/0 |
| mug (upright) | handle | lateral | 355/60/1/1/0 | 345/60/2/1/1 |
| mug (upright) | handle | through_thumb_top | 5084/60/29/1/1 | 9014/60/41/0/0 |
| mug (upside_down) | handle | through_thumb_top | 8431/60/21/1/0 | 12745/60/36/0/0 |
| teapot (upright) | handle | pinch_ti | 850/60/1/0/0 | 240/60/2/1/0 |
| teapot (upright) | lid | multi_tip | 441/60/5/1/1 | 445/60/0/0/0 |
| teapot (upright) | lid | tripod | 275/60/3/1/1 | 262/60/0/0/0 |
| bottle (standing) | cap | pinch_ti | (元の探索対象でない) | 83/60/9/3/0 |
| bottle (standing) | cap | pinch_tm | (元の探索対象でない) | 76/60/1/1/0 |
| mug (lying) | body | lateral | (元の探索対象でない) | 1173/60/20/1/0 |
| mug (lying) | handle | pinch_tm | (元の探索対象でない) | 547/60/6/1/0 |
| mug (upright) | handle | through_thumb | (元の探索対象でない) | 11474/60/37/1/1 |
| mug (upside_down) | body | lateral | (元の探索対象でない) | 1028/60/6/0/0 |
| mug (upside_down) | body | power | (元の探索対象でない) | 118/60/59/1/1 |
| mug (upside_down) | handle | multi_tip | (元の探索対象でない) | 207/60/25/4/2 |
| teapot (upright) | handle | multi_tip | (元の探索対象でない) | 338/60/11/3/3 |
| teapot (upright) | handle | through_thumb_top | (元の探索対象でない) | 4138/60/41/0/0 |
| teapot (upright) | handle | tripod | (元の探索対象でない) | 270/60/5/2/1 |
| teapot (upright) | lid | power | (元の探索対象でない) | 713/60/0/0/0 |
| teapot (upright) | spout | tripod | (元の探索対象でない) | 209/60/0/0/0 |

### 保存された例示姿勢の再生 (127 例)

元の設定での再生と新しい設定での再生で、ラベル以外の項目が違う例: **0**。元の設定での再生が保存時と同じ型・部位で持ち上がった例: 122。 新しい設定で同じセル (型・部位) のままの例: 115。

| 探索 | 物体 (置き方) | セルの部位 | セルの型 | 元の設定での再生: 結果, 型, 部位 | 新しい設定での再生: 型, 部位 | 厳密な穴の判定 (type_rule_check) |
|---|---|---|---|---|---|---|
| round1 | bottle (lying) | neck | multi_tip | success, multi_tip, body | multi_tip, body+neck |  |
| round1 | bottle (standing) | cap | lateral | success, lateral, cap | lateral, neck |  |
| round1 | bottle (standing) | cap | multi_tip | success, multi_tip, cap | multi_tip, cap+neck |  |
| round1 | bottle (standing) | cap | pinch_ti | success, pinch_ti, cap | pinch_ti, cap+neck |  |
| round1 | bottle (standing) | cap | tripod | success, tripod, cap | tripod, cap+neck |  |
| round1 | bottle (standing) | neck | tripod | success, tripod, body | tripod, body+neck |  |
| round1 | mug (upright) | handle | through_thumb | success, through_thumb, handle | tripod, handle | pass 通る指: index |
| round1 | mug (upside_down) | body | pinch_ti | success, pinch_ti, body | rim_outside, body |  |
| round1 | mug (upside_down) | handle | through_thumb | success, through_thumb, body+handle | multi_tip, body+handle | pass 通る指: index |
| round1 | pillbottle (lying) | cap | multi_tip | success, multi_tip, cap | multi_tip, body+cap |  |
| round1 | pillbottle (standing) | cap | multi_tip | success, multi_tip, cap | multi_tip, body+cap |  |
| round1 | pillbottle (standing) | cap | pinch_tm | success, pinch_tm, cap | pinch_tm, body+cap |  |
| round1 | teapot (upright) | handle | multi_tip | success, multi_tip, handle+lid | multi_tip, handle |  |
| round1 | teapot (upright) | lid | power | success, power, body+lid | power, handle |  |
| round1 | teapot (upright) | lid | tripod | success, tripod, handle+lid | tripod, handle |  |
| round2 | bottle (lying) | cap | power | success, power, cap | power, cap+neck |  |
| round2 | bottle (standing) | cap | lateral | success, lateral, cap | lateral, cap+neck |  |
| round2 | bottle (standing) | neck | tripod | success, tripod, body+cap+neck | tripod, body+neck |  |
| round2 | mug (upright) | handle | through_thumb_top | success, through_thumb_top, handle | tripod, handle | pass 通る指: index |
| round2 | teapot (upright) | lid | multi_tip | success, multi_tip, handle+lid | multi_tip, handle |  |
| round2 | teapot (upright) | lid | tripod | success, tripod, handle+lid | tripod, handle |  |
