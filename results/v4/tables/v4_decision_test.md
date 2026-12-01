# V4 decision (test)

Runs: `20261201T191031Z_gbm_transfer_test_oslofjord`, `20261201T192151Z_gbm_transfer_test_skagen`, `20261201T192821Z_intervals_E_fairway_test`, `20261201T192821Z_intervals_E_fairway_transfer_test_oslofjord_localcal`, `20261201T192821Z_intervals_E_fairway_transfer_test_skagen_localcal`, `20261201T195632Z_deviation_E_fairway_test`, `20261201T162739Z_gbm_test`

| Hypothesis | Outcome |
|---|---|
| V4-H1 | **supported** |
| V4-H2 | **supported** |
| V4-H3 | **supported** |
| V4-H4 | **supported** |
| V4-H5 | **supported** |

## V4-H1

| Check | Value | Pass |
|---|---|---|
| oslofjord: E_fairway - A_motion at 20 min, 95% CI upper < 0 | −310 m (−394 to −233) | yes |
| oslofjord: E_fairway - A_motion at 60 min, 95% CI upper < 0 | −951 m (−1,226 to −723) | yes |
| skagen: E_fairway - A_motion at 20 min, 95% CI upper < 0 | −112 m (−137 to −91) | yes |
| skagen: E_fairway - A_motion at 60 min, 95% CI upper < 0 | −694 m (−815 to −597) | yes |

## V4-H2

| Check | Value | Pass |
|---|---|---|
| oslofjord: C_location - A_motion at 20 min, 95% CI lower > 0 | +574 m (+455 to +726) | yes |
| oslofjord: C_location - A_motion at 60 min, 95% CI lower > 0 | +1,058 m (+705 to +1,484) | yes |
| skagen: C_location - A_motion at 20 min, 95% CI lower > 0 | +1,703 m (+1,534 to +1,903) | yes |
| skagen: C_location - A_motion at 60 min, 95% CI lower > 0 | +5,220 m (+4,669 to +5,864) | yes |

## V4-H3

| Check | Value | Pass |
|---|---|---|
| home: 80% box at 20 min within ±3 points | 80.4% (nominal 80%) | yes |
| home: 80% box at 60 min within ±3 points | 80.1% (nominal 80%) | yes |
| home: 90% box at 20 min within ±3 points | 90.1% (nominal 90%) | yes |
| home: 90% box at 60 min within ±3 points | 89.9% (nominal 90%) | yes |
| oslofjord: 80% box at 20 min within ±3 points | 79.9% (nominal 80%) | yes |
| oslofjord: 80% box at 60 min within ±3 points | 79.6% (nominal 80%) | yes |
| oslofjord: 90% box at 20 min within ±3 points | 90.0% (nominal 90%) | yes |
| oslofjord: 90% box at 60 min within ±3 points | 89.3% (nominal 90%) | yes |
| skagen: 80% box at 20 min within ±3 points | 79.7% (nominal 80%) | yes |
| skagen: 80% box at 60 min within ±3 points | 78.5% (nominal 80%) | yes |
| skagen: 90% box at 20 min within ±3 points | 89.6% (nominal 90%) | yes |
| skagen: 90% box at 60 min within ±3 points | 88.7% (nominal 90%) | yes |

## V4-H4

| Check | Value | Pass |
|---|---|---|
| turn_30: model − cv_distance detection at 20 min, 95% CI lower > 0 | +20.8 points (+17.6 to +23.8) | yes |
| turn_30: model − turn detection at 20 min, 95% CI lower > 0 | +22.6 points (+20.1 to +25.1) | yes |
| turn_30: model − speed detection at 20 min, 95% CI lower > 0 | +20.8 points (+17.0 to +24.3) | yes |
| turn_60: model − cv_distance detection at 20 min, 95% CI lower > 0 | +31.2 points (+27.6 to +34.7) | yes |
| turn_60: model − turn detection at 20 min, 95% CI lower > 0 | +33.4 points (+30.4 to +36.3) | yes |
| turn_60: model − speed detection at 20 min, 95% CI lower > 0 | +31.2 points (+26.9 to +35.1) | yes |
| turn_90: model − cv_distance detection at 20 min, 95% CI lower > 0 | +34.9 points (+31.0 to +38.6) | yes |
| turn_90: model − turn detection at 20 min, 95% CI lower > 0 | +36.5 points (+33.3 to +39.5) | yes |
| turn_90: model − speed detection at 20 min, 95% CI lower > 0 | +34.7 points (+30.3 to +38.8) | yes |
| stop: model − cv_distance detection at 20 min, 95% CI lower > 0 | +34.3 points (+30.5 to +37.6) | yes |
| stop: model − turn detection at 20 min, 95% CI lower > 0 | +36.4 points (+33.7 to +38.9) | yes |
| stop: model − speed detection at 20 min, 95% CI lower > 0 | +31.3 points (+26.7 to +35.3) | yes |
| slow_50pct: model − cv_distance detection at 20 min, 95% CI lower > 0 | +25.9 points (+22.9 to +28.6) | yes |
| slow_50pct: model − turn detection at 20 min, 95% CI lower > 0 | +24.8 points (+22.3 to +27.2) | yes |
| slow_50pct: model − speed detection at 20 min, 95% CI lower > 0 | +24.6 points (+20.8 to +27.9) | yes |
| fast_150pct: model − cv_distance detection at 20 min, 95% CI lower > 0 | +26.3 points (+23.1 to +29.2) | yes |
| fast_150pct: model − turn detection at 20 min, 95% CI lower > 0 | +27.9 points (+25.3 to +30.5) | yes |
| fast_150pct: model − speed detection at 20 min, 95% CI lower > 0 | +27.1 points (+23.1 to +30.8) | yes |
| control: model false alarms at 20 min within 4%–6% | 4.8% | yes |

## V4-H5

| Check | Value | Pass |
|---|---|---|
| home: H_wind_current − E_fairway at 60 min, 95% CI inside ±150 m | +5 m (−13 to +22) | yes |
