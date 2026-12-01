# MORVA

**Context-aware vessel manoeuvre prediction from AIS, with reproducible baselines, manoeuvring-regime analysis,
explicit generalisation tests, including transfer to independent waterways, and calibrated deviation screening.**

MORVA (Maritime Operational Reasoning and Vessel Analytics) is an independent maritime machine-learning research project. It asks a focused question:

> When do vessel and geographic context improve 5–60-minute trajectory prediction beyond constant-motion and
> motion-only learned baselines, and do those improvements transfer to unseen vessels and unseen waters?

Raw coordinates give strong local accuracy but make prediction worse in unseen waters (V1). Fairway context learned
from historical traffic fixes this: it beats motion-only models in the training area and in two independently
evaluated Danish waterways (V2). Whether geography transfers depends on how it is encoded. At a 60-minute horizon,
fairway context learned in Denmark also transfers to the Salish Sea in the USA, and prediction boxes reach their
stated coverage in new waters once calibrated on a few days of local data (V3). Trained instead on the Norwegian
west coast, the same pattern holds in the Oslofjord and at Skagen; the calibrated forecast boxes flag injected turns,
stops and speed changes far more often than simple rules at the same false-alarm rate; and wind and current at the
forecast origin add nothing measurable (V4).

The project combines AIS data engineering, geospatial processing, interpretable kinematic models, residual machine
learning and leakage-aware evaluation. It is an offline research prototype, not a real-time or safety-certified
navigation system.

## AIS shows motion, not intent

AIS reports where a vessel is, how fast it is moving and its course over ground. It does not say why the vessel is
manoeuvring or when the manoeuvre will end. A turn can continue, settle onto a new course, follow a fairway bend or
lead into a terminal approach.

Recent motion is a strong short-term baseline. Vessel type, dimensions and location may add information, but they
also open shortcuts: vessel attributes can identify a recurring service, and raw coordinates let a model memorise
local routes. That is why MORVA measures transfer as well as accuracy.

## Study at a glance

| Item | V1 | V2 | V3 | V4 |
|---|---|---|---|---|
| Data | Danish Maritime Authority historical shore-based AIS, Class A | same | DMA (Denmark) and NOAA/BOEM Marine Cadastre (USA), Class A | Kystverket Historisk AIS (Norway, shore stations) and DMA (Skagen), Class A; MET Norway MEPS wind and NorKyst v3 current |
| Period | 19 Sep–6 Oct 2026 (18 days) | 19 Sep–15 Oct 2026 (27 days) | 19 Sep–29 Oct (41 days): 2026 in Denmark, same calendar dates in 2025 in the USA | Norway 19 Sep–29 Oct 2026 (41 days); Skagen 19 Sep–21 Nov 2026 |
| Split | train 19–30 Sep; validation 1–3 Oct; test 4–6 Oct | train 19–30 Sep; validation 1–6 Oct; test 7–15 Oct | train 19 Sep–6 Oct; validation 7–11 Oct; calibration 12–15 Oct; test 16–29 Oct | Norway as V3 (dates in 2026); Skagen: map 19 Sep–29 Oct, validation 30 Oct–3 Nov, calibration 4–7 Nov, test 8–21 Nov |
| Training area | Home: Great Belt, Øresund, southern Kattegat | Home only | Home only | Norwegian west coast (Karmsund to Fedje/Mongstad) |
| Evaluation settings | Home; home with unseen vessels; home with held-out longitude bands | V1 settings plus two independent waterways | Home, Bornholm, Skagen, Salish Sea (primary US) and Houston (descriptive) | Home, Oslofjord, Skagen |
| Prediction task | 20-minute history → 20-minute future at one-minute resolution | same | 20-minute history → 60-minute future at one-minute resolution | same as V3 |
| Baselines | Persistence, CV, CTRV, damped CTRV, CV Kalman filter | same | same | same |
| Learned model | Gradient-boosted residual correction to constant velocity | same model and hyperparameters in every region | same, plus quantile models for prediction boxes with split-conformal calibration (home or local) | same as V3, plus a deviation score: conformal p-values from E's calibrated boxes, compared with three rule detectors on injected deviations |
| Feature sets | A motion; B + vessel; C + raw location; D all | adds E motion + fairway; F motion + vessel + fairway | A–F, with fairway features extended to 60 minutes ahead | A, C, E; adds G = E + wind and H = G + surface current (no vessel attributes in Norwegian data) |
| Hypotheses | V1-H1 to V1-H4b, frozen 11 Oct | V2-H1, V2-H2, frozen 21 Oct, plus two pre-test amendments | V3-H1 to V3-H4, frozen 26 Oct | V4-H1 to V4-H5, frozen 10 Nov |
| Metrics | ADE, FDE and horizon errors with vessel-grouped bootstrap intervals | same | same, plus paired differences at every horizon, box coverage and box width | same as V3, plus detection rate at a fixed false-alarm rate |

