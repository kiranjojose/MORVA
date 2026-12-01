# When does geographic context transfer? A controlled AIS study of vessel trajectory prediction and deviation screening in Danish, US and Norwegian waters

**Kiran Jose Puthussery · Preliminary research summary · 1 December 2026 · MORVA V1–V4**

*Earlier versions of this summary, covering V1, V1–V2 and V1–V3, are in the repository history.*

## Motivation and research question

Short-term vessel trajectory prediction is relevant to maritime traffic monitoring, situational awareness and, in the
longer term, decision-support systems. AIS provides frequent observations of position, speed and course, but these
measurements describe what a vessel is doing rather than why it is doing it. A vessel that has started turning may
continue the turn, settle on a new course, follow a bend in a fairway or approach a terminal. Its recent motion alone
does not resolve these alternatives.

My starting point was therefore not to develop another large prediction architecture. I wanted to establish how far
transparent kinematic models could go, and then isolate the value of additional information. My starting question for
V1 and V2 was:

> Does vessel and geographic context improve 5-, 10- and 20-minute trajectory prediction beyond transparent
> kinematic and motion-only learned baselines, in which manoeuvring regimes, and does the improvement transfer to
> unseen vessels and unseen waters?

V3 broadened this question to a 60-minute horizon and added a second issue: whether prediction boxes, calibrated where
the model was trained, remain calibrated in new waters. V4 moved the training area to Norway and asked two further
questions: whether those calibrated boxes can serve as a screen for unusual behaviour, and whether wind and surface
current add information beyond motion and fairway context.

This question was motivated partly by my naval-architecture background. Vessel type and dimensions are physically
related to manoeuvrability, while waterway geometry constrains where a manoeuvre can lead. At the same time, these
variables can act as shortcuts: dimensions may identify a frequently observed vessel, and raw coordinates may encode a
memorised route. I therefore treated generalisation as part of the research question rather than as an afterthought.

The study has four stages. V1 tested raw context and found that raw coordinates help locally but fail in held-out
areas. V2 asked whether a different representation of geography, describing a vessel's relation to the local traffic
flow, would transfer to independent waterways. V3 tested that representation in two US waterways at the longer
horizon, together with its prediction boxes. V4 repeated the transfer test with a model trained in Norwegian waters,
and used the calibrated boxes to screen for deviations and to test environmental context.

AIS trajectory-prediction research now spans classical machine learning, recurrent networks, graph models and
transformers, but reviews continue to identify data quality, heterogeneous evaluation and incomplete contextual
information as important problems [1,2]. A comparative study across channel, archipelago and port settings also shows
that the relative suitability of prediction methods depends on the traffic environment [3]. MORVA complements
this literature with a controlled feature ablation, past-only manoeuvring regimes, and separate tests for familiar
waters, unseen vessels, held-out areas and independent waterways.

## Data and experimental protocol

I used 18 daily files of historical shore-based AIS data made available by the Danish Maritime Authority, covering
19 September to 6 October 2026. The study area is a fixed bounding box covering the Great Belt, Øresund and southern
Kattegat (54.8–56.2° N, 10.4–13.0° E). I retained Class A transmitters because they represent the larger commercial and
passenger vessels most relevant to this first study and generally report more frequently than Class B equipment.

The raw in-area data contained 63.3 million rows. After removing 53.4% exact duplicate rows, applying quality flags and
segmenting tracks, the pipeline produced 359,738 gap-safe prediction windows from 1,971 vessels. Each sample contains
20 minutes of history and 20 minutes of future movement on a one-minute grid. A sample is rejected if an original AIS
gap anywhere in the window exceeds 180 seconds. This prevents interpolation from disguising a substantial observation
outage.

I split the data by complete UTC days: 19–30 September for training, 1–3 October for validation and 4–6 October for
testing. A window is assigned to a split only when its complete history and future lie inside that block. I used the
validation period for model development and exploratory analysis, documented the resulting hypotheses, and froze them
on 11 October before the single test evaluation. The test set contains 57,068 windows from 622 vessels.

