# 代表例の負荷テスト(質量・摩擦・指どうしの衝突)

把持探索で保存した代表例の姿勢(1 回目と 2 回目の探索の全部)を、条件を 1 つずつ変えて再生した結果。このファイルは `scripts/stress_examples.py` が `stress_<版>.json` から作る。

## やったこと

- 再生の手順は `robustness_examples.py` と同じ(保存した手の姿勢・指の初期形・曲げる関節・接近方向、手前 6 cm から接近)。
- 「成立」は、持ち上げ成功、かつ揺すっても保持、かつ物体の傾きが 30 度未満。
- 条件(1 つずつ変える。ほかは標準のまま):
  - 標準: 探索のときと同じ場面。
  - 質量 2 倍 / 半分: 物体の質量と慣性を 2 倍 / 0.5 倍。
  - 摩擦 半分: 手のすべての部品と物体のすべり摩擦係数を 0.6 から 0.3 に。MuJoCo は接触する 2 つのうち大きいほうの係数を使うので、手と物体の間は 0.3 になり、机との間(物体と机、手と机)は机の 0.6 のまま。ねじり摩擦は変えない。
  - 摩擦とねじり摩擦 半分: 上に加えて、同じ部品のねじり摩擦係数も半分(0.02 → 0.01)。
  - 指どうしの衝突あり: 手の部品どうしの接触を有効にする(下の「指どうしの衝突の入れ方」)。開いた手ですでに重なっている組だけを除外する。
  - 衝突あり(b): 上と同じだが、手のひらと親指の付け根側の部品(`hand_base_link` と `thumb_metacarpals`)の組も、どちらの手でも除外する。この組は V6 では開いた手で重なっているので最初から除外されるが、L20lite では開いた手では重ならず、多くの初期形で重なる。2 つの手を同じ扱いにして比べるための条件。V6 では「指どうしの衝突あり」と同じモデルになるので、再生し直さず同じ結果を入れている。
- 追加(再生し直さない): 標準条件の再生で、持ち上げて静止した最後の時点の関節角を取り出し、隣り合わない部品の凸包どうしがどれだけ重なっているか(めり込みの深さ)を測った。開いた手ですでに重なっている組は数えない。深さは 2 通り出した: 手のひらを含まない組だけ(指どうし)と、手のひらを含む組も入れたもの。2 mm 超の印は「指どうし」のほうで付けた(手のひらの凸包は実際の手のひらより大きく、付け根まわりを覆ってしまうため)。

## 確かめた設定(v6、手のモデル `linkerhand_l10`)

- 摩擦係数(すべり, ねじり, 転がり): 手 [[0.6, 0.02, 0.0001]]、物体 [[0.6, 0.02, 0.0001]]、机 [0.6, 0.02, 0.0001]。
- 接触の次元 condim = [4]。4 なので、すべりとねじり摩擦は効いていて、転がり摩擦(0.0001)は使われていない。
- 摩擦錐は elliptic(楕円錐)、impratio = 10、noslip_iterations = 2。優先度 priority = [0](全部同じなので大きいほうの係数が使われる)。
- 標準では手の部品は contype = [1]、conaffinity = [6](物体と机にだけ当たる)。
- 質量の変え方の確認: コンパイル済みモデルの物体の質量と慣性を掛け算したものは、`SimParams.mass_scale = 2` でコンパイルし直したモデルと一致: はい。

### 指どうしの衝突の入れ方(v6)

- 既存のソースは変えていない。場面の XML を `mujoco.MjSpec` で読み、手の部品の conaffinity に手のビット(1)を足した(→ [7])。これで手の部品どうしが当たるようになる。それ以外(質量・摩擦・メッシュ・関節の範囲・アクチュエータ)は標準のモデルと同じ: はい。
- 関節 1 つでつながった隣どうし(親と子)は、MuJoCo の既定の親子フィルタで当たらないまま。手のひら(`hand_base_link`)は手の根元に固定されているので、各指の最初の部品の親として扱われる。
- 開いた手の姿勢(設定ファイルの `open`)で、隣り合わない部品の凸包がすでに重なっている組(深さ mm):
  - `hand_base_link~index_proximal`: 6.68 mm
  - `hand_base_link~pinky_proximal`: 3.08 mm
  - `hand_base_link~ring_proximal`: 10.82 mm
  - `hand_base_link~thumb_metacarpals`: 3.03 mm
  - `hand_base_link~thumb_metacarpals_base2`: 41.32 mm
- 上の 5 組だけを `<contact><exclude>` で除外した。ほかの隣り合わない組はすべて有効。「衝突あり(b)」で除外した組は 5 組(同じ)。
- 開いた手を物体なしで 1 秒動かした確認(除外後): 接触の数の最大 0、接触力の最大 0.0 N、関節角のずれの最大 0.0 rad(衝突なしのモデルでは 0.0 rad)。衝突あり・なしの 2 つのモデルの 1 秒後の状態の差の最大は 0.00e+00。

## 確かめた設定(l20lite、手のモデル `linkerhand_l20lite`)

- 摩擦係数(すべり, ねじり, 転がり): 手 [[0.6, 0.02, 0.0001]]、物体 [[0.6, 0.02, 0.0001]]、机 [0.6, 0.02, 0.0001]。
- 接触の次元 condim = [4]。4 なので、すべりとねじり摩擦は効いていて、転がり摩擦(0.0001)は使われていない。
- 摩擦錐は elliptic(楕円錐)、impratio = 10、noslip_iterations = 2。優先度 priority = [0](全部同じなので大きいほうの係数が使われる)。
- 標準では手の部品は contype = [1]、conaffinity = [6](物体と机にだけ当たる)。
- 質量の変え方の確認: コンパイル済みモデルの物体の質量と慣性を掛け算したものは、`SimParams.mass_scale = 2` でコンパイルし直したモデルと一致: はい。

