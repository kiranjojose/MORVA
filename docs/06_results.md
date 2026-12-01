# 06 — Results

This file has three parts. **V1** (below) reports validation results from 1–3 October 2026 and the single V1 test run
on 4–6 October; sources are under `results/tables/`. **V2** reports the fairway-context study with two independent
waterways, validated on 1–6 October and tested once on 7–15 October; sources are under `results/v2/tables/`. **V3** (at
the end) reports 60-minute forecasts, transfer to two US waterways and calibrated prediction boxes, validated on 7–15
October and tested once on 16–29 October; sources are under `results/v3/tables/`. All three test periods are closed to
further model development.

## E2: Kinematic baselines (62,982 windows, 692 vessels)
| Model | ADE (m) | FDE@20 min (m) |
|---|---|---|
| Persistence | 2,899 | 5,413 |
| Constant velocity (CV) | **640** | **1,574** |
| CTRV | 837 | 2,042 |
| Damped CTRV (τ tuned on train) | 643 | 1,578 |

Extrapolating the current turn rate makes predictions worse (+468 m FDE vs CV). Turns in this area rarely persist
over 20 minutes.

## E3/E4: Learned residual model and context ablation
| Model | Features | FDE@20 min (m) | vs CV |
|---|---|---|---|
| A | motion | 1,273 | −19% |
| B | + vessel (type group, length, beam, draught) | 1,131 | −28% |
| C | + location (position, course) | 864 | −45% |
| D | all | **827** | **−47%** |

Stable across seeds 0–2 (sd ≤ 5.3 m).

## Generalisation: vessel-held-out evaluation
Training without any validation vessel (109,866 train windows), compared with a random training subset of the same size:

| FDE@20 min (m) | Full training | Same-size random subset | **Vessel-held-out** |
|---|---|---|---|
| CV | 1,574 | 1,574 | 1,574 |
| A motion | 1,272 | 1,295 | 1,452 |
| B + vessel | 1,130 | 1,157 | 1,435 |
| C + location | 865 | 904 | 1,171 |
| D all | 823 | 861 | **1,163 (−26% vs CV)** |

- **Location context generalises to vessels never seen in training** (−281 m vs motion-only, 95% CI −312 to −252).
- **Vessel attributes do not measurably help new vessels** (−17 m, CI −35 to +1). Their gain in the standard setup comes
  from recognising known vessels.
- Cargo and tanker gains are unchanged under held-out (D: 553 / 642 m); passenger-vessel gains mostly disappear (944 →
  2,162 m). Ferry prediction relies on having seen the same route operator.

## E2–E4 by past-only manoeuvring regime (`results/tables/regimes_val.md`)
Regime shares (val): steady 52%, turning 23%, low-speed 16%, combined 7%, speed-changing 2%.

| FDE@20 min (m) | Low-speed | Steady | Turning | Speed-changing | Combined |
|---|---|---|---|---|---|
| CV | 1,587 | 1,190 | 1,836 | 2,734 | 3,104 |
| CTRV | 1,788 | 1,301 | **3,257** | 2,971 | 3,800 |
| A motion | 1,072 | 1,105 | 1,501 | 2,028 | 1,959 |
| D all | 871 | 656 | 927 | 1,449 | 1,448 |

- **V1-H1 direction:** motion-only learning helps most outside steady transit (A − CV: steady −85 m; combined −1,145 m).
- **Location (C − A)** improves every regime (−170 to −511 m), largest when turning. Holds in **50/50** regime ×
  threshold-sensitivity cells (95% CI excluding zero).
- **Vessel-held-out:** location still helps strongly for steady (−358 m) and turning (−362 m), less for combined
  (−135 m), and **not at low speed** (+24 m, CI 0 to +48). Harbour and low-speed behaviour seems to be vessel- or
  route-specific. Vessel attributes help little for unseen vessels and **hurt at low speed** (+66 m).

## RQ7/V1-H4: Spatially held-out evaluation (`results/tables/gbm_ablation_val_spatialheldout.md`)
Each validation window is predicted by a model trained without its longitude band (4 bands, 3 km buffer).

| FDE@20 min (m) | In-area (standard) | Vessel-held-out | **Spatially held-out** |
|---|---|---|---|
| CV | 1,574 | 1,574 | 1,574 |
| A motion | 1,272 | 1,452 | 1,477 |
| B + vessel | 1,130 | 1,435 | 1,452 |
| C + location (raw lat/lon) | 865 | 1,171 | **2,599** |
| D all | 823 | 1,163 | 1,922 |

- **Raw coordinates do not transfer to held-out longitude bands. They harm** (C − A = +1,122 m), because route corrections learned
  elsewhere are applied in the wrong place. The harm is largest in steady transit and at the edge bands.
- **Motion-only learning transfers** (−97 m vs CV); vessel attributes help when turning (−109 m) but not overall.
- So the strong in-area location gain is memorised geography, not transferable knowledge. This result motivated V2's
  evaluation of fairway-relative context.

---

# TEST RESULTS: single run after hypothesis freeze (4–6 Oct 2026; 57,068 windows)
Run 11 Oct 2026, 20:24–20:46 UTC, after the freeze commit `f8ded2d`. Every model trained on the train split only, exactly
as for validation. Sources: `results/tables/*_test*.md`, `results/tables/regimes_test.md`.

| FDE@20 min (m) | Home | Home: unseen vessels | Home: held-out longitude bands |
|---|---|---|---|
| CV | 1,554 | 1,554 | 1,554 |
| A motion | 1,267 | 1,429 | 1,465 |
| B + vessel | 1,128 | 1,367 | 1,442 |
| C + location | 863 | 1,165 | **2,592** |
| D all | **831 (−47%)** | 1,140 (−27%) | 1,918 (+23%) |

Kinematic baselines vs CV (ΔFDE): CTRV +467 m, damped CTRV +2 m, Kalman +0 m. Seeds 0–2: sd ≤ 3.6 m.
Validation and test agree to within ~25 m on every headline number.