V2 regions and prediction windows (vessels in brackets):

| Region | Box | Training period (19–30 Sep) | Validation (1–6 Oct) | Test (7–15 Oct) |
|---|---|---:|---:|---:|
| Home | 54.8–56.2° N, 10.4–13.0° E | 238,829 (1,535), used for training | 120,412 (1,048) | 167,533 (1,209) |
| Independent waterway: Bornholm | 54.7–55.6° N, 14.0–15.6° E | 80,760 (1,147), map only | 41,675 (752) | 55,561 (904) |
| Independent waterway: Skagen | 57.2–58.0° N, 9.6–11.2° E | 156,175 (1,310), map only | 67,809 (797) | 97,396 (1,011) |

The fairway context uses no external chart or fairway dataset: each region's flow map is built from that region's own
DMA AIS in the training period. Bornholm and Skagen were chosen on 18 October from a one-day traffic check on
training-period data, before any model was run on them; their windows are never used to fit a model. The nine V2 test
days were downloaded after the V2 split was set, and no model results on them were inspected before the V2 freeze.

## Main result: the representation of geography determines transfer

![V2 test FDE at 20 minutes: raw location vs fairway context in four settings](results/v2/figures/transfer_test.png)

Raw coordinates produce strong local accuracy but negative geographic transfer. Fairway-relative context reverses this
failure: it improves FDE@20 over motion-only prediction in the home area and in two independent waterways.

Mean FDE@20 on the locked V2 test period (7–15 October). Every model is trained on the home area only:

| Model | Home: chronological test | Home: held-out longitude bands | Independent waterway: Bornholm | Independent waterway: Skagen |
|---|---:|---:|---:|---:|
| Constant velocity | 1,566 m | 1,566 m | 569 m | 846 m |
| A: motion only | 1,292 m | 1,483 m | 585 m | 844 m |
| C: + raw location | 872 m | 2,572 m | 1,816 m | 1,320 m |
| E: + fairway context | 802 m | 1,031 m | **459 m** | 749 m |
| F: + vessel + fairway | **768 m** | **1,030 m** | 470 m | **740 m** |

Medians, 90th percentiles and all paired differences are in [docs/06_results.md](docs/06_results.md).

Both frozen V2 hypotheses were supported by the single test run:

1. **V2-H1, fairway context:** E improves on motion-only A by 490 m at home, 127 m in Bornholm and 95 m in Skagen
   (paired 95% CIs all below zero). The improvement is similar when every evaluated vessel is removed from training,
   and it is 452 m in held-out longitude bands.
2. **V2-H2, raw-coordinate negative transfer:** C is worse than A by 1,231 m in Bornholm and 476 m in Skagen (CI lower
   bounds above zero). Before the test run, this decision rule was strengthened from "C does not reduce error" to
   "the CI lower bound of C − A exceeds zero"; the conclusion is the same under the original rule.

Further observations:

- **Bornholm:** motion-only learning does not beat constant velocity, but fairway context does (E − CV −110 m, 95% CI
  −144 to −86), mostly by cutting large errors in straight transit. This does not pin down the mechanism.
- **Regimes:** E improves on A in every manoeuvring regime and setting, except Skagen low-speed, where there is no
  detectable difference (+9 m, CI −15 to +32).
- **Seeds:** the hypotheses were decided on the prespecified seed 0; seeds 0–2 are a sensitivity check. A and E vary by
  at most 2 m across seeds, while C is unstable in the waterways (Bornholm 1,816 / 1,816 / 2,218 m).
- **Exploratory:** at home, E's mean error is 70 m lower than C's. This was not a prespecified comparison.

Other seasons and waterway types were not tested in V2. The hypotheses, both pre-test amendments and every test
command are recorded in the [protocol](docs/05_protocol.md) and [research log](docs/08_research_log.md).