For V2, I extended the data to 27 days (19 September–15 October) and added two independent waterways processed with
the same pipeline: Bornholm (Bornholmsgat, 54.7–55.6° N, 14.0–15.6° E) and Skagen (57.2–58.0° N, 9.6–11.2° E). I chose
them on 18 October from a one-day traffic count on training-period data, before running any model on them. Models are
still trained only on the home area (19–30 September). Validation now covers 1–6 October, and nine new days
(7–15 October), downloaded after the V2 split was set, form a new locked test period. The V2 test set contains
167,533 home windows from 1,209 vessels, 55,561 Bornholm windows from 904 vessels and 97,396 Skagen windows from
1,011 vessels.

For V3, I extended the Danish data to 41 days (19 September–29 October 2026) and added a second source: NOAA/BOEM
Marine Cadastre AIS for two US areas, the Salish Sea (47.0–48.8° N, 124.7–122.2° W), the primary cross-country test,
and the Houston area (28.9–29.8° N, 95.3–94.3° W), a descriptive stress test dominated by tugs and towboats. The
US archive was available for 2025, so the US regions use the same calendar dates one year earlier. Every region follows
the same calendar: 19 September–6 October for training (home) or flow-map history (other regions), 7–11 October for
model selection, 12–15 October for calibrating prediction boxes, and 16–29 October as a locked test period. Each
window now has 20 minutes of history and 60 minutes of future. The V3 test set contains 230,570 home windows,
76,694 in Bornholm, 146,955 in Skagen, 110,193 in the Salish Sea and 179,930 in Houston. The US source is sparser than
DMA's: the median in-region reporting interval is about 80 seconds rather than 10, so the 180-second gap rule keeps the
better-covered part of the US traffic.

For V4, I used historical AIS from the Norwegian Coastal Administration (Kystverket), ordered by area and date, keeping
only Class A reports from shore stations. The model is trained on a new home area on the Norwegian west coast, from
Karmsund to Fedje and Mongstad (59.0–61.2° N, 4.4–6.0° E), which I fixed from a one-day traffic count before any model
was run; its moving traffic matched the Danish home area on the same day. Transfer is tested in the Oslofjord, an
independent Norwegian waterway, and again at Skagen. The Norwegian regions follow the V3 calendar dates in 2026. Skagen's October days were already spent, so it is evaluated on new November days
(validation 30 October–3 November, calibration 4–7 November, test 8–21 November), with its earlier days used only to
build its flow map. Wind comes from MET Norway's MEPS weather model and surface current from its NorKyst v3 ocean
model. The Norwegian files contain no ship type or dimensions, so V4 has no vessel-attribute models. The V4 test set
contains 270,125 home windows, 56,855 in the Oslofjord and 148,973 at Skagen. Ground-station data for most of 23–24
October are missing from the Norwegian archive; a second order returned the same rows, so I used the days as delivered
and recorded this as a deviation.

The main metrics are average displacement error (ADE) and final displacement error at 20 minutes (FDE@20), calculated
as geodesic distances in metres; V3 reports errors at 20 and 60 minutes. Model differences are paired on identical
samples. I estimate 95% confidence intervals by resampling whole vessels rather than individual windows, because
windows belonging to the same vessel are strongly correlated. For prediction boxes, V3 reports coverage, the share of
windows whose true position lies inside the box, and box width.

## Models and contextual ablation

The transparent baselines are persistence, constant velocity (CV), constant turn rate and velocity (CTRV), a damped
CTRV model and a constant-velocity Kalman filter. Parameters for damped CTRV and the Kalman filter were selected using
training data only.

The learned model is deliberately compact: a histogram gradient-boosting regressor predicts corrections to the CV
forecast. Corrections are represented in the vessel's local body frame as along-track and cross-track residuals at 5,
10, 15 and 20 minutes. This formulation gives the model a strong physical starting point and asks it to learn only the
departure from constant motion.

I trained four feature sets on otherwise identical targets and samples:

