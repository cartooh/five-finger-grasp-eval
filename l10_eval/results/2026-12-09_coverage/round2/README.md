# 姿勢探索 第 2 ラウンド (2026-12-09)

第 1 ラウンド (`../search_<hand>.json`) とは別の探索として記録する。記録の `source` は `pose search, round 2`
(別セルの副産物は `pose search, round 2 (by-product of other cells)`)。`coverage.py` の `--evidence` に追加で渡せる形式。

## 対象と予算

- 対象: 第 1 ラウンドの直接探索セルのうち `n_strict == 0` のもの (副産物レコードは除く、置き方が安定しないセルは除く)。
  V6 (`linkerhand_l10`) 198 セル、L20lite (`linkerhand_l20lite`) 185 セル。すべて実行した (未実行 0)。
- 予算は第 1 ラウンドと同じ: 1 セルあたり最大 20,000 サンプル、静的チェックを通った最初の 60 本をシミュレーション。seed 2。
- 把持の型の定義 (taxonomy)、成功の条件 (実現した型と部位が一致)、静的チェックの閾値 (机 5 mm、物体 3 mm、接近経路 3 mm)、
  試行手順は変えていない。
- 注意: `power` だけ、1 サンプルの中で候補姿勢を最大 6 個引き、そのうち 1 個を返す (下記)。`n_tried` は返した姿勢の数なので、
  `power` の `n_tried` は第 1 ラウンドと同じ意味ではない (内部の候補数は最大 6 倍)。

## 第 1 ラウンドで静的チェックに通らなかった理由 (`--diagnose`、各セル 2,000 サンプル、シミュレーションなし)

`diagnose_<hand>.json`。数字は V6 / L20lite の順、サンプル全体に対する割合。

| セル | 机にめり込む (机のみ + 机と物体) | 物体のみ | サンプラが姿勢を作れない | 接近経路 | 通過 |
|---|---|---|---|---|---|
| bottle lying body power | 95.2% / 93.4% | 3.1% / 4.2% | 1.6% / 2.5% | 0.1% / 0% | 0.1% / 0% |
| can lying body power | 96.8% / 99.3% | 0.1% / 0.7% | 2.9% / 0% | 0% / 0% | 0.1% / 0% |
| mug upright body power | 26.7% / 84.9% | 2.5% / 14.8% | 70.3% / 0% | 0.1% / 0% | 0.5% / 0.3% |
| screwdriver lying handle power | 93.1% / 99.1% | 0.1% / 0.1% | 6.8% / 0.7% | 0% / 0% | 0% / 0% |
| nist_peg_round lying body power | 87.1% / 100% | 0% / 0% | 12.9% / 0% | 0% / 0% | 0% / 0% |
| stemfie_beam lying middle power | 38.3% / 96.8% | 0% / 0.1% | 61.6% / 3.2% | 0% / 0% | 0% / 0% |
| nist_gear_medium flat body power | 57.4% / 89.0% | 0% / 0.1% | 42.6% / 11.0% | 0% / 0% | 0% / 0% |
| flat_cup upside_down rim power | 18.6% / 99.8% | 0% / 0.2% | 81.4% / 0% | 0% / 0% | 0% / 0% |
| stemfie_screw_long lying shaft lateral | 82.5% / 82.6% | 0% / 0% | 17.4% / 17.4% | 0% / 0% | 0% / 0% |
| stemfie_washer flat body lateral | 83.3% / 83.4% | 0% / 0% | 16.7% / 16.7% | 0% / 0% | 0% / 0% |
| flat_cup upright bottom lateral | 99.9% / 100% | 0% / 0% | 0% / 0% | 0% / 0% | 0% / 0% |
| stemfie_screw_short lying shaft multi_tip | 30.8% / 85.7% | 0% / 0% | 69.2% / 14.4% | 0% / 0% | 0% / 0% |