## Hypothesis outcomes (test)
| | Frozen hypothesis | Evidence (ΔFDE@20, 95% CI, vessel bootstrap) | Outcome |
|---|---|---|---|
| V1-H1 | Motion-only learning beats CV; largest gain in non-steady regimes | A − CV −287 (−380 to −195); steady −88 vs turning −316, low-speed −485, speed-changing −756, combined −1,078 | **Supported** |
| V1-H2 | Vessel context helps beyond motion; more when turning or changing speed than in steady transit | B − A −138 (−176 to −103); turning −216 (−275 to −157) vs steady −75 (−107 to −48); speed-changing −119 (−191 to −45), CI overlaps steady | **Supported in-area** (turning clearly; speed-changing directionally). Shrinks for unseen vessels (−62, −84 to −41) and vanishes in held-out longitude bands (−23, −51 to +9) |
| V1-H3 | Geographic > vessel context in turning and combined | C − B turning −295 (−327 to −263); combined −132 (−188 to −75) | **Supported** (in-area) |
| V1-H4 | Geographic gain decreases in unseen areas but stays positive | spatial C − A **+1,127** (+1,031 to +1,229) | **Rejected**: the gain reverses |
| V1-H4b | Raw-coordinate context does not transfer; motion-only still beats CV (validation-informed) | spatial C − A +1,127; A − CV −89 (−137 to −39) | **Supported** |

Location context improves FDE in all 50 regime × threshold-sensitivity cells in-area (test), as on validation.

---

# V2: FAIRWAY CONTEXT AND INDEPENDENT WATERWAYS

Models are trained on the home area (19–30 Sep) only, with the same hyperparameters as V1. Bornholm and Skagen are
never used for training; their fairway maps come from their own AIS in the same training period. Feature sets:
E = motion + fairway (35 features), F = motion + vessel + fairway (39 features); see `docs/04_methods.md`, "V2".
Confidence intervals are paired, vessel-grouped bootstrap 95% intervals, as in V1.

Settings are labelled by the kind of evidence they provide:

- **Home: chronological test**: later days, same waters;
- **Home: unseen vessels**: every evaluated vessel removed from training;
- **Home: held-out longitude bands**: local spatial extrapolation within the home area (as in V1);
- **Independent waterway: Bornholm / Skagen**: transfer to separate geographic regions.

## Validation (1–6 Oct; seed 0)

| FDE@20 min (m) | Home | Home: held-out longitude bands | Independent waterway: Bornholm | Independent waterway: Skagen |
|---|---:|---:|---:|---:|
| CV | 1,563 | 1,563 | 583 | 877 |
| A motion | 1,271 | 1,466 | 584 | 856 |
| C + raw location | 861 | 2,552 | 1,778 | 1,335 |
| E + fairway | 795 | 1,028 | 474 | 766 |

These results informed the V2 hypotheses.

## Freeze, amendments and test access

| Step | Date (UTC) | Commit | Content |
|---|---|---|---|
| V2 hypotheses frozen | 21 Oct 06:15 | `da2ed78` | V2-H1 and V2-H2, validation-informed |
| Pre-test amendment 1 | 21 Oct | `3575154` | Explicit decision rules; V2-H2 rule strengthened; test configuration and commands pinned |
| Reporting code extended | 21 Oct | `9491f7d` | Regime report covers models A–F and the waterways; pinned code for the test run |
| Pre-test amendment 2 | 21 Oct | `e0437e9` | Regime-reporting change recorded; reason for the V2-H2 change; original rule kept as sensitivity analysis |
| Single test run | 21 Oct 20:51–22:05 | `e0437e9` | 13 prespecified commands, each run once, no reruns |

No V2 `test` or `transfer_test` model results were inspected before the test run.

**V2-H2 amendment.** Before test evaluation, the V2-H2 rule was strengthened from the original directional reading
("C does not reduce mean FDE@20", which an inconclusive result would satisfy) to requiring the lower bound of the
paired 95% CI for C − A to exceed zero in both waterways. The reason was that the original rule could be met without
evidence. The conclusion is unchanged under the original rule.

**Seed.** The hypotheses were decided on seed 0, the configuration seed fixed before the test run. Seeds 1 and 2 are
a sensitivity analysis only.

## TEST RESULTS: single run after the V2 freeze (7–15 Oct 2026)

Windows (vessels): home 167,533 (1,209); Bornholm 55,561 (904); Skagen 97,396 (1,011).

**Mean FDE@20 (m), seed 0**

| Model | Home: chronological test | Home: unseen vessels | Home: held-out longitude bands | Independent waterway: Bornholm | Independent waterway: Skagen |
|---|---:|---:|---:|---:|---:|
| CV | 1,566 | 1,566 | 1,566 | 569 | 846 |
| A motion | 1,292 | 1,462 | 1,483 | 585 | 844 |
| B + vessel | 1,152 | 1,419 | 1,458 | 592 | 822 |
| C + raw location | 872 | 1,205 | 2,572 | 1,816 | 1,320 |
| D all (raw location) | 851 | 1,186 | 1,954 | 2,026 | 1,183 |
| E + fairway | 802 | 1,010 | 1,031 | **459** | 749 |
| F all (fairway) | **768** | **1,003** | **1,030** | 470 | **740** |

**Median / 90th percentile FDE@20 (m), seed 0**

| Model | Home: chronological test | Home: unseen vessels | Home: held-out longitude bands | Independent waterway: Bornholm | Independent waterway: Skagen |
|---|---:|---:|---:|---:|---:|
| CV | 754 / 4,105 | 754 / 4,105 | 754 / 4,105 | 170 / 1,552 | 257 / 2,380 |
| A motion | 694 / 3,193 | 772 / 3,742 | 834 / 3,647 | 213 / 1,543 | 314 / 2,258 |
| C + raw location | 416 / 2,104 | 511 / 3,250 | 2,206 / 4,841 | 1,285 / 3,935 | 848 / 2,659 |
| E + fairway | 336 / 1,961 | 377 / 2,815 | 455 / 2,648 | 190 / 1,028 | 316 / 1,811 |
| F all (fairway) | 330 / 1,859 | 392 / 2,732 | 463 / 2,649 | 197 / 1,058 | 316 / 1,776 |

The waterways differ in intrinsic difficulty: CV error is much lower in Bornholm and Skagen, where most traffic is
straight transit. In relative terms E reduces mean FDE@20 against A by 38% at home, 22% in Bornholm and 11% in Skagen.
Error distributions are right-skewed (means well above medians). In the waterways, E mainly shortens the tail: the
Bornholm p90 falls from 1,543 m (A) to 1,028 m (E), while the median changes little. CV has the lowest Bornholm median
(170 m), so E's mean gain there comes from fewer large errors, not from typical windows.

## Hypothesis outcomes (test)