- **A — motion:** recent speed, speed change, course change, course jitter and past along/cross-track positions;
- **B — vessel:** motion plus vessel group, length, beam and draught;
- **C — location:** motion plus latitude, longitude and course orientation;
- **D — all:** motion, vessel and location variables.

V2 adds two feature sets without absolute position:

- **E — fairway:** motion plus fourteen fairway features;
- **F — vessel and fairway:** motion plus vessel attributes and fairway features.

The fairway features come from a flow map of each waterway, built from that waterway's own AIS in the training period:
where moving vessels sailed and in which direction, on a 300 m grid with 30° course bins. For a vessel, only
same-direction traffic within 1.5 km is pooled, so the opposite lane of a traffic separation scheme is ignored. The
features describe the vessel's lateral offset from the lane and its heading relative to it, the lane's width, density
and coherence, and how the lane bends at the positions a constant-velocity forecast would reach after 5, 10 and 20
minutes. No external chart data is used. To stop a training sample from seeing its own future path, each training
window uses a map built without the day or days its future covers. In V3 the same learner and features are used, with
the lane queried out to 60 minutes ahead (23 fairway features instead of 14).

V3 also adds uncertainty. For each forecast time and each body-frame axis, quantile versions of the same
gradient-boosting model predict the central 80% and 90% ranges of the correction. Together they form a box around the
forecast position. Split-conformal calibration then widens or narrows every box by one amount per forecast time, chosen
so that the stated share of calibration windows falls inside it [4]. I compared two versions: boxes calibrated on the
home area, and boxes calibrated on four days of the evaluated region's own data. Calibration changes only the box size,
never the model.

V4 adds two feature sets: **G** (E plus wind) and **H** (G plus surface current), each described at the forecast
origin relative to the vessel's course. Wind for each hour is taken from a forecast issued before that hour.

V4 also turns the calibrated box into a deviation score. No labelled anomalies exist, so I injected simple deviations
into the observed future of real test tracks, ten minutes after the forecast starts: turns of 15–90°, a stop, speed
changes of ±25% and ±50%, and position jumps of 200–1,000 m as examples of data faults. The history is never changed.
The model's score is how far the true track lies outside E's 80% box. It is compared with three simple rules: distance
from the constant-velocity forecast, course change and speed change. Every score, the model's and the rules', is turned
into a conformal p-value against the same score on unchanged calibration windows [5], so all detectors are compared at
the same false-alarm rate. I fixed the deviation sizes and timing before looking at any V4 validation result.

For interpretation, each sample is assigned to one of five manoeuvring regimes using only the final 10 minutes of its
observed history: low-speed, steady transit, turning, speed-changing or combined turning and speed-changing. I repeated
the analysis across alternative turn, speed, low-speed and lookback thresholds so that the conclusion would not depend
on one arbitrary definition.

## V1 results: raw context

**Table 1. Mean FDE@20 (m) on the V1 test period (4–6 October).** “Unseen vessels” removes every test vessel from
training. “Held-out longitude bands” predicts each band of the home area using a model trained outside that band with
a buffer.

| Model | Home | Home: unseen vessels | Home: held-out longitude bands |
|---|---:|---:|---:|
| Constant velocity | 1,554 | 1,554 | 1,554 |
| A: motion only | 1,267 | 1,429 | 1,465 |
| B: + vessel attributes | 1,128 | 1,367 | 1,442 |
| C: + raw location | 863 | 1,165 | 2,592 |
| D: all features | **831** | **1,140** | 1,918 |

The first finding is that a simple CV forecast is a demanding baseline. Ordinary CTRV is 467 m worse than CV at 20
minutes. Damping the turn and filtering the state both converge to approximately the CV result. The recent turn rate
does not reliably indicate how long the turn will continue; extrapolating it over the full horizon frequently
overshoots bends and course alterations.

The motion-only learned model improves FDE@20 by 287 m over CV in-area. The gain is small during steady transit
(88 m) and much larger during turning (316 m), speed-changing (756 m) and combined manoeuvres (1,078 m). This supports
the hypothesis that learned corrections are most useful where constant-motion assumptions break down.