- 落ちる原因はほぼすべて机へのめり込み。接近経路で落ちるものは 0.1% 以下。
- 机に最も深く入っているリンクは掌が約 5-7 割、次が親指。机に入った姿勢の掌の向きは 下/横/上 がほぼ 1:2:1 で、
  第 1 ラウンドは対向軸まわりの回転を一様に引いているため、手の甲や掌が机側に回った姿勢が大半になる。
- V6 では「サンプラが姿勢を作れない」も多い。ほぼ「部位の幅 + 10 mm 以上の開きを持つ 4 指対向の構えがライブラリにない」
  (mug body 70%、flat_cup rim 81%)。

## サンプリングの変更点 (`grasp_search.py --round2`、関数 `sample_round2`、定数 `R2`、値は `params.json`)

対向型 (power, multi_tip, tripod, pinch_ti, pinch_tm, lateral, rim_outside):

1. 表面点: 85% の確率で、法線がほぼ水平 (|n_z| < 0.4) の点から選ぶ (そういう点が無い部位は従来どおり)。
   親指と指を結ぶ線が水平になり、どちらかが部位の下に来る姿勢を避ける。
2. 対向軸まわりの回転: 一様ではなく、接近軸が下向きになるように決める。真上から (鉛直からの傾き ~ N(0, 20°)、最大 45°)、
   斜め上から (水平から 15-75° 下向き、35%)、表面点が机から 35 mm 以上のときは 40% でほぼ水平 (-10° から +20°)。
   対向線が水平で接近軸が上を向かないので、掌が上を向く (手の甲が机側になる) 姿勢は出ない。
3. 構えの開き: 部位の幅 + 4 mm から + 45 mm (第 1 ラウンドは + 10 mm から)。
4. `power` の押し込み量: 固定の 20-90 mm をやめ、形から決める。上からのときは手の最下点が机に届く (めり込み 0-4 mm) まで、
   それ以外は最大 90 mm。どちらも構えた手が物体に 3 mm を超えて入るなら 0.6 倍ずつ 3 回まで縮め、その後 2 回の二分で詰める。
   こうして作った候補を最大 6 個引き、掌と物体の隙間が 10 mm 以下の最初の候補、無ければ隙間が最小の候補を 1 サンプルとして返す。

全型 (取っ手の型 hook1/hook2/through_thumb/through_thumb_top はこれ以外は第 1 ラウンドと同じサンプラ):

5. 机に 4 mm を超えて入った手は、めり込みが 1-4 mm になるまで真上に上げる。12 mm を超えて上げる必要がある姿勢は捨てる。

## 結果

「成立」= 型と部位が一致し、揺すりと傾き 30° 未満も満たす例が 1 本以上 (`n_strict > 0`)。「持ち上げのみ」= 一致する成功はあるが strict は 0。
「なし」= 一致する成功 0。いずれも第 2 ラウンドの直接探索だけで数えた。

| 型 | V6: セル数 | 成立 | 持ち上げのみ | なし | L20lite: セル数 | 成立 | 持ち上げのみ | なし |
|---|---|---|---|---|---|---|---|---|
| power | 39 | 6 | 1 | 32 | 39 | 4 | 0 | 35 |
| lateral | 37 | 4 | 3 | 30 | 39 | 2 | 3 | 34 |
| multi_tip | 29 | 2 | 1 | 26 | 23 | 2 | 1 | 20 |
| tripod | 28 | 3 | 5 | 20 | 19 | 1 | 1 | 17 |
| pinch_ti | 26 | 3 | 2 | 21 | 26 | 3 | 1 | 22 |
| pinch_tm | 27 | 3 | 0 | 24 | 25 | 4 | 2 | 19 |
| rim_outside | 0 | - | - | - | 1 | 1 | 0 | 0 |
| hook1 | 4 | 0 | 2 | 2 | 4 | 0 | 1 | 3 |
| hook2 | 4 | 1 | 1 | 2 | 3 | 0 | 0 | 3 |
| through_thumb | 1 | 0 | 0 | 1 | 3 | 0 | 0 | 3 |
| through_thumb_top | 3 | 1 | 1 | 1 | 3 | 0 | 1 | 2 |
| 計 | 198 | 23 | 16 | 159 | 185 | 17 | 10 | 158 |