| | Frozen hypothesis and decision rule | Evidence (ΔFDE@20, 95% CI, vessel bootstrap) | Outcome |
|---|---|---|---|
| V2-H1 | E improves on A at home and in each waterway; CI upper bound < 0 in all three | home −490 (−523 to −457); Bornholm −127 (−157 to −106); Skagen −95 (−123 to −74) | **Supported** |
| V2-H2 | C is worse than A in both waterways (amended rule); CI lower bound > 0 in both | Bornholm +1,231 (+1,142 to +1,320); Skagen +476 (+429 to +528) | **Supported**; also supported under the original rule |

Validation and test paired differences agreed within 17 m for the three V2-H1 comparisons and within 37 m for the two
V2-H2 comparisons (Bornholm C − A: +1,194 validation, +1,231 test), without changing any hypothesis outcome.

## Robustness (prespecified)

| E − A, ΔFDE@20 (m, 95% CI) | Value |
|---|---|
| Home: unseen vessels | −453 (−476 to −427) |
| Independent waterway: Bornholm, evaluated vessels removed from training | −126 (−152 to −106) |
| Independent waterway: Skagen, evaluated vessels removed from training | −103 (−132 to −81) |
| Home: held-out longitude bands | −452 (−494 to −416) |

C − A in held-out longitude bands is +1,090 m (+1,004 to +1,185), reproducing V1-H4b on new days.

- **Seeds 0–2 (sensitivity):** A and E vary by at most 2 m in every setting. C is unstable in the waterways
  (Bornholm 1,816 / 1,816 / 2,218 m; Skagen 1,320 / 1,279 / 1,229 m). This is consistent with tree extrapolation
  outside the training coordinate range, but the seed results alone do not establish that mechanism.
- **Regimes** (primary regime analysis, `results/v2/tables/regimes_*test*.md`): E − A has a CI below 0 in every regime
  of every setting except Skagen low-speed, which showed no detectable difference (+9 m, CI −15 to +32). The largest
  waterway gains are in turning (Bornholm −223, Skagen −317) and combined manoeuvres (−484, −271). C − A is negative in
  every home regime but positive in steady, turning and speed-changing in both waterways.
- **Threshold sensitivity:** each setting has 50 cells (10 regime-threshold configurations × 5 regimes), 150 in all.
  E − A has a CI below 0 in 140 of 150 cells (all 50 at home, all 50 in Bornholm, 40 in Skagen) and a lower point
  estimate in 142. In Skagen, all 10 cells without a CI below 0 are low-speed: 9 are inconclusive and one (low-speed
  threshold 3 kn) favours A (+37 m, CI +13 to +64). C − A has a CI above 0 in 32 Bornholm and 31 Skagen cells and below
  0 in none. The cells reuse the same windows and differ only in regime assignment, so they are correlated: the grid
  shows that the conclusion does not depend on one threshold configuration, and is a descriptive robustness check, not
  150 independent tests.

## Exploratory (no claim)

- Home E − C: −70 m (mean difference only; not a prespecified comparison).
- F − E: home −35, Bornholm +11, Skagen −10 m. F had no frozen comparison; vessel attributes add little once fairway
  context is present.
- Bornholm: motion-only learning does not improve on CV (A − CV +16 m), whereas E does (E − CV −110 m, −144 to −86).

The V2 test period is now spent. Further development uses validation data only and is reported as post hoc.

---

# V3 VALIDATION RESULTS — not confirmatory test evidence

Models are trained on the Danish home area (19 Sep–6 Oct 2026). Validation uses the model-selection days 7–11 Oct (2026
for Danish regions, 2025 for US regions); 12–15 Oct are used only to calibrate prediction boxes. The locked test period,
16–29 Oct, has not been downloaded. Forecasts cover 60 minutes. Each region's flow map is built from its own AIS in the
training period, so a waterway contributes local traffic history but no model-training windows. These results informed
the draft V3 hypotheses and are provisional. Sources: `results/v3/tables/`.

## Point forecasts: mean error at 20 and 60 minutes (m)

FDE denotes the final (60-minute) error; the 20-minute value is the error at 20 minutes.

| Setting | Windows | CV | A motion | C raw location | E fairway | F vessel + fairway |
|---|---:|---:|---:|---:|---:|---:|
| Home | 80,145 | 1,589 / 7,983 | 1,285 / 5,817 | 835 / 2,956 | 783 / 3,420 | 744 / 3,126 |
| Bornholm | 25,021 | 531 / 3,283 | 552 / 3,696 | 2,118 / 9,553 | 410 / 2,416 | 419 / 2,438 |
| Skagen | 44,871 | 891 / 4,940 | 883 / 4,807 | 1,484 / 6,984 | 762 / 3,935 | 753 / 3,883 |
| Salish Sea | 34,247 | 2,716 / 11,347 | 2,200 / 7,547 | 3,329 / 13,537 | 1,798 / 6,368 | 1,819 / 6,911 |
| Houston | 54,432 | 1,509 / 6,086 | 1,286 / 4,580 | 2,032 / 9,049 | 1,256 / 4,768 | 1,231 / 5,044 |

Paired differences on identical windows (m, 95% CI, vessel bootstrap; negative = first model better):

| Setting | E − A at 20 min | E − A at 60 min | C − A at 20 min | C − A at 60 min |
|---|---|---|---|---|
| Home | not computed | −2,397 (−2,643 to −2,172) | not computed | −2,861 (−3,151 to −2,612) |
| Bornholm | not computed | −1,280 (−1,422 to −1,154) | not computed | +5,857 (+5,386 to +6,336) |
| Skagen | not computed | −872 (−1,059 to −713) | not computed | +2,177 (+1,963 to +2,413) |
| Salish Sea | −402 (−458 to −356) | −1,179 (−1,357 to −1,014) | +1,128 (+965 to +1,325) | +5,990 (+5,006 to +7,028) |
| Houston | −30 (−55 to −3) | +187 (+103 to +305) | +746 (+689 to +806) | +4,469 (+4,144 to +4,785) |

Paired 20-minute differences were added to the reporting on 25 Oct and computed by repeating the Salish Sea and Houston
validation runs (identical point results); the other settings were not repeated.

**Houston by ship group (mean FDE at 60 min, m):**