## V4 result: Norwegian training, deviation screening and environmental context

V4 moves the training area to the Norwegian west coast, using Kystverket's historical AIS, and evaluates transfer in
the Oslofjord and at Skagen (November days, as its earlier days are spent). It adds two questions: whether a score from
the calibrated V3 boxes detects injected deviations better than simple rules, and whether wind and surface current
from MET Norway's models improve forecasts. Five hypotheses were frozen on 10 Nov 2026 and tested once (Norway 16–29
Oct, Skagen 8–21 Nov); **all five were supported**.

![V4 test summary](results/v4/figures/v4_summary_test.png)

Mean error at 20 / 60 minutes on the locked V4 test period (m):

| Model | West coast (home) | Oslofjord | Skagen |
|---|---:|---:|---:|
| Constant velocity | 2,807 / 11,677 | 2,341 / 9,606 | 872 / 4,793 |
| A: motion only | 1,642 / 5,525 | 1,752 / 5,184 | 878 / 4,567 |
| C: + raw location | 1,281 / **4,032** | 2,326 / 6,243 | 2,580 / 9,787 |
| E: motion + fairway | **1,278** / 4,515 | **1,441 / 4,233** | **766 / 3,873** |
| H: E + wind + current | 1,288 / 4,519 | 1,443 / 4,239 | 767 / 3,896 |

1. **Fairway context transfers from Norway too.** E beats A in the Oslofjord (−310 m at 20 min, −951 m at 60 min) and
   at Skagen (−112 m, −694 m), all 95% CIs below zero (V4-H1). Raw coordinates are best at home at 60 minutes but
   worse than A in both new waterways, and at Skagen worse than constant velocity (V4-H2).
2. **Local calibration gives honest boxes** in all three regions: 78.5–80.4% for 80% boxes and 88.7–90.1% for 90%
   boxes at 20 and 60 minutes (V4-H3). Home calibration alone under-covers in the Oslofjord (about 70%).
3. **Calibrated residuals flag deviations that rules miss.** At home, at a 5% false-alarm rate, the box score detects
   26–40% of injected turns (30–90°), stops and ±50% speed changes within 20 minutes; rules based on distance from
   constant velocity, course change or speed change stay at about 5%. All 18 paired gaps are above zero (V4-H4).
   A speed rule still catches large position jumps better, and screening was weak in the Oslofjord (13–15% for the
   largest turns and stops).
4. **Wind and current at the forecast origin change nothing that matters:** H − E at 60 minutes at home is +5 m (−13
   to +22), inside the ±150 m equivalence margin (V4-H5).

Details are in [docs/06_results.md](docs/06_results.md); the frozen hypotheses and every test command are in the
[protocol](docs/05_protocol.md) and [research log](docs/08_research_log.md).

## V3 result: 60-minute transfer across countries and calibrated boxes

V3 extends the forecast to 60 minutes and adds two US waterways from NOAA/BOEM Marine Cadastre AIS: the Salish Sea
(primary) and Houston (descriptive stress test). The model is still trained only in the Danish home area; each
waterway's flow map is built from its own AIS. Prediction boxes are split-conformal 2-D boxes in the vessel frame,
calibrated either in the home area or on four days of the evaluated region's own data. Four hypotheses were frozen on
26 Oct 2026 and tested once on 16–29 October (2026 in Denmark, 2025 in the USA); **all four were supported**.

Mean error at 20 / 60 minutes on the locked V3 test period (m):

| Model | Home | Bornholm | Skagen | Salish Sea | Houston |
|---|---:|---:|---:|---:|---:|
| Constant velocity | 1,605 / 8,059 | 535 / 3,126 | 843 / 4,719 | 2,619 / 10,991 | 1,462 / 5,934 |
| A: motion only | 1,305 / 5,895 | 550 / 3,540 | 833 / 4,526 | 2,125 / 7,386 | 1,244 / 4,442 |
| C: + raw location | 846 / 3,013 | 2,002 / 9,165 | 1,341 / 6,342 | 3,282 / 13,392 | 1,960 / 8,712 |
| E: motion + fairway | 797 / 3,484 | **430 / 2,362** | **736 / 3,842** | **1,729 / 6,150** | 1,220 / 4,628 |

Coverage of 80% boxes from model E at 60 minutes:

