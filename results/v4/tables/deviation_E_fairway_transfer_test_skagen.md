# Deviation screening (E_fairway; transfer_test_skagen; alpha 0.05)

376,524 train / 31,597 calibration / 99,819 evaluated windows (1321 vessels), anchor speed >= 5.0 kn. Deviations start 10 min into the forecast. First flag = first horizon with p <= 0.05 / 7; per-horizon columns use p <= 0.05.

| deviation | detector | false alarms, first flag | detected, first flag | median delay (min) | detected at 20 min | detected at 60 min |
|---|---|---:|---:|---:|---:|---:|
| none | model_box | 0.011 | 0.009 | 0 | 0.047 | 0.048 |
| none | cv_distance | 0.015 | 0.013 | 0 | 0.054 | 0.057 |
| none | turn | 0.024 | 0.022 | 5 | 0.047 | 0.053 |
| none | speed | 0.019 | 0.016 | 0 | 0.052 | 0.052 |
| turn_15 | model_box | 0.011 | 0.011 | 0 | 0.173 | 0.156 |
| turn_15 | cv_distance | 0.015 | 0.013 | 0 | 0.057 | 0.063 |
| turn_15 | turn | 0.024 | 0.019 | 5 | 0.049 | 0.050 |
| turn_15 | speed | 0.019 | 0.016 | 0 | 0.052 | 0.052 |
| turn_30 | model_box | 0.011 | 0.036 | 20 | 0.404 | 0.386 |
| turn_30 | cv_distance | 0.015 | 0.012 | 0 | 0.066 | 0.081 |
| turn_30 | turn | 0.024 | 0.017 | 5 | 0.054 | 0.047 |
| turn_30 | speed | 0.019 | 0.016 | 0 | 0.052 | 0.052 |
| turn_60 | model_box | 0.011 | 0.131 | 10 | 0.563 | 0.560 |
| turn_60 | cv_distance | 0.015 | 0.013 | 0 | 0.100 | 0.204 |
| turn_60 | turn | 0.024 | 0.021 | 5 | 0.070 | 0.055 |
| turn_60 | speed | 0.019 | 0.016 | 0 | 0.052 | 0.052 |
| turn_90 | model_box | 0.011 | 0.204 | 10 | 0.611 | 0.622 |
| turn_90 | cv_distance | 0.015 | 0.017 | 10 | 0.149 | 0.506 |
| turn_90 | turn | 0.024 | 0.031 | 10 | 0.121 | 0.077 |
| turn_90 | speed | 0.019 | 0.016 | 0 | 0.052 | 0.052 |
| stop | model_box | 0.011 | 0.239 | 10 | 0.628 | 0.609 |
| stop | cv_distance | 0.015 | 0.007 | 0 | 0.087 | 0.167 |
| stop | turn | 0.024 | 0.009 | 0 | 0.027 | 0.007 |
| stop | speed | 0.019 | 0.034 | 5 | 0.793 | 0.397 |
| slow_50pct | model_box | 0.011 | 0.056 | 10 | 0.488 | 0.461 |
| slow_50pct | cv_distance | 0.015 | 0.009 | 0 | 0.050 | 0.046 |
| slow_50pct | turn | 0.024 | 0.020 | 5 | 0.043 | 0.047 |
| slow_50pct | speed | 0.019 | 0.017 | 0 | 0.117 | 0.059 |
| slow_75pct | model_box | 0.011 | 0.015 | 5 | 0.223 | 0.190 |
| slow_75pct | cv_distance | 0.015 | 0.011 | 0 | 0.050 | 0.050 |
| slow_75pct | turn | 0.024 | 0.021 | 5 | 0.045 | 0.051 |
| slow_75pct | speed | 0.019 | 0.016 | 0 | 0.056 | 0.052 |
| fast_125pct | model_box | 0.011 | 0.011 | 0 | 0.225 | 0.185 |
| fast_125pct | cv_distance | 0.015 | 0.014 | 0 | 0.062 | 0.069 |
| fast_125pct | turn | 0.024 | 0.023 | 5 | 0.049 | 0.055 |
| fast_125pct | speed | 0.019 | 0.018 | 0 | 0.057 | 0.056 |
| fast_150pct | model_box | 0.011 | 0.046 | 10 | 0.544 | 0.503 |
| fast_150pct | cv_distance | 0.015 | 0.016 | 5 | 0.075 | 0.090 |
| fast_150pct | turn | 0.024 | 0.023 | 5 | 0.050 | 0.057 |
| fast_150pct | speed | 0.019 | 0.022 | 0 | 0.152 | 0.081 |
| jump_200m | model_box | 0.011 | 0.010 | 0 | 0.077 | 0.065 |
| jump_200m | cv_distance | 0.015 | 0.013 | 0 | 0.054 | 0.057 |
| jump_200m | turn | 0.024 | 0.026 | 5 | 0.063 | 0.054 |
| jump_200m | speed | 0.019 | 0.017 | 0 | 0.061 | 0.053 |
| jump_500m | model_box | 0.011 | 0.026 | 0 | 0.464 | 0.390 |
| jump_500m | cv_distance | 0.015 | 0.013 | 0 | 0.055 | 0.057 |
| jump_500m | turn | 0.024 | 0.062 | 0 | 0.228 | 0.070 |
| jump_500m | speed | 0.019 | 0.294 | 0 | 0.618 | 0.470 |
| jump_1000m | model_box | 0.011 | 0.257 | 0 | 0.715 | 0.674 |
| jump_1000m | cv_distance | 0.015 | 0.013 | 0 | 0.059 | 0.057 |
| jump_1000m | turn | 0.024 | 0.093 | 0 | 0.327 | 0.085 |
| jump_1000m | speed | 0.019 | 0.871 | 0 | 0.973 | 0.938 |