| Group | Windows | CV | A motion | E fairway |
|---|---:|---:|---:|---:|
| service | 35,695 | 5,513 | 4,016 | 4,302 |
| unknown | 6,812 | 6,900 | 4,567 | 4,683 |
| tanker | 5,035 | 7,795 | 7,835 | 7,875 |
| passenger | 2,658 | 8,468 | 4,536 | 4,142 |
| other | 2,570 | 4,911 | 3,878 | 4,121 |
| cargo | 1,662 | 7,883 | 8,048 | 7,716 |
| merchant (cargo + tanker) | 6,697 | 7,817 | 7,888 | 7,836 |

## Prediction boxes: coverage of conformal 2-D boxes (model E)

Coverage is the share of validation windows whose true position lies inside the box; it is aggregate (marginal)
coverage, not calibration for every ship type, regime or location.

| Setting | Calibration | 80% box, 20 min | 80% box, 60 min | 90% box, 20 min | 90% box, 60 min |
|---|---|---|---|---|---|
| Home | home | 79.5% (78.7%–80.5%) | 79.1% (77.8%–80.5%) | 89.7% (89.0%–90.4%) | 89.4% (88.4%–90.3%) |
| Bornholm | home | 86.0% (85.1%–86.9%) | 83.3% (82.1%–84.4%) | 92.7% (92.1%–93.2%) | 91.5% (90.6%–92.3%) |
| Bornholm | local | 80.0% (79.0%–81.0%) | 81.2% (79.9%–82.4%) | 90.4% (89.8%–91.1%) | 91.2% (90.3%–92.0%) |
| Skagen | home | 76.7% (74.9%–78.3%) | 69.3% (67.5%–71.0%) | 86.6% (85.3%–87.7%) | 81.3% (79.9%–82.5%) |
| Skagen | local | 79.3% (77.5%–80.9%) | 79.7% (78.0%–81.2%) | 89.7% (88.5%–90.7%) | 89.1% (88.0%–90.2%) |
| Salish Sea | home | 61.0% (57.9%–64.3%) | 58.1% (54.9%–61.3%) | 74.6% (71.8%–77.5%) | 72.6% (69.5%–75.6%) |
| Salish Sea | local | 78.2% (74.9%–81.7%) | 78.8% (75.3%–82.1%) | 88.9% (86.6%–91.2%) | 89.1% (86.3%–91.5%) |
| Houston | home | 49.6% (48.2%–51.0%) | 38.4% (36.6%–40.4%) | 71.1% (69.8%–72.4%) | 57.5% (56.0%–59.1%) |
| Houston | local | 77.7% (76.0%–79.1%) | 79.4% (78.0%–80.7%) | 88.7% (87.3%–89.7%) | 89.8% (88.9%–90.7%) |

Half-widths of the 90% box at 60 min (along / cross-track, m), local calibration except at home:

| Setting | E fairway | A motion |
|---|---|---|
| Home | 5,406 / 5,240 | 8,724 / 9,522 |
| Bornholm | 3,848 / 3,966 | 7,054 / 10,061 |
| Skagen | 6,411 / 5,991 | 8,139 / 9,070 |
| Salish Sea | 11,263 / 10,198 | 12,648 / 11,844 |
| Houston | 8,884 / 7,973 | 8,053 / 7,374 |

## Provisional findings

- **Point skill transfers to the Salish Sea but only weakly and briefly to Houston.** Fairway context has lower mean
  error than motion-only in Bornholm, Skagen and the Salish Sea at 20 and 60 minutes, with confidence intervals below
  zero at 60 minutes in all three and at 20 minutes in the Salish Sea (the only one of the three with a 20-minute paired
  interval). In Houston the gain is small at 20 minutes (E − A −30 m, −55 to −3) and reverses by 60 minutes. The Houston
  shortfall is concentrated in a service-craft-dominated sample, which suggests a mismatch between the current
  traffic-flow representation and heterogeneous local operations; this is an interpretation of the subgroup pattern, not
  a demonstrated cause.
- **Raw coordinates are worse than motion-only in every independent waterway**, including both US areas.
- **Point skill and uncertainty calibration transfer differently.** Home-calibrated boxes are close to nominal at home
  but not elsewhere: they over-cover in Bornholm and under-cover in Skagen at 60 minutes and strongly in both US areas.
  Four days of local calibration restore approximately nominal aggregate coverage in every waterway without retraining
  the model.
- **Calibration is not usefulness.** At 60 minutes the boxes are many kilometres wide even when calibrated.
- **Timing caveat:** in validation the calibration days (12–15 Oct) come after the evaluated days (7–11 Oct), whereas a
  deployed system can calibrate only on past data. The test period (16–29 Oct) follows its calibration days as in
  deployment.
- At home, raw location beats fairway context at 60 minutes, while fairway context is better at 20 minutes.

These results are validation-informed. They were written before the V3 test period was accessed; the test results
follow below.

---

# V3 TEST RESULTS — single locked test pass (1 Nov 2026)

The 12 commands frozen in `docs/05_protocol.md` (`126dda2`, pinned code `ba7032c`) were run once, in order, on 1 Nov
2026; every command exited 0 and none was repeated (research log, 1 Nov). Evaluated days: 16–29 Oct (2026 for the
Danish regions, 2025 for the US regions). Models are trained only on the Danish home area, 19 Sep–6 Oct 2026; each
region's flow map is built from its own AIS in the same period. Prediction boxes are calibrated on 12–15 Oct, which now
precede the evaluated days as they would in deployment. Seed 0. Confidence intervals are paired and vessel-grouped.
The hypotheses were applied mechanically by `scripts/v3_decide.py`, written before any test result existed; the tables
below are generated by `scripts/v3_results.py` from the saved run summaries. Sources: `results/v3/runs/20261101T*`,
`results/v3/tables/*_test*.md` and `results/v3/tables/v3_decision_test.md`.

Rebuilding the data with the test days left every training, validation and transfer-context window unchanged and added
84 calibration windows (all anchored at 23:00 UTC on 15 Oct; data card).

## Hypotheses

