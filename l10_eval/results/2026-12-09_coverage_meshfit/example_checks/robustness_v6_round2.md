# 例示姿勢の頑健性(v6)

把持探索で各セル(物体・置き方・部位・把持型)に 1 つ保存した例示姿勢を、そのまま 1 回と、手の姿勢に固定の摂動を加えて 8 回再生した。摂動は世界座標 x・y・z 方向の ±1 mm の並進(6 通り)と、把持位置(手の姿勢の原点)を通る世界 z 軸まわりの ±1 度の回転(2 通り)。物体の置き方・指の初期形・接近方向は保存値のまま。再生が「ok」とは、持ち上げ成功(success)かつ揺すっても保持(shake_ok)かつ物体の傾きが基準内(tilt_ok)であること。「n_ok」は 8 通りの摂動のうち ok だった数、「壊れやすい」は n_ok が 2 以下のセル。摂動後の把持型は再判定していない(別の型で保持しても ok に数える)。「摂動なし」は保存値(小数 5 桁に丸めた姿勢)での再生。

## 把持型ごとの集計

| 把持型 | セル数 | 摂動なしで ok | 摂動なしで success | n_ok の中央値(/8) | 壊れやすい(n_ok <= 2) |
|---|---:|---:|---:|---:|---:|
| power | 2 | 2 | 2 | 8 | 0 |
| multi_tip | 2 | 2 | 2 | 8 | 0 |
| tripod | 1 | 1 | 1 | 7 | 0 |
| pinch_ti | 5 | 2 | 5 | 3 | 2 |
| pinch_tm | 5 | 2 | 4 | 0 | 3 |
| lateral | 6 | 3 | 6 | 5.5 | 2 |
| hook1 | 2 | 0 | 2 | 0 | 2 |
| hook2 | 1 | 1 | 1 | 6 | 0 |
| through_thumb_top | 2 | 1 | 2 | 4 | 1 |
| 計 | 26 | 14 | 25 | 6 | 10 |

## 壊れやすいセル(10 件)

| 物体 | 置き方 | 部位 | 把持型 | 摂動なし ok | 摂動なし success | n_ok(/8) | n_success(/8) |
|---|---|---|---|:-:|:-:|---:|---:|
| mug | upright | handle | hook1 | いいえ | はい | 0 | 8 |
| teapot | upright | handle | hook1 | いいえ | はい | 0 | 8 |
| mug | lying | body | lateral | いいえ | はい | 0 | 8 |
| teapot | upright | handle | lateral | いいえ | はい | 0 | 8 |
| bottle | standing | cap | pinch_ti | いいえ | はい | 0 | 6 |
| mug | upright | rim | pinch_ti | いいえ | はい | 0 | 5 |
| bottle | standing | cap | pinch_tm | いいえ | いいえ | 0 | 1 |
| mug | lying | handle | pinch_tm | いいえ | はい | 0 | 5 |
| teapot | upright | handle | pinch_tm | いいえ | はい | 0 | 8 |
| mug | upside_down | handle | through_thumb_top | いいえ | はい | 0 | 8 |