### 指どうしの衝突の入れ方(l20lite)

- 既存のソースは変えていない。場面の XML を `mujoco.MjSpec` で読み、手の部品の conaffinity に手のビット(1)を足した(→ [7])。これで手の部品どうしが当たるようになる。それ以外(質量・摩擦・メッシュ・関節の範囲・アクチュエータ)は標準のモデルと同じ: はい。
- 関節 1 つでつながった隣どうし(親と子)は、MuJoCo の既定の親子フィルタで当たらないまま。手のひら(`hand_base_link`)は手の根元に固定されているので、各指の最初の部品の親として扱われる。
- 開いた手の姿勢(設定ファイルの `open`)で、隣り合わない部品の凸包がすでに重なっている組(深さ mm):
  - `hand_base_link~index_proximal`: 9.52 mm
  - `hand_base_link~pinky_proximal`: 6.0 mm
  - `hand_base_link~ring_proximal`: 13.32 mm
  - `hand_base_link~thumb_metacarpals_base2`: 10.22 mm
- 上の 4 組だけを `<contact><exclude>` で除外した。ほかの隣り合わない組はすべて有効。「衝突あり(b)」で除外した組は 5 組(`hand_base_link~thumb_metacarpals` を追加)。
- 開いた手を物体なしで 1 秒動かした確認(除外後): 接触の数の最大 0、接触力の最大 0.0 N、関節角のずれの最大 0.0 rad(衝突なしのモデルでは 0.0 rad)。衝突あり・なしの 2 つのモデルの 1 秒後の状態の差の最大は 0.00e+00。

## 入力(v6)

代表例は `results/2026-12-09_coverage/meshfit_c` の探索の記録(1 回目・2 回目・3 回目)から読んだ。

## 結果(v6)

再生した代表例は 133 本(1 回目 102、2 回目 26、3 回目 5)。

標準条件の照合: `robustness_v6.json` の「摂動なし」と比べた 1 回目の 102 本のうち、成立の判定が違うもの 0 本、持ち上げ成功の判定が違うもの 0 本。探索のときに記録された成立の判定(`example_pose.strict`)と違うもの 4 本(全 133 本中)。

### 把持型ごとの成立数(分母は再生した代表例の数)

| 把持型 | 例数 | 標準 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| power | 19 | 17/19 | 12/19 | 18/19 | 10/19 | 9/19 | 14/19 | 14/19 |
| multi_tip | 19 | 16/19 | 12/19 | 19/19 | 2/19 | 2/19 | 15/19 | 15/19 |
| tripod | 19 | 18/19 | 10/19 | 18/19 | 6/19 | 6/19 | 18/19 | 18/19 |
| pinch_ti | 20 | 12/20 | 4/20 | 18/20 | 5/20 | 3/20 | 12/20 | 12/20 |
| pinch_tm | 20 | 11/20 | 3/20 | 20/20 | 6/20 | 3/20 | 11/20 | 11/20 |
| lateral | 18 | 11/18 | 4/18 | 15/18 | 5/18 | 5/18 | 11/18 | 11/18 |
| rim_outside | 6 | 6/6 | 2/6 | 6/6 | 2/6 | 2/6 | 6/6 | 6/6 |
| hook1 | 4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| hook2 | 2 | 1/2 | 1/2 | 0/2 | 0/2 | 0/2 | 1/2 | 1/2 |
| through_thumb | 3 | 3/3 | 3/3 | 3/3 | 2/3 | 1/3 | 3/3 | 3/3 |
| through_thumb_top | 3 | 2/3 | 2/3 | 2/3 | 1/3 | 1/3 | 1/3 | 1/3 |
| 計 | 133 | 97/133 | 53/133 | 119/133 | 39/133 | 32/133 | 92/133 | 92/133 |

### 標準で成立した代表例のうち、各条件でも成立した数(分母は標準で成立した数)

| 把持型 | 標準で成立 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|
| power | 17 | 12/17 | 16/17 | 9/17 | 8/17 | 14/17 | 14/17 |
| multi_tip | 16 | 11/16 | 16/16 | 2/16 | 2/16 | 15/16 | 15/16 |
| tripod | 18 | 10/18 | 18/18 | 6/18 | 6/18 | 18/18 | 18/18 |
| pinch_ti | 12 | 4/12 | 12/12 | 5/12 | 3/12 | 12/12 | 12/12 |
| pinch_tm | 11 | 3/11 | 11/11 | 4/11 | 2/11 | 11/11 | 11/11 |
| lateral | 11 | 4/11 | 10/11 | 5/11 | 5/11 | 11/11 | 11/11 |
| rim_outside | 6 | 2/6 | 6/6 | 2/6 | 2/6 | 6/6 | 6/6 |
| hook1 | 0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| hook2 | 1 | 1/1 | 0/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| through_thumb | 3 | 3/3 | 3/3 | 2/3 | 1/3 | 3/3 | 3/3 |
| through_thumb_top | 2 | 2/2 | 2/2 | 1/2 | 1/2 | 1/2 | 1/2 |
| 計 | 97 | 52/97 | 94/97 | 36/97 | 30/97 | 92/97 | 92/97 |

### 標準では成立せず、条件を変えると成立した数(参考)

質量 2 倍 1、質量 半分 25、摩擦 半分 3、摩擦とねじり摩擦 半分 2、指どうしの衝突あり 0、衝突あり(b) 0(標準で成立しない代表例は 36 本)。