| Hypothesis | Rule | Test result | Outcome |
|---|---|---|---|
| V3-H1: fairway context transfers to the Salish Sea | E − A 95% CI below 0 at 20 and 60 min | −396 m (−442 to −348); −1,236 m (−1,385 to −1,097) | **supported** |
| V3-H2: raw coordinates fail in the Salish Sea | C − A 95% CI above 0 at 20 and 60 min | +1,156 m (+993 to +1,343); +6,006 m (+5,000 to +7,033) | **supported** |
| V3-H3: local calibration in new waters | 12 coverage checks (Bornholm, Skagen, Salish Sea; 80%/90% boxes; 20/60 min) within ±3 points | 78.9–82.3% (80% boxes); 89.0–91.7% (90% boxes); 12 of 12 pass | **supported** |
| V3-H4: home calibration at home | 4 coverage checks within ±3 points | 79.0 / 78.5% (80%); 89.1 / 88.8% (90%) | **supported** |

The individual checks are listed in `results/v3/tables/v3_decision_test.md`.

## Point forecasts: mean error at 20 / 60 minutes (m)

| Setting | Windows | CV | A motion | C raw location | E fairway | F vessel + fairway |
|---|---:|---:|---:|---:|---:|---:|
| Home | 230,570 | 1,605 / 8,059 | 1,305 / 5,895 | 846 / 3,013 | 797 / 3,484 | 764 / 3,198 |
| Bornholm | 76,694 | 535 / 3,126 | 550 / 3,540 | 2,002 / 9,165 | 430 / 2,362 | 438 / 2,416 |
| Skagen | 146,955 | 843 / 4,719 | 833 / 4,526 | 1,341 / 6,342 | 736 / 3,842 | 730 / 3,764 |
| Salish Sea | 110,193 | 2,619 / 10,991 | 2,125 / 7,386 | 3,282 / 13,392 | 1,729 / 6,150 | 1,764 / 6,742 |
| Houston | 179,930 | 1,462 / 5,934 | 1,244 / 4,442 | 1,960 / 8,712 | 1,220 / 4,628 | 1,168 / 4,924 |

Paired differences (m, 95% CI; negative = first model better) and E's relative change against A:

| Setting | E − A, 20 min | E − A, 60 min | C − A, 20 min | C − A, 60 min | E vs A, 20 / 60 min |
|---|---|---|---|---|---|
| Home | −507 (−539 to −474) | −2,411 (−2,630 to −2,203) | −459 (−496 to −421) | −2,882 (−3,131 to −2,626) | −38.9% / −40.9% |
| Bornholm | −120 (−145 to −101) | −1,178 (−1,268 to −1,081) | +1,452 (+1,376 to +1,522) | +5,625 (+5,355 to +5,879) | −21.8% / −33.3% |
| Skagen | −97 (−118 to −79) | −684 (−799 to −580) | +508 (+469 to +554) | +1,816 (+1,643 to +2,002) | −11.6% / −15.1% |
| Salish Sea | −396 (−442 to −348) | −1,236 (−1,385 to −1,097) | +1,156 (+993 to +1,343) | +6,006 (+5,000 to +7,033) | −18.6% / −16.7% |
| Houston | −24 (−45 to −4) | +186 (+116 to +268) | +717 (+671 to +759) | +4,270 (+4,037 to +4,496) | −1.9% / +4.2% |

Home area, raw location vs fairway (descriptive, mean difference E − C): −49 m at 20 min, +471 m at 60 min.

## Houston (descriptive): mean error at 60 minutes by ship group (m)

| Group | Windows | CV | A motion | E fairway |
|---|---:|---:|---:|---:|
| service | 122,211 | 5,445 | 3,966 | 4,218 |
| unknown | 19,079 | 6,984 | 4,559 | 4,668 |
| tanker | 14,953 | 7,372 | 7,540 | 7,727 |
| other | 8,488 | 4,635 | 3,480 | 3,620 |
| passenger | 7,692 | 8,487 | 4,216 | 3,776 |
| cargo | 7,507 | 7,229 | 7,048 | 7,040 |
| merchant (cargo + tanker) | 22,460 | 7,324 | 7,376 | 7,498 |

## Prediction boxes: coverage (model E)

Marginal empirical coverage over all windows of a setting (95% CI, vessel bootstrap).

| Setting | Calibration | 80% box, 20 min | 80% box, 60 min | 90% box, 20 min | 90% box, 60 min |
|---|---|---|---|---|---|
| Home | home | 79.0% (78.3%–79.8%) | 78.5% (77.5%–79.5%) | 89.1% (88.5%–89.7%) | 88.8% (88.0%–89.5%) |
| Bornholm | home | 85.8% (85.1%–86.5%) | 84.1% (83.2%–84.9%) | 92.4% (91.9%–92.9%) | 92.0% (91.4%–92.5%) |
| Bornholm | local | 79.5% (78.8%–80.2%) | 82.3% (81.5%–83.2%) | 90.3% (89.8%–90.8%) | 91.7% (91.1%–92.3%) |
| Skagen | home | 76.7% (75.3%–77.9%) | 69.2% (67.9%–70.3%) | 86.4% (85.4%–87.3%) | 81.7% (80.7%–82.6%) |
| Skagen | local | 79.4% (78.0%–80.5%) | 80.0% (78.6%–81.1%) | 89.6% (88.7%–90.4%) | 89.6% (88.7%–90.5%) |
| Salish Sea | home | 62.7% (59.6%–66.1%) | 59.6% (56.3%–62.7%) | 75.8% (73.1%–78.7%) | 73.5% (70.7%–76.5%) |
| Salish Sea | local | 78.9% (75.6%–82.4%) | 79.5% (76.3%–82.7%) | 89.0% (86.6%–91.4%) | 89.5% (87.0%–91.9%) |
| Houston | home | 50.9% (49.8%–52.1%) | 40.2% (38.6%–41.7%) | 71.9% (70.7%–72.9%) | 59.1% (57.8%–60.4%) |
| Houston | local | 78.2% (77.0%–79.4%) | 80.5% (79.4%–81.6%) | 89.1% (88.0%–90.0%) | 90.6% (89.8%–91.2%) |

## Prediction boxes: half-widths along / cross-track (m)

Local calibration for the independent waterways, home calibration for the home area.