Within the same waters, contextual features produce a much larger gain. The full model reduces FDE@20 from 1,554 to
831 m, a 47% improvement over CV. Raw location is more informative than vessel attributes during turning and combined
manoeuvres. The in-area location gain occurs in every regime and persists across all 50 combinations of regime and
threshold sensitivity tested.

The generalisation experiments change the interpretation. When all test vessels are excluded from training, the full
model still improves on CV by 27%, and raw location improves by 264 m over motion alone. The model can therefore apply
local route regularities to vessels it has not previously observed. Vessel features contribute much less under this
condition, suggesting that part of their in-area value comes from recurring vessel or service patterns rather than
from transferable manoeuvring physics.

The spatial hold-out produces the most important negative result. When the longitude band being predicted is absent
from training, raw location makes FDE@20 **1,127 m worse** than motion alone. The location model has learned useful
local corrections, but those corrections are attached to absolute coordinates and are applied incorrectly in held-out
areas. My original V1-H4 predicted that the geographic benefit would decrease but remain positive; the test evidence
rejects it. A validation-informed V1-H4b—that raw-coordinate context would not transfer—was supported on the test
period and is reported separately for transparency.

![V1 test FDE at 20 minutes in the three generalisation settings](../results/figures/generalisation_test.png)

## V2 results: fairway context in independent waterways

After validation, I froze two hypotheses on 21 October. V2-H1 predicted that fairway context (E) would improve on the
motion-only model (A) at home and in each waterway; V2-H2 predicted that raw coordinates (C) would make prediction
worse than A in both waterways. Before the test run I added two amendments. The first made the decision rules
explicit and strengthened V2-H2: originally "C does not reduce error", which an inconclusive result would satisfy, it
now required the lower bound of the 95% confidence interval for C − A to exceed zero. The second extended the
regime report to all six models. No test results were inspected before either amendment. The hypotheses were decided
on one prespecified seed; two further seeds were a sensitivity check.

**Table 2. Mean FDE@20 (m) on the V2 test period (7–15 October).** Models trained on the home area only.

| Model | Home | Home: held-out longitude bands | Independent waterway: Bornholm | Independent waterway: Skagen |
|---|---:|---:|---:|---:|
| Constant velocity | 1,566 | 1,566 | 569 | 846 |
| A: motion only | 1,292 | 1,483 | 585 | 844 |
| C: + raw location | 872 | 2,572 | 1,816 | 1,320 |
| E: + fairway context | **802** | **1,031** | **459** | **749** |

Both hypotheses were supported. Fairway context improved on motion-only prediction at home (−490 m), in Bornholm
(−127 m) and in Skagen (−95 m), with all 95% confidence intervals below zero, and the improvements remained similar when
every evaluated vessel was removed from training. Raw coordinates made prediction worse in both waterways (+1,231 m and
+476 m); the conclusion is the same under the original, weaker V2-H2 rule. Validation and test agreed within 17 m on
the V2-H1 comparisons and within 37 m on the V2-H2 comparisons.

The waterways are easier than the home area: constant velocity alone gives 569 m in Bornholm, where most traffic is
straight transit. There, a motion-only learned model could not beat constant velocity, but fairway context could, by
110 m (19%), mainly by reducing large errors: the 90th-percentile error fell from 1,543 m (A) to 1,028 m (E). By
manoeuvring regime, E improved on A everywhere except low-speed traffic in Skagen, where there was no detectable
difference. Across the regime-threshold sensitivity grid, E's confidence interval lay below zero in 140 of 150 cells;
all ten exceptions were low-speed cells in Skagen, one of which favoured A. These cells are correlated and serve as a
robustness check rather than independent tests. Raw-coordinate results were unstable across seeds in the waterways,
consistent with, though not proof of, tree models extrapolating outside the coordinates seen in training.

![V2 test FDE at 20 minutes: raw location vs fairway context](../results/v2/figures/transfer_test.png)

## V3 results: 60-minute transfer across countries and calibrated boxes

