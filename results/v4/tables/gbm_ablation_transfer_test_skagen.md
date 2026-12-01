# Residual GBM context ablation (transfer_test, skagen; 376,524 train windows)

| model | ADE m (95% CI) | FDE@60 m (95% CI) | err@5 | err@10 | err@20 | err@30 | err@45 |
|---|---|---|---|---|---|---|---|
| cv | 1929 (1654–2256) | 4793 (4178–5504) | 99 | 291 | 872 | 1652 | 3092 |
| A_motion | 1881 (1717–2063) | 4567 (4243–4935) | 93 | 288 | 878 | 1648 | 3013 |
| C_location | 4619 (4271–4985) | 9787 (9098–10547) | 161 | 608 | 2580 | 4429 | 7545 |
| E_fairway | 1578 (1432–1749) | 3873 (3590–4188) | 89 | 259 | 766 | 1379 | 2502 |
| G_wind | 1576 (1431–1747) | 3888 (3602–4201) | 89 | 258 | 766 | 1377 | 2490 |
| H_wind_current | 1581 (1435–1750) | 3896 (3613–4206) | 89 | 259 | 767 | 1378 | 2499 |

Paired differences on identical windows (m, negative = first model better), vessel bootstrap:

| comparison | ΔADE | ΔFDE |
|---|---|---|
| A_motion - cv | -48 (-232 to +90) | -226 (-738 to +169) |
| C_location - cv | +2691 (+2311 to +3105) | +4994 (+4165 to +5835) |
| E_fairway - cv | -351 (-529 to -222) | -920 (-1407 to -553) |
| G_wind - cv | -352 (-530 to -224) | -905 (-1391 to -539) |
| H_wind_current - cv | -348 (-526 to -220) | -897 (-1381 to -533) |
| C_location - A_motion | +2739 (+2449 to +3076) | +5220 (+4669 to +5864) |
| E_fairway - A_motion | -303 (-355 to -261) | -694 (-815 to -597) |
| G_wind - A_motion | -304 (-356 to -263) | -680 (-800 to -582) |
| H_wind_current - A_motion | -300 (-353 to -259) | -671 (-792 to -573) |
| G_wind - E_fairway | -2 (-3 to -0) | +14 (+10 to +19) |
| H_wind_current - E_fairway | +3 (+1 to +4) | +23 (+16 to +30) |

Paired error differences at earlier horizons (m, 95% CI, vessel bootstrap):

| comparison | Δerr@5 | Δerr@10 | Δerr@20 | Δerr@30 | Δerr@45 |
|---|---|---|---|---|---|
| A_motion - cv | -6 (-8 to -5) | -4 (-8 to +1) | +5 (-37 to +42) | -4 (-135 to +97) | -79 (-397 to +159) |
| C_location - cv | +61 (+55 to +69) | +316 (+286 to +352) | +1708 (+1524 to +1926) | +2777 (+2423 to +3176) | +4453 (+3812 to +5154) |
| E_fairway - cv | -11 (-14 to -8) | -32 (-41 to -24) | -106 (-150 to -69) | -273 (-403 to -175) | -590 (-901 to -372) |
| G_wind - cv | -11 (-13 to -8) | -33 (-42 to -25) | -106 (-150 to -69) | -275 (-407 to -178) | -602 (-912 to -386) |
| H_wind_current - cv | -10 (-13 to -8) | -32 (-41 to -24) | -105 (-149 to -69) | -274 (-404 to -176) | -592 (-903 to -375) |
| C_location - A_motion | +68 (+61 to +75) | +320 (+289 to +354) | +1703 (+1534 to +1903) | +2782 (+2486 to +3136) | +4532 (+4043 to +5096) |
| E_fairway - A_motion | -4 (-7 to -3) | -29 (-37 to -21) | -112 (-137 to -91) | -268 (-316 to -228) | -511 (-600 to -442) |
| G_wind - A_motion | -4 (-6 to -3) | -29 (-38 to -22) | -111 (-137 to -91) | -271 (-319 to -231) | -523 (-611 to -453) |
| H_wind_current - A_motion | -4 (-6 to -2) | -29 (-37 to -21) | -111 (-137 to -90) | -269 (-317 to -231) | -514 (-601 to -443) |
| G_wind - E_fairway | +0 (-0 to +0) | -1 (-1 to -0) | +0 (-1 to +1) | -3 (-4 to -1) | -12 (-15 to -9) |
| H_wind_current - E_fairway | +0 (+0 to +1) | -0 (-1 to +0) | +1 (-0 to +2) | -1 (-4 to +1) | -2 (-6 to +1) |

Mean FDE@60 min (m) by past turn rate (°/min):

| turn_bin | n | cv | A_motion | C_location | E_fairway | G_wind | H_wind_current |
|---|---|---|---|---|---|---|---|
| 0–0.5 | 92534 | 3614 | 3849 | 10724 | 3252 | 3273 | 3277 |
| 0.5–1 | 16768 | 4868 | 4891 | 8907 | 4021 | 4036 | 4044 |
| 1–2 | 12212 | 6193 | 6046 | 9109 | 4816 | 4820 | 4837 |
| 2–5 | 11806 | 7748 | 6999 | 9527 | 5648 | 5642 | 5675 |
| 5–10 | 6605 | 8555 | 6288 | 6924 | 5926 | 5924 | 5952 |
| 10–inf | 9048 | 8211 | 4884 | 5176 | 4863 | 4863 | 4862 |

Mean FDE@60 min (m) by ship group:

| ship_group | n | cv | A_motion | C_location | E_fairway | G_wind | H_wind_current |
|---|---|---|---|---|---|---|---|
| other | 61177 | 3265 | 3064 | 4731 | 2863 | 2871 | 2874 |
| cargo | 47070 | 4116 | 5046 | 14528 | 3817 | 3830 | 3844 |
| tanker | 22876 | 4764 | 5329 | 15074 | 4421 | 4451 | 4469 |
| service | 12771 | 12184 | 6611 | 6108 | 6597 | 6609 | 6633 |
| passenger | 4179 | 12069 | 10656 | 12111 | 7922 | 7974 | 7888 |
| unknown | 900 | 6060 | 5043 | 12535 | 4122 | 4090 | 4141 |

ΔFDE@60 min (m) for vessels NOT seen in training vs vessels seen in training:

| comparison | unseen_vessels (1212 vessels) | seen_vessels (121 vessels) |
|---|---|---|
| C_location - A_motion | +4979 (+4442 to +5648) | +8540 (+7651 to +9439) |
| E_fairway - A_motion | -681 (-808 to -578) | -870 (-1018 to -750) |
| G_wind - A_motion | -668 (-792 to -566) | -840 (-984 to -722) |
| H_wind_current - A_motion | -659 (-788 to -559) | -832 (-988 to -708) |
| A_motion - cv | -269 (-809 to +136) | +366 (+70 to +601) |