### 標準で成立し、「質量 2 倍」で成立しなくなったセル(45 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / standing / cap / power | dropped (slipped during lift) | いいえ | いいえ | 5.5 |
| bottle / standing / neck / power | dropped (not lifted) | いいえ | いいえ | 3.7 |
| mug / lying / rim / power (2 回目) | success | はい | はい | 31.3 |
| pillbottle / lying / cap / power | success | はい | いいえ | 6.7 |
| teapot / upright / spout / power | dropped (slipped during lift) | いいえ | いいえ | 3.2 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 47.7 |
| bottle / lying / neck / multi_tip (2 回目) | dropped (not lifted) | いいえ | いいえ | 29.4 |
| bottle / standing / body / multi_tip | success | はい | いいえ | 4.4 |
| bottle / standing / neck / multi_tip | success | はい | いいえ | 13.0 |
| mug / upright / handle / multi_tip | dropped (not lifted) | いいえ | いいえ | 2.3 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 76.7 |
| bottle / standing / cap / tripod | success | はい | いいえ | 5.7 |
| mug / upright / handle / tripod | success | はい | いいえ | 1.3 |
| mug / upright / rim / tripod | dropped (not lifted) | いいえ | いいえ | 0.9 |
| mug / upside_down / body / tripod | success | はい | いいえ | 3.3 |
| mug / upside_down / handle / tripod | dropped (not lifted) | いいえ | いいえ | 0.9 |
| pillbottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 13.1 |
| teapot / upright / handle / tripod (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 51.6 |
| bottle / standing / neck / pinch_ti | dropped (not lifted) | いいえ | いいえ | 0.9 |
| mug / lying / body / pinch_ti | success | はい | いいえ | 46.0 |
| mug / lying / handle / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 1.5 |
| mug / lying / rim / pinch_ti | dropped (not lifted) | いいえ | いいえ | 19.6 |
| mug / upside_down / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 1.2 |
| mug / upside_down / handle / pinch_ti (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 119.7 |
| pillbottle / lying / body / pinch_ti | success | はい | いいえ | 2.1 |
| pillbottle / standing / cap / pinch_ti | success | はい | いいえ | 1.4 |
| bottle / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 0.7 |
| bottle / standing / neck / pinch_tm | success | はい | いいえ | 2.1 |
| mug / lying / rim / pinch_tm (2 回目) | success | はい | いいえ | 22.3 |
| mug / upright / body / pinch_tm | success | はい | いいえ | 3.9 |
| mug / upright / handle / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 157.9 |
| mug / upside_down / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 0.7 |
| mug / upside_down / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 0.2 |
| pillbottle / lying / body / pinch_tm | success | はい | いいえ | 1.6 |
| bottle / lying / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 95.3 |
| bottle / standing / cap / lateral | dropped (not lifted) | いいえ | いいえ | 8.7 |
| bottle / standing / neck / lateral | dropped (not lifted) | いいえ | いいえ | 6.4 |
| mug / upright / body / lateral | success | はい | いいえ | 5.0 |
| mug / upside_down / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 11.6 |
| pillbottle / lying / cap / lateral | success | はい | いいえ | 1.0 |
| pillbottle / standing / cap / lateral | success | はい | いいえ | 1.5 |
| mug / lying / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 3.6 |
| mug / upright / body / rim_outside | success | はい | いいえ | 4.3 |
| mug / upright / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 7.0 |
| mug / upside_down / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 3.4 |

### 標準で成立し、「質量 半分」で成立しなくなったセル(3 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / standing / neck / power | success | はい | はい | 31.9 |
| bottle / standing / cap / lateral | success | はい | いいえ | 2.0 |
| teapot / upright / handle / hook2 (2 回目) | success | はい | はい | 31.7 |

### 標準で成立し、「摩擦 半分」で成立しなくなったセル(61 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / standing / cap / power | dropped (slipped during lift) | いいえ | いいえ | 85.7 |
| bottle / standing / neck / power | dropped (slipped during lift) | いいえ | いいえ | 6.0 |
| mug / lying / body / power (3 回目) | success | はい | いいえ | 23.5 |
| mug / upright / rim / power | success | はい | いいえ | 1.7 |
| mug / upside_down / body / power (3 回目) | dropped (not lifted) | いいえ | いいえ | 41.6 |
| pillbottle / lying / body / power | success | はい | いいえ | 2.3 |
| pillbottle / lying / cap / power | dropped (not lifted) | いいえ | いいえ | 2.4 |
| teapot / upright / spout / power | dropped (not lifted) | いいえ | いいえ | 3.5 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 3.6 |
| bottle / standing / body / multi_tip | no_contact | いいえ | いいえ |  |
| bottle / standing / cap / multi_tip | success | はい | いいえ | 47.7 |
| bottle / standing / neck / multi_tip | dropped (not lifted) | いいえ | いいえ | 3.4 |
| mug / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 6.5 |
| mug / lying / handle / multi_tip | success | はい | いいえ | 1.3 |
| mug / upright / body / multi_tip | success | はい | いいえ | 9.9 |
| mug / upright / handle / multi_tip | dropped (not lifted) | いいえ | いいえ | 2.2 |
| mug / upright / rim / multi_tip | dropped (not lifted) | いいえ | いいえ | 7.4 |
| mug / upside_down / handle / multi_tip (2 回目) | success | はい | いいえ | 1.4 |
| pillbottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 106.3 |
| pillbottle / lying / cap / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 8.2 |
| pillbottle / standing / body / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 88.5 |
| pillbottle / standing / cap / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 97.5 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 96.6 |
| bottle / standing / cap / tripod | dropped (slipped during lift) | いいえ | いいえ | 6.8 |
| bottle / standing / neck / tripod | dropped (not lifted) | いいえ | いいえ | 3.5 |
| mug / upright / handle / tripod | dropped (not lifted) | いいえ | いいえ | 3.1 |
| mug / upright / rim / tripod | dropped (not lifted) | いいえ | いいえ | 4.4 |
| mug / upside_down / body / tripod | dropped (not lifted) | いいえ | いいえ | 3.0 |
| mug / upside_down / handle / tripod | dropped (not lifted) | いいえ | いいえ | 0.6 |
| mug / upside_down / rim / tripod | dropped (not lifted) | いいえ | いいえ | 5.7 |
| pillbottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 109.6 |
| pillbottle / lying / cap / tripod | no_contact | いいえ | いいえ |  |
| pillbottle / standing / body / tripod | no_contact | いいえ | いいえ |  |
| teapot / upright / handle / tripod (2 回目) | dropped (not lifted) | いいえ | いいえ | 1.6 |
| bottle / standing / neck / pinch_ti | dropped (not lifted) | いいえ | いいえ | 2.0 |
| mug / lying / handle / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 7.6 |
| mug / lying / rim / pinch_ti | dropped (not lifted) | いいえ | いいえ | 17.8 |
| mug / upside_down / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 1.4 |
| pillbottle / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 106.8 |
| pillbottle / lying / cap / pinch_ti | no_contact | いいえ | いいえ |  |
| pillbottle / standing / cap / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 80.9 |
| bottle / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.9 |
| bottle / standing / neck / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.2 |
| mug / lying / rim / pinch_tm (2 回目) | success | はい | いいえ | 13.5 |
| mug / upright / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 3.1 |
| mug / upside_down / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 1.0 |
| pillbottle / standing / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 102.0 |
| pillbottle / standing / cap / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 90.9 |
| bottle / lying / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 95.5 |
| bottle / standing / cap / lateral | dropped (not lifted) | いいえ | いいえ | 8.7 |
| bottle / standing / neck / lateral | dropped (not lifted) | いいえ | いいえ | 5.4 |
| mug / upright / body / lateral | dropped (not lifted) | いいえ | いいえ | 1.5 |
| pillbottle / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 112.3 |
| pillbottle / standing / cap / lateral | success | はい | いいえ | 0.4 |
| mug / lying / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 11.7 |
| mug / upright / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 1.3 |
| mug / upright / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 8.2 |
| mug / upside_down / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 6.9 |
| teapot / upright / handle / hook2 (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 7.5 |
| mug / upside_down / handle / through_thumb | dropped (not lifted) | いいえ | いいえ | 8.7 |
| teapot / upright / handle / through_thumb_top | success | はい | はい | 58.1 |

### 標準で成立し、「摩擦とねじり摩擦 半分」で成立しなくなったセル(67 件)

このうち 60 件は「摩擦 半分」でも成立しなかったセル(上の表にある)。下の表は残りの 7 件。逆に「摩擦 半分」で成立せず、この条件では成立したのは 1 件: mug / lying / body / power (3 回目)。

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| mug / upright / handle / power (2 回目) | dropped (not lifted) | いいえ | いいえ | 41.9 |
| teapot / upright / handle / power | success | はい | はい | 34.6 |
| mug / lying / body / pinch_ti | success | はい | いいえ | 22.5 |
| mug / upright / body / pinch_ti | success | はい | いいえ | 17.9 |
| mug / upside_down / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 135.3 |
| pillbottle / lying / body / pinch_tm | success | はい | いいえ | 1.2 |
| teapot / upright / handle / through_thumb | success | はい | はい | 30.7 |

### 標準で成立し、「指どうしの衝突あり」で成立しなくなったセル(5 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) | 初期形の重なり 指どうし / 手のひら込み(mm) | 標準の静止時 指どうし / 手のひら込み(mm) |
|---|---|:-:|:-:|---:|---:|---:|
| bottle / standing / cap / power | success | はい | いいえ | 10.0 | 0.0 / 0.0 | 2.38 / 2.38 |
| teapot / upright / handle / power | no_contact | いいえ | いいえ |  | 0.0 / 0.0 | 17.13 / 17.13 |
| teapot / upright / spout / power | dropped (not lifted) | いいえ | いいえ | 0.2 | 0.0 / 0.0 | 16.07 / 16.07 |
| mug / lying / handle / multi_tip | success | はい | はい | 34.4 | 0.0 / 0.0 | 0.0 / 0.0 |
| teapot / upright / handle / through_thumb_top | success | はい | はい | 65.0 | 0.0 / 0.0 | 13.69 / 13.69 |

### 標準で成立し、「衝突あり(b)」で成立しなくなったセル(5 件)

「指どうしの衝突あり」と同じ(同じモデル)。

### 標準の再生で、指どうしが 2 mm を超えてめり込んでいた代表例(8 件 / 測った 133 本)

深さは、手のひらを含まない、隣り合わない部品の組の最大値(凸包どうし)。測った時点は持ち上げ後の静止の最後。

- 8 件のうち標準で成立していたのは 6 件。その 6 件のうち、指どうしの衝突ありでも成立したのは 2 件、衝突あり(b)でも成立したのは 2 件。
- 標準で成立しなかった 2 件のうち、衝突ありで成立したのは 0 件。

| 物体 / 置き方 / 部位 / 把持型 | 深さ(mm) | 最も深い組 | 初期形での深さ(mm) | 標準で成立 | 衝突ありで成立 | 衝突あり(b)で成立 | 衝突ありの結果 |
|---|---:|---|---:|:-:|:-:|:-:|---|
| teapot / upright / handle / power | 17.13 | ring_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | no_contact |
| teapot / upright / spout / power | 16.07 | ring_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | dropped |
| mug / upside_down / handle / power | 15.37 | ring_distal~thumb_distal | 0.0 | いいえ | いいえ | いいえ | dropped |
| teapot / upright / handle / through_thumb_top | 13.69 | index_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| teapot / upright / handle / through_thumb | 13.52 | index_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| mug / upright / handle / through_thumb | 9.26 | index_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| bottle / standing / cap / pinch_tm (2 回目) | 8.92 | middle_distal~thumb_distal | 0.0 | いいえ | いいえ | いいえ | dropped |
| bottle / standing / cap / power | 2.38 | index_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |

把持型の内訳: power 4 件(例数 19)、through_thumb 2 件(例数 3)、through_thumb_top 1 件(例数 3)、pinch_tm 1 件(例数 20)。

### 手のひらの凸包との重なり

手のひらを含む組も入れると、2 mm 超は 8 件になる。増える 0 件は手のひらの凸包との重なりだけが 2 mm を超える例で、組の内訳は なし。このうち標準で成立は 0 件、その中で衝突ありでも成立 0 件、衝突あり(b)でも成立 0 件。

閉じる前の初期形の時点で 2 mm を超えて重なっている代表例は、指どうしで 0 件、手のひら込みで 0 件。指どうしの衝突ありの再生で、静止の最後に残った重なりは最大 0.71 mm、2 mm 超は 0 件。

## 入力(l20lite)

代表例は `results/2026-12-09_coverage/meshfit_c` の探索の記録(1 回目・2 回目・3 回目)から読んだ。

## 結果(l20lite)

再生した代表例は 139 本(1 回目 108、2 回目 26、3 回目 5)。

標準条件の照合: `robustness_l20lite.json` の「摂動なし」と比べた 1 回目の 108 本のうち、成立の判定が違うもの 0 本、持ち上げ成功の判定が違うもの 0 本。探索のときに記録された成立の判定(`example_pose.strict`)と違うもの 4 本(全 139 本中)。

### 把持型ごとの成立数(分母は再生した代表例の数)

| 把持型 | 例数 | 標準 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| power | 19 | 17/19 | 12/19 | 19/19 | 10/19 | 11/19 | 14/19 | 13/19 |
| multi_tip | 20 | 19/20 | 10/20 | 20/20 | 5/20 | 6/20 | 17/20 | 17/20 |
| tripod | 23 | 14/23 | 5/23 | 21/23 | 9/23 | 8/23 | 12/23 | 13/23 |
| pinch_ti | 22 | 14/22 | 4/22 | 16/22 | 2/22 | 1/22 | 12/22 | 14/22 |
| pinch_tm | 21 | 14/21 | 2/21 | 16/21 | 1/21 | 1/21 | 13/21 | 14/21 |
| lateral | 16 | 11/16 | 2/16 | 14/16 | 2/16 | 2/16 | 7/16 | 8/16 |
| rim_outside | 6 | 5/6 | 1/6 | 6/6 | 0/6 | 0/6 | 5/6 | 5/6 |
| hook1 | 4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| hook2 | 2 | 1/2 | 0/2 | 1/2 | 0/2 | 0/2 | 1/2 | 1/2 |
| through_thumb | 2 | 1/2 | 0/2 | 2/2 | 1/2 | 0/2 | 1/2 | 1/2 |
| through_thumb_top | 4 | 1/4 | 1/4 | 1/4 | 1/4 | 0/4 | 1/4 | 1/4 |
| 計 | 139 | 97/139 | 37/139 | 116/139 | 31/139 | 29/139 | 83/139 | 87/139 |

### 標準で成立した代表例のうち、各条件でも成立した数(分母は標準で成立した数)

| 把持型 | 標準で成立 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|
| power | 17 | 12/17 | 17/17 | 10/17 | 11/17 | 14/17 | 13/17 |
| multi_tip | 19 | 10/19 | 19/19 | 5/19 | 6/19 | 17/19 | 17/19 |
| tripod | 14 | 5/14 | 14/14 | 7/14 | 7/14 | 12/14 | 13/14 |
| pinch_ti | 14 | 4/14 | 14/14 | 2/14 | 1/14 | 12/14 | 14/14 |
| pinch_tm | 14 | 2/14 | 14/14 | 1/14 | 1/14 | 12/14 | 14/14 |
| lateral | 11 | 2/11 | 11/11 | 1/11 | 1/11 | 7/11 | 8/11 |
| rim_outside | 5 | 1/5 | 5/5 | 0/5 | 0/5 | 5/5 | 5/5 |
| hook1 | 0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| hook2 | 1 | 0/1 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| through_thumb | 1 | 0/1 | 1/1 | 1/1 | 0/1 | 1/1 | 1/1 |
| through_thumb_top | 1 | 0/1 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| 計 | 97 | 36/97 | 97/97 | 27/97 | 27/97 | 82/97 | 87/97 |

### 標準では成立せず、条件を変えると成立した数(参考)

質量 2 倍 1、質量 半分 19、摩擦 半分 4、摩擦とねじり摩擦 半分 2、指どうしの衝突あり 1、衝突あり(b) 0(標準で成立しない代表例は 42 本)。

### 標準で成立し、「質量 2 倍」で成立しなくなったセル(61 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / standing / cap / power | success | はい | いいえ | 11.0 |
| bottle / standing / neck / power | success | はい | いいえ | 5.7 |
| pillbottle / lying / cap / power (2 回目) | success | はい | はい | 32.7 |
| teapot / upright / handle / power | success | はい | はい | 51.0 |
| teapot / upright / spout / power | success | はい | いいえ | 7.8 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 136.2 |
| bottle / lying / neck / multi_tip | dropped (not lifted) | いいえ | いいえ | 70.9 |
| bottle / standing / cap / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 88.5 |
| bottle / standing / neck / multi_tip | success | はい | いいえ | 13.0 |
| mug / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 17.3 |
| mug / upright / handle / multi_tip | success | はい | いいえ | 10.0 |
| mug / upside_down / handle / multi_tip | success | はい | はい | 35.7 |
| teapot / upright / handle / multi_tip | success | はい | はい | 65.4 |
| teapot / upright / spout / multi_tip (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 13.9 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 37.3 |
| bottle / standing / body / tripod | success | はい | いいえ | 1.9 |
| bottle / standing / cap / tripod (2 回目) | dropped (not lifted) | いいえ | いいえ | 1.8 |
| bottle / standing / neck / tripod | success | はい | いいえ | 6.1 |
| mug / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 10.8 |
| mug / lying / handle / tripod (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 95.7 |
| mug / upside_down / body / tripod | dropped (not lifted) | いいえ | いいえ | 90.4 |
| mug / upside_down / handle / tripod | dropped (not lifted) | いいえ | いいえ | 162.5 |
| pillbottle / lying / cap / tripod | dropped (not lifted) | いいえ | いいえ | 2.1 |
| bottle / standing / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 88.6 |
| bottle / standing / neck / pinch_ti (2 回目) | success | はい | いいえ | 1.4 |
| mug / lying / body / pinch_ti | success | はい | いいえ | 24.1 |
| mug / lying / rim / pinch_ti (2 回目) | success | はい | いいえ | 39.7 |
| mug / upright / rim / pinch_ti | dropped (not lifted) | いいえ | いいえ | 0.7 |
| mug / upside_down / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 5.5 |
| mug / upside_down / handle / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 4.7 |
| pillbottle / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 75.3 |
| pillbottle / lying / cap / pinch_ti | dropped (not lifted) | いいえ | いいえ | 7.3 |
| teapot / upright / handle / pinch_ti (2 回目) | success | はい | はい | 70.9 |
| bottle / lying / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 133.1 |
| bottle / standing / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 90.3 |
| bottle / standing / cap / pinch_tm | success | はい | いいえ | 2.8 |
| bottle / standing / neck / pinch_tm (2 回目) | success | はい | いいえ | 0.9 |
| mug / lying / rim / pinch_tm | dropped (not lifted) | いいえ | いいえ | 89.5 |
| mug / upright / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 1.5 |
| mug / upright / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.7 |
| mug / upside_down / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 2.5 |
| mug / upside_down / handle / pinch_tm | success | はい | いいえ | 14.9 |
| pillbottle / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.6 |
| pillbottle / lying / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 6.4 |
| pillbottle / standing / body / pinch_tm | success | はい | いいえ | 3.8 |
| bottle / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 63.6 |
| bottle / standing / cap / lateral (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 89.8 |
| bottle / standing / neck / lateral | dropped (slipped during lift) | いいえ | いいえ | 90.5 |
| mug / lying / handle / lateral | dropped (not lifted) | いいえ | いいえ | 11.3 |
| mug / upright / body / lateral | success | はい | いいえ | 16.6 |
| mug / upside_down / body / lateral | dropped (not lifted) | いいえ | いいえ | 0.4 |
| pillbottle / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 26.9 |
| pillbottle / lying / cap / lateral | dropped (not lifted) | いいえ | いいえ | 102.1 |
| pillbottle / standing / cap / lateral | dropped (slipped during lift) | いいえ | いいえ | 89.7 |
| mug / lying / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 0.6 |
| mug / upright / body / rim_outside | success | はい | いいえ | 6.5 |
| mug / upright / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 1.8 |
| mug / upside_down / body / rim_outside | success | はい | いいえ | 3.0 |
| teapot / upright / handle / hook2 (2 回目) | success | はい | はい | 34.3 |
| teapot / upright / handle / through_thumb | success | はい | はい | 38.9 |
| teapot / upright / handle / through_thumb_top | dropped (slipped during lift) | いいえ | いいえ | 38.0 |

### 標準で成立し、「質量 半分」で成立しなくなったセル(0 件)

なし。

### 標準で成立し、「摩擦 半分」で成立しなくなったセル(70 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / standing / cap / power | dropped (slipped during lift) | いいえ | いいえ | 89.8 |
| bottle / standing / neck / power | dropped (slipped during lift) | いいえ | いいえ | 85.7 |
| mug / upright / body / power (3 回目) | dropped (slipped during lift) | いいえ | いいえ | 3.9 |
| mug / upside_down / body / power (3 回目) | success | はい | いいえ | 3.8 |
| pillbottle / lying / cap / power (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 173.5 |
| pillbottle / standing / cap / power | dropped (slipped during lift) | いいえ | いいえ | 89.7 |
| teapot / upright / spout / power | dropped (not lifted) | いいえ | いいえ | 4.8 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 105.8 |
| bottle / lying / neck / multi_tip | success | はい | いいえ | 17.9 |
| bottle / standing / cap / multi_tip | dropped (not lifted) | いいえ | いいえ | 2.3 |
| bottle / standing / neck / multi_tip | no_contact | いいえ | いいえ |  |
| mug / lying / body / multi_tip | no_contact | いいえ | いいえ |  |
| mug / lying / handle / multi_tip | success | はい | いいえ | 16.1 |
| mug / upright / handle / multi_tip | dropped (not lifted) | いいえ | いいえ | 15.7 |
| mug / upright / rim / multi_tip | dropped (not lifted) | いいえ | いいえ | 33.1 |
| mug / upside_down / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 4.5 |
| pillbottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 76.0 |
| pillbottle / lying / cap / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 154.3 |
| pillbottle / standing / body / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 89.5 |
| pillbottle / standing / cap / multi_tip | no_contact | いいえ | いいえ |  |
| teapot / upright / spout / multi_tip (2 回目) | dropped (not lifted) | いいえ | いいえ | 10.8 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 12.7 |
| bottle / standing / body / tripod | success | はい | いいえ | 1.0 |
| bottle / standing / cap / tripod (2 回目) | success | はい | いいえ | 2.1 |
| bottle / standing / neck / tripod | dropped (slipped during lift) | いいえ | いいえ | 89.0 |
| pillbottle / lying / cap / tripod | dropped (not lifted) | いいえ | いいえ | 179.8 |
| pillbottle / standing / body / tripod | dropped (slipped during lift) | いいえ | いいえ | 84.7 |
| pillbottle / standing / cap / tripod | no_contact | いいえ | いいえ |  |
| bottle / standing / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 88.7 |
| bottle / standing / neck / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 1.5 |
| mug / lying / rim / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 26.2 |
| mug / upright / body / pinch_ti | success | はい | いいえ | 21.5 |
| mug / upright / handle / pinch_ti | success | はい | いいえ | 13.5 |
| mug / upright / rim / pinch_ti | dropped (not lifted) | いいえ | いいえ | 3.2 |
| mug / upside_down / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 1.9 |
| mug / upside_down / handle / pinch_ti (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 12.1 |
| pillbottle / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 47.3 |
| pillbottle / lying / cap / pinch_ti | success | はい | いいえ | 0.7 |
| pillbottle / standing / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 92.0 |
| teapot / upright / handle / pinch_ti (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 20.8 |
| bottle / lying / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 147.7 |
| bottle / standing / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 89.8 |
| bottle / standing / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.0 |
| bottle / standing / neck / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 2.3 |
| mug / lying / rim / pinch_tm | dropped (not lifted) | いいえ | いいえ | 12.9 |
| mug / upright / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 0.2 |
| mug / upright / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 7.7 |
| mug / upside_down / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 16.7 |
| mug / upside_down / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 21.6 |
| pillbottle / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 7.2 |
| pillbottle / lying / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 8.2 |
| pillbottle / standing / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 95.7 |
| pillbottle / standing / cap / pinch_tm | success | はい | いいえ | 2.1 |
| bottle / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 94.1 |
| bottle / standing / cap / lateral (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 89.8 |
| bottle / standing / neck / lateral | dropped (slipped during lift) | いいえ | いいえ | 90.1 |
| mug / lying / handle / lateral | dropped (slipped during lift) | いいえ | いいえ | 43.0 |
| mug / upright / body / lateral | dropped (slipped during lift) | いいえ | いいえ | 12.5 |
| mug / upside_down / body / lateral | dropped (not lifted) | いいえ | いいえ | 2.2 |
| pillbottle / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 26.8 |
| pillbottle / lying / cap / lateral | dropped (not lifted) | いいえ | いいえ | 55.0 |
| pillbottle / standing / body / lateral | dropped (slipped during lift) | いいえ | いいえ | 92.5 |
| pillbottle / standing / cap / lateral | dropped (not lifted) | いいえ | いいえ | 2.9 |
| mug / lying / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 1.4 |
| mug / lying / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 36.0 |
| mug / upright / body / rim_outside | dropped (slipped during lift) | いいえ | いいえ | 8.9 |
| mug / upright / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 1.0 |
| mug / upside_down / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 11.6 |
| teapot / upright / handle / hook2 (2 回目) | success | はい | いいえ | 50.9 |
| teapot / upright / handle / through_thumb_top | success | はい | いいえ | 22.1 |

### 標準で成立し、「摩擦とねじり摩擦 半分」で成立しなくなったセル(70 件)

このうち 67 件は「摩擦 半分」でも成立しなかったセル(上の表にある)。下の表は残りの 3 件。逆に「摩擦 半分」で成立せず、この条件では成立したのは 3 件: mug / upright / body / power (3 回目)、pillbottle / lying / cap / power (2 回目)、pillbottle / lying / cap / multi_tip。

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| pillbottle / lying / body / power (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 91.4 |
| mug / lying / body / pinch_ti | success | はい | いいえ | 20.8 |
| teapot / upright / handle / through_thumb | success | はい | はい | 44.9 |

### 標準で成立し、「指どうしの衝突あり」で成立しなくなったセル(15 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) | 初期形の重なり 指どうし / 手のひら込み(mm) | 標準の静止時 指どうし / 手のひら込み(mm) |
|---|---|:-:|:-:|---:|---:|---:|
| bottle / standing / neck / power | dropped (not lifted) | いいえ | いいえ | 8.0 | 0.0 / 0.0 | 6.66 / 6.66 |
| mug / upright / handle / power | success | はい | はい | 52.2 | 0.0 / 0.0 | 8.94 / 8.94 |
| teapot / upright / spout / power | success | はい | いいえ | 4.2 | 0.0 / 0.0 | 11.81 / 11.81 |
| teapot / upright / handle / multi_tip | success | はい | はい | 39.9 | 0.0 / 2.05 | 5.08 / 5.08 |
| teapot / upright / spout / multi_tip (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 2.4 | 0.0 / 2.05 | 0.0 / 1.56 |
| mug / lying / body / tripod | success | はい | はい | 33.0 | 0.38 / 5.22 | 0.74 / 6.2 |
| mug / upside_down / handle / tripod | dropped (slipped during lift) | いいえ | いいえ | 78.7 | 0.0 / 0.0 | 3.09 / 3.09 |
| mug / lying / rim / pinch_ti (2 回目) | success | はい | いいえ | 24.7 | 0.0 / 0.0 | 0.0 / 0.64 |
| mug / upside_down / handle / pinch_ti (2 回目) | success | はい | いいえ | 35.0 | 0.0 / 1.82 | 0.0 / 2.43 |
| bottle / lying / body / pinch_tm (2 回目) | success | はい | いいえ | 12.4 | 0.0 / 0.02 | 0.0 / 0.27 |
| mug / upside_down / handle / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 64.3 | 0.0 / 1.82 | 0.0 / 2.84 |
| bottle / lying / body / lateral | dropped (slipped during lift) | いいえ | いいえ | 20.0 | 1.52 / 5.15 | 1.53 / 5.18 |
| bottle / standing / neck / lateral | dropped (slipped during lift) | いいえ | いいえ | 87.2 | 2.7 / 6.28 | 2.6 / 6.17 |
| mug / upright / body / lateral | no_contact | いいえ | いいえ |  | 0.91 / 4.52 | 0.92 / 4.56 |
| pillbottle / standing / cap / lateral | dropped (not lifted) | いいえ | いいえ | 5.6 | 1.31 / 4.9 | 1.61 / 4.99 |

### 標準で成立し、「衝突あり(b)」で成立しなくなったセル(10 件)

このうち 8 件は「指どうしの衝突あり」でも成立しなかったセル(上の表にある)。下の表は残りの 2 件。逆に「指どうしの衝突あり」で成立せず、この条件では成立したのは 7 件: teapot / upright / spout / multi_tip (2 回目)、mug / lying / body / tripod、mug / lying / rim / pinch_ti (2 回目)、mug / upside_down / handle / pinch_ti (2 回目)、bottle / lying / body / pinch_tm (2 回目)、mug / upside_down / handle / pinch_tm、mug / upright / body / lateral。

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) | 初期形の重なり 指どうし / 手のひら込み(mm) | 標準の静止時 指どうし / 手のひら込み(mm) |
|---|---|:-:|:-:|---:|---:|---:|
| bottle / standing / cap / power | dropped (slipped during lift) | いいえ | いいえ | 7.1 | 0.0 / 0.0 | 10.67 / 10.67 |
| mug / upside_down / handle / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 89.9 | 0.0 / 2.09 | 16.03 / 16.03 |

### 標準の再生で、指どうしが 2 mm を超えてめり込んでいた代表例(28 件 / 測った 139 本)

深さは、手のひらを含まない、隣り合わない部品の組の最大値(凸包どうし)。測った時点は持ち上げ後の静止の最後。

- 28 件のうち標準で成立していたのは 15 件。その 15 件のうち、指どうしの衝突ありでも成立したのは 9 件、衝突あり(b)でも成立したのは 7 件。
- 標準で成立しなかった 13 件のうち、衝突ありで成立したのは 0 件。

| 物体 / 置き方 / 部位 / 把持型 | 深さ(mm) | 最も深い組 | 初期形での深さ(mm) | 標準で成立 | 衝突ありで成立 | 衝突あり(b)で成立 | 衝突ありの結果 |
|---|---:|---|---:|:-:|:-:|:-:|---|
| bottle / lying / cap / power | 17.0 | middle_distal~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | dropped |
| bottle / lying / cap / power (2 回目) | 16.71 | index_distal~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | dropped |
| mug / upside_down / handle / multi_tip | 16.03 | middle_middle~thumb_distal | 0.0 | はい | はい | いいえ | success |
| mug / upside_down / handle / power | 14.01 | ring_distal~thumb_proximal | 0.0 | はい | はい | はい | success |
| teapot / upright / spout / power | 11.81 | middle_distal~thumb_proximal | 0.0 | はい | いいえ | いいえ | success |
| mug / upright / rim / pinch_tm | 11.42 | index_distal~thumb_proximal | 11.32 | いいえ | いいえ | いいえ | success |
| bottle / standing / cap / power | 10.67 | middle_distal~thumb_distal | 0.0 | はい | はい | いいえ | success |
| mug / upside_down / handle / pinch_ti | 9.66 | index_distal~thumb_distal | 0.0 | いいえ | いいえ | いいえ | dropped |
| mug / lying / rim / power (3 回目) | 8.98 | index_distal~thumb_proximal | 0.0 | はい | はい | はい | success |
| mug / upright / handle / power | 8.94 | ring_middle~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| teapot / upright / handle / power | 8.88 | ring_middle~thumb_distal | 0.0 | はい | はい | はい | success |
| mug / upside_down / handle / through_thumb_top | 8.52 | index_middle~thumb_distal | 0.0 | いいえ | いいえ | いいえ | dropped |
| teapot / upright / handle / through_thumb | 7.51 | middle_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| bottle / standing / neck / power | 6.66 | ring_distal~thumb_proximal | 0.0 | はい | いいえ | いいえ | dropped |
| teapot / upright / handle / multi_tip | 5.08 | middle_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| teapot / upright / handle / hook1 | 3.57 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | dropped |
| teapot / upright / handle / hook2 | 3.57 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | success |
| teapot / upright / handle / hook2 (2 回目) | 3.57 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | はい | はい | はい | success |
| mug / upright / handle / hook1 | 3.56 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | success |
| mug / upright / handle / hook1 (2 回目) | 3.56 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | success |
| teapot / upright / handle / hook1 (2 回目) | 3.56 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | success |
| mug / upside_down / handle / tripod | 3.09 | index_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | dropped |
| mug / upright / body / power (3 回目) | 2.83 | thumb_metacarpals~thumb_metacarpals_base1 | 2.05 | はい | はい | はい | success |
| pillbottle / lying / body / lateral | 2.82 | thumb_metacarpals~thumb_metacarpals_base1 | 2.81 | はい | はい | はい | success |
| mug / upside_down / handle / through_thumb | 2.71 | index_distal~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | dropped |
| bottle / standing / neck / lateral | 2.6 | thumb_metacarpals~thumb_metacarpals_base1 | 2.7 | はい | いいえ | いいえ | dropped |
| teapot / upright / spout / pinch_tm | 2.27 | ring_middle~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | success |
| mug / upside_down / handle / lateral | 2.07 | thumb_metacarpals~thumb_metacarpals_base1 | 1.96 | いいえ | いいえ | いいえ | dropped |

把持型の内訳: power 10 件(例数 19)、hook1 4 件(例数 4)、lateral 3 件(例数 16)、multi_tip 2 件(例数 20)、pinch_tm 2 件(例数 21)、through_thumb 2 件(例数 2)、hook2 2 件(例数 2)、pinch_ti 1 件(例数 22)、through_thumb_top 1 件(例数 4)、tripod 1 件(例数 23)。

### 手のひらの凸包との重なり

手のひらを含む組も入れると、2 mm 超は 54 件になる。増える 26 件は手のひらの凸包との重なりだけが 2 mm を超える例で、組の内訳は `hand_base_link~thumb_metacarpals` 26 件。このうち標準で成立は 17 件、その中で衝突ありでも成立 11 件、衝突あり(b)でも成立 15 件。

閉じる前の初期形の時点で 2 mm を超えて重なっている代表例は、指どうしで 10 件、手のひら込みで 37 件。指どうしの衝突ありの再生で、静止の最後に残った重なりは最大 4.32 mm、2 mm 超は 31 件。

