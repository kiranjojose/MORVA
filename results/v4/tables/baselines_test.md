| model | metric | mean (95% CI, vessel bootstrap) | median | p90 | n |
|---|---|---|---|---|---|
| persistence | ade_m | 6182 (5799–6587) | 6229 | 10806 | 270125 / 946 vessels |
| persistence | fde_m | 10347 (9494–11210) | 10150 | 20092 | 270125 / 946 vessels |
| persistence | err_5min_m | 1317 (1248–1386) | 1355 | 2262 | 270125 / 946 vessels |
| persistence | err_10min_m | 2549 (2417–2686) | 2618 | 4362 | 270125 / 946 vessels |
| persistence | err_20min_m | 4749 (4496–5023) | 4924 | 8047 | 270125 / 946 vessels |
| persistence | err_30min_m | 6569 (6207–6970) | 6828 | 11342 | 270125 / 946 vessels |
| persistence | err_45min_m | 8728 (8151–9331) | 8952 | 15966 | 270125 / 946 vessels |
| persistence | err_60min_m | 10347 (9494–11210) | 10150 | 20092 | 270125 / 946 vessels |
| cv | ade_m | 5329 (4786–5860) | 3534 | 12673 | 270125 / 946 vessels |
| cv | fde_m | 11677 (10499–12848) | 7881 | 28382 | 270125 / 946 vessels |
| cv | err_5min_m | 323 (288–359) | 89 | 947 | 270125 / 946 vessels |
| cv | err_10min_m | 979 (882–1079) | 381 | 2675 | 270125 / 946 vessels |
| cv | err_20min_m | 2807 (2525–3075) | 1639 | 7009 | 270125 / 946 vessels |
| cv | err_30min_m | 5012 (4502–5521) | 3250 | 12451 | 270125 / 946 vessels |
| cv | err_45min_m | 8464 (7574–9337) | 5535 | 20940 | 270125 / 946 vessels |
| cv | err_60min_m | 11677 (10499–12848) | 7881 | 28382 | 270125 / 946 vessels |
| ctrv | ade_m | 5293 (4828–5764) | 3862 | 11805 | 270125 / 946 vessels |
| ctrv | fde_m | 10498 (9613–11380) | 7357 | 24675 | 270125 / 946 vessels |
| ctrv | err_5min_m | 432 (385–479) | 135 | 1234 | 270125 / 946 vessels |
| ctrv | err_10min_m | 1240 (1114–1368) | 563 | 3271 | 270125 / 946 vessels |
| ctrv | err_20min_m | 3241 (2930–3550) | 2078 | 7667 | 270125 / 946 vessels |
| ctrv | err_30min_m | 5347 (4850–5852) | 3834 | 12387 | 270125 / 946 vessels |
| ctrv | err_45min_m | 8153 (7427–8900) | 5593 | 19206 | 270125 / 946 vessels |
| ctrv | err_60min_m | 10498 (9613–11380) | 7357 | 24675 | 270125 / 946 vessels |
| ctrv_damped | ade_m | 5334 (4788–5867) | 3517 | 12691 | 270125 / 946 vessels |
| ctrv_damped | fde_m | 11681 (10499–12851) | 7887 | 28394 | 270125 / 946 vessels |
| ctrv_damped | err_5min_m | 330 (294–367) | 96 | 954 | 270125 / 946 vessels |
| ctrv_damped | err_10min_m | 989 (889–1089) | 392 | 2686 | 270125 / 946 vessels |
| ctrv_damped | err_20min_m | 2815 (2531–3085) | 1634 | 7055 | 270125 / 946 vessels |
| ctrv_damped | err_30min_m | 5015 (4503–5522) | 3228 | 12484 | 270125 / 946 vessels |
| ctrv_damped | err_45min_m | 8467 (7578–9338) | 5494 | 20968 | 270125 / 946 vessels |
| ctrv_damped | err_60min_m | 11681 (10499–12851) | 7887 | 28394 | 270125 / 946 vessels |
| kalman_cv | ade_m | 5328 (4786–5859) | 3534 | 12674 | 270125 / 946 vessels |
| kalman_cv | fde_m | 11677 (10498–12845) | 7881 | 28382 | 270125 / 946 vessels |
| kalman_cv | err_5min_m | 323 (288–359) | 89 | 948 | 270125 / 946 vessels |
| kalman_cv | err_10min_m | 979 (882–1079) | 381 | 2677 | 270125 / 946 vessels |
| kalman_cv | err_20min_m | 2807 (2525–3075) | 1639 | 7009 | 270125 / 946 vessels |
| kalman_cv | err_30min_m | 5012 (4502–5521) | 3251 | 12454 | 270125 / 946 vessels |
| kalman_cv | err_45min_m | 8464 (7574–9337) | 5536 | 20935 | 270125 / 946 vessels |
| kalman_cv | err_60min_m | 11677 (10498–12845) | 7881 | 28382 | 270125 / 946 vessels |

Paired difference vs CV on identical windows (model − CV, m; negative = better). Damped-CTRV tau = 30 s, Kalman q = 1 m²/s³, both tuned on train.

| model | ΔADE (95% CI) | ΔFDE (95% CI) |
|---|---|---|
| persistence | +854 (+254 to +1465) | -1331 (-2772 to +194) |
| ctrv | -36 (-237 to +175) | -1179 (-1777 to -539) |
| ctrv_damped | +5 (-1 to +10) | +4 (-4 to +11) |
| kalman_cv | -0 (-1 to +0) | -1 (-2 to -0) |