| Calibration | Home | Bornholm | Skagen | Salish Sea | Houston |
|---|---:|---:|---:|---:|---:|
| Home area | 78.5% | 84.1% | 69.2% | 59.6% | 40.2% |
| Region's own four days | — | 82.3% | 80.0% | 79.5% | 80.5% |

1. **Fairway context transfers to another country.** In the Salish Sea, E improves on motion-only A by 396 m at 20
   minutes and 1,236 m at 60 minutes (both 95% CIs below zero; V3-H1), about 17–19%, matching validation.
2. **Raw coordinates fail again,** in every independent waterway and at both horizons (Salish Sea C − A +1,156 m and
   +6,006 m; V3-H2).
3. **Point skill and calibration transfer differently.** Boxes calibrated in Danish waters are honest there (V3-H4) but
   not in new waters. Four days of local calibration, with no retraining, give coverage within 3 points of nominal in
   every waterway, Houston included (V3-H3).
4. **Limits.** Houston gains nothing at 60 minutes, and on test not even for cargo and tanker traffic alone; the cause
   is unknown. Calibrated boxes are honest but wide: about 11 km along track for a 90% box at 60 minutes in the Salish
   Sea.

Details are in [docs/06_results.md](docs/06_results.md); the frozen hypotheses and every test command are in the
[protocol](docs/05_protocol.md) and [research log](docs/08_research_log.md).

## V1 result: raw location helps in familiar waters only

![V1 test FDE at 20 minutes in three evaluation settings](results/figures/generalisation_test.png)

Mean final displacement error at 20 minutes on the 57,068-window V1 test period (4–6 October):

| Model | Home | Home: unseen vessels | Home: held-out longitude bands |
|---|---:|---:|---:|
| Constant velocity | 1,554 m | 1,554 m | 1,554 m |
| A: motion only | 1,267 m | 1,429 m | 1,465 m |
| B: + vessel attributes | 1,128 m | 1,367 m | 1,442 m |
| C: + raw location | 863 m | 1,165 m | 2,592 m |
| D: all features | **831 m** | **1,140 m** | 1,918 m |

Four conclusions defined V1:

1. **Constant velocity is a strong baseline.** Ordinary CTRV is 467 m worse at 20 minutes; damped CTRV and the
   constant-velocity Kalman filter converge to approximately the CV result.
2. **Motion-only learning helps most during non-steady behaviour.** The test improvement over CV is 88 m during
   steady transit, 316 m while turning and 1,078 m during combined turning and speed change.
3. **Raw location is highly predictive inside familiar waters.** The full model reduces in-area FDE@20 by 47%, and
   the benefit survives when every test vessel is removed from training.
4. **Raw location does not transfer to held-out longitude bands.** Spatial hold-out reverses the gain: location is
   1,127 m worse than motion alone (V1-H4 rejected, V1-H4b supported). The in-area model learned useful but
   geographically attached route corrections.

This negative transfer result is what V2 set out to fix.

## Research design

### Leakage-aware windows

AIS messages are irregular. MORVA segments tracks, resamples them to one-minute intervals and rejects a prediction
window if any original reporting gap inside its history or future exceeds 180 seconds. Windows never cross the
train/validation/test boundaries.

### Transparent baselines

- **Persistence:** remain at the last observed position.
- **Constant velocity (CV):** continue with the latest speed and course.
- **CTRV:** continue with the recent speed and turn rate.
- **Damped CTRV:** decay the recent turn rate over the forecast horizon.
- **CV Kalman:** estimate position and velocity using a linear Kalman filter.

Baseline parameters are selected using training data only.

### Residual prediction

The learned model starts from the CV trajectory and predicts an along-track and cross-track correction in the vessel's
local body frame. Corrections are estimated at 5, 10, 15 and 20 minutes (V3 adds 30, 45 and 60) and interpolated
between those knots.

The four controlled feature sets are:

- **A — motion:** recent speed, speed change, course change, course jitter and past relative positions;
- **B — vessel:** A plus vessel group, length, beam and draught;
- **C — location:** A plus latitude, longitude and course orientation;
- **D — all:** motion, vessel and location features.

V2 adds two feature sets that use historical traffic instead of coordinates:

- **E — fairway:** A plus fairway context (below);
- **F — vessel + fairway:** A plus vessel attributes and fairway context.

The learner and samples stay fixed, so a change in error can be put down to the added information.

