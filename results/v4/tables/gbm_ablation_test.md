# Residual GBM context ablation (test; 376,524 train windows)

| model | ADE m (95% CI) | FDE@60 m (95% CI) | err@5 | err@10 | err@20 | err@30 | err@45 |
|---|---|---|---|---|---|---|---|
| cv | 5329 (4786–5860) | 11677 (10499–12848) | 323 | 979 | 2807 | 5012 | 8464 |
| A_motion | 2742 (2555–2930) | 5525 (5113–5943) | 241 | 659 | 1642 | 2696 | 4208 |
| C_location | 2044 (1905–2184) | 4032 (3727–4356) | 213 | 547 | 1281 | 2020 | 3068 |
| E_fairway | 2190 (2008–2382) | 4515 (4132–4934) | 194 | 511 | 1278 | 2129 | 3351 |
| G_wind | 2193 (2011–2383) | 4529 (4146–4948) | 193 | 513 | 1281 | 2128 | 3356 |
| H_wind_current | 2197 (2016–2388) | 4519 (4140–4943) | 194 | 514 | 1288 | 2133 | 3368 |

Paired differences on identical windows (m, negative = first model better), vessel bootstrap:

| comparison | ΔADE | ΔFDE |
|---|---|---|
| A_motion - cv | -2587 (-3104 to -2074) | -6153 (-7379 to -4925) |
| C_location - cv | -3284 (-3818 to -2746) | -7646 (-8875 to -6369) |
| E_fairway - cv | -3139 (-3658 to -2610) | -7163 (-8413 to -5933) |
| G_wind - cv | -3135 (-3656 to -2606) | -7149 (-8400 to -5919) |
| H_wind_current - cv | -3132 (-3651 to -2606) | -7158 (-8411 to -5922) |
| C_location - A_motion | -697 (-786 to -614) | -1493 (-1690 to -1307) |
| E_fairway - A_motion | -552 (-609 to -493) | -1010 (-1135 to -888) |
| G_wind - A_motion | -549 (-606 to -491) | -996 (-1122 to -872) |
| H_wind_current - A_motion | -545 (-602 to -487) | -1005 (-1135 to -881) |
| G_wind - E_fairway | +3 (+1 to +5) | +14 (+4 to +24) |
| H_wind_current - E_fairway | +7 (+2 to +12) | +5 (-13 to +22) |

Paired error differences at earlier horizons (m, 95% CI, vessel bootstrap):

| comparison | Δerr@5 | Δerr@10 | Δerr@20 | Δerr@30 | Δerr@45 |
|---|---|---|---|---|---|
| A_motion - cv | -82 (-97 to -66) | -320 (-382 to -258) | -1166 (-1392 to -933) | -2316 (-2790 to -1839) | -4256 (-5118 to -3392) |
| C_location - cv | -110 (-130 to -90) | -432 (-506 to -357) | -1526 (-1777 to -1271) | -2992 (-3492 to -2480) | -5396 (-6295 to -4484) |
| E_fairway - cv | -129 (-147 to -110) | -468 (-535 to -396) | -1529 (-1772 to -1277) | -2883 (-3363 to -2393) | -5113 (-5963 to -4239) |
| G_wind - cv | -130 (-148 to -110) | -467 (-534 to -395) | -1527 (-1769 to -1274) | -2884 (-3360 to -2394) | -5108 (-5959 to -4238) |
| H_wind_current - cv | -128 (-147 to -109) | -465 (-531 to -394) | -1519 (-1761 to -1267) | -2879 (-3356 to -2391) | -5097 (-5949 to -4228) |
| C_location - A_motion | -28 (-33 to -23) | -112 (-130 to -95) | -360 (-407 to -317) | -675 (-763 to -589) | -1140 (-1283 to -997) |
| E_fairway - A_motion | -47 (-52 to -42) | -148 (-160 to -134) | -364 (-393 to -331) | -567 (-620 to -510) | -857 (-956 to -758) |
| G_wind - A_motion | -48 (-53 to -43) | -146 (-159 to -133) | -361 (-390 to -328) | -567 (-619 to -510) | -852 (-950 to -753) |
| H_wind_current - A_motion | -47 (-51 to -42) | -145 (-157 to -131) | -354 (-382 to -321) | -562 (-615 to -504) | -840 (-938 to -742) |
| G_wind - E_fairway | -1 (-1 to -0) | +1 (+0 to +2) | +3 (+0 to +5) | -1 (-6 to +4) | +5 (-1 to +10) |
| H_wind_current - E_fairway | +0 (-0 to +1) | +3 (+1 to +5) | +10 (+7 to +14) | +4 (+0 to +9) | +16 (+7 to +25) |

Mean FDE@60 min (m) by past turn rate (°/min):

| turn_bin | n | cv | A_motion | C_location | E_fairway | G_wind | H_wind_current |
|---|---|---|---|---|---|---|---|
| 0–0.5 | 76465 | 7770 | 5525 | 3726 | 4041 | 4047 | 4026 |
| 0.5–1 | 28926 | 10701 | 5893 | 4123 | 4518 | 4533 | 4510 |
| 1–2 | 33336 | 12558 | 6492 | 4597 | 5159 | 5169 | 5150 |
| 2–5 | 50336 | 14592 | 6311 | 4529 | 5271 | 5283 | 5288 |
| 5–10 | 30965 | 13263 | 5647 | 4485 | 5134 | 5156 | 5166 |
| 10–inf | 50097 | 13710 | 3802 | 3291 | 3663 | 3690 | 3686 |

Mean FDE@60 min (m) by ship group:

| ship_group | n | cv | A_motion | C_location | E_fairway | G_wind | H_wind_current |
|---|---|---|---|---|---|---|---|
| unknown | 270125 | 11677 | 5525 | 4032 | 4515 | 4529 | 4519 |

ΔFDE@60 min (m) for vessels NOT seen in training vs vessels seen in training:

| comparison | unseen_vessels (246 vessels) | seen_vessels (700 vessels) |
|---|---|---|
| C_location - A_motion | -1165 (-1347 to -996) | -1541 (-1752 to -1336) |
| E_fairway - A_motion | -990 (-1133 to -867) | -1013 (-1151 to -881) |
| G_wind - A_motion | -979 (-1123 to -855) | -998 (-1138 to -865) |
| H_wind_current - A_motion | -997 (-1141 to -871) | -1007 (-1145 to -874) |
| A_motion - cv | -625 (-885 to -363) | -6968 (-8149 to -5587) |