| Setting | Model | 80% box, 20 min | 80% box, 60 min | 90% box, 20 min | 90% box, 60 min |
|---|---|---|---|---|---|
| Home | E | 883 / 801 | 4,063 / 3,779 | 1,208 / 1,125 | 5,452 / 5,267 |
| Home | A | 1,400 / 1,612 | 6,442 / 7,238 | 1,955 / 2,335 | 8,769 / 9,600 |
| Bornholm | E | 503 / 538 | 2,873 / 2,810 | 736 / 784 | 3,951 / 4,096 |
| Bornholm | A | 772 / 1,323 | 5,110 / 7,465 | 1,201 / 2,020 | 7,071 / 9,784 |
| Skagen | E | 861 / 743 | 4,589 / 3,995 | 1,282 / 1,124 | 6,407 / 5,883 |
| Skagen | A | 1,034 / 1,143 | 5,615 / 6,221 | 1,532 / 1,776 | 7,656 / 8,430 |
| Salish Sea | E | 2,049 / 1,790 | 8,051 / 7,251 | 3,053 / 2,724 | 11,030 / 10,132 |
| Salish Sea | A | 2,686 / 2,481 | 9,273 / 8,837 | 3,743 / 3,588 | 12,372 / 11,798 |
| Houston | E | 1,445 / 1,284 | 6,762 / 6,105 | 2,068 / 1,841 | 8,837 / 7,945 |
| Houston | A | 1,712 / 1,492 | 6,027 / 5,195 | 2,285 / 2,107 | 7,894 / 7,219 |

Coverage shows whether the boxes are honest, not whether they are narrow enough to be useful.

In the test evaluation the calibration days (12–15 Oct) precede the evaluated days (16–29 Oct), as they would in deployment.


## Findings

- **Fairway context transfers to the USA, and the result replicates validation.** In the Salish Sea, E's mean error is
  19% lower than A's at 20 minutes and 17% lower at 60 minutes (validation: 18% and 16%). The 60-minute paired
  difference is −1,236 m on test against −1,179 m on validation. E also improves on A at both horizons at home, in
  Bornholm and in Skagen, with every confidence interval below zero.
- **Houston again shows no useful transfer.** E is slightly better than A at 20 minutes (−24 m, −45 to −4) and worse at
  60 minutes (+186 m, +116 to +268), the same pattern as validation. On test the merchant-only result also does not
  favour E (cargo + tanker, 60-minute error: A 7,376 m, E 7,498 m; on validation E was 52 m better), so the shortfall is
  not confined to service craft. Houston was a descriptive setting with no hypothesis.
- **Raw coordinates fail in every independent waterway at both horizons** (C − A lower 95% bound above zero in Bornholm,
  Skagen, the Salish Sea and Houston at 20 and 60 minutes). At home, C beats A at both horizons, as in V1 and V2.
- **At home, raw location is better than fairway context at 60 minutes** (E − C +471 m) while fairway context is better
  at 20 minutes (−49 m). This replicates the validation pattern and is descriptive only.
- **E's relative gain grows with horizon in the Danish waterways but not in the USA:** Bornholm 22% → 33%, Skagen 12% →
  15%, Salish Sea 19% → 17%. This matches validation and the decision, before the freeze, to drop this as a hypothesis.
- **Point skill and uncertainty calibration transfer differently.** Home-calibrated E boxes are close to nominal at home
  but not elsewhere: they over-cover in Bornholm (84–86% for 80% boxes), under-cover in Skagen at 60 minutes (69%) and
  under-cover strongly in the USA (80% boxes at 60 minutes: Salish Sea 60%, Houston 40%). Calibration on four days of
  the region's own data restores coverage within 3 points of nominal in every region, Houston included (78.2–80.5% and
  89.1–90.6%), without retraining the model and now with calibration days that precede the evaluated days.
- **Fairway context gives narrower boxes at the same coverage** at home, in both Danish waterways and in the Salish Sea
  (home 80% box at 20 minutes: 883 / 801 m along / cross-track for E against 1,400 / 1,612 m for A). In Houston, E's
  boxes are narrower at 20 minutes but wider than A's at 60 minutes, consistent with its weaker point forecasts there.
- **Calibrated is not the same as useful.** The locally calibrated 90% box at 60 minutes in the Salish Sea has mean
  half-widths of 11.0 km along track and 10.1 km across track.

The V3 test period is now spent. Further analyses of these days are post-freeze and exploratory.


# V4 VALIDATION RESULTS — not confirmatory test evidence

Validation runs of 6 and 10 Nov 2026 (`results/v4/runs/20261106T*`, `20261110T*`; research log). Models trained on the
Norwegian west coast, 19 Sep–6 Oct 2026, evaluated on home `val` (7–11 Oct), Oslofjord `transfer_val` (7–11 Oct) and
Skagen `transfer_val` (30 Oct–3 Nov). These results shaped the V4 hypotheses and are therefore not independent
evidence for them.

| Setting | CV | A motion | C raw location | E fairway | G wind | H wind + current |
|---|---:|---:|---:|---:|---:|---:|
| West coast (home), FDE@60 m | 11,674 | 5,494 | 3,935 | 4,375 | 4,393 | 4,379 |
| Oslofjord, FDE@60 m | 9,486 | 5,149 | 6,364 | 4,159 | 4,114 | 4,158 |
| Skagen, FDE@60 m | 4,481 | 4,349 | 9,630 | 3,634 | 3,647 | 3,647 |

- E − A at 60 min was below zero everywhere (home −1,119 m, Oslofjord −990 m, Skagen −714 m), and C − A was above
  zero in both transfer regions (+1,215 m and +5,281 m): the V1–V3 pattern held with training in another country.
- G and H stayed within ±45 m of E at 60 min in every region.
- E's boxes were within 2 points of nominal at home with home calibration. Home calibration under-covered in the
  Oslofjord (80% box: 68.0 / 70.7% at 20 / 60 min); local calibration restored 80.6 / 80.6% there and 80.1 / 79.8% at
  Skagen.
- Deviation screening at home: the model detected 26–41% of the six primary deviations at 20 min while the rules stayed near
  their 5% false-alarm rate, with control false alarms at 4.6–4.8%. All 18 model − rule gaps had lower 95% bounds above zero.
- `scripts/v4_decide.py --split val --latest` (10 Nov): all five draft hypotheses supported.

# V4 TEST RESULTS — single locked test pass (1 Dec 2026)

The 13 commands frozen in `docs/05_protocol.md` (freeze `3ad0019`, pinned code `ebed8c6`) were run once, in order, on
1 Dec 2026; every command exited 0 and none was repeated (research log, 1 Dec; console output in
`results/v4/test_pass_logs/`). Evaluated days: Norway 16–29 Oct 2026, Skagen 8–21 Nov 2026. Models are trained only on
the Norwegian west coast, 19 Sep–6 Oct 2026; each region's flow map is built from its own traffic history. Boxes and
detectors are calibrated on days that precede the evaluated days (Norway 12–15 Oct, Skagen 4–7 Nov). Seed 0.
Confidence intervals are paired and vessel-grouped (1,000 resamples). The hypotheses were applied mechanically by
`scripts/v4_decide.py`, written before any test data existed. Sources: `results/v4/runs/20261201T*`,
`results/v4/tables/*_test*.md` and `results/v4/tables/v4_decision_test.md`.