### Fairway context from historical traffic (V2)

For each waterway, a flow map summarises where and in which direction moving vessels (≥ 3 kn) sailed during the
training period, from that waterway's own AIS: a 300 m grid with 12 course bins. No external chart or fairway dataset
is used. A query pools a 1.5 km block and only traffic heading the same way, so the
opposite lane of a traffic separation scheme is ignored. Fourteen features describe the vessel's relation to that
flow: traffic density, flow coherence, heading and lateral offset from the lane and lane width at the vessel; and the
lane's heading, offset and density at the constant-velocity positions 5, 10 and 20 minutes ahead. None of them uses
absolute position.

A training window gets a map without the day(s) its own future covers, so it can never see its own path. The map of
an independent waterway comes from that waterway's historical traffic; the model's weights never see the waterway.
Method details, including how junctions and missing coverage are handled, are in [docs/04_methods.md](docs/04_methods.md).

### Past-only manoeuvring regimes

Every sample is classified from the last 10 minutes of observed history:

| Regime | Past-only definition |
|---|---|
| Low-speed | Mean SOG below 5 kn |
| Steady | At least 5 kn, turn below 1°/min, speed change below 2 kn |
| Turning | At least 5 kn, turn at least 1°/min, speed change below 2 kn |
| Speed-changing | At least 5 kn, turn below 1°/min, speed change at least 2 kn |
| Combined | At least 5 kn, turn at least 1°/min, speed change at least 2 kn |

The regime analysis includes alternative thresholds and a position-derived turn check. Context variables are not part
of the regime definition, so their contribution can be measured within each motion state.

### Generalisation tests

- **Chronological test:** later whole-day time block.
- **Vessel-held-out:** every evaluation vessel is removed from training, with a same-size random-subset control.
- **Spatially held-out:** each longitude band is predicted by a model trained outside that band with a buffer.
- **Independent waterways (V2):** Bornholm and Skagen are processed with the same pipeline but never used for
  training; each is evaluated separately.
- **Multiple seeds:** learned models are repeated with seeds 0–2.

Paired error differences use identical windows. Confidence intervals resample whole vessels because overlapping
windows from one vessel are not independent.

## Reproducible pipeline

```text
raw DMA ZIP/CSV (V3 adds Marine Cadastre, V4 Kystverket HAIS Parquet) + checksummed manifests
  → ingest: AOI and Class A filtering, schema conversion, exact de-duplication
  → quality: sentinel normalisation, flags and quality report
  → tracks: gap-based segmentation and vessel metadata
  → windows: one-minute resampling, gap-safe histories/futures, chronological split
  → baselines: persistence, CV, CTRV, damped CTRV and CV Kalman
  → fairway (V2): traffic-flow maps from the training period and fairway features per window
  → learning: residual GBM with motion/vessel/location/fairway ablations
  → environment (V4): MEPS wind and NorKyst surface current at the forecast origin
  → intervals (V3): quantile boxes with split-conformal calibration
  → deviation (V4): injected deviations, conformal p-values for the box score and rule detectors
  → evaluation: horizon metrics, paired differences, grouped confidence intervals
  → analysis: regimes, vessel hold-out, spatial hold-out and sensitivity tests
```

Raw data are not committed. Manifests record filenames, checksums and provenance; derived aggregate tables and figures
are versioned.

## Quick start

