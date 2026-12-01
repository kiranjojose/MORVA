# Deviation screening (E_fairway; test; alpha 0.05)

376,524 train / 68,222 calibration / 205,702 evaluated windows (927 vessels), anchor speed >= 5.0 kn. Deviations start 10 min into the forecast. First flag = first horizon with p <= 0.05 / 7; per-horizon columns use p <= 0.05.

| deviation | detector | false alarms, first flag | detected, first flag | median delay (min) | detected at 20 min | detected at 60 min |
|---|---|---:|---:|---:|---:|---:|
| none | model_box | 0.018 | 0.016 | 5 | 0.048 | 0.050 |
| none | cv_distance | 0.016 | 0.014 | 5 | 0.047 | 0.049 |
| none | turn | 0.032 | 0.027 | 10 | 0.049 | 0.053 |
| none | speed | 0.017 | 0.014 | 0 | 0.048 | 0.046 |
| turn_15 | model_box | 0.018 | 0.052 | 10 | 0.146 | 0.160 |
| turn_15 | cv_distance | 0.016 | 0.014 | 5 | 0.047 | 0.049 |
| turn_15 | turn | 0.032 | 0.013 | 0 | 0.034 | 0.016 |
| turn_15 | speed | 0.017 | 0.014 | 0 | 0.048 | 0.046 |
| turn_30 | model_box | 0.018 | 0.084 | 10 | 0.255 | 0.257 |
| turn_30 | cv_distance | 0.016 | 0.015 | 5 | 0.048 | 0.048 |
| turn_30 | turn | 0.032 | 0.012 | 0 | 0.029 | 0.015 |
| turn_30 | speed | 0.017 | 0.014 | 0 | 0.048 | 0.046 |
| turn_60 | model_box | 0.018 | 0.138 | 10 | 0.360 | 0.362 |
| turn_60 | cv_distance | 0.016 | 0.016 | 5 | 0.047 | 0.046 |
| turn_60 | turn | 0.032 | 0.010 | 0 | 0.025 | 0.008 |
| turn_60 | speed | 0.017 | 0.014 | 0 | 0.048 | 0.046 |
| turn_90 | model_box | 0.018 | 0.166 | 10 | 0.395 | 0.407 |
| turn_90 | cv_distance | 0.016 | 0.019 | 10 | 0.046 | 0.045 |
| turn_90 | turn | 0.032 | 0.011 | 0 | 0.030 | 0.010 |
| turn_90 | speed | 0.017 | 0.014 | 0 | 0.048 | 0.046 |
| stop | model_box | 0.018 | 0.135 | 10 | 0.382 | 0.371 |
| stop | cv_distance | 0.016 | 0.007 | 0 | 0.039 | 0.036 |
| stop | turn | 0.032 | 0.009 | 0 | 0.018 | 0.002 |
| stop | speed | 0.017 | 0.018 | 5 | 0.069 | 0.051 |
| slow_50pct | model_box | 0.018 | 0.062 | 5 | 0.296 | 0.271 |
| slow_50pct | cv_distance | 0.016 | 0.009 | 0 | 0.037 | 0.031 |
| slow_50pct | turn | 0.032 | 0.027 | 10 | 0.048 | 0.052 |
| slow_50pct | speed | 0.017 | 0.015 | 0 | 0.050 | 0.047 |
| slow_75pct | model_box | 0.018 | 0.034 | 10 | 0.144 | 0.130 |
| slow_75pct | cv_distance | 0.016 | 0.012 | 0 | 0.040 | 0.040 |
| slow_75pct | turn | 0.032 | 0.027 | 10 | 0.049 | 0.053 |
| slow_75pct | speed | 0.017 | 0.014 | 0 | 0.048 | 0.046 |
| fast_125pct | model_box | 0.018 | 0.034 | 10 | 0.154 | 0.135 |
| fast_125pct | cv_distance | 0.016 | 0.018 | 5 | 0.056 | 0.057 |
| fast_125pct | turn | 0.032 | 0.027 | 10 | 0.050 | 0.053 |
| fast_125pct | speed | 0.017 | 0.016 | 0 | 0.053 | 0.053 |
| fast_150pct | model_box | 0.018 | 0.062 | 5 | 0.329 | 0.292 |
| fast_150pct | cv_distance | 0.016 | 0.026 | 10 | 0.066 | 0.069 |
| fast_150pct | turn | 0.032 | 0.027 | 10 | 0.050 | 0.053 |
| fast_150pct | speed | 0.017 | 0.020 | 0 | 0.058 | 0.059 |
| jump_200m | model_box | 0.018 | 0.027 | 5 | 0.084 | 0.072 |
| jump_200m | cv_distance | 0.016 | 0.014 | 5 | 0.047 | 0.049 |
| jump_200m | turn | 0.032 | 0.027 | 10 | 0.050 | 0.053 |
| jump_200m | speed | 0.017 | 0.014 | 0 | 0.049 | 0.047 |
| jump_500m | model_box | 0.018 | 0.053 | 0 | 0.304 | 0.211 |
| jump_500m | cv_distance | 0.016 | 0.015 | 0 | 0.047 | 0.049 |
| jump_500m | turn | 0.032 | 0.030 | 10 | 0.055 | 0.053 |
| jump_500m | speed | 0.017 | 0.016 | 0 | 0.055 | 0.051 |
| jump_1000m | model_box | 0.018 | 0.206 | 0 | 0.516 | 0.432 |
| jump_1000m | cv_distance | 0.016 | 0.015 | 0 | 0.048 | 0.049 |
| jump_1000m | turn | 0.032 | 0.032 | 5 | 0.059 | 0.054 |
| jump_1000m | speed | 0.017 | 0.275 | 0 | 0.699 | 0.587 |

