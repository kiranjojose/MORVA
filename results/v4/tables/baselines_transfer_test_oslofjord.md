| model | metric | mean (95% CI, vessel bootstrap) | median | p90 | n |
|---|---|---|---|---|---|
| persistence | ade_m | 4665 (3993–5455) | 3564 | 10615 | 56855 / 224 vessels |
| persistence | fde_m | 7835 (6584–9451) | 4391 | 20236 | 56855 / 224 vessels |
| persistence | err_5min_m | 986 (874–1111) | 870 | 2076 | 56855 / 224 vessels |
| persistence | err_10min_m | 1893 (1664–2146) | 1558 | 4085 | 56855 / 224 vessels |
| persistence | err_20min_m | 3540 (3074–4059) | 2760 | 7679 | 56855 / 224 vessels |
| persistence | err_30min_m | 4951 (4261–5735) | 3594 | 10664 | 56855 / 224 vessels |
| persistence | err_45min_m | 6610 (5614–7788) | 4237 | 15582 | 56855 / 224 vessels |
| persistence | err_60min_m | 7835 (6584–9451) | 4391 | 20236 | 56855 / 224 vessels |
| cv | ade_m | 4411 (3622–5163) | 3602 | 9669 | 56855 / 224 vessels |
| cv | fde_m | 9606 (7845–11336) | 7467 | 24548 | 56855 / 224 vessels |
| cv | err_5min_m | 276 (240–311) | 112 | 746 | 56855 / 224 vessels |
| cv | err_10min_m | 816 (703–914) | 472 | 2042 | 56855 / 224 vessels |
| cv | err_20min_m | 2341 (1957–2700) | 1881 | 5346 | 56855 / 224 vessels |
| cv | err_30min_m | 4169 (3428–4867) | 3283 | 9134 | 56855 / 224 vessels |
| cv | err_45min_m | 6992 (5670–8305) | 5718 | 15804 | 56855 / 224 vessels |
| cv | err_60min_m | 9606 (7845–11336) | 7467 | 24548 | 56855 / 224 vessels |
| ctrv | ade_m | 3910 (3227–4599) | 2484 | 9061 | 56855 / 224 vessels |
| ctrv | fde_m | 7496 (6236–8794) | 4345 | 20081 | 56855 / 224 vessels |
| ctrv | err_5min_m | 356 (306–401) | 160 | 890 | 56855 / 224 vessels |
| ctrv | err_10min_m | 964 (824–1089) | 586 | 2322 | 56855 / 224 vessels |
| ctrv | err_20min_m | 2487 (2078–2903) | 1873 | 5922 | 56855 / 224 vessels |
| ctrv | err_30min_m | 3995 (3291–4741) | 2667 | 9402 | 56855 / 224 vessels |
| ctrv | err_45min_m | 5994 (4825–7195) | 3525 | 14774 | 56855 / 224 vessels |
| ctrv | err_60min_m | 7496 (6236–8794) | 4345 | 20081 | 56855 / 224 vessels |
| ctrv_damped | ade_m | 4413 (3625–5173) | 3600 | 9779 | 56855 / 224 vessels |
| ctrv_damped | fde_m | 9597 (7837–11321) | 7451 | 24544 | 56855 / 224 vessels |
| ctrv_damped | err_5min_m | 282 (246–319) | 114 | 753 | 56855 / 224 vessels |
| ctrv_damped | err_10min_m | 822 (707–922) | 473 | 2044 | 56855 / 224 vessels |
| ctrv_damped | err_20min_m | 2343 (1959–2700) | 1842 | 5347 | 56855 / 224 vessels |
| ctrv_damped | err_30min_m | 4174 (3431–4863) | 3265 | 9201 | 56855 / 224 vessels |
| ctrv_damped | err_45min_m | 6994 (5674–8311) | 5719 | 15917 | 56855 / 224 vessels |
| ctrv_damped | err_60min_m | 9597 (7837–11321) | 7451 | 24544 | 56855 / 224 vessels |
| kalman_cv | ade_m | 4411 (3622–5164) | 3604 | 9668 | 56855 / 224 vessels |
| kalman_cv | fde_m | 9606 (7845–11336) | 7466 | 24546 | 56855 / 224 vessels |
| kalman_cv | err_5min_m | 276 (240–311) | 112 | 746 | 56855 / 224 vessels |
| kalman_cv | err_10min_m | 816 (703–914) | 472 | 2042 | 56855 / 224 vessels |
| kalman_cv | err_20min_m | 2341 (1957–2700) | 1880 | 5347 | 56855 / 224 vessels |
| kalman_cv | err_30min_m | 4169 (3428–4867) | 3281 | 9135 | 56855 / 224 vessels |
| kalman_cv | err_45min_m | 6992 (5670–8306) | 5713 | 15803 | 56855 / 224 vessels |
| kalman_cv | err_60min_m | 9606 (7845–11336) | 7466 | 24546 | 56855 / 224 vessels |

Paired difference vs CV on identical windows (model − CV, m; negative = better). Damped-CTRV tau = 30 s, Kalman q = 1 m²/s³, both tuned on train.

| model | ΔADE (95% CI) | ΔFDE (95% CI) |
|---|---|---|
| persistence | +254 (-621 to +1301) | -1771 (-3836 to +712) |
| ctrv | -501 (-785 to -136) | -2110 (-3035 to -966) |
| ctrv_damped | +2 (-7 to +11) | -9 (-16 to -3) |
| kalman_cv | +0 (-0 to +0) | -0 (-1 to +0) |