Requirements: Python 3.12 and [uv](https://docs.astral.sh/uv/).

```bash
uv sync
uv run pytest
make smoke
```

`make smoke` runs the complete pipeline in an isolated synthetic workspace, so synthetic artifacts cannot be mixed
with real experiment outputs.

To process DMA data:

```bash
uv run morva manifest data/raw/aisdk-YYYY-MM-DD.zip --notes "..."
make pipeline
uv run morva fairway
uv run morva gbm
uv run morva gbm --split transfer_val --region bornholm
```

V3 runs with `--data-config configs/v3/data.yaml --exp-config configs/v3/experiment.yaml`; `make smoke-v3` runs it
end to end on synthetic data. V4 uses `configs/v4/` in the same way; its additional commands are `environment` and
`deviation`.

Outputs go to `results/` (V1), `results/v2/`, `results/v3/` and `results/v4/`, set by `results_dir` in each
experiment config. The `test` and `transfer_test` splits are protected by `--confirm-test`. All four test periods
have been used once for their recorded runs and must not be used for further model development.

Built with Polars, PyArrow, NumPy, scikit-learn (histogram gradient boosting), DuckDB and Matplotlib; tested with
pytest and Ruff. PyTorch is an optional dependency kept for later sequence-model work.

## Repository structure

| Path | Purpose |
|---|---|
| `src/morva/ingestion/` | DMA, Marine Cadastre and Kystverket HAIS ingestion, manifests and synthetic data |
| `src/morva/quality/` | Sentinel normalisation and quality flags |
| `src/morva/trajectories/` | Track segmentation and vessel metadata |
| `src/morva/features/` | Windows, motion features and regimes |
| `src/morva/context/` | MEPS wind and NorKyst surface-current readers (V4) |
| `src/morva/models/` | Kinematic baselines, Kalman filter and residual GBM |
| `src/morva/anomaly/` | Deviation injection, rule detectors and conformal p-values (V4) |
| `src/morva/evaluation/` | Splits, metrics and grouped uncertainty |
| `src/morva/viz/` | Maps and result visualisations |
| `configs/` | Data and experiment configuration |
| `docs/` | Problem, literature, methods, protocol, results and limitations |
| `paper/` | Preliminary research summary |
| `results/` | Versioned tables, figures and run summaries |
| `tests/` | Geodesy, quality, segmentation, window, model and regime tests |

## Documentation

- [Problem statement and motivation](docs/01_problem.md)
- [Literature position](docs/02_literature.md)
- [Data card and terms](docs/03_data_card.md)
- [Methods](docs/04_methods.md)
- [Protocol and hypothesis provenance](docs/05_protocol.md)
- [Validation and test results](docs/06_results.md)
- [Limitations](docs/07_limitations.md)
- [Research log](docs/08_research_log.md)
- [Preliminary research summary](paper/preliminary_summary.md)

## Scope and limitations

The results cover autumn traffic only (19 Sep–21 Nov) and Class A transmitters. V1–V3 train in one Danish area and
evaluate in two other Danish waterways and two US waterways, but the US data come from a different year (2025) and a
sparser source, and Houston shows no benefit. V4 trains on the Norwegian west coast and evaluates in the Oslofjord and
at Skagen; Norwegian AIS has no ship type or size. The learned comparison uses one model family and one seed in V3
and V4. Deviation screening is measured on injected deviations, not real incidents, and a flag is not a judgement of
safety. Fairway context and local calibration both need historical traffic for the waterway, so they do not apply to
waters without AIS history. V3 coverage is aggregate, not per ship type or location, and calibrated boxes are wide at
60 minutes. AIS omits control commands, route intent and several environmental and interaction variables.

MORVA does not provide collision avoidance, infer intent, certify anomalies or replace radar, bridge judgement or
VTS procedures. See the full [limitations](docs/07_limitations.md).

## Next research steps

1. Model surrounding-vessel interactions under the same controlled evaluation (planned V5; see the
   [roadmap](docs/00_plan.md)).
2. Evaluate deviation screening on real cases reviewed by maritime experts, and separate AIS data faults from
   behaviour; find out why screening was weak in the Oslofjord.
3. Test transfer across seasons and with sparser traffic history, and how often local calibration must be refreshed.
4. Add chart-based context that does not need traffic history (coastline, bathymetry, port proximity), and multiple
   plausible future trajectories near junctions in place of a single box.
5. Investigate why fairway context does not help in Houston.

## Data access

Historical AIS files are available from the
[Danish Maritime Authority](https://www.dma.dk/safety-at-sea/navigational-information/ais-data), for US waters from
NOAA/BOEM [Marine Cadastre](https://hub.marinecadastre.gov/pages/vesseltraffic), and for Norwegian waters from the
Norwegian Coastal Administration's [Historisk AIS](https://hais.kystverket.no/) (contains data under the Norwegian
licence for Open Government data, NLOD, made available by Kystverket). Wind and current come from MET Norway's MEPS and
NorKyst v3 archives on [thredds.met.no](https://thredds.met.no/) (credit: MET Norway). Raw files are not redistributed
here. The [data card](docs/03_data_card.md) records the study selection, observed quality, source terms and known
biases.

## Licence

Code is released under the [MIT License](LICENSE). DMA, Marine Cadastre and Kystverket AIS data and MET Norway model
data are not included and remain subject to their providers' terms.
