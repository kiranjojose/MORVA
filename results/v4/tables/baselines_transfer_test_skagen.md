| model | metric | mean (95% CI, vessel bootstrap) | median | p90 | n |
|---|---|---|---|---|---|
| persistence | ade_m | 6566 (6153–7012) | 6752 | 11680 | 148973 / 1333 vessels |
| persistence | fde_m | 12448 (11648–13333) | 12565 | 22783 | 148973 / 1333 vessels |
| persistence | err_5min_m | 1164 (1095–1238) | 1228 | 1984 | 148973 / 1333 vessels |
| persistence | err_10min_m | 2297 (2161–2444) | 2420 | 3947 | 148973 / 1333 vessels |
| persistence | err_20min_m | 4484 (4218–4779) | 4710 | 7813 | 148973 / 1333 vessels |
| persistence | err_30min_m | 6580 (6172–7020) | 6867 | 11612 | 148973 / 1333 vessels |
| persistence | err_45min_m | 9583 (8987–10241) | 9883 | 17220 | 148973 / 1333 vessels |
| persistence | err_60min_m | 12448 (11648–13333) | 12565 | 22783 | 148973 / 1333 vessels |
| cv | ade_m | 1929 (1654–2256) | 683 | 5388 | 148973 / 1333 vessels |
| cv | fde_m | 4793 (4178–5504) | 1835 | 13121 | 148973 / 1333 vessels |
| cv | err_5min_m | 99 (84–119) | 28 | 231 | 148973 / 1333 vessels |
| cv | err_10min_m | 291 (244–350) | 78 | 772 | 148973 / 1333 vessels |
| cv | err_20min_m | 872 (731–1045) | 244 | 2546 | 148973 / 1333 vessels |
| cv | err_30min_m | 1652 (1396–1960) | 495 | 4842 | 148973 / 1333 vessels |
| cv | err_45min_m | 3092 (2656–3613) | 1035 | 8771 | 148973 / 1333 vessels |
| cv | err_60min_m | 4793 (4178–5504) | 1835 | 13121 | 148973 / 1333 vessels |
| ctrv | ade_m | 2408 (2188–2672) | 1303 | 6237 | 148973 / 1333 vessels |
| ctrv | fde_m | 5869 (5429–6338) | 3524 | 14507 | 148973 / 1333 vessels |
| ctrv | err_5min_m | 128 (106–156) | 38 | 303 | 148973 / 1333 vessels |
| ctrv | err_10min_m | 379 (320–454) | 122 | 998 | 148973 / 1333 vessels |
| ctrv | err_20min_m | 1127 (978–1304) | 438 | 3101 | 148973 / 1333 vessels |
| ctrv | err_30min_m | 2100 (1869–2369) | 943 | 5732 | 148973 / 1333 vessels |
| ctrv | err_45min_m | 3847 (3516–4235) | 2053 | 10002 | 148973 / 1333 vessels |
| ctrv | err_60min_m | 5869 (5429–6338) | 3524 | 14507 | 148973 / 1333 vessels |
| ctrv_damped | ade_m | 1926 (1652–2252) | 690 | 5357 | 148973 / 1333 vessels |
| ctrv_damped | fde_m | 4782 (4169–5491) | 1845 | 13057 | 148973 / 1333 vessels |
| ctrv_damped | err_5min_m | 101 (85–122) | 29 | 235 | 148973 / 1333 vessels |
| ctrv_damped | err_10min_m | 293 (245–351) | 80 | 772 | 148973 / 1333 vessels |
| ctrv_damped | err_20min_m | 872 (732–1043) | 249 | 2525 | 148973 / 1333 vessels |
| ctrv_damped | err_30min_m | 1650 (1393–1958) | 503 | 4809 | 148973 / 1333 vessels |
| ctrv_damped | err_45min_m | 3085 (2649–3605) | 1044 | 8724 | 148973 / 1333 vessels |
| ctrv_damped | err_60min_m | 4782 (4169–5491) | 1845 | 13057 | 148973 / 1333 vessels |
| kalman_cv | ade_m | 1928 (1654–2256) | 682 | 5389 | 148973 / 1333 vessels |
| kalman_cv | fde_m | 4792 (4178–5504) | 1833 | 13120 | 148973 / 1333 vessels |
| kalman_cv | err_5min_m | 99 (84–119) | 28 | 231 | 148973 / 1333 vessels |
| kalman_cv | err_10min_m | 291 (244–349) | 78 | 772 | 148973 / 1333 vessels |
| kalman_cv | err_20min_m | 872 (731–1045) | 244 | 2547 | 148973 / 1333 vessels |
| kalman_cv | err_30min_m | 1652 (1396–1960) | 494 | 4843 | 148973 / 1333 vessels |
| kalman_cv | err_45min_m | 3091 (2655–3613) | 1034 | 8771 | 148973 / 1333 vessels |
| kalman_cv | err_60min_m | 4792 (4178–5504) | 1833 | 13120 | 148973 / 1333 vessels |

Paired difference vs CV on identical windows (model − CV, m; negative = better). Damped-CTRV tau = 30 s, Kalman q = 1 m²/s³, both tuned on train.

| model | ΔADE (95% CI) | ΔFDE (95% CI) |
|---|---|---|
| persistence | +4638 (+4184 to +5110) | +7655 (+6695 to +8650) |
| ctrv | +480 (+381 to +556) | +1077 (+750 to +1333) |
| ctrv_damped | -3 (-5 to -1) | -11 (-15 to -7) |
| kalman_cv | -0 (-1 to -0) | -1 (-1 to -0) |