The V3 plan was revised after validation. Validation showed that home-calibrated boxes were honest at home but not in
other waters, and that local calibration fixed this, so I split the planned coverage hypothesis into one for the home
area and one for local calibration elsewhere. I froze four hypotheses on 26 October, before downloading any test data.
V3-H1 predicted that fairway context (E) would improve on motion-only (A) in the Salish Sea at 20 and 60 minutes;
V3-H2, that raw coordinates (C) would be worse than A there at both horizons; V3-H3, that locally calibrated 80% and
90% boxes would cover within 3 percentage points of nominal in Bornholm, Skagen and the Salish Sea at 20 and 60
minutes (12 checks); and V3-H4, that home-calibrated boxes would do the same at home (4 checks). Houston had no
hypothesis. The test pass ran once on 1 November, after the last Danish test day was published, and a decision script
written before any test result existed applied the rules.

**Table 3. Mean error at 20 / 60 minutes (m) on the V3 test period (16–29 October).** Models trained on the Danish home
area only.

| Model | Home | Bornholm | Skagen | Salish Sea | Houston |
|---|---:|---:|---:|---:|---:|
| Constant velocity | 1,605 / 8,059 | 535 / 3,126 | 843 / 4,719 | 2,619 / 10,991 | 1,462 / 5,934 |
| A: motion only | 1,305 / 5,895 | 550 / 3,540 | 833 / 4,526 | 2,125 / 7,386 | 1,244 / 4,442 |
| C: + raw location | 846 / 3,013 | 2,002 / 9,165 | 1,341 / 6,342 | 3,282 / 13,392 | 1,960 / 8,712 |
| E: + fairway context | 797 / 3,484 | **430 / 2,362** | **736 / 3,842** | **1,729 / 6,150** | 1,220 / 4,628 |

All four hypotheses were supported (figure, panel A). In the Salish Sea, fairway context reduced error by 396 m at 20
minutes (95% CI −442 to −348) and by 1,236 m at 60 minutes (−1,385 to −1,097), about 17–19%, close to the validation
result. E also improved on A at both horizons at home, in Bornholm and in Skagen. Raw coordinates were worse than
motion-only in every independent waterway at both horizons, including the Salish Sea (+1,156 m and +6,006 m). At home,
raw location was slightly worse than fairway context at 20 minutes but better at 60 minutes (3,013 against 3,484 m), as
on validation: within familiar waters, memorised routes still help most over longer horizons.

Houston is the exception. Fairway context gave a small gain at 20 minutes (−24 m) and was worse than motion-only at 60
minutes (+186 m). About two-thirds of Houston windows come from tugs and towboats, but on the test period cargo and
tanker traffic alone also did not benefit, so vessel mix does not explain the result on its own.

Point skill and uncertainty transfer differently (figure, panels B and C). Boxes calibrated in the home area were
honest there (78.5–79.0% for 80% boxes and 88.8–89.1% for 90% boxes), but too wide in Bornholm, too narrow in Skagen at
60 minutes and far too narrow in the USA: an 80% box at 60 minutes contained the vessel's position only 60% of the time
in the Salish Sea and 40% in Houston. Calibrating on four days of the region's own data, without retraining, brought
coverage within 3 points of nominal in every region, Houston included. In the test, unlike validation, the calibration
days preceded the evaluated days, as they would in use. Fairway context also gave narrower boxes than motion-only at
the same coverage, except in Houston at 60 minutes. Honest is not the same as useful, however: the 90% box at 60
minutes in the Salish Sea extends on average about 11 km along track and 10 km across track on each side of the
forecast.

![V3 test: paired E − A differences and 60-minute box coverage under home and local calibration](../results/v3/figures/v3_summary_test.png)

*Post-test figure drawn from the saved outputs of the single V3 test pass; it adds no analysis and does not affect the
frozen decisions.*

## V4 results: Norwegian training, deviation screening and environmental context

