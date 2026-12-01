# 07 — Limitations

## Geographic and temporal scope

V1 used 18 days of traffic in one Danish area. V2 extends this to 27 days and adds two independent waterways, Bornholm
and Skagen, but the evidence still covers only three Danish geographic settings over the same autumn weeks. All three
share one national AIS receiver network and navigational-data environment, and part of their traffic: in the V2
validation period, vessels also seen in home training account for 44% of Bornholm and 28% of Skagen windows (results
with those vessels removed from training are reported separately). Seasonal conditions, severe weather, other
countries' traffic cultures and other waterway types (rivers, archipelagos, open ocean, busy port basins) remain
untested. The V2 test period is one to two weeks after training; agreement between validation and test supports
short-term repeatability, not long-term robustness.

The longitude-band hold-out uses four bands with a buffer inside the home area. It tests local spatial extrapolation,
which is not the same as transfer to an independent region; so V2 reports it separately from the two
independent waterways. The folds also differ in traffic mix
and sit at different positions within the coordinate range. Tree models can extrapolate particularly poorly at the
outer bands, so the experiment measures both geographic novelty and feature-range extrapolation.

## AIS observation limits

The source is shore-based AIS and V1 retains Class A transmitters only. Small craft and vessels without functioning AIS
are not represented, and receiver coverage, reporting frequency and duplicates vary. Dynamic fields originate from
onboard instruments; static and voyage-related fields can be missing, stale or entered incorrectly. AIS does not
provide rudder angle, engine command, pilot instruction, route plan or a complete account of wind, current, depth and
traffic interactions. The model predicts from an incomplete observation of the navigational situation.

More than half of the in-area raw rows were exact duplicates. Conflicting records with the same MMSI and timestamp are
currently handled through quality flags and the existing de-duplication rule; a stronger provenance-based resolution
strategy would be preferable. Interpolation regularises irregular reports, but it also smooths real motion. The
180-second gap rule limits rather than removes this risk.

## Dependence between samples

Prediction windows overlap and recurring vessels contribute many samples. Vessel-grouped bootstrap confidence
intervals address within-vessel dependence more honestly than resampling windows, but they do not fully represent
dependence by day, route, operator or weather condition. The mean error can still be dominated by high-frequency
services. Future studies should report route- and day-block uncertainty in addition to vessel-grouped intervals.

The vessel-held-out experiment changes the training population as well as vessel familiarity. A same-size random
subset controls for training quantity, but unseen vessels are not exchangeable with familiar vessels: they may belong
to different services, ship types or routes. Read the result as performance on this unseen
vessel population, not as a causal estimate of vessel identity alone.

## Model and feature scope

The learned comparison uses one residual histogram-gradient-boosting family. Three random seeds show that its ranking
is stable, but this does not establish superiority over well-tuned sequence, graph or probabilistic models. The Kalman
baseline is a constant-velocity formulation; alternative dynamic or route-conditioned filters could behave
differently.

The location feature set contains raw latitude, longitude and course orientation. Its strong in-area result reflects
useful local regularities, but V1 and V2 show that this representation does not transfer. It should not be described
as learning fairway geometry or navigational understanding. Only one learned model family (residual gradient boosting
with one hyperparameter configuration) was evaluated, and the hypotheses were decided on one prespecified seed.

## Fairway context (V2)

The V2 fairway features are derived from historical AIS of the same waterway. They cannot be computed for waters
without AIS history, and their quality depends on traffic volume and receiver coverage: flow features were missing for
3.5–6.6% of test windows, and sparse areas give noisier maps. The map describes where vessels have sailed, not where
they may sail: it contains no chart, depth, coastline or regulatory information, and recent changes to routes are not
represented until they appear in the traffic history.

The method pools all same-direction traffic in a 1.5 km block and does not choose between branches. Near junctions and
route splits the flow direction is a mixture, and only a lower coherence value signals the ambiguity. Route choice at
junctions is therefore not modelled.

Fairway alignment says little about low-speed behaviour such as berthing, anchoring and manoeuvring in port. In the
V2 test, fairway context gave no detectable improvement for low-speed windows in Skagen, and one threshold
configuration favoured the motion-only model there.

Vessel type, length, beam and draught are coarse proxies for manoeuvring capability. Important variables such as
loading condition, trim, propulsion arrangement and control input are unavailable or unreliable. Vessel attributes
can also act as identity or service fingerprints, as indicated by their reduced benefit under held-out evaluation.

## Regime definitions

The five manoeuvring regimes are analytical categories derived from the final 10 minutes of history. Their thresholds
are interpretable but are not universal ship-handling laws. Course over ground is unstable at low speed, and a net
course change can hide oscillating motion. Position-derived turn agreement, reliability flags and threshold
sensitivity reduce this concern; they do not create operationally validated regime labels. Expert review and tests in
other waterways remain necessary.

## Statistical and operational meaning

