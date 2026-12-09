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

## 結果(v6)

再生した代表例は 220 本(1 回目 181、2 回目 39)。

標準条件の照合: `robustness_v6.json` の「摂動なし」と比べた 1 回目の 181 本のうち、成立の判定が違うもの 0 本、持ち上げ成功の判定が違うもの 0 本。探索のときに記録された成立の判定(`example_pose.strict`)と違うもの 7 本(全 220 本中)。

### 把持型ごとの成立数(分母は再生した代表例の数)

| 把持型 | 例数 | 標準 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| power | 25 | 22/25 | 16/25 | 22/25 | 12/25 | 11/25 | 21/25 | 21/25 |
| multi_tip | 30 | 27/30 | 20/30 | 29/30 | 12/30 | 14/30 | 27/30 | 27/30 |
| tripod | 40 | 29/40 | 16/40 | 34/40 | 11/40 | 11/40 | 29/40 | 29/40 |
| pinch_ti | 38 | 29/38 | 19/38 | 32/38 | 8/38 | 8/38 | 29/38 | 29/38 |
| pinch_tm | 34 | 31/34 | 14/34 | 28/34 | 9/34 | 8/34 | 30/34 | 30/34 |
| lateral | 30 | 21/30 | 12/30 | 23/30 | 8/30 | 7/30 | 21/30 | 21/30 |
| rim_outside | 10 | 10/10 | 5/10 | 10/10 | 2/10 | 3/10 | 10/10 | 10/10 |
| hook1 | 4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 | 0/4 |
| hook2 | 3 | 0/3 | 0/3 | 2/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| through_thumb | 3 | 3/3 | 3/3 | 3/3 | 2/3 | 1/3 | 3/3 | 3/3 |
| through_thumb_top | 3 | 2/3 | 2/3 | 2/3 | 1/3 | 1/3 | 1/3 | 1/3 |
| 計 | 220 | 174/220 | 107/220 | 185/220 | 65/220 | 64/220 | 171/220 | 171/220 |

### 標準で成立した代表例のうち、各条件でも成立した数(分母は標準で成立した数)

| 把持型 | 標準で成立 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|
| power | 22 | 16/22 | 21/22 | 12/22 | 11/22 | 19/22 | 19/22 |
| multi_tip | 27 | 20/27 | 26/27 | 12/27 | 14/27 | 27/27 | 27/27 |
| tripod | 29 | 16/29 | 29/29 | 9/29 | 9/29 | 29/29 | 29/29 |
| pinch_ti | 29 | 17/29 | 26/29 | 8/29 | 8/29 | 29/29 | 29/29 |
| pinch_tm | 31 | 13/31 | 28/31 | 9/31 | 8/31 | 30/31 | 30/31 |
| lateral | 21 | 12/21 | 21/21 | 8/21 | 7/21 | 21/21 | 21/21 |
| rim_outside | 10 | 5/10 | 10/10 | 2/10 | 3/10 | 10/10 | 10/10 |
| hook1 | 0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| hook2 | 0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| through_thumb | 3 | 3/3 | 3/3 | 2/3 | 1/3 | 3/3 | 3/3 |
| through_thumb_top | 2 | 2/2 | 2/2 | 1/2 | 1/2 | 1/2 | 1/2 |
| 計 | 174 | 104/174 | 166/174 | 63/174 | 62/174 | 169/174 | 169/174 |

### 標準では成立せず、条件を変えると成立した数(参考)

質量 2 倍 3、質量 半分 19、摩擦 半分 2、摩擦とねじり摩擦 半分 2、指どうしの衝突あり 2、衝突あり(b) 2(標準で成立しない代表例は 46 本)。

### 標準で成立し、「質量 2 倍」で成立しなくなったセル(70 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / standing / cap / power | success | はい | いいえ | 4.8 |
| can / lying / top / power | dropped (not lifted) | いいえ | いいえ | 154.8 |
| can / standing / top / power | success | はい | いいえ | 0.6 |
| mug / lying / body / power (2 回目) | success | はい | はい | 32.2 |
| teapot / upright / lid / power | success | はい | いいえ | 8.9 |
| teapot / upright / spout / power | success | はい | いいえ | 9.4 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 47.7 |
| bottle / standing / body / multi_tip | success | はい | いいえ | 4.4 |
| bottle / standing / neck / multi_tip | success | はい | いいえ | 12.7 |
| can / standing / top / multi_tip | success | はい | いいえ | 5.4 |
| mug / lying / rim / multi_tip | no_contact | いいえ | いいえ |  |
| screwdriver / lying / handle / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 7.3 |
| teapot / upright / handle / multi_tip | success | はい | はい | 39.3 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 76.7 |
| bottle / standing / cap / tripod | success | はい | いいえ | 3.9 |
| can / lying / top / tripod | success | はい | いいえ | 7.5 |
| mug / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 0.4 |
| mug / lying / handle / tripod | dropped (not lifted) | いいえ | いいえ | 21.5 |
| mug / upright / body / tripod | success | はい | いいえ | 1.3 |
| mug / upright / handle / tripod | dropped (slipped during lift) | いいえ | いいえ | 38.3 |
| mug / upside_down / body / tripod | dropped (not lifted) | いいえ | いいえ | 3.4 |
| nist_gear_medium / flat / body / tripod | dropped (not lifted) | いいえ | いいえ | 7.2 |
| pillbottle / lying / cap / tripod | success | はい | いいえ | 3.1 |
| screwdriver / lying / handle / tripod | dropped (slipped during lift) | いいえ | いいえ | 121.0 |
| teapot / upright / handle / tripod | dropped (slipped during lift) | いいえ | いいえ | 38.4 |
| teapot / upright / spout / tripod | dropped (slipped during lift) | いいえ | いいえ | 2.9 |
| bottle / standing / cap / pinch_ti | dropped (not lifted) | いいえ | いいえ | 1.6 |
| can / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 110.2 |
| can / lying / top / pinch_ti | success | はい | いいえ | 1.2 |
| can / standing / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 3.0 |
| flat_cup / upright / rim / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 15.0 |
| flat_cup / upright / wall / pinch_ti | success | はい | いいえ | 32.8 |
| mug / lying / rim / pinch_ti | success | はい | いいえ | 30.8 |
| mug / upright / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 1.4 |
| mug / upright / handle / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 164.9 |
| mug / upside_down / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 0.3 |
| mug / upside_down / rim / pinch_ti (2 回目) | success | はい | はい | 37.4 |
| nist_gear_medium / flat / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 1.1 |
| bottle / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 0.7 |
| bottle / standing / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.0 |
| can / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 36.4 |
| can / lying / top / pinch_tm | dropped (not lifted) | いいえ | いいえ | 33.5 |
| can / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 13.6 |
| can / standing / top / pinch_tm | dropped (not lifted) | いいえ | いいえ | 2.2 |
| mug / lying / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 10.8 |
| mug / lying / rim / pinch_tm (2 回目) | success | はい | いいえ | 45.2 |
| mug / upright / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 2.0 |
| mug / upright / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 8.0 |
| mug / upside_down / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 0.5 |
| mug / upside_down / handle / pinch_tm | success | はい | いいえ | 19.6 |
| nist_bolt_m16 / lying / head / pinch_tm | success | はい | いいえ | 5.2 |
| nist_gear_medium / flat / body / pinch_tm | success | はい | いいえ | 2.3 |
| pillbottle / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 96.3 |
| pillbottle / lying / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 19.8 |
| screwdriver / lying / shaft / pinch_tm | dropped (not lifted) | いいえ | いいえ | 57.1 |
| teapot / upright / handle / pinch_tm | success | はい | はい | 32.9 |
| bottle / lying / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 95.3 |
| can / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 21.5 |
| can / lying / top / lateral | dropped (not lifted) | いいえ | いいえ | 4.2 |
| mug / lying / body / lateral | success | はい | はい | 30.8 |
| mug / upside_down / body / lateral | dropped (not lifted) | いいえ | いいえ | 0.9 |
| mug / upside_down / handle / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 0.5 |
| nist_bolt_m16 / lying / head / lateral | dropped (not lifted) | いいえ | いいえ | 117.6 |
| nist_gear_medium / flat / body / lateral | dropped (not lifted) | いいえ | いいえ | 0.5 |
| pillbottle / standing / cap / lateral | dropped (not lifted) | いいえ | いいえ | 2.7 |
| mug / lying / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 4.5 |
| mug / upright / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 0.4 |
| mug / upright / rim / rim_outside | dropped (slipped during lift) | いいえ | いいえ | 90.2 |
| mug / upside_down / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 0.0 |
| mug / upside_down / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 1.5 |

