# Residual GBM context ablation (transfer_test, oslofjord; 376,524 train windows)

| model | ADE m (95% CI) | FDE@60 m (95% CI) | err@5 | err@10 | err@20 | err@30 | err@45 |
|---|---|---|---|---|---|---|---|
| cv | 4411 (3622–5163) | 9606 (7845–11336) | 276 | 816 | 2341 | 4169 | 6992 |
| A_motion | 2681 (2320–3044) | 5184 (4447–6040) | 250 | 713 | 1752 | 2728 | 4100 |
| C_location | 3470 (3019–3973) | 6243 (5310–7338) | 296 | 872 | 2326 | 3653 | 5408 |
| E_fairway | 2162 (1905–2420) | 4233 (3660–4890) | 211 | 568 | 1441 | 2275 | 3248 |
| G_wind | 2161 (1904–2416) | 4190 (3631–4841) | 210 | 574 | 1441 | 2284 | 3255 |
| H_wind_current | 2174 (1916–2434) | 4239 (3679–4892) | 210 | 574 | 1443 | 2287 | 3283 |

Paired differences on identical windows (m, negative = first model better), vessel bootstrap:

| comparison | ΔADE | ΔFDE |
|---|---|---|
| A_motion - cv | -1730 (-2290 to -1104) | -4422 (-5902 to -2795) |
| C_location - cv | -941 (-1624 to -128) | -3363 (-5079 to -1442) |
| E_fairway - cv | -2248 (-2838 to -1624) | -5373 (-6830 to -3784) |
| G_wind - cv | -2250 (-2838 to -1627) | -5416 (-6888 to -3818) |
| H_wind_current - cv | -2236 (-2824 to -1613) | -5368 (-6847 to -3777) |
| C_location - A_motion | +789 (+579 to +1037) | +1058 (+705 to +1484) |
| E_fairway - A_motion | -518 (-654 to -402) | -951 (-1226 to -723) |
| G_wind - A_motion | -520 (-660 to -403) | -994 (-1275 to -760) |
| H_wind_current - A_motion | -506 (-642 to -391) | -946 (-1227 to -714) |
| G_wind - E_fairway | -2 (-5 to +1) | -43 (-67 to -22) |
| H_wind_current - E_fairway | +12 (+7 to +16) | +5 (-25 to +34) |

Paired error differences at earlier horizons (m, 95% CI, vessel bootstrap):

| comparison | Δerr@5 | Δerr@10 | Δerr@20 | Δerr@30 | Δerr@45 |
|---|---|---|---|---|---|
| A_motion - cv | -26 (-35 to -17) | -103 (-140 to -67) | -589 (-740 to -411) | -1442 (-1889 to -923) | -2892 (-3879 to -1823) |
| C_location - cv | +20 (+6 to +36) | +56 (-4 to +123) | -15 (-269 to +279) | -516 (-1102 to +181) | -1584 (-2824 to -152) |
| E_fairway - cv | -65 (-75 to -55) | -248 (-283 to -208) | -899 (-1087 to -709) | -1894 (-2375 to -1390) | -3744 (-4788 to -2624) |
| G_wind - cv | -66 (-75 to -55) | -242 (-277 to -202) | -900 (-1088 to -705) | -1886 (-2360 to -1388) | -3738 (-4778 to -2624) |
| H_wind_current - cv | -67 (-76 to -56) | -242 (-277 to -202) | -898 (-1082 to -703) | -1882 (-2360 to -1384) | -3709 (-4743 to -2603) |
| C_location - A_motion | +46 (+37 to +57) | +159 (+128 to +198) | +574 (+455 to +726) | +926 (+709 to +1204) | +1308 (+931 to +1762) |
| E_fairway - A_motion | -39 (-49 to -28) | -145 (-186 to -104) | -310 (-394 to -233) | -453 (-589 to -333) | -852 (-1078 to -655) |
| G_wind - A_motion | -40 (-49 to -30) | -139 (-179 to -100) | -311 (-394 to -232) | -444 (-580 to -330) | -846 (-1075 to -646) |
| H_wind_current - A_motion | -40 (-50 to -30) | -139 (-181 to -98) | -309 (-389 to -231) | -440 (-576 to -326) | -817 (-1037 to -625) |
| G_wind - E_fairway | -1 (-2 to +0) | +6 (+4 to +9) | -1 (-5 to +3) | +9 (+0 to +18) | +7 (-5 to +19) |
| H_wind_current - E_fairway | -2 (-3 to -0) | +6 (+3 to +9) | +2 (-6 to +9) | +12 (+3 to +20) | +35 (+16 to +56) |

Mean FDE@60 min (m) by past turn rate (°/min):

| turn_bin | n | cv | A_motion | C_location | E_fairway | G_wind | H_wind_current |
|---|---|---|---|---|---|---|---|
| 0–0.5 | 13098 | 7337 | 6471 | 9598 | 4963 | 4927 | 4993 |
| 0.5–1 | 4505 | 10542 | 6927 | 8071 | 5439 | 5419 | 5422 |
| 1–2 | 6170 | 11647 | 7157 | 7629 | 5504 | 5478 | 5463 |
| 2–5 | 9877 | 10185 | 6402 | 6853 | 5017 | 5011 | 5005 |
| 5–10 | 8296 | 10842 | 4398 | 4615 | 3905 | 3769 | 3929 |
| 10–inf | 14909 | 9402 | 2342 | 2672 | 2365 | 2330 | 2376 |

Mean FDE@60 min (m) by ship group:

| ship_group | n | cv | A_motion | C_location | E_fairway | G_wind | H_wind_current |
|---|---|---|---|---|---|---|---|
| unknown | 56855 | 9606 | 5184 | 6243 | 4233 | 4190 | 4239 |

ΔFDE@60 min (m) for vessels NOT seen in training vs vessels seen in training:

| comparison | unseen_vessels (180 vessels) | seen_vessels (44 vessels) |
|---|---|---|
| C_location - A_motion | +789 (+466 to +1135) | +4085 (+3526 to +4644) |
| E_fairway - A_motion | -923 (-1217 to -696) | -1266 (-1430 to -1096) |
| G_wind - A_motion | -969 (-1265 to -726) | -1273 (-1438 to -1102) |
| H_wind_current - A_motion | -920 (-1212 to -677) | -1243 (-1402 to -1081) |
| A_motion - cv | -4811 (-6317 to -3180) | -49 (-238 to +212) |