ADE and FDE measure positional accuracy, not collision risk, route validity or decision usefulness. A statistically
significant improvement of several hundred metres may be useful for regional traffic forecasting and insufficient for
close-quarters navigation. The project has not yet established an operational accuracy requirement with VTS operators,
navigators or ports.

The V1/V2 point model is deterministic. V3 adds calibrated rectangular prediction boxes, but these still do not
represent several distinct route alternatives. Near a junction or terminal, multiple futures may be reasonable, and
a mean trajectory or a single axis-aligned box can remain misleading despite competitive aggregate metrics.

The V1 hypotheses were developed after validation analysis and frozen before the single V1 test run. V1-H1–V1-H4 are
validation-informed, not a preregistration made before any results were seen. V1-H4b was explicitly
added after the spatial validation result and received its first independent check on the V1 test split. V2-H1 and
V2-H2 were likewise informed by V2 validation results and frozen before the V2 test run. Two pre-test amendments made
the decision rules and reporting coverage explicit; the stronger V2-H2 rule and the original rule produce the same
conclusion. This provenance is recorded because presenting either stage as fully prospective would overstate the
strength of confirmation.

## Safety, anomaly and deployment limits

MORVA is an offline research prototype. It has not been tested for real-time latency, missing live feeds, cyber
security, operator workload, alert fatigue or failure recovery. It is not a replacement for radar, bridge judgement,
VTS procedures or certified navigation equipment.

No real anomaly-detection claim is made. Statistical deviation, an AIS gap or large prediction residual may be caused
by legitimate manoeuvring, weather, traffic avoidance, receiver loss or data error. Synthetic anomaly injections can
test sensitivity to constructed patterns, but cannot demonstrate detection of real incidents, unsafe behaviour or
illegal activity. Any anomaly extension needs a separate taxonomy, credible labels, human review and evaluation of
false alarms.

## V3 limitations

These points follow from the frozen design, the validation analysis and the single locked test pass on 1 Nov 2026, in
which V3-H1 to V3-H4 were all supported. They define what those results do and do not show.

1. **A single model-training area.** All learned parameters come from the Danish home area. Bornholm, Skagen, the
   Salish Sea and Houston provide geographic evaluation, but only the Salish Sea is the primary cross-country setting;
   Houston is a descriptive stress test. The design does not establish transfer across countries generally, other
   seasons or every type of waterway.
2. **The countries are observed in different years.** Danish calendars use 2026 and US calendars use 2025. Matching
   month and day preserves the within-region temporal ordering, but does not control year-specific traffic, weather,
   regulation, receiver coverage or operational changes.
3. **The source resolutions differ.** The Marine Cadastre archive is nominally one-minute sampled, while DMA retains
   much denser reports. Observed median in-region intervals are about 79–80 seconds in the US areas and 10 seconds in
   the Danish areas; US 90th percentiles are about 181–183 seconds. Because MORVA rejects any window containing a gap
   above 180 seconds, retained US windows preferentially represent better-covered vessels and periods. Cross-country
   comparisons combine geographic shift with a source-resolution and selection shift.
4. **Transfer requires local traffic history.** Model weights never train on the transfer regions, but each fairway
   map is constructed from that region's historical AIS. So the method is not zero-local-data transfer and
   cannot be applied as evaluated where suitable traffic history is unavailable.
5. **Calibration is marginal and consumes local labels.** Reported coverage is aggregated over a region's windows; it
   does not guarantee coverage within each ship group, regime, route or location. The locally calibrated analysis also
   requires four days of recent trajectories with known futures. Its stability under seasonal or operational change
   has not been established.
6. **Calibration was tested over two weeks only.** In validation the calibration days (12–15 October) followed the
   evaluated days (7–11 October). The locked test used the deployment-realistic order, calibration before the 16–29
   October test period, and coverage held across those two weeks. Whether four days of calibration remain valid for
   longer, or need regular refreshing, has not been tested.
7. **Statistical calibration is not operational usefulness.** In the Salish Sea test, the locally calibrated 90% box
   at 60 minutes has mean half-widths of approximately 11.0 km along track and 10.1 km across track (validation: 11.3
   and 10.2 km). A box can achieve nominal aggregate coverage while being too broad for a practical decision; no
   operational width or utility requirement has been established.
8. **The Houston exception remains unexplained.** Fairway context fails to improve the 60-minute result in Houston on
   both validation and test. Service craft, principally tugs and towboats, provide about two-thirds of the windows, but
   on test the merchant-only result (cargo and tanker) also does not favour fairway context, unlike validation. Vessel
   mix alone does not account for the shortfall. Port-area operations, the US data resolution and the choice
   of area remain possible explanations; none has been demonstrated.
9. **Model and representation scope is narrow.** Point and quantile forecasts use one gradient-boosting family and one
   prespecified primary seed. Prediction regions are axis-aligned rectangles in the vessel frame rather than
   multimodal route alternatives. The map-history curve and explicit junction features were removed from V3 before
   testing, so the study does not determine the minimum history needed or solve branch ambiguity.