### 標準で成立し、「質量 半分」で成立しなくなったセル(8 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| screwdriver / standing / shaft / power | success | はい | いいえ | 15.6 |
| mug / upright / rim / multi_tip | success | はい | いいえ | 1.8 |
| nist_nut_m16 / flat / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 73.7 |
| pillbottle / lying / cap / pinch_ti | success | はい | いいえ | 0.3 |
| stemfie_screw_short / standing / shaft / pinch_ti | no_contact | いいえ | いいえ |  |
| nist_bolt_m16 / lying / head / pinch_tm | success | はい | いいえ | 3.0 |
| screwdriver / standing / shaft / pinch_tm | success | はい | いいえ | 20.5 |
| stemfie_beam / lying / end / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 126.0 |

### 標準で成立し、「摩擦 半分」で成立しなくなったセル(111 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / standing / cap / power | dropped (not lifted) | いいえ | いいえ | 3.8 |
| bottle / standing / neck / power | dropped (slipped during lift) | いいえ | いいえ | 91.2 |
| can / lying / top / power | dropped (not lifted) | いいえ | いいえ | 172.8 |
| can / standing / top / power | dropped (slipped during lift) | いいえ | いいえ | 82.9 |
| mug / lying / handle / power (2 回目) | dropped (not lifted) | いいえ | いいえ | 4.0 |
| mug / lying / rim / power (2 回目) | dropped (not lifted) | いいえ | いいえ | 11.2 |
| mug / upright / handle / power (2 回目) | dropped (not lifted) | いいえ | いいえ | 2.1 |
| pillbottle / lying / body / power (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 156.2 |
| screwdriver / standing / shaft / power | success | はい | いいえ | 3.2 |
| teapot / upright / spout / power | dropped (not lifted) | いいえ | いいえ | 4.7 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 3.6 |
| bottle / standing / body / multi_tip | no_contact | いいえ | いいえ |  |
| bottle / standing / cap / multi_tip | success | はい | いいえ | 11.6 |
| bottle / standing / neck / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 86.7 |
| can / lying / top / multi_tip | dropped (not lifted) | いいえ | いいえ | 12.9 |
| can / standing / body / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 93.2 |
| can / standing / top / multi_tip | dropped (not lifted) | いいえ | いいえ | 3.5 |
| flat_cup / upright / rim / multi_tip | success | はい | いいえ | 14.0 |
| mug / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 22.2 |
| mug / lying / rim / multi_tip | dropped (not lifted) | いいえ | いいえ | 12.0 |
| mug / upright / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 7.4 |
| mug / upright / rim / multi_tip | dropped (not lifted) | いいえ | いいえ | 5.6 |
| mug / upside_down / handle / multi_tip | success | はい | いいえ | 0.3 |
| pillbottle / standing / body / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 94.3 |
| screwdriver / lying / handle / multi_tip | dropped (not lifted) | いいえ | いいえ | 7.5 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 96.6 |
| bottle / standing / cap / tripod | success | はい | いいえ | 5.5 |
| can / lying / top / tripod | dropped (not lifted) | いいえ | いいえ | 76.4 |
| can / standing / body / tripod | success | はい | いいえ | 6.8 |
| mug / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 1.3 |
| mug / lying / handle / tripod | dropped (not lifted) | いいえ | いいえ | 29.8 |
| mug / upright / body / tripod | success | はい | いいえ | 2.2 |
| mug / upright / handle / tripod | dropped (slipped during lift) | いいえ | いいえ | 36.3 |
| mug / upside_down / body / tripod | dropped (not lifted) | いいえ | いいえ | 3.1 |
| mug / upside_down / handle / tripod | dropped (not lifted) | いいえ | いいえ | 7.0 |
| nist_bolt_m16 / lying / shaft / tripod | success | はい | いいえ | 14.7 |
| nist_bolt_m16 / standing / head / tripod | dropped (not lifted) | いいえ | いいえ | 2.9 |
| nist_gear_medium / flat / body / tripod | dropped (not lifted) | いいえ | いいえ | 1.0 |
| nist_peg_round / lying / body / tripod (2 回目) | success | はい | いいえ | 13.1 |
| pillbottle / lying / body / tripod | success | はい | いいえ | 2.0 |
| pillbottle / lying / cap / tripod | dropped (not lifted) | いいえ | いいえ | 8.3 |
| pillbottle / standing / cap / tripod | dropped (slipped during lift) | いいえ | いいえ | 19.1 |
| screwdriver / lying / handle / tripod | dropped (not lifted) | いいえ | いいえ | 31.7 |
| teapot / upright / handle / tripod | no_contact | いいえ | いいえ |  |
| teapot / upright / spout / tripod | dropped (not lifted) | いいえ | いいえ | 20.1 |
| bottle / standing / cap / pinch_ti | dropped (not lifted) | いいえ | いいえ | 0.4 |
| can / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 65.2 |
| can / standing / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 6.1 |
| flat_cup / upright / rim / pinch_ti | dropped (not lifted) | いいえ | いいえ | 4.3 |
| flat_cup / upright / wall / pinch_ti | success | はい | いいえ | 23.6 |
| mug / lying / rim / pinch_ti | success | はい | いいえ | 23.4 |
| mug / upright / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 10.1 |
| mug / upright / handle / pinch_ti | success | はい | はい | 85.2 |
| mug / upside_down / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 0.6 |
| mug / upside_down / rim / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 22.3 |
| nist_bolt_m16 / lying / head / pinch_ti | dropped (not lifted) | いいえ | いいえ | 89.9 |
| nist_bolt_m16 / standing / head / pinch_ti | success | はい | いいえ | 4.3 |
| nist_bolt_m16 / standing / shaft / pinch_ti | dropped (not lifted) | いいえ | いいえ | 39.6 |
| nist_gear_medium / flat / body / pinch_ti | success | はい | いいえ | 1.4 |
| nist_nut_m16 / flat / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 22.3 |
| nist_peg_round / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 5.3 |
| pillbottle / lying / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 14.5 |
| pillbottle / lying / cap / pinch_ti | no_contact | いいえ | いいえ |  |
| pillbottle / standing / body / pinch_ti | success | はい | いいえ | 1.2 |
| screwdriver / lying / handle / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 178.1 |
| stemfie_screw_short / standing / shaft / pinch_ti | no_contact | いいえ | いいえ |  |
| bottle / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.9 |
| bottle / standing / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 13.1 |
| can / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 141.2 |
| can / lying / top / pinch_tm | success | はい | いいえ | 1.8 |
| can / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 2.6 |
| can / standing / top / pinch_tm | dropped (not lifted) | いいえ | いいえ | 2.6 |
| flat_cup / upright / wall / pinch_tm | dropped (not lifted) | いいえ | いいえ | 17.4 |
| mug / lying / body / pinch_tm (2 回目) | success | はい | いいえ | 9.9 |
| mug / lying / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 18.8 |
| mug / upright / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 10.9 |
| mug / upside_down / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 0.5 |
| mug / upside_down / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 12.9 |
| nist_bolt_m16 / lying / head / pinch_tm | dropped (not lifted) | いいえ | いいえ | 25.7 |
| nist_peg_square / lying / body / pinch_tm | success | はい | いいえ | 2.8 |
| pillbottle / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 33.9 |
| pillbottle / lying / cap / pinch_tm | success | はい | いいえ | 1.0 |
| pillbottle / standing / cap / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 91.3 |
| screwdriver / lying / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 63.8 |
| screwdriver / standing / handle / pinch_tm | no_contact | いいえ | いいえ |  |
| screwdriver / standing / shaft / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 99.5 |
| stemfie_beam / lying / end / pinch_tm | success | はい | いいえ | 1.5 |
| teapot / upright / handle / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 25.7 |
| bottle / lying / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 95.5 |
| can / lying / body / lateral | success | はい | いいえ | 3.2 |
| mug / upside_down / body / lateral | dropped (not lifted) | いいえ | いいえ | 0.8 |
| mug / upside_down / handle / lateral (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 178.3 |
| nist_bolt_m16 / lying / head / lateral | dropped (not lifted) | いいえ | いいえ | 26.1 |
| nist_bolt_m16 / lying / shaft / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 8.7 |
| nist_gear_medium / flat / body / lateral | dropped (not lifted) | いいえ | いいえ | 0.7 |
| nist_nut_m16 / flat / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 2.9 |
| nist_peg_round / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 8.3 |
| pillbottle / lying / body / lateral | dropped (slipped during lift) | いいえ | いいえ | 65.2 |
| pillbottle / standing / cap / lateral | dropped (not lifted) | いいえ | いいえ | 6.3 |
| screwdriver / lying / handle / lateral | dropped (slipped during lift) | いいえ | いいえ | 42.2 |
| screwdriver / standing / shaft / lateral | no_contact | いいえ | いいえ |  |
| flat_cup / upright / rim / rim_outside | success | はい | いいえ | 1.8 |
| flat_cup / upside_down / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 0.4 |
| flat_cup / upside_down / wall / rim_outside | success | はい | いいえ | 3.2 |
| mug / lying / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 7.3 |
| mug / upright / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 2.5 |
| mug / upright / rim / rim_outside | dropped (slipped during lift) | いいえ | いいえ | 90.3 |
| mug / upside_down / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 4.3 |
| mug / upside_down / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 5.0 |
| mug / upside_down / handle / through_thumb | dropped (not lifted) | いいえ | いいえ | 8.7 |
| teapot / upright / handle / through_thumb_top | success | はい | はい | 58.1 |

### 標準で成立し、「摩擦とねじり摩擦 半分」で成立しなくなったセル(112 件)

このうち 105 件は「摩擦 半分」でも成立しなかったセル(上の表にある)。下の表は残りの 7 件。逆に「摩擦 半分」で成立せず、この条件では成立したのは 6 件: can / lying / top / multi_tip、flat_cup / upright / rim / multi_tip、pillbottle / lying / body / tripod、nist_peg_square / lying / body / pinch_tm、pillbottle / lying / body / lateral、flat_cup / upright / rim / rim_outside。

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| teapot / upright / lid / power | success | はい | いいえ | 24.7 |
| pillbottle / standing / body / tripod | success | はい | いいえ | 3.0 |
| mug / lying / rim / pinch_tm (2 回目) | success | はい | いいえ | 18.7 |
| mug / upright / handle / pinch_tm | success | はい | はい | 45.3 |
| mug / lying / body / lateral | success | はい | はい | 40.3 |
| nist_bolt_m16 / standing / head / lateral | dropped (not lifted) | いいえ | いいえ | 1.7 |
| teapot / upright / handle / through_thumb | success | はい | はい | 30.7 |

### 標準で成立し、「指どうしの衝突あり」で成立しなくなったセル(5 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) | 初期形の重なり 指どうし / 手のひら込み(mm) | 標準の静止時 指どうし / 手のひら込み(mm) |
|---|---|:-:|:-:|---:|---:|---:|
| screwdriver / standing / shaft / power | no_contact | いいえ | いいえ |  | 0.0 / 0.0 | 16.69 / 16.69 |
| teapot / upright / handle / power | success | はい | いいえ | 18.4 | 0.0 / 0.0 | 11.94 / 11.94 |
| teapot / upright / lid / power | dropped (slipped during lift) | いいえ | いいえ | 61.9 | 0.0 / 0.0 | 17.15 / 17.15 |
| flat_cup / upright / wall / pinch_tm | dropped (not lifted) | いいえ | いいえ | 3.6 | 0.0 / 0.0 | 2.54 / 2.54 |
| teapot / upright / handle / through_thumb_top | success | はい | はい | 65.0 | 0.0 / 0.0 | 13.69 / 13.69 |

### 標準で成立し、「衝突あり(b)」で成立しなくなったセル(5 件)

「指どうしの衝突あり」と同じ(同じモデル)。

### 標準の再生で、指どうしが 2 mm を超えてめり込んでいた代表例(17 件 / 測った 220 本)

深さは、手のひらを含まない、隣り合わない部品の組の最大値(凸包どうし)。測った時点は持ち上げ後の静止の最後。

- 17 件のうち標準で成立していたのは 12 件。その 12 件のうち、指どうしの衝突ありでも成立したのは 7 件、衝突あり(b)でも成立したのは 7 件。
- 標準で成立しなかった 5 件のうち、衝突ありで成立したのは 1 件。

| 物体 / 置き方 / 部位 / 把持型 | 深さ(mm) | 最も深い組 | 初期形での深さ(mm) | 標準で成立 | 衝突ありで成立 | 衝突あり(b)で成立 | 衝突ありの結果 |
|---|---:|---|---:|:-:|:-:|:-:|---|
| teapot / upright / lid / power | 17.15 | ring_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | dropped |
| screwdriver / standing / shaft / power | 16.69 | ring_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | no_contact |
| nist_bolt_m16 / standing / shaft / power | 16.03 | middle_distal~thumb_distal | 0.0 | いいえ | はい | はい | success |
| screwdriver / standing / shaft / tripod (2 回目) | 15.95 | index_middle~thumb_distal | 11.05 | はい | はい | はい | success |
| teapot / upright / handle / through_thumb_top | 13.69 | index_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| teapot / upright / handle / through_thumb | 13.52 | index_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| teapot / upright / handle / power | 11.94 | middle_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| screwdriver / standing / handle / power | 11.5 | middle_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| stemfie_beam / lying / end / tripod (2 回目) | 11.4 | middle_distal~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | dropped |
| mug / upright / handle / through_thumb | 9.26 | index_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| mug / upright / handle / pinch_tm | 8.51 | middle_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| teapot / upright / handle / lateral (2 回目) | 7.19 | index_middle~thumb_distal | 0.0 | いいえ | いいえ | いいえ | success |
| nist_bolt_m16 / lying / head / tripod | 7.13 | index_distal~thumb_distal | 0.0 | いいえ | いいえ | いいえ | dropped |
| teapot / upright / spout / power | 4.09 | ring_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| screwdriver / lying / shaft / pinch_tm | 3.26 | index_distal~thumb_proximal | 0.0 | はい | はい | はい | success |
| flat_cup / upright / wall / pinch_tm | 2.54 | index_distal~thumb_proximal | 0.0 | はい | いいえ | いいえ | dropped |
| mug / upright / rim / tripod (2 回目) | 2.42 | index_middle~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | success |

把持型の内訳: power 6 件(例数 25)、tripod 4 件(例数 40)、pinch_tm 3 件(例数 34)、through_thumb 2 件(例数 3)、through_thumb_top 1 件(例数 3)、lateral 1 件(例数 30)。

### 手のひらの凸包との重なり

手のひらを含む組も入れると、2 mm 超は 17 件になる。増える 0 件は手のひらの凸包との重なりだけが 2 mm を超える例で、組の内訳は なし。このうち標準で成立は 0 件、その中で衝突ありでも成立 0 件、衝突あり(b)でも成立 0 件。

閉じる前の初期形の時点で 2 mm を超えて重なっている代表例は、指どうしで 1 件、手のひら込みで 1 件。指どうしの衝突ありの再生で、静止の最後に残った重なりは最大 1.89 mm、2 mm 超は 0 件。

### めり込みの大きい例の静止画(v6)

赤とオレンジが最も深くめり込んでいる 2 つの部品。物体は半透明。3 方向から見た図。

- `docs/figs/stress_v6_1.jpg`: teapot / upright / lid / power、`ring_distal~thumb_distal`、17.15 mm。標準で成立: はい、衝突ありで成立: いいえ
- `docs/figs/stress_v6_2.jpg`: screwdriver / standing / shaft / power、`ring_distal~thumb_distal`、16.69 mm。標準で成立: はい、衝突ありで成立: いいえ
- `docs/figs/stress_v6_3.jpg`: nist_bolt_m16 / standing / shaft / power、`middle_distal~thumb_distal`、16.03 mm。標準で成立: いいえ、衝突ありで成立: はい

## 結果(l20lite)

再生した代表例は 220 本(1 回目 193、2 回目 27)。

標準条件の照合: `robustness_l20lite.json` の「摂動なし」と比べた 1 回目の 193 本のうち、成立の判定が違うもの 0 本、持ち上げ成功の判定が違うもの 0 本。探索のときに記録された成立の判定(`example_pose.strict`)と違うもの 2 本(全 220 本中)。

### 把持型ごとの成立数(分母は再生した代表例の数)

| 把持型 | 例数 | 標準 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| power | 22 | 20/22 | 16/22 | 19/22 | 12/22 | 11/22 | 14/22 | 16/22 |
| multi_tip | 35 | 34/35 | 25/35 | 32/35 | 11/35 | 13/35 | 32/35 | 34/35 |
| tripod | 40 | 36/40 | 19/40 | 37/40 | 9/40 | 8/40 | 28/40 | 34/40 |
| pinch_ti | 38 | 32/38 | 16/38 | 33/38 | 9/38 | 9/38 | 28/38 | 32/38 |
| pinch_tm | 40 | 34/40 | 16/40 | 35/40 | 5/40 | 6/40 | 24/40 | 32/40 |
| lateral | 25 | 17/25 | 9/25 | 19/25 | 4/25 | 3/25 | 10/25 | 15/25 |
| rim_outside | 10 | 10/10 | 6/10 | 9/10 | 3/10 | 3/10 | 9/10 | 10/10 |
| hook1 | 3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 | 0/3 |
| hook2 | 1 | 1/1 | 0/1 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| through_thumb | 2 | 1/2 | 0/2 | 2/2 | 1/2 | 0/2 | 1/2 | 1/2 |
| through_thumb_top | 4 | 1/4 | 1/4 | 1/4 | 1/4 | 0/4 | 1/4 | 1/4 |
| 計 | 220 | 186/220 | 108/220 | 188/220 | 55/220 | 53/220 | 148/220 | 176/220 |

### 標準で成立した代表例のうち、各条件でも成立した数(分母は標準で成立した数)

| 把持型 | 標準で成立 | 質量 2 倍 | 質量 半分 | 摩擦 半分 | 摩擦とねじり摩擦 半分 | 指どうしの衝突あり | 衝突あり(b) |
|---|---:|---:|---:|---:|---:|---:|---:|
| power | 20 | 15/20 | 19/20 | 12/20 | 11/20 | 12/20 | 14/20 |
| multi_tip | 34 | 25/34 | 31/34 | 11/34 | 13/34 | 32/34 | 34/34 |
| tripod | 36 | 19/36 | 35/36 | 9/36 | 7/36 | 28/36 | 34/36 |
| pinch_ti | 32 | 16/32 | 30/32 | 9/32 | 9/32 | 28/32 | 32/32 |
| pinch_tm | 34 | 16/34 | 32/34 | 5/34 | 6/34 | 24/34 | 32/34 |
| lateral | 17 | 9/17 | 16/17 | 4/17 | 3/17 | 10/17 | 15/17 |
| rim_outside | 10 | 6/10 | 9/10 | 3/10 | 3/10 | 9/10 | 10/10 |
| hook1 | 0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 | 0/0 |
| hook2 | 1 | 0/1 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| through_thumb | 1 | 0/1 | 1/1 | 1/1 | 0/1 | 1/1 | 1/1 |
| through_thumb_top | 1 | 0/1 | 1/1 | 0/1 | 0/1 | 1/1 | 1/1 |
| 計 | 186 | 106/186 | 175/186 | 54/186 | 52/186 | 146/186 | 174/186 |

### 標準では成立せず、条件を変えると成立した数(参考)

質量 2 倍 2、質量 半分 13、摩擦 半分 1、摩擦とねじり摩擦 半分 1、指どうしの衝突あり 2、衝突あり(b) 2(標準で成立しない代表例は 34 本)。

### 標準で成立し、「質量 2 倍」で成立しなくなったセル(80 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / lying / cap / power (2 回目) | success | はい | いいえ | 14.9 |
| bottle / standing / neck / power | dropped (slipped during lift) | いいえ | いいえ | 90.3 |
| can / standing / top / power | dropped (slipped during lift) | いいえ | いいえ | 94.0 |
| screwdriver / lying / shaft / power (2 回目) | dropped (not lifted) | いいえ | いいえ | 94.6 |
| teapot / upright / spout / power | success | はい | いいえ | 5.9 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 136.2 |
| bottle / standing / cap / multi_tip | dropped (not lifted) | いいえ | いいえ | 0.7 |
| bottle / standing / neck / multi_tip | success | はい | いいえ | 41.3 |
| can / lying / top / multi_tip | success | はい | いいえ | 0.9 |
| mug / upright / handle / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 21.2 |
| mug / upright / rim / multi_tip | success | はい | いいえ | 3.8 |
| mug / upside_down / body / multi_tip | success | はい | いいえ | 12.8 |
| screwdriver / lying / handle / multi_tip | success | はい | いいえ | 9.9 |
| teapot / upright / lid / multi_tip | success | はい | はい | 43.2 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 37.3 |
| bottle / standing / body / tripod | success | はい | いいえ | 1.9 |
| bottle / standing / cap / tripod | success | はい | いいえ | 2.4 |
| bottle / standing / neck / tripod | success | はい | いいえ | 5.9 |
| can / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 26.1 |
| can / standing / top / tripod | dropped (not lifted) | いいえ | いいえ | 4.0 |
| flat_cup / upright / rim / tripod | dropped (slipped during lift) | いいえ | いいえ | 22.1 |
| mug / lying / handle / tripod | dropped (not lifted) | いいえ | いいえ | 52.8 |
| mug / upright / handle / tripod | success | はい | はい | 63.2 |
| mug / upright / rim / tripod | dropped (not lifted) | いいえ | いいえ | 9.3 |
| mug / upside_down / handle / tripod | success | はい | いいえ | 43.4 |
| nist_gear_medium / flat / body / tripod | success | はい | いいえ | 2.0 |
| nist_peg_round / lying / body / tripod | dropped (slipped during lift) | いいえ | いいえ | 180.0 |
| nist_peg_square / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 8.2 |
| pillbottle / lying / cap / tripod | success | はい | いいえ | 4.9 |
| screwdriver / lying / shaft / tripod | dropped (slipped during lift) | いいえ | いいえ | 34.8 |
| teapot / upright / handle / tripod (2 回目) | success | はい | はい | 31.2 |
| bottle / standing / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 88.6 |
| bottle / standing / cap / pinch_ti | success | はい | いいえ | 2.4 |
| can / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 158.7 |
| can / standing / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 1.2 |
| can / standing / top / pinch_ti | dropped (not lifted) | いいえ | いいえ | 4.4 |
| flat_cup / upright / wall / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 2.9 |
| mug / lying / body / pinch_ti | success | はい | はい | 36.4 |
| mug / lying / rim / pinch_ti (2 回目) | success | はい | いいえ | 25.2 |
| mug / upright / handle / pinch_ti | success | はい | はい | 30.6 |
| mug / upside_down / body / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 90.1 |
| mug / upside_down / handle / pinch_ti (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 44.8 |
| nist_gear_medium / flat / body / pinch_ti | success | はい | いいえ | 1.3 |
| nist_peg_round / lying / body / pinch_ti | success | はい | いいえ | 3.4 |
| pillbottle / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 20.4 |
| pillbottle / lying / cap / pinch_ti | dropped (not lifted) | いいえ | いいえ | 2.3 |
| screwdriver / lying / shaft / pinch_ti | dropped (not lifted) | いいえ | いいえ | 9.8 |
| bottle / lying / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 133.1 |
| bottle / standing / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 90.3 |
| bottle / standing / cap / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 89.8 |
| can / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 21.3 |
| can / lying / top / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 23.6 |
| can / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 3.4 |
| can / standing / top / pinch_tm | success | はい | いいえ | 3.4 |
| flat_cup / upright / rim / pinch_tm (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 9.0 |
| flat_cup / upright / wall / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 3.4 |
| mug / lying / body / pinch_tm | success | はい | はい | 33.8 |
| mug / lying / rim / pinch_tm | dropped (not lifted) | いいえ | いいえ | 89.5 |
| mug / upright / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.0 |
| mug / upright / handle / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 0.6 |
| mug / upside_down / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 28.8 |
| mug / upside_down / handle / pinch_tm | success | はい | はい | 33.5 |
| nist_gear_medium / flat / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 3.0 |
| pillbottle / lying / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 162.9 |
| screwdriver / lying / shaft / pinch_tm | dropped (not lifted) | いいえ | いいえ | 20.2 |
| bottle / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 63.6 |
| bottle / standing / cap / lateral | success | はい | いいえ | 3.1 |
| can / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 98.6 |
| can / standing / top / lateral | dropped (slipped during lift) | いいえ | いいえ | 91.5 |
| mug / lying / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 8.9 |
| mug / upright / handle / lateral | success | はい | はい | 32.2 |
| mug / upside_down / body / lateral | dropped (slipped during lift) | いいえ | いいえ | 16.3 |
| nist_gear_medium / flat / body / lateral | success | はい | いいえ | 0.6 |
| mug / lying / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 0.2 |
| mug / lying / rim / rim_outside | success | はい | いいえ | 31.3 |
| mug / upright / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 0.7 |
| mug / upright / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 1.4 |
| teapot / upright / handle / hook2 | success | はい | はい | 46.0 |
| teapot / upright / handle / through_thumb | success | はい | はい | 38.9 |
| teapot / upright / handle / through_thumb_top | dropped (slipped during lift) | いいえ | いいえ | 38.0 |

### 標準で成立し、「質量 半分」で成立しなくなったセル(11 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| screwdriver / lying / shaft / power (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 5.7 |
| nist_bolt_m16 / standing / shaft / multi_tip (2 回目) | success | はい | いいえ | 16.1 |
| pillbottle / standing / body / multi_tip | success | はい | いいえ | 12.3 |
| screwdriver / lying / shaft / multi_tip | success | はい | はい | 109.6 |
| screwdriver / lying / shaft / tripod | success | はい | いいえ | 33.8 |
| stemfie_beam / lying / middle / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 64.5 |
| stemfie_screw_short / standing / shaft / pinch_ti | success | はい | いいえ | 9.7 |
| nist_peg_square / lying / body / pinch_tm | success | はい | いいえ | 27.5 |
| stemfie_screw_short / standing / shaft / pinch_tm | no_contact | いいえ | いいえ |  |
| bottle / standing / cap / lateral | success | はい | いいえ | 3.0 |
| flat_cup / upside_down / rim / rim_outside | no_contact | いいえ | いいえ |  |

### 標準で成立し、「摩擦 半分」で成立しなくなったセル(132 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| bottle / lying / cap / power (2 回目) | success | はい | いいえ | 11.6 |
| bottle / standing / cap / power | dropped (slipped during lift) | いいえ | いいえ | 87.0 |
| bottle / standing / neck / power | dropped (slipped during lift) | いいえ | いいえ | 89.7 |
| can / standing / top / power | dropped (slipped during lift) | いいえ | いいえ | 95.7 |
| flat_cup / upright / rim / power | success | はい | はい | 34.6 |
| mug / lying / rim / power | dropped (not lifted) | いいえ | いいえ | 17.3 |
| screwdriver / lying / shaft / power (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 54.9 |
| teapot / upright / spout / power | dropped (not lifted) | いいえ | いいえ | 2.1 |
| bottle / lying / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 105.8 |
| bottle / standing / cap / multi_tip | dropped (not lifted) | いいえ | いいえ | 1.2 |
| bottle / standing / neck / multi_tip | no_contact | いいえ | いいえ |  |
| can / lying / body / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 71.9 |
| can / lying / top / multi_tip | dropped (not lifted) | いいえ | いいえ | 10.8 |
| can / standing / body / multi_tip | no_contact | いいえ | いいえ |  |
| can / standing / top / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 100.5 |
| flat_cup / upright / rim / multi_tip | dropped (not lifted) | いいえ | いいえ | 3.4 |
| flat_cup / upside_down / wall / multi_tip | dropped (not lifted) | いいえ | いいえ | 5.0 |
| mug / upright / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 8.2 |
| mug / upright / rim / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 91.3 |
| mug / upside_down / body / multi_tip | dropped (not lifted) | いいえ | いいえ | 95.3 |
| nist_bolt_m16 / lying / head / multi_tip | success | はい | いいえ | 6.1 |
| nist_bolt_m16 / lying / shaft / multi_tip | dropped (not lifted) | いいえ | いいえ | 97.6 |
| nist_bolt_m16 / standing / shaft / multi_tip (2 回目) | dropped (not lifted) | いいえ | いいえ | 2.1 |
| nist_gear_medium / flat / body / multi_tip | success | はい | いいえ | 8.1 |
| pillbottle / standing / body / multi_tip | no_contact | いいえ | いいえ |  |
| pillbottle / standing / cap / multi_tip | success | はい | いいえ | 1.0 |
| screwdriver / lying / handle / multi_tip | dropped (not lifted) | いいえ | いいえ | 87.5 |
| screwdriver / lying / shaft / multi_tip | success | はい | いいえ | 1.7 |
| screwdriver / standing / handle / multi_tip | no_contact | いいえ | いいえ |  |
| screwdriver / standing / shaft / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 122.5 |
| teapot / upright / handle / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 30.9 |
| bottle / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 12.7 |
| bottle / standing / body / tripod | success | はい | いいえ | 1.0 |
| bottle / standing / cap / tripod | success | はい | いいえ | 2.1 |
| bottle / standing / neck / tripod | no_contact | いいえ | いいえ |  |
| can / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 9.6 |
| can / lying / top / tripod | success | はい | いいえ | 1.6 |
| can / standing / body / tripod | success | はい | いいえ | 4.2 |
| can / standing / top / tripod | dropped (slipped during lift) | いいえ | いいえ | 90.4 |
| flat_cup / upright / rim / tripod | dropped (slipped during lift) | いいえ | いいえ | 34.4 |
| flat_cup / upright / wall / tripod | success | はい | いいえ | 22.7 |
| mug / lying / handle / tripod | dropped (not lifted) | いいえ | いいえ | 39.2 |
| mug / upright / body / tripod | success | はい | いいえ | 4.2 |
| mug / upright / rim / tripod | dropped (not lifted) | いいえ | いいえ | 7.0 |
| mug / upside_down / body / tripod | dropped (not lifted) | いいえ | いいえ | 1.2 |
| mug / upside_down / handle / tripod | success | はい | いいえ | 13.7 |
| nist_bolt_m16 / lying / head / tripod | success | はい | いいえ | 5.4 |
| nist_gear_medium / flat / body / tripod | dropped (not lifted) | いいえ | いいえ | 5.4 |
| nist_nut_m16 / flat / body / tripod | dropped (slipped during lift) | いいえ | いいえ | 88.5 |
| nist_peg_round / lying / body / tripod | no_contact | いいえ | いいえ |  |
| nist_peg_square / lying / body / tripod | dropped (not lifted) | いいえ | いいえ | 1.8 |
| pillbottle / lying / body / tripod | success | はい | いいえ | 0.1 |
| pillbottle / lying / cap / tripod | dropped (not lifted) | いいえ | いいえ | 122.5 |
| pillbottle / standing / body / tripod | no_contact | いいえ | いいえ |  |
| pillbottle / standing / cap / tripod | dropped (slipped during lift) | いいえ | いいえ | 90.2 |
| screwdriver / lying / shaft / tripod | dropped (not lifted) | いいえ | いいえ | 62.2 |
| screwdriver / standing / handle / tripod | success | はい | いいえ | 1.3 |
| stemfie_beam / lying / middle / tripod | success | はい | いいえ | 17.5 |
| bottle / standing / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 88.7 |
| bottle / standing / cap / pinch_ti | dropped (not lifted) | いいえ | いいえ | 0.5 |
| can / standing / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 90.4 |
| can / standing / top / pinch_ti | dropped (not lifted) | いいえ | いいえ | 5.0 |
| flat_cup / upright / wall / pinch_ti | dropped (not lifted) | いいえ | いいえ | 7.6 |
| mug / lying / rim / pinch_ti (2 回目) | success | はい | いいえ | 16.9 |
| mug / upright / body / pinch_ti | success | はい | いいえ | 15.0 |
| mug / upside_down / body / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 88.9 |
| mug / upside_down / handle / pinch_ti (2 回目) | dropped (not lifted) | いいえ | いいえ | 10.2 |
| nist_bolt_m16 / lying / head / pinch_ti | success | はい | いいえ | 2.6 |
| nist_bolt_m16 / lying / shaft / pinch_ti | success | はい | いいえ | 2.7 |
| nist_bolt_m16 / standing / shaft / pinch_ti | dropped (not lifted) | いいえ | いいえ | 11.0 |
| nist_gear_medium / flat / body / pinch_ti | success | はい | いいえ | 0.4 |
| nist_nut_m16 / flat / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 44.8 |
| nist_peg_round / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 19.2 |
| nist_peg_square / lying / body / pinch_ti | success | はい | いいえ | 3.7 |
| pillbottle / lying / body / pinch_ti | dropped (not lifted) | いいえ | いいえ | 20.1 |
| pillbottle / lying / cap / pinch_ti | dropped (not lifted) | いいえ | いいえ | 8.4 |
| pillbottle / standing / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 85.8 |
| screwdriver / lying / shaft / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 168.2 |
| screwdriver / standing / shaft / pinch_ti | success | はい | いいえ | 31.8 |
| stemfie_beam / lying / middle / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 97.6 |
| stemfie_screw_short / standing / shaft / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 97.0 |
| bottle / lying / body / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 147.7 |
| bottle / standing / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 89.8 |
| bottle / standing / cap / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 90.2 |
| can / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 101.0 |
| can / lying / top / pinch_tm | success | はい | いいえ | 0.1 |
| can / standing / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.6 |
| can / standing / top / pinch_tm | dropped (not lifted) | いいえ | いいえ | 3.9 |
| flat_cup / upright / rim / pinch_tm (2 回目) | dropped (not lifted) | いいえ | いいえ | 7.2 |
| flat_cup / upright / wall / pinch_tm | dropped (not lifted) | いいえ | いいえ | 1.9 |
| mug / lying / body / pinch_tm | success | はい | はい | 31.1 |
| mug / lying / rim / pinch_tm | dropped (not lifted) | いいえ | いいえ | 12.9 |
| mug / upright / body / pinch_tm | success | はい | いいえ | 22.8 |
| mug / upside_down / body / pinch_tm (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 82.7 |
| mug / upside_down / handle / pinch_tm | dropped (not lifted) | いいえ | いいえ | 17.4 |
| nist_bolt_m16 / lying / head / pinch_tm | success | はい | いいえ | 4.1 |
| nist_bolt_m16 / standing / head / pinch_tm | dropped (not lifted) | いいえ | いいえ | 20.9 |
| nist_gear_medium / flat / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 3.9 |
| nist_nut_m16 / flat / body / pinch_tm | success | はい | いいえ | 5.9 |
| nist_peg_round / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 13.5 |
| nist_peg_square / lying / body / pinch_tm | dropped (not lifted) | いいえ | いいえ | 6.0 |
| pillbottle / lying / body / pinch_tm | success | はい | いいえ | 1.0 |
| pillbottle / lying / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 155.5 |
| pillbottle / standing / body / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 115.1 |
| pillbottle / standing / cap / pinch_tm | dropped (not lifted) | いいえ | いいえ | 2.3 |
| screwdriver / lying / handle / pinch_tm | success | はい | いいえ | 2.6 |
| screwdriver / lying / shaft / pinch_tm | dropped (not lifted) | いいえ | いいえ | 6.2 |
| screwdriver / standing / shaft / pinch_tm | no_contact | いいえ | いいえ |  |
| stemfie_beam / lying / middle / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 130.2 |
| stemfie_screw_short / standing / shaft / pinch_tm | no_contact | いいえ | いいえ |  |
| bottle / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 94.1 |
| bottle / standing / cap / lateral | success | はい | いいえ | 5.0 |
| can / lying / body / lateral | dropped (not lifted) | いいえ | いいえ | 13.3 |
| can / standing / top / lateral | dropped (slipped during lift) | いいえ | いいえ | 86.5 |
| mug / lying / body / lateral (2 回目) | dropped (not lifted) | いいえ | いいえ | 10.7 |
| mug / upside_down / body / lateral | dropped (not lifted) | いいえ | いいえ | 3.4 |
| nist_gear_medium / flat / body / lateral | dropped (not lifted) | いいえ | いいえ | 7.8 |
| pillbottle / lying / body / lateral | success | はい | いいえ | 6.4 |
| pillbottle / lying / cap / lateral | dropped (not lifted) | いいえ | いいえ | 11.0 |
| pillbottle / standing / body / lateral | no_contact | いいえ | いいえ |  |
| pillbottle / standing / cap / lateral | dropped (not lifted) | いいえ | いいえ | 8.7 |
| screwdriver / lying / handle / lateral | success | はい | いいえ | 5.3 |
| screwdriver / standing / handle / lateral | no_contact | いいえ | いいえ |  |
| flat_cup / upright / rim / rim_outside (2 回目) | success | はい | いいえ | 2.5 |
| flat_cup / upside_down / rim / rim_outside | no_contact | いいえ | いいえ |  |
| flat_cup / upside_down / wall / rim_outside | success | はい | いいえ | 5.7 |
| mug / lying / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 6.5 |
| mug / lying / rim / rim_outside | success | はい | いいえ | 23.7 |
| mug / upright / body / rim_outside | dropped (not lifted) | いいえ | いいえ | 1.0 |
| mug / upright / rim / rim_outside | dropped (not lifted) | いいえ | いいえ | 5.1 |
| teapot / upright / handle / hook2 | success | はい | はい | 36.3 |
| teapot / upright / handle / through_thumb_top | success | はい | いいえ | 22.1 |

### 標準で成立し、「摩擦とねじり摩擦 半分」で成立しなくなったセル(134 件)

このうち 127 件は「摩擦 半分」でも成立しなかったセル(上の表にある)。下の表は残りの 7 件。逆に「摩擦 半分」で成立せず、この条件では成立したのは 5 件: nist_gear_medium / flat / body / multi_tip、teapot / upright / handle / multi_tip、mug / upright / body / tripod、mug / lying / body / pinch_tm、flat_cup / upside_down / rim / rim_outside。

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) |
|---|---|:-:|:-:|---:|
| pillbottle / standing / cap / power | success | はい | いいえ | 2.2 |
| mug / lying / body / tripod | success | はい | はい | 32.5 |
| nist_bolt_m16 / standing / head / tripod | success | はい | いいえ | 4.6 |
| teapot / upright / handle / tripod (2 回目) | success | はい | はい | 84.9 |
| mug / upright / handle / lateral | success | はい | はい | 50.2 |
| mug / upside_down / body / rim_outside | success | はい | いいえ | 0.6 |
| teapot / upright / handle / through_thumb | success | はい | はい | 44.9 |

### 標準で成立し、「指どうしの衝突あり」で成立しなくなったセル(40 件)

| 物体 / 置き方 / 部位 / 把持型 | 結果 | 持ち上げ | 揺すり | 傾き(度) | 初期形の重なり 指どうし / 手のひら込み(mm) | 標準の静止時 指どうし / 手のひら込み(mm) |
|---|---|:-:|:-:|---:|---:|---:|
| bottle / lying / cap / power (2 回目) | success | はい | いいえ | 19.8 | 0.0 / 0.0 | 8.21 / 8.21 |
| mug / lying / rim / power | dropped (not lifted) | いいえ | いいえ | 8.0 | 0.0 / 0.0 | 9.95 / 9.95 |
| mug / upright / handle / power | success | はい | はい | 43.1 | 0.0 / 0.0 | 13.44 / 13.44 |
| mug / upside_down / handle / power | dropped (slipped during lift) | いいえ | いいえ | 68.0 | 0.0 / 0.01 | 13.86 / 13.86 |
| screwdriver / lying / shaft / power (2 回目) | dropped (not lifted) | いいえ | いいえ | 36.1 | 0.0 / 2.05 | 0.15 / 3.29 |
| screwdriver / standing / handle / power | success | はい | いいえ | 0.7 | 0.0 / 0.0 | 9.96 / 9.96 |
| teapot / upright / lid / power | success | はい | はい | 71.3 | 0.0 / 0.0 | 12.56 / 12.56 |
| teapot / upright / spout / power | dropped (slipped during lift) | いいえ | いいえ | 4.3 | 0.0 / 0.0 | 10.63 / 10.63 |
| mug / upside_down / body / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 137.3 | 0.0 / 3.09 | 0.0 / 2.6 |
| screwdriver / standing / shaft / multi_tip | dropped (slipped during lift) | いいえ | いいえ | 108.3 | 0.0 / 3.74 | 0.0 / 3.25 |
| mug / lying / body / tripod | success | はい | はい | 32.5 | 0.0 / 0.55 | 0.0 / 1.58 |
| mug / upright / rim / tripod | dropped (slipped during lift) | いいえ | いいえ | 47.5 | 0.0 / 3.28 | 0.0 / 3.46 |
| nist_bolt_m16 / standing / head / tripod | no_contact | いいえ | いいえ |  | 0.0 / 2.22 | 0.0 / 3.11 |
| nist_nut_m16 / flat / body / tripod | dropped (not lifted) | いいえ | いいえ | 51.6 | 0.0 / 4.17 | 0.0 / 4.42 |
| nist_peg_square / lying / body / tripod | success | はい | いいえ | 21.4 | 0.0 / 0.56 | 0.0 / 1.32 |
| screwdriver / lying / shaft / tripod | dropped (not lifted) | いいえ | いいえ | 12.7 | 0.0 / 0.56 | 0.0 / 1.4 |
| screwdriver / standing / shaft / tripod | no_contact | いいえ | いいえ |  | 0.0 / 0.0 | 18.84 / 18.84 |
| teapot / upright / handle / tripod (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 49.0 | 0.0 / 0.0 | 0.11 / 0.11 |
| can / lying / body / pinch_ti | dropped (slipped during lift) | いいえ | いいえ | 79.8 | 0.0 / 1.74 | 0.0 / 2.49 |
| mug / upside_down / handle / pinch_ti (2 回目) | success | はい | いいえ | 31.1 | 0.0 / 3.28 | 0.0 / 3.43 |
| screwdriver / lying / shaft / pinch_ti | success | はい | いいえ | 9.6 | 0.0 / 0.38 | 0.0 / 1.44 |
| screwdriver / standing / shaft / pinch_ti | success | はい | いいえ | 43.6 | 0.0 / 0.0 | 0.0 / 0.71 |
| bottle / lying / body / pinch_tm (2 回目) | success | はい | いいえ | 12.4 | 0.0 / 0.02 | 0.0 / 0.27 |
| bottle / standing / cap / pinch_tm | success | はい | いいえ | 8.7 | 8.49 / 8.49 | 8.72 / 8.72 |
| can / standing / top / pinch_tm | success | はい | いいえ | 5.3 | 0.0 / 2.02 | 0.0 / 2.05 |
| flat_cup / upright / rim / pinch_tm (2 回目) | dropped (slipped during lift) | いいえ | いいえ | 34.6 | 11.33 / 11.33 | 10.95 / 10.95 |
| flat_cup / upright / wall / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 38.1 | 0.0 / 0.62 | 0.0 / 1.32 |
| nist_bolt_m16 / lying / shaft / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 101.7 | 0.68 / 2.2 | 0.75 / 2.97 |
| nist_bolt_m16 / standing / shaft / pinch_tm | no_contact | いいえ | いいえ |  | 0.7 / 1.89 | 3.68 / 3.68 |
| nist_peg_square / lying / body / pinch_tm | success | はい | いいえ | 5.7 | 0.0 / 0.0 | 0.46 / 1.3 |
| screwdriver / lying / shaft / pinch_tm | dropped (slipped during lift) | いいえ | いいえ | 80.9 | 0.0 / 4.72 | 0.0 / 4.93 |
| stemfie_beam / lying / end / pinch_tm | no_contact | いいえ | いいえ |  | 2.48 / 2.48 | 4.27 / 4.27 |
| bottle / lying / body / lateral | dropped (slipped during lift) | いいえ | いいえ | 20.0 | 1.52 / 5.15 | 1.53 / 5.18 |
| can / lying / body / lateral | success | はい | いいえ | 10.5 | 0.0 / 2.58 | 0.0 / 2.78 |
| can / standing / body / lateral | dropped (slipped during lift) | いいえ | いいえ | 16.5 | 3.07 / 6.61 | 3.28 / 6.76 |
| can / standing / top / lateral | success | はい | いいえ | 23.5 | 3.28 / 7.17 | 3.28 / 7.06 |
| mug / lying / body / lateral (2 回目) | success | はい | いいえ | 8.8 | 2.93 / 6.58 | 3.0 / 6.66 |
| mug / upright / handle / lateral | success | はい | いいえ | 11.6 | 2.43 / 6.75 | 2.51 / 7.17 |
| nist_gear_medium / flat / body / lateral | no_contact | いいえ | いいえ |  | 3.9 / 7.28 | 3.75 / 7.24 |
| mug / lying / rim / rim_outside | success | はい | いいえ | 0.3 | 0.08 / 5.03 | 0.48 / 5.85 |

### 標準で成立し、「衝突あり(b)」で成立しなくなったセル(12 件)

このうち 12 件は「指どうしの衝突あり」でも成立しなかったセル(上の表にある)。下の表は残りの 0 件。逆に「指どうしの衝突あり」で成立せず、この条件では成立したのは 28 件: mug / upside_down / handle / power、screwdriver / lying / shaft / power (2 回目)、mug / upside_down / body / multi_tip、screwdriver / standing / shaft / multi_tip、mug / lying / body / tripod、mug / upright / rim / tripod、nist_bolt_m16 / standing / head / tripod、nist_nut_m16 / flat / body / tripod、nist_peg_square / lying / body / tripod、screwdriver / lying / shaft / tripod、can / lying / body / pinch_ti、mug / upside_down / handle / pinch_ti (2 回目)、screwdriver / lying / shaft / pinch_ti、screwdriver / standing / shaft / pinch_ti、bottle / lying / body / pinch_tm (2 回目)、bottle / standing / cap / pinch_tm、can / standing / top / pinch_tm、flat_cup / upright / rim / pinch_tm (2 回目)、flat_cup / upright / wall / pinch_tm、nist_bolt_m16 / lying / shaft / pinch_tm、nist_peg_square / lying / body / pinch_tm、screwdriver / lying / shaft / pinch_tm、can / lying / body / lateral、can / standing / body / lateral、can / standing / top / lateral、mug / lying / body / lateral (2 回目)、mug / upright / handle / lateral、mug / lying / rim / rim_outside。

なし。

### 標準の再生で、指どうしが 2 mm を超えてめり込んでいた代表例(34 件 / 測った 220 本)

深さは、手のひらを含まない、隣り合わない部品の組の最大値(凸包どうし)。測った時点は持ち上げ後の静止の最後。

- 34 件のうち標準で成立していたのは 27 件。その 27 件のうち、指どうしの衝突ありでも成立したのは 10 件、衝突あり(b)でも成立したのは 17 件。
- 標準で成立しなかった 7 件のうち、衝突ありで成立したのは 1 件。

| 物体 / 置き方 / 部位 / 把持型 | 深さ(mm) | 最も深い組 | 初期形での深さ(mm) | 標準で成立 | 衝突ありで成立 | 衝突あり(b)で成立 | 衝突ありの結果 |
|---|---:|---|---:|:-:|:-:|:-:|---|
| screwdriver / standing / shaft / tripod | 18.84 | ring_distal~thumb_proximal | 0.0 | はい | いいえ | いいえ | no_contact |
| nist_bolt_m16 / standing / shaft / power | 16.57 | middle_distal~thumb_proximal | 0.0 | いいえ | はい | はい | success |
| teapot / upright / handle / power | 16.11 | ring_middle~thumb_distal | 0.0 | はい | はい | はい | success |
| screwdriver / standing / shaft / power | 15.65 | middle_distal~thumb_proximal | 0.47 | はい | はい | はい | success |
| mug / upside_down / handle / power | 13.86 | middle_distal~thumb_proximal | 0.0 | はい | いいえ | はい | dropped |
| mug / upright / handle / power | 13.44 | ring_distal~thumb_proximal | 0.0 | はい | いいえ | いいえ | success |
| mug / lying / body / pinch_tm | 12.75 | index_distal~thumb_proximal | 13.45 | はい | はい | はい | success |
| teapot / upright / lid / power | 12.56 | ring_proximal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| teapot / upright / handle / pinch_ti | 11.07 | middle_distal~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | success |
| flat_cup / upright / rim / pinch_tm (2 回目) | 10.95 | index_distal~thumb_proximal | 11.33 | はい | いいえ | はい | dropped |
| teapot / upright / spout / power | 10.63 | middle_distal~thumb_proximal | 0.0 | はい | いいえ | いいえ | dropped |
| screwdriver / standing / handle / power | 9.96 | middle_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| mug / lying / rim / power | 9.95 | middle_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | dropped |
| bottle / standing / cap / pinch_tm | 8.72 | index_distal~thumb_proximal | 8.49 | はい | いいえ | はい | success |
| mug / upside_down / handle / through_thumb_top | 8.52 | index_middle~thumb_distal | 0.0 | いいえ | いいえ | いいえ | dropped |
| bottle / standing / cap / power | 8.38 | index_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| bottle / lying / cap / power (2 回目) | 8.21 | ring_distal~thumb_distal | 0.0 | はい | いいえ | いいえ | success |
| teapot / upright / handle / through_thumb | 7.51 | middle_distal~thumb_distal | 0.0 | はい | はい | はい | success |
| nist_bolt_m16 / standing / shaft / multi_tip (2 回目) | 4.52 | index_distal~thumb_proximal | 0.0 | はい | はい | はい | success |
| stemfie_beam / lying / end / pinch_tm | 4.27 | index_distal~thumb_proximal | 2.48 | はい | いいえ | いいえ | no_contact |
| nist_gear_medium / flat / body / lateral | 3.75 | thumb_metacarpals~thumb_metacarpals_base1 | 3.9 | はい | いいえ | いいえ | no_contact |
| nist_bolt_m16 / standing / shaft / pinch_tm | 3.68 | index_distal~thumb_proximal | 0.7 | はい | いいえ | いいえ | no_contact |
| mug / upright / handle / hook1 | 3.56 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | success |
| mug / upright / handle / hook1 (2 回目) | 3.56 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | success |
| teapot / upright / handle / hook1 | 3.56 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | いいえ | いいえ | いいえ | success |
| teapot / upright / handle / hook2 | 3.56 | thumb_metacarpals~thumb_metacarpals_base1 | 3.57 | はい | はい | はい | success |
| can / standing / body / lateral | 3.28 | thumb_metacarpals~thumb_metacarpals_base1 | 3.07 | はい | いいえ | はい | dropped |
| can / standing / top / lateral | 3.28 | thumb_metacarpals~thumb_metacarpals_base1 | 3.28 | はい | いいえ | はい | success |
| pillbottle / lying / body / lateral | 3.23 | thumb_metacarpals~thumb_metacarpals_base1 | 3.15 | はい | はい | はい | success |
| mug / upright / handle / pinch_tm (2 回目) | 3.22 | index_distal~thumb_proximal | 2.48 | はい | はい | はい | success |
| mug / lying / body / lateral (2 回目) | 3.0 | thumb_metacarpals~thumb_metacarpals_base1 | 2.93 | はい | いいえ | はい | success |
| mug / upside_down / handle / through_thumb | 2.71 | index_distal~thumb_proximal | 0.0 | いいえ | いいえ | いいえ | dropped |
| pillbottle / lying / cap / lateral | 2.66 | thumb_metacarpals~thumb_metacarpals_base1 | 2.5 | はい | はい | はい | success |
| mug / upright / handle / lateral | 2.51 | thumb_metacarpals~thumb_metacarpals_base1 | 2.43 | はい | いいえ | はい | success |

把持型の内訳: power 11 件(例数 22)、lateral 7 件(例数 25)、pinch_tm 6 件(例数 40)、hook1 3 件(例数 3)、through_thumb 2 件(例数 2)、tripod 1 件(例数 40)、pinch_ti 1 件(例数 38)、through_thumb_top 1 件(例数 4)、multi_tip 1 件(例数 35)、hook2 1 件(例数 1)。

### 手のひらの凸包との重なり

手のひらを含む組も入れると、2 mm 超は 69 件になる。増える 35 件は手のひらの凸包との重なりだけが 2 mm を超える例で、組の内訳は `hand_base_link~thumb_metacarpals` 35 件。このうち標準で成立は 22 件、その中で衝突ありでも成立 8 件、衝突あり(b)でも成立 21 件。

閉じる前の初期形の時点で 2 mm を超えて重なっている代表例は、指どうしで 16 件、手のひら込みで 49 件。指どうしの衝突ありの再生で、静止の最後に残った重なりは最大 4.50 mm、2 mm 超は 41 件。

### めり込みの大きい例の静止画(l20lite)

赤とオレンジが最も深くめり込んでいる 2 つの部品。物体は半透明。3 方向から見た図。

- `docs/figs/stress_l20lite_1.jpg`: screwdriver / standing / shaft / tripod、`ring_distal~thumb_proximal`、18.84 mm。標準で成立: はい、衝突ありで成立: いいえ
- `docs/figs/stress_l20lite_2.jpg`: nist_bolt_m16 / standing / shaft / power、`middle_distal~thumb_proximal`、16.57 mm。標準で成立: いいえ、衝突ありで成立: はい
- `docs/figs/stress_l20lite_3.jpg`: nist_gear_medium / flat / body / lateral、`hand_base_link~thumb_metacarpals`、7.24 mm。標準で成立: はい、衝突ありで成立: いいえ

## まとめ(事実と推測を分けて)

### 事実(この再生で数えたもの)

- 標準条件の再生は、`robustness_<版>.json` の「摂動なし」と全部一致した(V6 181 本、L20lite 193 本)。2 回目の探索の代表例は頑健性の確認に入っていないので、照合できたのは 1 回目だけ。
- 標準で成立したのは V6 174/220、L20lite 186/220。
- 質量 2 倍: 標準で成立したもののうち、V6 104/174、L20lite 106/186 が成立。約 4 割が落ちる。落ち方は「持ち上がらない」が最も多い。
- 質量 半分: V6 166/174、L20lite 175/186。軽くしても少し落ちる(揺すりで外れるなど)。逆に、標準で成立しなかったものが成立する例もある(V6 19、L20lite 13)。
- 摩擦 半分(0.6 → 0.3): V6 63/174、L20lite 54/186。約 3 分の 2 が落ちる。ねじり摩擦も半分にしても数はほとんど変わらない(V6 62、L20lite 52)。
- 指どうしの衝突あり: V6 169/174。L20lite は 146/186 だが、手のひらと親指の付け根側の組も除外した (b) では 174/186。
- 3 条件(質量 2 倍、摩擦 半分、衝突あり (b))の全部で成立した代表例は、V6 52/174、L20lite 38/186。
- 標準の再生で指どうしが 2 mm を超えてめり込んでいた代表例は V6 17 件、L20lite 34 件。最大は 17〜19 mm。握り込み(power)に多い(V6 6/25、L20lite 11/22)。
  このうち標準で成立していたのは V6 12 件、L20lite 27 件で、衝突ありでも成立したのは V6 7 件、L20lite 10 件((b) では 17 件)。
- V6 で衝突ありにして落ちた 5 件は、全部この「2 mm 超」に入っている。L20lite の (b) で落ちた 12 件のうち 10 件も同じ。
- 静止画 6 枚を見た。V6 の 2 枚(急須のふた、ドライバーの軸の握り込み)は、親指の先がほかの指の先と同じ場所に重なっている。
  L20lite の 1 枚(ドライバーの軸)は、握った指の下に親指が重なっている。L20lite の手のひらと親指付け根の 1 枚は、見た目のメッシュでは親指の付け根が手のひらの横の台座に載っているだけで、食い込んでいるようには見えない。

### 推測(確かめていない)

- 摩擦半分で 3 分の 2 が落ちるのは、指先でつまむ型の多くが摩擦 0.6 を前提にした保持になっているためと考えられる。閉じる力(関節トルク 0.6 N·m)は変えていないので、力を上げれば持てるのか、形として持てないのかは分けていない。
- L20lite の「指どうしの衝突あり」で落ちる数が多いのは、大部分が手のひらの凸包のせいと考えられる。手のひらの凸包は実物より大きく、親指の付け根まわりを覆う。V6 では同じ組が開いた手で重なるので最初から除外されていて、2 つの手で扱いが違っていた。(b) の数のほうが比べやすい。
  ただし、親指を手のひら側に倒した構えが実機で本当に干渉しないかは、この確認では分からない。
- 2 mm 超のめり込みがあっても衝突ありで成立する例は、指が互いに押し合って別の形に落ち着いて保持している。把持型が探索時と同じかは見ていない。
- 探索時の記録(`example_pose.strict`)と標準の再生が違うもの(V6 7 本、L20lite 2 本)は、保存した姿勢を小数 5 桁に丸めたための差と考えられる(頑健性の確認でも同じ注意が書かれている)。

### 確かめていないこと

- 条件の組み合わせ(質量 2 倍かつ摩擦半分、など)は再生していない。上の「3 条件の全部で成立」は、1 つずつ変えた結果を重ねて数えただけ。
- 摩擦は 0.3 の 1 点だけ。どの値から落ち始めるかは見ていない。机との摩擦は 0.6 のまま。
- 各セルの代表例 1 本だけの確認。同じセルにほかの成立姿勢があるかどうか、条件を変えたうえで探索し直すと見つかるかどうかは分からない。
- 条件を変えた再生で、把持型と接触部位が探索時と同じかどうかは判定し直していない(別の型で保持しても成立に数える)。
- めり込みは凸包どうしで測った。凸包は実物より大きいので、深さは実際より大きめに出る。くぼみのある部品では、実際には当たらないのに重なりと出ることがある。
- めり込みを測ったのは持ち上げ後の静止の最後の 1 時点だけ。閉じる途中や揺すりの途中は見ていない。
- 衝突ありの再生で、接近が妨げられたときの理由の表示(机か物体か)は、手どうしの接触を机と数えてしまう作りになっている。今回その表示が出た例は無いが、結果欄の文言は成立の判定には使っていない。
- 質量を変えたとき、物体の置き姿勢は標準のものをそのまま使った(置き直していない)。
- 実機との対応(実際の摩擦係数、指の力、指の太さ)は確かめていない。