I froze five hypotheses on 10 November, before ordering or downloading any V4 test data. V4-H1 and V4-H2 repeat the
transfer tests: E better than A, and C worse than A, in the Oslofjord and at Skagen at 20 and 60 minutes. V4-H3
requires E's boxes, calibrated where they are evaluated, to cover within 3 points of nominal in all three regions
(12 checks). V4-H4 requires the deviation score to detect each of six deviations (turns of 30°, 60° and 90°, a stop,
half speed and 1.5 times speed) more often than each of the three rules at 20 minutes (18 checks), while flagging
between 4% and 6% of unchanged windows. V4-H5 is an equivalence hypothesis: that wind and current change E's 60-minute
error at home by less than 150 m. I chose that margin after seeing the validation results and record this alongside the
hypothesis. The test pass ran once on 1 December, after the last Skagen test day was published.

**Table 4. Mean error at 20 / 60 minutes (m) on the V4 test period (Norway 16–29 October, Skagen 8–21 November).**
Models trained on the Norwegian west coast only.

| Model | West coast (home) | Oslofjord | Skagen |
|---|---:|---:|---:|
| Constant velocity | 2,807 / 11,677 | 2,341 / 9,606 | 872 / 4,793 |
| A: motion only | 1,642 / 5,525 | 1,752 / 5,184 | 878 / 4,567 |
| C: + raw location | 1,281 / 4,032 | 2,326 / 6,243 | 2,580 / 9,787 |
| E: + fairway context | 1,278 / 4,515 | **1,441 / 4,233** | **766 / 3,873** |
| H: E + wind + current | 1,288 / 4,519 | 1,443 / 4,239 | 767 / 3,896 |

All five hypotheses were supported. Trained in another country, the model showed the same pattern as in V2 and V3.
Fairway context reduced error compared with motion-only by 310 m and 951 m in the Oslofjord (20 and 60 minutes) and by
112 m and 694 m at Skagen, all with 95% confidence intervals below zero and within 40 m of the validation result at 60
minutes. Raw coordinates were again the most accurate at home over 60 minutes, but worse than motion-only in both new
waterways; at Skagen they were worse even than constant velocity. At Skagen a motion-only model trained in Norway did
no better than constant velocity, while fairway context still helped.

Local calibration again made the boxes honest: 78.5–80.4% for 80% boxes and 88.7–90.1% for 90% boxes, at home and in
both new waterways. Boxes calibrated at home were too narrow in the Oslofjord, where an 80% box contained the true position only 68–70%
of the time, and at Skagen at 60 minutes (76%).

At home, the deviation score flagged 26–40% of injected turns of 30° or more, stops and ±50% speed changes at the
20-minute horizon, while the rules stayed close to 5%. The score flagged 4.8% of unchanged test windows. One
possible explanation is that routine manoeuvres can produce large changes in course or speed, whereas a forecast
conditioned on local traffic can account for some of those changes. The experiment did not isolate that mechanism.
The smallest of the 18 paired detection-rate gaps was 20.8 percentage points. Two results limit this. A simple speed rule caught large
position jumps better than the model (70% against 52% for 1,000 m jumps), so a basic data-quality check is still
needed alongside it. And screening transferred unevenly: with local calibration it detected 56–63% of large turns and
stops at Skagen but only 13–15% in the Oslofjord, for reasons I have not established.

Wind and current at the forecast origin made no practical difference: at home, H − E at 60 minutes was +5 m (95% CI
−13 to +22), about 0.1% of the error and well inside the margin. This shows only that this representation adds
nothing here; it does not show that wind or current are unimportant for vessel motion.

![V4 test: paired differences, box coverage and deviation detection](../results/v4/figures/v4_summary_test_print.png)

*Post-test figure drawn from the saved outputs of the single V4 test pass; it adds no analysis and does not affect the
frozen decisions.*

## Interpretation, limitations and next direction

