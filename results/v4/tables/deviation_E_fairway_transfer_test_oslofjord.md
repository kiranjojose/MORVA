# Deviation screening (E_fairway; transfer_test_oslofjord; alpha 0.05)

376,524 train / 12,609 calibration / 34,474 evaluated windows (217 vessels), anchor speed >= 5.0 kn. Deviations start 10 min into the forecast. First flag = first horizon with p <= 0.05 / 7; per-horizon columns use p <= 0.05.

| deviation | detector | false alarms, first flag | detected, first flag | median delay (min) | detected at 20 min | detected at 60 min |
|---|---|---:|---:|---:|---:|---:|
| none | model_box | 0.019 | 0.013 | 5 | 0.054 | 0.049 |
| none | cv_distance | 0.016 | 0.015 | 0 | 0.058 | 0.057 |
| none | turn | 0.031 | 0.026 | 10 | 0.053 | 0.052 |
| none | speed | 0.018 | 0.015 | 0 | 0.061 | 0.069 |
| turn_15 | model_box | 0.019 | 0.015 | 5 | 0.056 | 0.056 |
| turn_15 | cv_distance | 0.016 | 0.015 | 0 | 0.060 | 0.054 |
| turn_15 | turn | 0.031 | 0.015 | 5 | 0.040 | 0.022 |
| turn_15 | speed | 0.018 | 0.015 | 0 | 0.061 | 0.069 |
| turn_30 | model_box | 0.019 | 0.018 | 5 | 0.086 | 0.068 |
| turn_30 | cv_distance | 0.016 | 0.015 | 0 | 0.065 | 0.046 |
| turn_30 | turn | 0.031 | 0.013 | 0 | 0.032 | 0.016 |
| turn_30 | speed | 0.018 | 0.015 | 0 | 0.061 | 0.069 |
| turn_60 | model_box | 0.019 | 0.024 | 10 | 0.131 | 0.112 |
| turn_60 | cv_distance | 0.016 | 0.017 | 0 | 0.075 | 0.053 |
| turn_60 | turn | 0.031 | 0.012 | 0 | 0.034 | 0.016 |
| turn_60 | speed | 0.018 | 0.015 | 0 | 0.061 | 0.069 |
| turn_90 | model_box | 0.019 | 0.026 | 10 | 0.147 | 0.133 |
| turn_90 | cv_distance | 0.016 | 0.026 | 35 | 0.079 | 0.096 |
| turn_90 | turn | 0.031 | 0.012 | 0 | 0.035 | 0.012 |
| turn_90 | speed | 0.018 | 0.015 | 0 | 0.061 | 0.069 |
| stop | model_box | 0.019 | 0.018 | 5 | 0.153 | 0.102 |
| stop | cv_distance | 0.016 | 0.013 | 0 | 0.043 | 0.026 |
| stop | turn | 0.031 | 0.010 | 0 | 0.023 | 0.002 |
| stop | speed | 0.018 | 0.016 | 0 | 0.201 | 0.161 |
| slow_50pct | model_box | 0.019 | 0.018 | 5 | 0.107 | 0.068 |
| slow_50pct | cv_distance | 0.016 | 0.013 | 0 | 0.045 | 0.022 |
| slow_50pct | turn | 0.031 | 0.025 | 10 | 0.052 | 0.051 |
| slow_50pct | speed | 0.018 | 0.014 | 0 | 0.062 | 0.064 |
| slow_75pct | model_box | 0.019 | 0.014 | 5 | 0.062 | 0.052 |
| slow_75pct | cv_distance | 0.016 | 0.014 | 0 | 0.049 | 0.027 |
| slow_75pct | turn | 0.031 | 0.025 | 10 | 0.053 | 0.052 |
| slow_75pct | speed | 0.018 | 0.014 | 0 | 0.059 | 0.063 |
| fast_125pct | model_box | 0.019 | 0.017 | 5 | 0.074 | 0.066 |
| fast_125pct | cv_distance | 0.016 | 0.017 | 0 | 0.070 | 0.098 |
| fast_125pct | turn | 0.031 | 0.026 | 10 | 0.054 | 0.052 |
| fast_125pct | speed | 0.018 | 0.022 | 0 | 0.063 | 0.074 |
| fast_150pct | model_box | 0.019 | 0.023 | 5 | 0.129 | 0.090 |
| fast_150pct | cv_distance | 0.016 | 0.021 | 5 | 0.085 | 0.125 |
| fast_150pct | turn | 0.031 | 0.026 | 10 | 0.054 | 0.052 |
| fast_150pct | speed | 0.018 | 0.029 | 0 | 0.074 | 0.096 |
| jump_200m | model_box | 0.019 | 0.015 | 5 | 0.059 | 0.053 |
| jump_200m | cv_distance | 0.016 | 0.015 | 0 | 0.059 | 0.056 |
| jump_200m | turn | 0.031 | 0.026 | 10 | 0.056 | 0.052 |
| jump_200m | speed | 0.018 | 0.016 | 0 | 0.062 | 0.070 |
| jump_500m | model_box | 0.019 | 0.020 | 0 | 0.098 | 0.065 |
| jump_500m | cv_distance | 0.016 | 0.015 | 0 | 0.061 | 0.057 |
| jump_500m | turn | 0.031 | 0.029 | 5 | 0.062 | 0.052 |
| jump_500m | speed | 0.018 | 0.020 | 0 | 0.291 | 0.275 |
| jump_1000m | model_box | 0.019 | 0.035 | 0 | 0.243 | 0.146 |
| jump_1000m | cv_distance | 0.016 | 0.015 | 0 | 0.067 | 0.058 |
| jump_1000m | turn | 0.031 | 0.029 | 5 | 0.066 | 0.052 |
| jump_1000m | speed | 0.018 | 0.699 | 0 | 0.895 | 0.890 |