Rebuilding the data with the test days left every training, validation and transfer-context window unchanged and added
calibration windows at the boundary only (home +3, Skagen +7; data card). Ground-station data for 23 Oct 19:00 UTC to
24 Oct 15:55 UTC and after 24 Oct 19:48 UTC are missing from the HAIS archive, so the Norwegian test period has fewer
windows on those days; this is a logged deviation (data card; research log, 10 Nov).

![V4 test summary](../results/v4/figures/v4_summary_test.png)

*Post-test figure drawn by `scripts/v4_figure.py` from the saved outputs of the single test pass; it adds no analysis
and does not affect the frozen decisions.*

## Hypotheses

| Hypothesis | Rule | Test result | Outcome |
|---|---|---|---|
| V4-H1: fairway context transfers beyond the training area | E − A 95% CI below 0 at 20 and 60 min in the Oslofjord and at Skagen | Oslofjord −310 m (−394 to −233), −951 m (−1,226 to −723); Skagen −112 m (−137 to −91), −694 m (−815 to −597) | **supported** |
| V4-H2: raw coordinates do not generalise | C − A 95% CI above 0 at 20 and 60 min in both regions | Oslofjord +574 m (+455 to +726), +1,058 m (+705 to +1,484); Skagen +1,703 m (+1,534 to +1,903), +5,220 m (+4,669 to +5,864) | **supported** |
| V4-H3: local calibration restores coverage | 12 coverage checks (home, Oslofjord, Skagen; 80%/90% boxes; 20/60 min) within ±3 points | 78.5–80.4% (80% boxes); 88.7–90.1% (90% boxes); 12 of 12 pass | **supported** |
| V4-H4: residual-based screening beats simple rules | 18 model − rule detection gaps at 20 min with 95% CI above 0; control false alarms 4–6% | Smallest gap +20.8 points (turn 30° against distance from CV and against the speed rule); control 4.8% | **supported** |
| V4-H5: origin-point wind and current do not change home accuracy | H − E at 60 min, 95% CI inside ±150 m | +5 m (−13 to +22) | **supported** |

The individual checks are listed in `results/v4/tables/v4_decision_test.md`.

## Point forecasts: mean error at 20 / 60 minutes (m)

| Setting | Windows (vessels) | CV | A motion | C raw location | E fairway | G wind | H wind + current |
|---|---:|---:|---:|---:|---:|---:|---:|
| West coast (home) | 270,125 (946) | 2,807 / 11,677 | 1,642 / 5,525 | 1,281 / 4,032 | 1,278 / 4,515 | 1,281 / 4,529 | 1,288 / 4,519 |
| Oslofjord | 56,855 (224) | 2,341 / 9,606 | 1,752 / 5,184 | 2,326 / 6,243 | 1,441 / 4,233 | 1,441 / 4,190 | 1,443 / 4,239 |
| Skagen | 148,973 (1,333) | 872 / 4,793 | 878 / 4,567 | 2,580 / 9,787 | 766 / 3,873 | 766 / 3,888 | 767 / 3,896 |

Paired differences (m, 95% CI; negative = first model better) and E's relative change against A:

| Setting | E − A, 20 min | E − A, 60 min | C − A, 20 min | C − A, 60 min | E vs A, 20 / 60 min |
|---|---|---|---|---|---|
| West coast (home) | −364 (−393 to −331) | −1,010 (−1,135 to −888) | −360 (−407 to −317) | −1,493 (−1,690 to −1,307) | −22.2% / −18.3% |
| Oslofjord | −310 (−394 to −233) | −951 (−1,226 to −723) | +574 (+455 to +726) | +1,058 (+705 to +1,484) | −17.8% / −18.3% |
| Skagen | −112 (−137 to −91) | −694 (−815 to −597) | +1,703 (+1,534 to +1,903) | +5,220 (+4,669 to +5,864) | −12.8% / −15.2% |

Environmental features, paired difference at 60 min (m, 95% CI): H − E home +5 (−13 to +22), Oslofjord +5 (−25 to
+34), Skagen +23 (+16 to +30); G − E home +14 (+4 to +24), Oslofjord −43 (−67 to −22), Skagen +14 (+10 to +19).

Motion only against constant velocity, 60 min: home −6,153 m (−7,379 to −4,925), Oslofjord −4,422 m (−5,902 to
−2,795), Skagen −226 m (−738 to +169).

## Prediction boxes: coverage (model E)

Marginal empirical coverage over all windows of a setting (95% CI, vessel bootstrap).

| Setting | Calibration | 80% box, 20 min | 80% box, 60 min | 90% box, 20 min | 90% box, 60 min |
|---|---|---|---|---|---|
| West coast (home) | home | 80.4% (79.2–81.5) | 80.1% (78.7–81.5) | 90.1% (89.4–90.9) | 89.9% (89.0–90.7) |
| Oslofjord | home | 67.5% (62.1–73.8) | 70.2% (62.9–76.8) | 81.3% (77.3–85.5) | 84.2% (78.7–89.4) |
| Oslofjord | local | 79.9% (75.4–84.9) | 79.6% (73.1–85.6) | 90.0% (87.8–92.3) | 89.3% (85.7–92.8) |
| Skagen | home | 81.4% (80.1–82.7) | 75.5% (73.9–76.8) | 89.4% (88.5–90.3) | 85.3% (84.0–86.4) |
| Skagen | local | 79.7% (78.3–80.9) | 78.5% (76.9–79.9) | 89.6% (88.7–90.5) | 88.7% (87.4–89.8) |

Before conformal adjustment E's quantile boxes cover only 52–61% (80% boxes) and 73–81% (90% boxes); the adjustment is
essential in every region. A and H reach the same coverage after calibration (A 78.8–80.9%, H 78.5–80.3% for 80% boxes
at 20 and 60 min).

## Prediction boxes: half-widths along / cross-track (m)

Local calibration for the Oslofjord and Skagen, home calibration for the home area.