- このうち第 1 ラウンドで成功が 1 本も無かったセル (直接探索も副産物も 0): V6 143 → 成立 8、持ち上げのみ 3、なし 132。
  L20lite 136 → 成立 8、持ち上げのみ 1、なし 127。
- 第 1 ラウンドで `n_sim == 0` だったセル: V6 42 のうち 37、L20lite 30 のうち 25 でシミュレーションまで進んだ。
  `power` は両ハンドとも全セルで 60 本シミュレーションできた (V6 24 セル、L20lite 14 セルが 0 本 → 60 本)。
- 第 2 ラウンドでも `n_sim == 0`: 両ハンドとも `flat_cup upright bottom` の lateral / multi_tip / pinch_ti / pinch_tm / tripod の 5 セル
  (立てたカップの底は机に接していて、つまめる側面が無い)。60 本に届かなかったのは V6 でほかに 9、L20lite で 12 セル
  (`flat_cup upside_down bottom` と取っ手の hook など)。
- `power` は静的チェックを通るようになったが、型としてはほとんど成立しない。例: V6 `bottle lying body` 60 本中 52 本、
  `can lying body` 56 本、`mug upright body` 59 本が持ち上がるが、掌が触れないので `multi_tip` などと判定され、`power` としては 0。
  横倒しの物体では指先が机に届いた時点で掌が物体から 3-4 cm 離れている (候補 1 個あたりの隙間の中央値 38 mm、`can lying`、V6)。
  つまり `power` の未確認は「静的チェックで落ちる」から「持てるが掌が当たらない」に変わった。
- セルあたりの型一致成功率は最大でも V6 14/60 (`teapot upright handle hook1`、strict 0)、L20lite 8/60 で、急に高い率は無い。

## 確認したこと

- 代表姿勢 7 本 (V6: `pillbottle lying body power`、`mug lying handle power`、`flat_cup upright rim power`、`nist_nut_m16 flat body lateral`。
  L20lite: `screwdriver lying shaft power`、`pillbottle lying body power`、`flat_cup upside_down rim multi_tip`) を再実行し、
  すべて成功が再現し、保持後の接触 (指・掌・部位ごとの力) から判定した型と部位が記録どおりであることを確かめた。
  保持中の画像を 2 方向から出力し、うち 4 本を目で見た。
- 目で見て気になった点: L20lite `screwdriver lying shaft power` は、軸の取っ手寄りを指と掌で挟み、軸が 22° 傾いてぶら下がる姿勢。
  接触の規則では `power` (掌 + 親指 + 3 指) だが、握り込みらしい握りではない。V6 `mug lying handle power` は部位が `body+handle`
  (取っ手の力の割合が 20% 以上) で、取っ手だけを握っているわけではない。`flat_cup upright rim power` は手に隠れて画像では接触を確認できず、
  接触の数値だけで確認した。
- `--round2` を付けない既定の経路は変わっていない: 第 1 ラウンドと同じ seed で V6 の 3 セル (`bottle standing body power`、
  `can lying body power`、`mug upright handle hook1`) を再実行し、試行数・シミュレーション数・成功数・結果の内訳が一致した。

## ファイル

- `search_<hand>.json` / `search_<hand>.log` / `search_<hand>_params.json`: 結果、進行ログ、ハンド別パラメータ
- `params.json`: 両ハンド共通のパラメータ (予算、seed、サンプラの定数、対象の選び方)
- `diagnose_<hand>.json`: 上の診断 (第 1 ラウンドのサンプラ)

再実行:

    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/grasp_search.py --hand <label> --round2 \
        --first l10_eval/results/2026-12-09_coverage/search_<label>.json --seed 2 --workers 2 \
        --out l10_eval/results/2026-12-09_coverage/round2
    L10EVAL_GRIPPER=<gripper> python l10_eval/scripts/grasp_search.py --hand <label> --diagnose <object>:<placement>:<part>:<type> ...