Paired detection gap at 20 min, model minus each rule (percentage points, 95% CI, vessel bootstrap):

| deviation | cv_distance | turn | speed |
|---|---:|---:|---:|
| none | -0.4 (-4.1 to +2.7) | +0.1 (-4.1 to +3.8) | -0.6 (-3.6 to +2.1) |
| turn_15 | -0.4 (-4.0 to +2.8) | +1.6 (-2.3 to +5.2) | -0.5 (-3.5 to +2.4) |
| turn_30 | +2.1 (-1.5 to +5.1) | +5.4 (+1.7 to +8.9) | +2.5 (-0.7 to +5.4) |
| turn_60 | +5.5 (+1.9 to +8.8) | +9.6 (+5.5 to +13.4) | +7.0 (+3.4 to +10.0) |
| turn_90 | +6.8 (+3.0 to +10.2) | +11.1 (+7.1 to +14.9) | +8.6 (+4.8 to +11.8) |
| stop | +10.9 (+7.2 to +14.3) | +13.0 (+9.6 to +16.2) | -4.9 (-11.2 to +1.1) |
| slow_50pct | +6.2 (+2.8 to +9.2) | +5.5 (+1.7 to +9.1) | +4.5 (+1.4 to +7.3) |
| slow_75pct | +1.3 (-2.2 to +4.2) | +0.9 (-2.9 to +4.4) | +0.3 (-2.4 to +2.7) |
| fast_125pct | +0.4 (-3.1 to +3.5) | +2.0 (-2.2 to +5.8) | +1.0 (-2.3 to +3.9) |
| fast_150pct | +4.4 (+0.6 to +7.8) | +7.5 (+3.1 to +11.7) | +5.5 (+1.5 to +8.8) |
| jump_200m | -0.0 (-3.8 to +3.1) | +0.2 (-4.1 to +4.0) | -0.3 (-3.3 to +2.5) |
| jump_500m | +3.7 (-0.2 to +7.1) | +3.5 (-1.0 to +7.8) | -19.3 (-23.1 to -15.8) |
| jump_1000m | +17.6 (+12.1 to +22.4) | +17.7 (+11.6 to +23.4) | -65.2 (-70.6 to -60.1) |