Paired detection gap at 20 min, model minus each rule (percentage points, 95% CI, vessel bootstrap):

| deviation | cv_distance | turn | speed |
|---|---:|---:|---:|
| none | -0.7 (-3.0 to +1.1) | +0.0 (-2.1 to +1.5) | -0.5 (-3.1 to +1.4) |
| turn_15 | +11.6 (+8.6 to +13.8) | +12.4 (+9.7 to +14.5) | +12.0 (+8.5 to +14.6) |
| turn_30 | +33.8 (+29.6 to +37.1) | +35.0 (+31.1 to +38.2) | +35.2 (+30.6 to +38.8) |
| turn_60 | +46.3 (+41.5 to +50.3) | +49.3 (+44.7 to +53.1) | +51.1 (+45.9 to +55.3) |
| turn_90 | +46.2 (+41.4 to +50.4) | +49.0 (+44.2 to +53.0) | +55.9 (+50.5 to +60.2) |
| stop | +54.1 (+48.7 to +58.5) | +60.1 (+56.1 to +63.5) | -16.5 (-20.4 to -13.1) |
| slow_50pct | +43.8 (+39.1 to +47.6) | +44.5 (+40.2 to +47.9) | +37.1 (+31.8 to +41.5) |
| slow_75pct | +17.3 (+14.0 to +19.8) | +17.7 (+14.7 to +20.0) | +16.6 (+12.9 to +19.6) |
| fast_125pct | +16.3 (+13.1 to +18.8) | +17.5 (+14.6 to +20.0) | +16.7 (+13.0 to +19.6) |
| fast_150pct | +46.9 (+42.2 to +50.8) | +49.4 (+44.7 to +53.1) | +39.2 (+33.9 to +43.6) |
| jump_200m | +2.3 (-0.2 to +4.1) | +1.5 (-0.9 to +3.2) | +1.6 (-1.3 to +3.7) |
| jump_500m | +40.8 (+36.6 to +44.3) | +23.6 (+19.8 to +26.7) | -15.4 (-18.7 to -12.6) |
| jump_1000m | +65.5 (+60.4 to +69.6) | +38.8 (+34.5 to +42.3) | -25.8 (-28.7 to -23.3) |