Paired detection gap at 20 min, model minus each rule (percentage points, 95% CI, vessel bootstrap):

| deviation | cv_distance | turn | speed |
|---|---:|---:|---:|
| none | +0.2 (-1.4 to +1.5) | -0.1 (-1.2 to +0.9) | +0.0 (-2.4 to +2.0) |
| turn_15 | +9.8 (+7.3 to +12.2) | +11.1 (+9.2 to +13.0) | +9.8 (+6.5 to +12.8) |
| turn_30 | +20.8 (+17.6 to +23.8) | +22.6 (+20.1 to +25.1) | +20.8 (+17.0 to +24.3) |
| turn_60 | +31.2 (+27.6 to +34.7) | +33.4 (+30.4 to +36.3) | +31.2 (+26.9 to +35.1) |
| turn_90 | +34.9 (+31.0 to +38.6) | +36.5 (+33.3 to +39.5) | +34.7 (+30.3 to +38.8) |
| stop | +34.3 (+30.5 to +37.6) | +36.4 (+33.7 to +38.9) | +31.3 (+26.7 to +35.3) |
| slow_50pct | +25.9 (+22.9 to +28.6) | +24.8 (+22.3 to +27.2) | +24.6 (+20.8 to +27.9) |
| slow_75pct | +10.4 (+8.3 to +12.4) | +9.5 (+7.9 to +11.2) | +9.6 (+6.7 to +12.3) |
| fast_125pct | +9.8 (+7.6 to +12.0) | +10.5 (+8.8 to +12.3) | +10.2 (+7.2 to +13.2) |
| fast_150pct | +26.3 (+23.1 to +29.2) | +27.9 (+25.3 to +30.5) | +27.1 (+23.1 to +30.8) |
| jump_200m | +3.8 (+1.7 to +5.7) | +3.4 (+2.1 to +4.8) | +3.5 (+0.7 to +6.0) |
| jump_500m | +25.7 (+22.6 to +28.4) | +24.9 (+22.5 to +27.2) | +24.9 (+21.0 to +28.2) |
| jump_1000m | +46.8 (+42.8 to +50.5) | +45.7 (+42.4 to +48.9) | -18.3 (-22.3 to -14.2) |