Together, the four stages suggest that the difficult part of vessel prediction is not simply detecting a manoeuvre.
It is identifying how that manoeuvre relates to the waterway and when it will end. Absolute coordinates provide this
information within a familiar region but attach it to places. Describing the same information relative to the local
traffic flow kept its value in two independently evaluated Danish waterways, at a 60-minute horizon in a US waterway
with a different AIS source, and when the model was trained in Norway instead of Denmark. How geography is represented, not merely whether it is present, determines
whether it transfers. V3 showed that point accuracy and prediction-box coverage can transfer differently. Four days
of local calibration brought marginal coverage close to nominal in the evaluated regions without refitting the
forecast model. In V4, the calibrated forecast-box score detected the six selected synthetic manoeuvres
more often than each of the three rules at 20 minutes on the Norwegian west coast. Detection varied across
waterways, and performance on real anomalies remains untested.

These findings are limited to autumn traffic, from September to November, and to Class A transmitters. The Danish and US
regions are observed in different years and with sources of different resolution, so the cross-country comparison
mixes geography with data differences. Houston shows that transfer can fail without an obvious cause. Fairway context
and local calibration both depend on historical traffic, so neither applies to waters without AIS history; the flow
map averages diverging branches near junctions and says little about low-speed harbour behaviour. Coverage is
aggregate rather than per ship type or location, and calibrated boxes are wide at 60 minutes. The learned comparison
uses one gradient-boosting model family and, in V3 and V4, one seed. The deviation results rest on simple injected
manoeuvres, not real incidents, and no real case has yet been reviewed by maritime experts. Norwegian AIS here has no
ship type or size, and wind and current were tested only at the forecast origin. AIS itself does not expose rudder
commands, propulsion state, pilot instructions, route plans or all traffic interactions, and it carries no weather or
current information; V4 takes these from model data. This work evaluates statistical
trajectory forecasting, not navigational intent or a safety-certified function, and displacement accuracy is not
operational safety performance.

The next questions are how surrounding vessels change a forecast (planned V5); how to represent route choice at
junctions, where one box should become several plausible futures; whether chart-based context (coastline, bathymetry,
ports and anchorages) can replace traffic history where it is sparse; why Houston does not benefit; and how long local
calibration stays valid across seasons. For deviation screening, the next step is to test it on real flagged cases
reviewed by experts, to separate data faults from behaviour, and to understand why it was weak in the Oslofjord. A
flagged trajectory is unusual, not automatically unsafe, illegal or erroneous.

## References

1. Y. Yang, Y. Liu, G. Li, Z. Zhang and Y. Liu, “Harnessing the power of machine learning for AIS data-driven
   maritime research: A comprehensive review,” *Transportation Research Part E*, 183, 103426, 2024.
2. H. Li, H. Jiao and Z. Yang, “Ship trajectory prediction based on machine learning and deep learning: A systematic
   review and methods analysis,” *Engineering Applications of Artificial Intelligence*, 126, 107062, 2023.
3. H. Li, H. Jiao and Z. Yang, “AIS data-driven ship trajectory prediction modelling and analysis based on machine
   learning and deep learning methods,” *Transportation Research Part E*, 175, 103152, 2023.
4. Y. Romano, E. Patterson and E. J. Candès, “Conformalized quantile regression,” *Advances in Neural Information
   Processing Systems*, 32, 2019.
5. R. Laxhammar and G. Falkman, “Inductive conformal anomaly detection for sequential detection of anomalous
   sub-trajectories,” *Annals of Mathematics and Artificial Intelligence*, 74(1–2), 67–94, 2015.
   [doi:10.1007/s10472-013-9381-7](https://doi.org/10.1007/s10472-013-9381-7).

**Reproducibility and provenance.** Code and documentation: <https://github.com/kiranjojose/morva>. The repository records the data manifests and checksums, experiment configuration,
quality reports, run summaries, the four hypothesis freezes and the V2 pre-test amendments, and every test command.
Raw DMA, Marine Cadastre and Kystverket files are not redistributed; Norwegian AIS contains data under the Norwegian
licence for Open Government data (NLOD) made available by Kystverket, and wind and current data are from MET Norway.
All four test periods are now spent; any subsequent model development is treated as post hoc and returns to
validation or new data.