| Setting | Model | 80% box, 20 min | 80% box, 60 min | 90% box, 20 min | 90% box, 60 min |
|---|---|---|---|---|---|
| West coast (home) | E | 1,461 / 1,439 | 5,530 / 5,016 | 2,012 / 2,026 | 7,408 / 6,950 |
| West coast (home) | A | 2,090 / 1,993 | 7,035 / 6,394 | 2,762 / 2,752 | 9,201 / 8,663 |
| Oslofjord | E | 1,943 / 1,821 | 6,026 / 5,807 | 2,509 / 2,510 | 7,854 / 7,807 |
| Oslofjord | A | 2,375 / 2,193 | 6,368 / 5,631 | 3,010 / 2,941 | 8,138 / 7,428 |
| Skagen | E | 845 / 784 | 5,000 / 4,526 | 1,277 / 1,230 | 7,146 / 6,785 |
| Skagen | A | 1,068 / 1,114 | 6,145 / 6,004 | 1,624 / 1,813 | 8,370 / 8,313 |

## Deviation screening: detection at 20 minutes (α = 0.05)

Share of windows flagged at the 20-minute horizon. Model = E's calibrated box score; rules: distance from the
constant-velocity forecast, course change, speed change. All detectors are calibrated to the same false-alarm rate.

| Deviation | Home model | Home best rule | Oslofjord model | Oslofjord best rule | Skagen model | Skagen best rule |
|---|---:|---:|---:|---:|---:|---:|
| none (control) | 4.8% | 4.9% | 5.4% | 6.1% | 4.7% | 5.4% |
| turn 15° | 14.6% | 4.8% | 5.6% | 6.1% | 17.3% | 5.7% |
| turn 30° | 25.5% | 4.8% | 8.6% | 6.5% | 40.4% | 6.6% |
| turn 60° | 36.0% | 4.8% | 13.1% | 7.5% | 56.3% | 10.0% |
| turn 90° | 39.5% | 4.8% | 14.7% | 7.9% | 61.1% | 14.9% |
| stop | 38.2% | 6.9% | 15.3% | 20.1% | 62.8% | 79.3% |
| speed ×0.5 | 29.6% | 5.0% | 10.7% | 6.2% | 48.8% | 11.7% |
| speed ×1.5 | 32.9% | 6.6% | 12.9% | 8.5% | 54.4% | 15.2% |
| jump 500 m | 30.4% | 5.5% | 9.8% | 29.1% | 46.4% | 61.8% |
| jump 1,000 m | 51.6% | 69.9% | 24.3% | 89.5% | 71.5% | 97.3% |

Evaluated windows (anchor speed ≥ 5 kn): home 205,702 (927 vessels), Oslofjord 34,474 (217), Skagen 99,819 (1,321).
"Best rule" is the highest of the three rules for that row, chosen after the fact, so it flatters the rules; the
frozen test compares the model with each rule separately. Full tables, including 15°, ×0.75, ×1.25 and 200 m
scenarios, first-flag detection and delays: `results/v4/tables/deviation_E_fairway_*test*.md`.

Paired gaps outside the home area (descriptive): at Skagen the model beats every rule for every turn and speed
scenario (lower 95% bounds above 0); the speed rule is better for stops (−16.5 points) and jumps of 500 and 1,000 m.
In the Oslofjord the model beats each rule for turns of 60° and 90°, ×0.5 and ×1.5, and beats the distance and course
rules for stops; for 30° turns it beats only the course rule, and it does not separate from any rule for 15° turns,
×0.75 and ×1.25; the speed rule is better
for 500 and 1,000 m jumps.

## Findings

- **Training in another country gives the same answer as in Denmark.** Fairway context improves on motion only in
  both waterways the model has never seen: 18% lower mean error in the Oslofjord at both horizons and 13% / 15% lower
  at Skagen. The test differences match validation closely (60-min E − A: Oslofjord −951 m on test against −990 m on
  validation; Skagen −694 m against −714 m).
- **Raw coordinates help at home and fail elsewhere.** At home C is the most accurate model at 60 min (C − A
  −1,493 m; E − C +483 m, descriptive), as in V1–V3. In the Oslofjord C is worse than motion only, and at Skagen C is
  worse even than constant velocity (60-min error 9.8 km against 4.8 km).
- **At Skagen, motion-only learning adds nothing over constant velocity** (A − CV at 60 min −226 m, CI across zero):
  what a model learns from Norwegian motion alone does not transfer to Skagen's traffic, while the fairway features do.
- **Wind and current at the origin change nothing that matters.** The H − E difference at home is +5 m (−13 to +22),
  about 0.1% of E's 60-minute error; the largest difference in any region is 43 m. This holds for
  this representation (origin values, one learner, a 60-minute metric) and says nothing about whether wind or current
  matter physically.
- **Calibration has to be local.** Home-calibrated boxes are honest at home but too narrow elsewhere (Oslofjord 80%
  box 67.5–70.2%; Skagen 75.5% at 60 min). Four days of local calibration bring every setting within 1.5 points of
  nominal, without retraining. Coverage in the Oslofjord has wide intervals (224 vessels).
- **Fairway context also narrows the boxes** at the same coverage at home and at Skagen (home 80% box at 20 min:
  1,461 / 1,439 m for E against 2,090 / 1,993 m for A). In the Oslofjord the 60-minute boxes are similar.
- **Residual-based screening catches behavioural deviations that rules miss, but not data faults.** At home the model
  detects 26–40% of turns of 30° or more, stops and ±50% speed changes at 20 minutes, while the three rules stay at
  their 5% false-alarm rate. The speed rule remains the better detector of large position jumps (1,000 m: 69.9% against
  51.6%), as on validation, which supports keeping a simple data-fault check alongside the model.
- **Screening transfers to Skagen but is weak in the Oslofjord.** With local calibration the model detects more at
  Skagen than at home (56–63% for turns of 60° or more and stops), but only 13–15% of the same deviations in the
  Oslofjord. The Oslofjord boxes are wider relative to the injected deviations, and its narrow fjord traffic is not
  well represented by the west-coast training data; this was not investigated further.
- **Calibrated is not the same as useful.** E's 90% box at 60 minutes at home has half-widths of 7.4 km along track
  and 7.0 km across track, and the mean 60-minute error is still 3.9–4.5 km in every region.

The V4 test period is now spent. Further analyses of these days are post-freeze and exploratory.