10. **The hypotheses are validation-informed.** V3 hypotheses and thresholds were revised after examining validation
    results and frozen before test access. The locked test is their first independent evaluation, not a preregistration
    made before model development. The test period is the same two calendar weeks in both countries and directly
    follows the validation period, so agreement between validation and test shows stability over adjacent weeks, not
    over seasons.
11. **One test pass, one seed.** The V3 decisions rest on a single run with seed 0. Seed variation was small for A and
    E in V2, but was not re-measured for the V3 60-minute models, and no V3 sensitivity analysis on the test period is
    permitted without being labelled exploratory.

## V4 limitations

These points follow from the frozen design, the validation analysis and the single locked test pass on 1 Dec 2026, in
which V4-H1 to V4-H5 were all supported. They define what those results do and do not show.

1. **Injected deviations are not real incidents.** V4-H4 measures how often simple, fixed-size manoeuvres added to
   real tracks are flagged. Real deviations (drift after engine failure, gradual course changes, manoeuvres to avoid
   other vessels, entry to an unusual area) may look different, may be smaller or slower, and may be exactly the
   events a fairway-aware model has learned to expect. No real anomaly has been labelled, and the expert review planned
   with `docs/10_expert_questionnaire.md` has not been carried out.
2. **A flag is not a judgement of safety.** The deviation score says that a track left its calibrated box; it does not
   say that the vessel is unsafe, non-compliant or in difficulty, nor that its AIS data are wrong. The false-alarm rate
   is controlled per horizon over normal traffic as a whole, not for each vessel, route or ship type.
3. **Position faults are better caught by a simple rule.** The speed-change rule detects 1,000 m position jumps more
   often than the model at home (69.9% against 51.6%) and, in both transfer regions, 500 and 1,000 m jumps and Skagen's
   stops. The model is not a replacement for basic data-quality checks, and the study does not separate data faults
   from behaviour (V4 RQ5 was not addressed).
4. **Screening is weak in the Oslofjord.** With local calibration the model detects only 13–15% of 60°–90° turns and
   stops there, against 36–40% at home and 56–63% at Skagen. The reason (wider boxes relative to the deviation, narrow
   fjord traffic, few vessels: 217 in the screening set) has not been established, so screening performance cannot be
   assumed for a new waterway without local evaluation.
5. **Wind and current were tested in one form only.** H adds wind and surface current at the forecast origin, relative
   to course, to one gradient-boosting learner, and is judged on the mean 60-minute error at home. The equivalence
   result does not show that wind or current are physically unimportant; values along the predicted path, interactions
   with vessel type and size (not available in HAIS), extreme conditions and other metrics were not tested. The ±150 m
   margin was chosen after the validation results had been seen. The NorKyst currents are analyses that assimilate
   same-day observations, so they contain slightly more information than a real-time forecast; this would favour H, so
   it does not weaken the null result. October and November 2026 may not include the strongest conditions.
6. **No vessel attributes in Norway.** HAIS position files contain no ship type, size or draught, so V4 cannot report
   results by ship group or test whether vessel attributes change transfer, as V2–V3 did. Differences in traffic mix
   between the home area, the Oslofjord and Skagen are therefore unmeasured.
7. **Skagen's role differs from the Norwegian regions.** Skagen is evaluated in November rather than October, with a
   41-day flow map against 18 days in Norway, from a different AIS network (DMA) and with earlier evaluation days that
   were spent in V2 and V3 and now serve only as map history. Its results combine geographic, seasonal and source
   differences and cannot be attributed to geography alone.
8. **A data gap in the Norwegian test period.** Most ground-station data for 23–24 Oct are missing from the HAIS
   archive (data card). The days were used as delivered; the test set has fewer windows from that period, and whether
   the missing hours differ systematically (for example in weather) is unknown.
9. **Coverage holds in aggregate, with less margin at long horizons in new waters.** Locally calibrated coverage at
   Skagen at 60 minutes is 78.5% (80% box) and 88.7% (90% box): within the ±3-point rule but below nominal. Coverage in
   the Oslofjord rests on 224 vessels and has 95% confidence intervals about ±5–6 points wide. Calibration was tested on four
   days immediately before a two-week test period, as in V3.
10. **Accuracy is still far from operational.** Mean 60-minute errors are 3.9–4.5 km for E in every region, and E's
    90% box at 60 minutes at home has half-widths of about 7 km. The V4 results concern which information generalises
    and whether uncertainty is honest, not whether forecasts are precise enough for a specific operational task.
11. **The hypotheses are validation-informed; one test pass, one seed.** As in V3, the V4 hypotheses, the ±150 m margin
    and the choice of the six decisive deviation scenarios were set after validation and frozen before any test file
    existed; the deviation sizes and onset were fixed before validation. The decisions rest on a single run with seed 0.
    Agreement between validation and test shows stability over adjacent weeks, not across seasons or years.
