# 08 — Research log

Dated entries. Keep failed attempts.

## 2026-10-09 (Fri)
- Repo scaffolded: pipeline ingest → clean → segment → windows → time-block split → baselines (persistence/CV/CTRV) → vessel-bootstrap evaluation.
- 11 unit tests pass; end-to-end smoke test on SYNTHETIC data works.
- Synthetic observation (not a finding): CTRV beats CV at 5 min but is worse at 20 min when turns are short-lived. Check on real data whether to damp the turn rate over time.
- Next: download the first DMA day, write the manifest, inspect the header and reporting intervals, and pick the AOI.

## 2026-10-09 (Fri), first real data
- File: `aisdk-2026-10-05.zip` (Mon 5 Oct 2026, DMA, 621 MB zipped / 3.16 GB CSV). Manifest with SHA-256 in `data/manifests/`.
- Header matches the expected DMA schema (26 columns). Timestamps run 00:00:00–23:59:58, consistent with one UTC day.
- AOI (provisional box): 2.97 M rows, 481 MMSIs, Class A only.
- **~47% of rows are exact full-row duplicates** (1.41 M). Another 4,159 (MMSI, t) groups have conflicting positions; the first row is kept under the V1 rule. A provenance-based conflict rule remains future data-quality work.
- Invalid MMSIs excluded: one transmitter with MMSI < 1e6 (44k rows) and two 111xxxxxx SAR aircraft (16k rows).
- SOG sentinel 102.3: 13.7k rows. Median report interval 10 s, p99 180 s.
- **Bug fixed:** DMA writes ship type "Undefined" on rows without a merged static message, which could win the per-vessel mode. It is now treated as missing. Metadata coverage on windows ≈ 97% (type and length).
- 542 segments / 441 vessels → 18.5k windows. The split is within one day (auto fractions, PROVISIONAL), so vessels overlap between splits. Not usable for claims.
- Early VALIDATION-ONLY observation (one day, provisional): CV beats CTRV at every horizon (ADE 564 m vs 763 m; FDE@20 min 1418 m vs 1904 m). The turn-rate estimate from COG is probably too noisy, or turns don't persist. Idea for later: damp the turn rate over the horizon.
- Decision: download 14 consecutive days (22 Sep – 5 Oct 2026) and use whole-day time blocks.

## 2026-10-09 (Fri), full study period ingested
- 18 DMA daily files, 2026-09-19 to 2026-10-06, with manifests (SHA-256) for all of them. Pipeline run time 8 min, peak memory 6.5 GB.
- Ingest now removes exact full-row duplicates per file and logs them (`results/tables/ingest_log.json`): 63.3 M rows in AOI → 33.8 M exact duplicates removed (53%) → 29.5 M rows, 2,185 MMSIs.
- Quality stage: 128.7k partial duplicates (same MMSI+t, different values), 222.5k rows with invalid MMSI, 1,085 speed spikes, 13.2k SOG > 40 kn.
- Segmentation (gap 20 min): 5,933 segments from 2,071 vessels.
- Split FROZEN (explicit whole days): train 19–30 Sep, val 1–3 Oct, test 4–6 Oct (locked). Windows: train 238,830 / val 62,982 / test 57,068; excluded 858 (straddling midnight boundaries).
- Vessel overlap: 448 vessels in both train and val, 381 in both train and test. This is expected for regular traffic (ferries, liners) under a time split. A vessel-held-out robustness slice is planned.
- Validation baselines (692 vessels): ADE persistence 2,899 m, **CV 640 m (95% CI 581–703)**, CTRV 837 m (769–905). FDE@20 min: CV 1,574 m, CTRV 2,042 m. CV beats CTRV at every horizon; this held from 1 to 18 days. Next: paired difference CI, then breakdown by regime and ship type.
- The one-day pipeline-check runs in `results/runs/20261009T1246*` and `T1256*` are superseded (provisional intra-day split) and kept for the record only.

## 2026-10-09 (Fri, evening), regime exploration (train+val only)
- First turn measure (mean |dCOG| per min) mostly measured COG jitter: median 5.1°/min at 1–5 kn. Replaced it with the NET course change over 10 min (signed sum), and cross-checked against course from positions only: 31.3% vs 34.5% of 10–15 kn windows above 1°/min, correlation 0.58. So the turning is real, not a COG artefact.
- Share of windows by net past turn rate: >1°/min 42%, >2°/min 31%, >5°/min 16%. The AOI is manoeuvring-heavy (strait bends, ferry terminals, port approaches; see `regime_turn_hotspots.png`).
- **CTRV vs CV by past turn rate (val FDE@20 min):** nearly equal when straight (<0.5°/min: 1,226 vs 1,145 m); CTRV worst in moderate turns (2–5°/min: 3,380 vs 1,785 m, +1.6 km). Interpretation to test: turns in this area are short (bends), so extrapolating a turn for 20 min overshoots. Whether a turn *continues* depends on where the ship is, which motivates spatial/vessel context.
- Speed distributions differ clearly by ship type (tankers narrow at 10–12 kn; passenger and pilot vessels wide; fishing slow), which supports ship type as a context feature.
- Next decision at this stage: freeze a past-only manoeuvring-regime definition.

## 2026-10-09 (Fri, night), baseline diagnosis + E0 sensitivity
- **Damped CTRV** (turn rate decays as exp(−t/τ)), with τ tuned on 60k TRAIN windows over {30…600 s}: train ADE increases monotonically with τ, so the best τ is 30 s, i.e. essentially CV. Validation, paired vs CV: ΔADE +3 m (+1 to +5), ΔFDE +4 m (+1 to +7). Plain CTRV: ΔADE +197 m (+180 to +214), ΔFDE +468 m (+420 to +513).
- **Is the turn estimate lagging?** Diagnostic on train (40k windows): estimating the turn rate from the last 1, 2 or 5 min, with τ 60 or 300 s. Best case is −15 m vs CV, only in the 1–2°/min bin; everything else is worse. A fresher estimate does not rescue turn extrapolation.
- **Preliminary conclusion (validation):** in this manoeuvring-heavy area, turns rarely persist long enough for kinematic extrapolation to help. Past motion alone cannot tell whether a turn will continue, which motivates spatial context (where the bend ends) and vessel context. This becomes the motivation paragraph for the learned and context models.
- **E0 sensitivity:** see `docs/03_data_card.md`. The retained data is robust to the gap thresholds (<0.1% change for the segmentation gap, ±2% for the window gap). Keeping 20 min / 180 s.
- `clean` now also saves `points_clean.parquet` (pre-segmentation) for threshold experiments.

## 2026-10-10 (Sat), E3/E4: residual GBM context ablation (VALIDATION, preliminary)
- Model: CV forecast + HistGradientBoosting correction in the body frame (along/cross-track) at 5/10/15/20 min, linear interpolation in between, absolute-error loss, seed 0. Trained on all 238,830 train windows; about 50 s per feature set.
- FDE@20 min on val (62,982 windows, 692 vessels): CV 1,574 → A motion 1,273 → B +vessel 1,131 → C +location 864 → D all 827 m (−47% vs CV).
- Paired vs A_motion (vessel bootstrap): B −142 m (−175 to −106), C −409 (−446 to −370), D −446 (−486 to −402).
- **Location helps even when the past turn rate is near zero** (0–0.5°/min: 1,051 → 660 m). It anticipates bends and stops that past motion cannot show, which is consistent with the turn-persistence diagnosis.
- Largest absolute gains for passenger vessels (CV 2,573 → 944 m; ferries stopping and turning at terminals) and cargo/tanker on location (984 → 583, 1,233 → 690).
- **Vessel novelty check (important caveat):** for the 244 val vessels NOT seen in training, location still helps (−391 m, CI −428 to −352), almost as much as for seen vessels (−417). So it is spatial knowledge, not identity. Vessel attributes help unseen vessels only a little (−25 m vs −189 for seen ones): length/beam/draught likely act partly as a vessel fingerprint. Motion-only gains are also much smaller for unseen vessels (−66 vs −396). Seen and unseen vessels are different populations (regular traffic vs occasional visitors), so this mixes novelty with traffic type.
- Next checks identified at this stage: vessel-held-out evaluation, three seeds and the final regime breakdown. These
  were completed in the subsequent runs below.

## 2026-10-10 (Sat, evening), seeds, vessel-held-out and size control (VALIDATION)
- **Seeds 0–2:** FDE@20 sd ≤ 5.3 m for every feature set (A 1,272 / B 1,130 / C 865 / D 823 m). The ablation ranking is not a seed artefact.
- **Vessel-held-out** (all 692 val vessels removed from training; train windows 238,830 → 109,866): FDE@20 CV 1,574 → A 1,452 → B 1,435 → C 1,171 → D 1,163 m (D −411 m vs CV, −26%). Location vs motion −281 m (−312 to −252). **Vessel attributes vs motion −17 m (−35 to +1): no evidence they generalise to new vessels.**
- **Size control** (random 109,866 train windows, seen vessels kept): D 861 m. So training size accounts for ~40 m (823 → 861); vessel/route familiarity accounts for ~300 m (861 → 1,163).
- By ship group, D_all FDE (full / size-control / held-out): cargo 573 / 590 / 553, tanker 680 / 700 / 642, **passenger 944 / 1,015 / 2,162**, service 1,346 / 1,399 / 1,692. Fairway knowledge generalises completely for transiting cargo and tankers. Ferry gains depend on having seen the same ferries (each route is served by few vessels, so holding them out removes the route).
- **Headline (preliminary):** spatial context generalises to unseen vessels (−26% FDE vs CV); vessel attributes add little beyond motion for new vessels; large ferry gains are route familiarity. This is a defensible, nuanced answer to RQ4.

## 2026-10-11 (Sun), regimes and research framing
- Adopted the past-only regime definition (low-speed / steady / turning / speed-changing / combined; last 10 min; net turn ≥ 1°/min; |ΔSOG| ≥ 2 kn; mean SOG < 5 kn), with continuous variables, a reliability safeguard (COG vs position-based turn agreement) and one-at-a-time sensitivity.
- Turn-label reliability: steady 95%, turning 81%, speed-changing 79%, combined 83%.
- Location context improves FDE in every regime and in all 50 regime × sensitivity cells (CI excluding 0). Under vessel-held-out training it does NOT help at low speed (+24 m), and vessel attributes hurt there (+66 m).
- RQ1–RQ7 and draft H1–H4 recorded in `05_protocol.md`, explicitly as drafted after validation and to be frozen before test. Literature reading questions and a working review draft (marked UNVERIFIED) are in `02_literature.md`; literature matrix expanded to 34 columns; R6 authors corrected to Wolsing, Roepert, Bauer & Wehrle (2022).
- New scope from the framing: Kalman-filter baseline (RQ2) and spatially held-out evaluation (RQ7/H4) before 16 Oct; engineered geographic features → V2.

## 2026-10-11 (Sun), Kalman baseline (RQ2)
- CV Kalman filter (state x, y, vx, vy; measurements: 1-min positions plus reported SOG/COG velocity; white-acceleration process noise q tuned on 60k TRAIN windows). Train ADE decreases monotonically with q: 1e-4 → 784 m, 1e-2 → 654 m, 1.0 → 643 m. The best q (largest in the grid) makes the filter follow the latest measurement, so it converges to CV: val paired ΔADE/ΔFDE vs CV = +0 m.
- Interpretation: smoothing over the 20-min history adds lag and does not improve on the latest reported SOG/COG. Together with CTRV and damped CTRV, every kinematic refinement tested collapses to, or loses against, CV. The most recent state is the best kinematic predictor in this area.
- Refactored `gbm` so feature sets can be fitted per spatial fold. Regression check on the synthetic workspace reproduces the earlier numbers exactly (A 1,013 / B 1,007 / C 1,086 / D 1,088 m).

## 2026-10-11 (Sun, night), spatially held-out evaluation (H4, VALIDATION)
- Design: 4 longitude bands (10.4 / 11.05 / 11.7 / 12.35 / 13.0 °E). For each band, train on train-split windows whose whole history+future stays more than 0.05° (~3 km) outside the band; evaluate val windows anchored in the band. Every val window is predicted by a model that never saw its band. Mean train size per fold 164k (size alone explains ~40 m, per the 10 Oct control).
- FDE@20 (all val): CV 1,574; A motion 1,477 (−97 vs CV); B +vessel 1,452; **C +location 2,599 (+1,122 vs A; +1,025 vs CV)**; D all 1,922 (+445 vs A).
- **Raw coordinates do not transfer; they actively harm in unseen areas.** The model applies route corrections learned elsewhere (bends, stops) at the wrong places. The harm is worst in steady transit (+1,414 m) and at the edge bands (fold 0 Great Belt west: C FDE 3,357 vs A 1,481; fold 3 Øresund: 2,250 vs 1,269), and smaller in interior bands (fold 1: 2,029 vs 1,910; fold 2: 1,607 vs 1,502), consistent with trees extrapolating at the edge of the coordinate range.
- Motion-only learning DOES transfer spatially (−97 m vs CV; combined −390, low-speed −206). Vessel attributes: ~0 overall, but −109 m (−159 to −58) when turning.
- **H4 as drafted ("decrease but remain positive") is contradicted on validation with raw lat/lon.** The location gain is memorised geography. This sharpens the research direction: geographic context needs transferable representations (distance/bearing to fairway centreline, coast, bathymetry, bend geometry) rather than coordinates. That is RQ6's "meaningful geographic features" → V2 and the central next research question.
- Note for honesty: H4 was drafted earlier today, BEFORE this run.

## 2026-10-11 (Sun, night), H4b added (option b)
- Decision: keep H4 unchanged and report it as tested; add H4b ("raw-coordinate context does not transfer to unseen areas"), explicitly marked as drafted AFTER the spatial validation result (commit `8e851c0`). Rewriting H4 was rejected because it would hide that the original prediction was wrong.
- The hypotheses are not frozen yet. The freeze (with commit hash) happens before the single test run.

## 2026-10-11 (Sun, 20:24 UTC), HYPOTHESES FROZEN
- H1–H4b frozen as of commit `9d4d83c`. Next: single test-set run of every experiment (baselines, GBM ablation, vessel-held-out, spatially held-out, regime report), each once, with `--confirm-test`.

## 2026-10-11 (Sun, 20:24–20:25 UTC), test run started
- First attempt (20:24:36) failed in argument parsing: the shell loop passed each command as one word (zsh does not word-split variables). The CLI exited before loading any data, so the test split was not accessed. Retried at 20:24:55 with explicit commands.
- Test baselines completed (`results/tables/baselines_test.md`). GBM test runs were started and completed in the
  following logged step.

## 2026-10-11 (Sun, 20:46 UTC), TEST RUN COMPLETE
- All five steps ran once (baselines, GBM 3 seeds, vessel-held-out, spatially held-out, regime report). Validation and test agree within ~25 m on every headline number.
- H1 supported; H2 supported in-area (turning clearly), weaker for unseen vessels (test −62 m, significant here unlike validation −17 m n.s.) and absent in unseen waters; H3 supported (C − B turning −295, combined −132); **H4 rejected** (spatial C − A +1,127 m); H4b supported.
- The test split is now spent. Any further model development uses validation only and is reported as post-hoc.

## 2026-10-18 (Sun), V2 split and independent waterways
- New DMA days 7–15 Oct 2026 were published (DMA posts each file about three days later). They were downloaded only after the V2 split below had been written into the config, so no V2 decision was made with them in view.
- V2 time split: train 19–30 Sep (unchanged), val 1–6 Oct (V1 val + spent V1 test), test 7–15 Oct (locked); `test_end` = 16 Oct 00:00 UTC excludes later windows.
- One-day traffic check on 24 Sep (Class A, already-seen training data) for candidate waterways outside the home box. Moving vessels (SOG > 5 kn) / moving rows: Skagen 262 / 350k, Bornholm 201 / 308k, northern Kattegat 174 / 202k, Little Belt 50 / 67k, Horns Rev 38 / 64k. Vessels also seen in the home area that day: Bornholm 104, northern Kattegat 104, Skagen 60, Little Belt 14, Horns Rev 0.
- Chose **Bornholm** (constrained TSS, home-like traffic mix) as the main unseen waterway and **Skagen** (open-sea bend, more fishing) as a different-type stress test. Rejected Little Belt and Horns Rev (too little traffic), and northern Kattegat (continues the home routes and their through-traffic).
- Pipeline changes: ingest tags `region`; segments never cross regions; transfer windows are labelled `transfer_context/val/test` so every existing `split == "train"` selection stays home-only; `transfer_test` is locked like `test`.
- `clean` and `windows` now process one region at a time (tracks in `data/processed/tracks/<region>.parquet`; vessel attributes keyed by MMSI and region), so peak memory stays near the V1 level and the home area is cleaned exactly as in V1, without points from other areas.
- Regression check: after re-ingesting the 18 V1 days with region tags, home-area rows match the V1 ingest log exactly on every day (0 mismatches).
- Downloaded the 9 new files (several network stalls; resumed downloads checked by size against the DMA listing and by `unzip -t`), checksummed and ingested them. No test-period content was looked at beyond row and window counts.
- **Determinism fix:** `add_flags` used an unstable sort, so the record kept from a conflicting duplicate (same MMSI and timestamp, different values) could change between runs. Found because home train had 238,829 windows against V1's 238,830. The missing window (vessel 219007393, 25 Sep 04:47) depends on a duplicate pair with SOG 1.3 vs 0.2 kn, and the 0.2 kn record puts it below the 1-knot threshold. The sort is now stable, so the first record in file order is always kept (as the docstring said), with a regression test. Two full reruns give identical windows. V1 val counts are identical (62,982). V1 train differs by this one window. V1 test windows rise from 57,068 to 57,079, because segments that used to end at the end of the data now continue into 7 Oct. V1 results are not re-run.
- V2 split counts (windows): home train 238,829 / val 120,412 / test 167,533; Bornholm context 80,760 / val 41,675 / test 55,561; Skagen context 156,175 / val 67,809 / test 97,396. Peak memory for `clean` is 10.1 GB.

## 2026-10-18 (Sun, evening), V1 models on the new validation data (reference for V2)
- Outputs now go to `results/v2/` (`results_dir` in `configs/experiment.yaml`), so V2 runs never overwrite V1 tables. The three V1 tables changed by the split commit were restored from `1c9bcfc`. `baselines` and `gbm` take `--region`, so each waterway is evaluated on its own.
- All runs are validation only (home val 1–6 Oct; transfer_val 1–6 Oct). FDE@20 (m):

| Model | In-area | In-area, unseen vessels | Bornholm | Bornholm, unseen vessels | Skagen | Skagen, unseen vessels |
|---|---:|---:|---:|---:|---:|---:|
| CV | 1,563 | 1,563 | 583 | 583 | 877 | 877 |
| A motion | 1,271 | 1,451 | 584 | 589 | 856 | 860 |
| B + vessel | 1,127 | 1,427 | 595 | 604 | 833 | 837 |
| C + raw location | 861 | 1,189 | 1,778 | 1,945 | 1,335 | 1,292 |
| D all | 835 | 1,179 | 1,983 | 1,631 | 1,197 | 1,184 |

- **Raw coordinates fail on truly independent waterways**, more severely than in the V1 longitude-band test: C − A = +1,194 m (CI +1,089 to +1,297) in Bornholm and +479 m (+434 to +527) in Skagen. Removing the evaluated vessels from training changes little, so this is geography, not vessel familiarity.
- **New finding: motion-only learning gives no gain over CV in the transfer waterways** (A − CV: Bornholm +1 m, −21 to +19; Skagen −21 m, −69 to +13), against −292 m in-area. CV error there is already low (583 m Bornholm, 877 m Skagen) because most traffic is straight transit through a traffic separation scheme or open water. V2 therefore has little room to improve on CV in these waters overall. The realistic test for fairway features is (a) no harm relative to A, and (b) gains in turning and bend regimes. This should shape the V2 hypotheses.
- The in-area vessel-held-out training set falls to 89,705 windows (val now covers 6 days and 1,048 vessels). Part of the in-area unseen-vessel gap is therefore a training-size effect; a same-size random control is needed before interpreting it.

## 2026-10-18 (Sun, night), feature set E: fairway context from historical traffic (VALIDATION)
- `morva fairway` builds a flow map per region from moving track points (≥ 3 kn, one point per vessel-minute) in the region's training period: a 300 m grid × 12 course bins storing counts, course sums and position moments. A query pools a 1.5 km block and ±1 course bin, so only same-direction traffic counts. Features (no absolute coordinates): same-direction density, flow coherence, heading offset from the flow, lateral offset from the flow centroid and lane width at the anchor; flow heading change, lateral offset and density at the constant-velocity positions 5, 10 and 20 min ahead (13 features). Config `fairway:` in `configs/experiment.yaml`.
- Leakage guard: a training window gets a map without the day(s) its own future covers (leave-day-out). Val and transfer windows use the full training-period map. Check: train and val feature distributions match (median |offset| 104 vs 104 m; median |heading| 3.3° vs 3.1°), and the flow bend 20 min ahead correlates equally with the actual turn on train and val (0.23 vs 0.25). When the map shows a bend > 20°, vessels turn the same way 81% (train), 82% (val), 85% (Bornholm), 70% (Skagen) of the time.
- New feature sets: E_fairway = motion + fairway (counterpart of C), F_all_fairway = motion + vessel + fairway (counterpart of D). One seed.
- FDE@20 (m), validation:

| Model | In-area | Unseen longitude bands | Bornholm | Bornholm, unseen vessels | Skagen | Skagen, unseen vessels |
|---|---:|---:|---:|---:|---:|---:|
| CV | 1,563 | 1,563 | 583 | 583 | 877 | 877 |
| A motion | 1,271 | 1,466 | 584 | 589 | 856 | 860 |
| C + raw location | 861 | 2,552 | 1,778 | 1,945 | 1,335 | 1,292 |
| D all (raw location) | 835 | 1,927 | 1,983 | 1,631 | 1,197 | 1,184 |
| **E + fairway** | **795** | **1,028** | **474** | **476** | 766 | 765 |
| F all (fairway) | 757 | 1,024 | 485 | 489 | **757** | **759** |

- E − A (paired, 95% CI): in-area −476 (−509 to −444); unseen bands −438 (−477 to −401); Bornholm −110 (−138 to −89); Skagen −90 (−114 to −69). Unchanged with vessel hold-out (−113, −95). Compare C − A: −409 in-area but +1,085 / +1,194 / +479 in unseen settings.
- **Fairway features keep and exceed the in-area gain of raw coordinates and transfer to unseen waters.** E is better than C even in-area (795 vs 861 m), so the flow map seems to be a better representation of route geometry, not only a more transferable one. In Bornholm, where motion-only learning could not beat CV, E improves on CV by 109 m (19%).
- By past turn rate, E improves on A in every bin and every setting. Steady transit gains too (Bornholm 449 → 356 m), probably from the lateral offset to the lane centre. In unseen bands, C is worst in steady transit (2,401 m) while E is best there (737 m).
- Vessel attributes add little once fairway context is present (F − E: −38 in-area, +11 Bornholm, −9 Skagen).
- Caveats: validation only and one seed; the result informs the V2 hypotheses, which must be frozen before any test run. The unseen-band maps include historical traffic of the held-out band, by design: the model's weights have not seen the band, but its traffic history is treated as available context, as for the transfer waterways.

## 2026-10-21 (Wed), V2 hypothesis freeze
- Reviewed the V2 protocol, data-card extension and all 18 Oct research-log entries before any V2 `test` or `transfer_test` model evaluation.
- Froze two validation-informed headline hypotheses: **V2-H1**, E (motion + fairway) improves on motion-only A in-area and separately in both independent waterways; **V2-H2**, raw-location C does not improve on A in either independent waterway. The exact wording and primary contrasts are in `docs/05_protocol.md`.
- The hypotheses are explicitly **validation-informed** by the 18 Oct `val` and `transfer_val` results, following the provenance treatment used for H4b. Locked-split row/window counts are bookkeeping only and were not used to formulate the claims.
- Prespecified robustness reporting: repeat transfer comparisons after removing evaluated vessels from home training; report manoeuvring-regime and horizon breakdowns. These are not additional headline hypotheses. Model F remains exploratory because validation showed little consistent gain from vessel attributes beyond E.
- **Freeze time: 2026-10-21 06:15 UTC.** No V2 `test` or `transfer_test` model outcomes had been inspected. The next permitted test access is the single recorded confirmatory run.
- **Pre-test amendment (21 Oct, before any test access):** added explicit decision rules (V2-H1 needs the CI upper bound below 0 in home, Bornholm and Skagen; V2-H2 is tested in the stronger form "C − A has a CI lower bound above 0 in both waterways"), pinned the test configuration (commit `02a2c6c`, train-only fitting, seed 0 headline with seeds 1–2 for stability, exact commands), added unseen longitude bands as a prespecified robustness analysis, disclosed the input-only fairway coverage summaries for the locked splits, and listed E − C in-area as exploratory. See `docs/05_protocol.md`, "V2 pre-test amendment". The frozen hypothesis text is unchanged.
- **Pre-test amendment 2 (21 Oct, before any test access):** extended `regime-report` from models A–D in the home area to all six models in the home area, Bornholm and Skagen (reporting only; regimes, thresholds, metrics and decision rules unchanged). Checked on validation: regime means reproduce each run's overall FDE exactly; reports written for `val`, `transfer_val` Bornholm and Skagen. The in-area vessel-held-out validation run was re-run with E and F because the report refused the older A–D run. Pinned commit moves from `02a2c6c` to `9491f7d`. Recorded the reason for the stronger V2-H2 rule (the original rule could be met by an inconclusive result) and added the original rule as a secondary sensitivity analysis. See `docs/05_protocol.md`, "V2 pre-test amendment 2".

## 2026-10-21 (Wed, 20:51–22:05 UTC), V2 TEST RUN COMPLETE
- Single confirmatory pass, exactly as listed in `docs/05_protocol.md` amendments 1 and 2, at commit `e0437e9` (code and configuration identical to pinned `9491f7d`). The four commits up to `e0437e9` were pushed before the run. Each command was run once, all exited 0; no reruns.

| Start (UTC) | End | Command |
|---|---|---|
| 20:51:36 | 20:51:47 | `baselines --split test` |
| 20:51:47 | 20:51:55 | `baselines --split transfer_test --region bornholm` |
| 20:51:55 | 20:52:04 | `baselines --split transfer_test --region skagen` |
| 20:52:04 | 21:08:15 | `gbm --split test --seeds 0 1 2` |
| 21:08:15 | 21:25:56 | `gbm --split transfer_test --region bornholm --seeds 0 1 2` |
| 21:25:56 | 21:41:06 | `gbm --split transfer_test --region skagen --seeds 0 1 2` |
| 21:41:06 | 21:43:53 | `gbm --split test --holdout-eval-vessels` |
| 21:43:53 | 21:47:35 | `gbm --split transfer_test --region bornholm --holdout-eval-vessels` |
| 21:47:35 | 21:51:22 | `gbm --split transfer_test --region skagen --holdout-eval-vessels` |
| 21:51:22 | 22:05:01 | `gbm --split test --spatial-holdout` |
| 22:05:01 | 22:05:04 | `regime-report --split test` |
| 22:05:04 | 22:05:06 | `regime-report --split transfer_test --region bornholm` |
| 22:05:06 | 22:05:09 | `regime-report --split transfer_test --region skagen` |

All with `--confirm-test`. Run folders `results/v2/runs/20261021T2*`; tables in `results/v2/tables/*test*`.

- **V2-H1 SUPPORTED.** `E_fairway − A_motion`, paired FDE@20 (m, 95% CI): home −490 (−523 to −457); Bornholm −127 (−157 to −106); Skagen −95 (−123 to −74). Upper bound below 0 in all three settings.
- **V2-H2 SUPPORTED** under the amended (primary) rule. `C_location − A_motion`: Bornholm +1,231 (+1,142 to +1,320); Skagen +476 (+429 to +528). Lower bound above 0 in both waterways. Sensitivity: also supported under the original rule.
- FDE@20 (m), seed 0:

| Model | Home | Bornholm | Skagen |
|---|---:|---:|---:|
| CV | 1,566 | 569 | 846 |
| A motion | 1,292 | 585 | 844 |
| B + vessel | 1,152 | 592 | 822 |
| C + raw location | 872 | 1,816 | 1,320 |
| D all (raw location) | 851 | 2,026 | 1,183 |
| E + fairway | 802 | 459 | 749 |
| F all (fairway) | 768 | 470 | 740 |

- Validation and test agree closely (E − A val/test: −476/−490, −110/−127, −90/−95; C − A in waterways: +1,194/+1,231, +479/+476).
- Seed stability (FDE@20, seeds 0/1/2): A and E vary by at most 2 m in every setting. C is unstable in the transfer waterways (Bornholm 1,816/1,816/2,218; Skagen 1,320/1,279/1,229), consistent with tree extrapolation outside the training coordinate range. The headline uses seed 0 as prespecified.
- Robustness (prespecified, not headline). E − A: home with unseen vessels −453 (−476 to −427); Bornholm with unseen vessels −126 (−152 to −106); Skagen with unseen vessels −103 (−132 to −81); home with unseen longitude bands −452 (−494 to −416). C − A in unseen longitude bands +1,090 (+1,004 to +1,185), reproducing the V1 H4b result on new data.
- Regimes (primary regime analysis, A–F). E − A has a CI below 0 in every regime and setting except Skagen low-speed (+9, −15 to +32). C − A is below 0 in every home regime, but above 0 in steady, turning and speed-changing in both waterways. Threshold sensitivity: E − A has a CI below 0 in 50/50 cells (home), 50/50 (Bornholm) and 40/41 (Skagen, one cell above 0); C − A is above 0 in 32 (Bornholm) and 31 (Skagen) cells and below 0 in none.
- Exploratory (descriptive, no claim): home E − C −70 m; F − E home −35, Bornholm +11, Skagen −10 m.
- The test and transfer_test splits are now spent. Any further development uses validation data only and is reported as post hoc.

## 2026-10-22 (Thu), V1–V2 write-up and corrections
- Drafted the V1→V2 updates to the README, `06_results.md`, `04_methods.md` (new V2 section), `07_limitations.md`, `00_plan.md` and the preliminary summary, after an external review of the drafts. Setting labels now separate "held-out longitude bands" (local spatial extrapolation) from "independent waterway" (Bornholm, Skagen); V1 hypotheses are referred to as V1-H1 to V1-H4b in combined documents.
- **Correction (feature count):** the fairway group has 14 features (5 at the anchor plus 3 at each of the 5, 10 and 20-min points), not 13 as written in the 18 Oct entry above and in the message of commit `02a2c6c`. E has 35 features and F has 39; the stored run summaries list them.
- **Correction (sensitivity denominator):** in the 21 Oct test entry, "40/41 (Skagen, one cell above 0)" is wrong. Each setting has 50 regime × threshold cells (150 in all). In Skagen, E − A has a CI below 0 in 40 of 50 cells, a lower point estimate in 42, and a CI above 0 in one (low-speed threshold 3 kn: +37 m, +13 to +64); all 10 cells without a CI below 0 are low-speed. Overall: CI below 0 in 140 of 150 cells. The cells share windows and are a descriptive robustness check, not independent tests.
- **Correction (validation–test agreement):** validation and test paired differences agree within 17 m for the V2-H1 comparisons but within 37 m for V2-H2 (Bornholm C − A +1,194 validation, +1,231 test). No hypothesis outcome changes.
- **Post-test code (reporting only):** added `summary-figure --v2` (`src/morva/cli.py`, `src/morva/viz/plots.py`) to draw `results/v2/figures/transfer_test.png` from the stored test summaries. It reads saved results only; no model was fitted or evaluated, and no test outcome was recomputed.
- Removed the tool acknowledgement section from the README.

## 2026-10-23 (Fri), V3 data feasibility and split
- Planned V3 (`docs/00_plan.md`): calibrated intervals, 60-minute horizons, transfer to the USA, map-history needs; interactions moved to V4, behaviour deviation to V5; Finland deferred (no historical archive).
- US data: NOAA/BOEM Marine Cadastre 2025 daily files. Downloaded the map-period and validation days only (19 Sep–15 Oct 2025, 27 files, 6.3 GB, `data/raw/us` via the raw store); every file matches the server's byte size and passes `zstd -t`. No test-period file (16–29 Oct 2025) was downloaded. Provenance manifests for the US files follow when the US adapter exists.
- One-day traffic count on 24 Sep 2025 (a map-period day; Class A; moving vessel-minutes) set the US boxes before any model was run: Salish Sea primary, Houston optional and reported overall and merchant-only. A Puget Sound-only box was rejected (133 moving vessels, 17 merchant).
- **V3 split and regions set before any V3 validation analysis**, in new files `configs/v3/data.yaml` and `configs/v3/experiment.yaml` (V2 configs unchanged): train 19 Sep–6 Oct, model selection 7–11 Oct, interval calibration 12–15 Oct, test 16–29 Oct (locked), in 2026 for Danish regions and 2025 for US regions; 20-minute history and 60-minute future. Fixed: sources, regions, calendars, windows and split. Provisional until the V3 freeze: fairway, GBM and uncertainty settings. `tests/test_v3_config.py` guards the fixed parts.
- **V3 infrastructure (no validation analysis run):**
  - Multi-source ingestion: `sources.py` reads V1/V2 single-source and V3 multi-source configs; new Marine Cadastre 2025 adapter (`ingestion/marinecadastre.py`, `.csv.zst` via `zstandard`) maps fields, numeric ship-type codes and navigational status onto the DMA canonical schema and keeps Class A only. On the real 24 Sep 2025 file it reproduces the box traffic count exactly (Salish Sea 256 moving vessels / 50,958 vessel-minutes; Houston 488 / 74,220) with a schema identical to the DMA interim files.
  - Per-region calendars with a calibration block (`resolve_calendars`, `assign_calendar_split`); flow maps use each region's own training block.
  - 60-minute windows and horizon labels taken from the configuration (tables show FDE@60 and errors at 5–45 min for V3, unchanged FDE@20 for V2).
  - Quantile residual model (`models/quantile.py`) and split-conformal 2-D boxes (`evaluation/conformal.py`), and a new `morva intervals` command with home or local (`--local-calibration`) calibration and vessel-grouped coverage intervals.
  - Tests (33 pass) cover the adapter, calendars, conformal boxes and the quantile model. A test caught a bug during development: the conformal offset used the empirical quantile at k/n with method "higher", which picks the next order statistic up and over-widens the boxes; it now takes the k-th smallest score, k = ceil((n + 1) × level), and is infinite when k > n.
  - `make smoke-v3` runs the full V3 chain on synthetic DMA and Marine Cadastre data. Synthetic coverage (56–68% for nominal 80%) reflects one synthetic day and tiny calibration sets, not the method.
  - V2 regression: rebuilding the real V2 windows and flow features with the new code reproduces the committed V2 split and fairway summaries byte for byte.
  - Provenance manifests written for the 27 US files. The map-history option (`map_history_days`, RQ4) is configured but not yet implemented.

## 2026-10-24/25, V3 VALIDATION (model selection 7–11 Oct; calibration 12–15 Oct used only inside `intervals`)
- Built V3 data at `6e3e38c`: 27 DMA and 27 Marine Cadastre days; windows per region on its own calendar; no test windows exist (latest labelled window ends 15 Oct). Validation windows: home 80,145; Bornholm 25,021; Skagen 44,871; Salish Sea 34,247; Houston 54,432.
- Code added before the runs (uncommitted at run time): `intervals --sweep` (fit once, evaluate home and every waterway with home and local calibration); quantiles reduced to the 80%/90% bounds [0.05, 0.1, 0.9, 0.95] to halve fitting time.
- Runs: baselines (5), models A–F (5), interval sweeps for E and A. Paused once on 23 Oct at 09:46 UTC after the Bornholm model run to free the machine; resumed 24 Oct 23:47 UTC with the remaining commands only. No run was repeated.
- **Point forecasts, mean error at 20 / 60 min (m):**

| Setting | CV | A motion | C raw location | E fairway | E − A at 60 (95% CI) | C − A at 60 | E vs A, 20 / 60 min |
|---|---|---|---|---|---|---|---|
| Home | 1,589 / 7,983 | 1,285 / 5,817 | 835 / 2,956 | 783 / 3,420 | −2,397 (−2,643 to −2,172) | −2,861 | −39% / −41% |
| Bornholm | 531 / 3,283 | 552 / 3,696 | 2,118 / 9,553 | 410 / 2,416 | −1,280 (−1,422 to −1,154) | +5,857 | −26% / −35% |
| Skagen | 891 / 4,940 | 883 / 4,807 | 1,484 / 6,984 | 762 / 3,935 | −872 (−1,059 to −713) | +2,177 | −14% / −18% |
| Salish Sea | 2,716 / 11,347 | 2,200 / 7,547 | 3,329 / 13,537 | 1,798 / 6,368 | −1,179 (−1,357 to −1,014) | +5,990 | −18% / −16% |
| Houston | 1,509 / 6,086 | 1,286 / 4,580 | 2,032 / 9,049 | 1,256 / 4,768 | +187 (+103 to +305) | +4,469 | −2% / +4% |

- Fairway context transfers to the USA on validation: in the Salish Sea E improves on A by 18% at 20 min and 16% at 60 min. In Houston it does not help: E is slightly worse than A at 60 min. Houston merchant-only (cargo and tanker, 6,697 windows): FDE@60 CV 7,817, A 7,888, E 7,836; for service craft (tugs and towboats, 35,695 windows) E is worse than A (4,302 vs 4,016 m).
- Raw coordinates fail in every independent waterway, including both US areas (C − A +2,177 to +5,990 m at 60 min).
- New in-area observation: at 60 min raw location beats fairway context at home (2,956 vs 3,420 m), whereas at 20 min E is better (783 vs 835 m).
- E's relative gain over A grows with horizon in Bornholm (26 → 35%) and Skagen (14 → 18%) but not in the Salish Sea (18 → 16%), so draft V3-H3 is not supported on validation.
- **Intervals (conformal boxes; coverage on validation days):** home calibration gives nominal coverage at home (E: 80% boxes 79.5% at 20 min and 79.1% at 60; 90% boxes 89.7% and 89.4%). It does not transfer: Bornholm over-covers (E 86% / 83% for 80% boxes), Skagen under-covers at 60 min (69%), and the US areas under-cover badly (Salish Sea 61% / 58%; Houston 50% / 38%). Local calibration on the region's own four calibration days restores near-nominal coverage everywhere (E, 80% boxes at 20 / 60 min: Bornholm 80.0 / 81.2%, Skagen 79.3 / 79.7%, Salish Sea 78.2 / 78.8%, Houston 77.7 / 79.4%; 90% boxes 88.7–91.2%).
- Fairway context makes intervals much narrower than motion-only at the same coverage (home 80% boxes at 20 min: half-widths 876 / 796 m for E vs 1,400 / 1,599 m for A). With home calibration, E's narrower boxes under-cover more in the US than A's (Houston 80% at 60 min: E 38%, A 78%).
- Draft V3-H1 (home calibration within ±3 points at home, Bornholm and Skagen) is not supported on validation: it holds at home only. These results are validation-informed and will shape the V3 hypotheses before the freeze. Map-history (RQ4) and junction features (RQ5) are not yet run.
- **25 Oct, reporting change before the V3 freeze:** `gbm` now reports paired differences (vessel-grouped 95% CI) at every horizon, not only ADE and the final horizon (`paired_summaries` in `evaluation/metrics.py`, with a test), saves per-sample errors at each horizon, and adds a table of paired differences at earlier horizons. Model fitting and predictions are unchanged. Check: the Salish Sea validation run was repeated once with the new code (`20261025T163105Z`); every point metric and the paired ADE and 60-minute differences are identical to the first run (`20261025T001303Z`). New paired differences at 20 min in the Salish Sea: E − A −402 m (−458 to −356); C − A +1,128 m (+965 to +1,325).
- **25 Oct, Houston validation repeated** with per-horizon reporting (`20261025T190037Z`); every point metric and the paired ADE and 60-minute differences are identical to the first run (`20261025T002558Z`). New paired differences at 20 min in Houston: E − A −30 m (−55 to −3), so fairway context gives a small gain at 20 min that reverses by 60 min (+187 m); C − A +746 m (+689 to +806). The V3 validation section of `docs/06_results.md` is generated from the saved run summaries.

## 2026-10-26 (Mon), V3 freeze and US test-file download
- V3 hypotheses and the test pass frozen in `126dda2` (26 Oct 08:39), before any V3 test-period file was downloaded or inspected; pinned code `ba7032c`. A data-preparation section was added to the frozen protocol before the commit (download, verification, manifests, then `ingest`, `clean`, `windows`, `fairway`).
- After the freeze: downloaded the 14 Marine Cadastre test files (2025-10-16 to 2025-10-29) to the raw store; every file matches the server's byte size and passes `zstd -t`; manifests written. They are deliberately not linked into `data/raw/us` and nothing has been ingested or run. The Danish test files (2026-10-16 to 2026-10-29) are not yet published (latest DMA file at the freeze: 2026-10-23); data preparation and the test pass wait until all 28 test files are present.
- Downloaded the 8 Danish test files already published (2026-10-16 to 2026-10-23) to the raw store after the freeze; every file matches DMA's byte size and passes `unzip -t`; manifests written. Not linked into `data/raw` and not ingested. The remaining 6 (24–29 Oct) follow once DMA publishes them (a one-time check is scheduled for 1 Nov).
- **Dry run of the frozen test pass on synthetic data:** the 12 commands in the protocol were run once, in order, with `--synthetic` (outputs only under `results/v3/_synthetic`), after a scratch script added synthetic voyages in Skagen and Houston so every region has test windows (no repository code changed). All 12 commands exited 0, including the sweep's skipped local calibration for a region without calibration windows. The runner's command list was checked line by line against the frozen protocol, and the test lock refused `test` and `transfer_test` commands without `--confirm-test`. No real test windows exist and no real test output was produced.


## 2026-11-01 (Sun), V3 single test pass
- DMA published 2026-10-28 and 2026-10-29 by 1 Nov. Downloaded the remaining 6 Danish test files (2026-10-24 to 2026-10-29); every file matches DMA's byte size and passes `unzip -t`; manifests written. All 28 test files (14 DMA, 14 Marine Cadastre) linked into `data/raw` and `data/raw/us`. Run code and configurations identical to pinned `ba7032c` (`git diff ba7032c HEAD -- src configs pyproject.toml uv.lock` empty).
- **Data preparation** (V3 configs; ingest 15:04–15:08, clean –15:14, windows –15:18, fairway –15:19 UTC; all exit 0). Window counts before → after: train, validation and transfer-context windows identical in every region (same vessel and anchor time for every window). Calibration gained 84 windows and lost none: home 66,974 → 66,982; Bornholm 20,330 → 20,333; Skagen 39,675 → 39,681; Salish Sea 36,761 → 36,785; Houston 48,628 → 48,671. All added windows are anchored at 23:00 UTC on 15 Oct (Houston 22:59–23:00), the last anchor whose 60-minute future fits the calibration block, which tracks reach now that the data no longer end at 16 Oct, as anticipated in the protocol. Test windows: home 230,570; Bornholm 76,694; Skagen 146,955; Salish Sea 110,193; Houston 179,930.
- **Test pass:** the 12 frozen commands run once, in order, from a runner whose command list was extracted verbatim from `docs/05_protocol.md`. Every command exited 0; none was repeated.

| # | Command | Start–end (UTC) | Run directory |
|---|---|---|---|
| 1 | baselines test | 15:20:22–15:20:44 | `20261101T152034Z_baselines_test` |
| 2 | baselines transfer_test bornholm | 15:20:44–15:20:57 | `20261101T152055Z_baselines_transfer_test_bornholm` |
| 3 | baselines transfer_test skagen | 15:20:57–15:21:13 | `20261101T152108Z_baselines_transfer_test_skagen` |
| 4 | baselines transfer_test salish_sea | 15:21:13–15:21:28 | `20261101T152124Z_baselines_transfer_test_salish_sea` |
| 5 | baselines transfer_test houston | 15:21:28–15:21:47 | `20261101T152139Z_baselines_transfer_test_houston` |
| 6 | gbm test | 15:21:47–15:34:35 | `20261101T153434Z_gbm_test` |
| 7 | gbm transfer_test bornholm | 15:34:35–15:46:30 | `20261101T154630Z_gbm_transfer_test_bornholm` |
| 8 | gbm transfer_test skagen | 15:46:30–15:58:43 | `20261101T155843Z_gbm_transfer_test_skagen` |
| 9 | gbm transfer_test salish_sea | 15:58:43–16:08:35 | `20261101T160834Z_gbm_transfer_test_salish_sea` |
| 10 | gbm transfer_test houston | 16:08:35–16:18:50 | `20261101T161849Z_gbm_transfer_test_houston` |
| 11 | intervals test E_fairway --sweep | 16:18:50–16:26:51 | `20261101T162450Z_intervals_E_fairway_*` (9 folders) |
| 12 | intervals test A_motion --sweep | 16:26:51–16:32:43 | `20261101T163100Z_intervals_A_motion_*` (9 folders) |

- **Decision** (`scripts/v3_decide.py results/v3 --split test`, written to `results/v3/tables/v3_decision_test.md`): V3-H1, V3-H2, V3-H3 and V3-H4 all supported. Salish Sea E − A: −396 m (−442 to −348) at 20 min, −1,236 m (−1,385 to −1,097) at 60 min; C − A: +1,156 m (+993 to +1,343) and +6,006 m (+5,000 to +7,033). Local-calibration coverage of E boxes in Bornholm, Skagen and the Salish Sea 78.9–82.3% (80% boxes) and 89.0–91.7% (90% boxes), all 12 within ±3 points; home coverage at home 79.0 / 78.5% and 89.1 / 88.8%.
- **1 Nov 2026, post-test visualisation (reporting only):** added `scripts/v3_figure.py` and generated `results/v3/figures/v3_summary_test.png` from the saved summaries of the single locked test pass (paired E − A differences at 20 and 60 min with 95% CIs for all five regions including Houston; 60-minute coverage of E's 80% and 90% boxes under home and local calibration). No model was rerun, no metric, subgroup or decision rule was added, and no hypothesis decision changed; the script reuses `v3_decide.load`, which refuses more than one run per command. The figure replaces Table 4 in `paper/preliminary_summary.md`. Package code pinned at `ba7032c` is unchanged.

## 2026-11-03 (Tue), V4 data access check and roadmap change
- Checked open sources for a Norwegian V4. Kystverket Historisk AIS: NLOD 2.0, ordered by date range and area, Parquet or CSV by email, up to one year per order; earliest date and reporting interval not yet confirmed (needs a test order). MET Norway on thredds.met.no: MEPS archive present to Nov 2026 (domain includes Denmark); NorKyst v3 hourly archive 2023–2026, CC BY 4.0 in file metadata. A coarse grid check shows NorKyst covers Skagen, Oslofjord and Bergen but only about 1% of the home area and none of Bornholm. Kartverket depth contours CC BY 4.0. Older NorKyst-800 ends Oct 2025; NORA3 ends Dec 2021.
- Roadmap: V4 proposed as Norwegian waters + deviation screening + wind/current feature sets; interaction moves to V5 (`docs/00_plan.md`). Nothing set or frozen.

## 2026-11-04 (Wed), Kystverket HAIS test order and reader
- Test order placed by the author on 3 Nov: 24 Sep 2026, Oslofjord and Bergen approach (WKT in the manifest). Delivered as a zip with `position/hais_2026-09-24.snappy.parquet` (2.13 M rows, 601 MMSIs). Raw files moved to `data/raw/no/` (git-ignored); manifests written. (Later the same day renamed into `orders/` and `checks/`; see `data/README.md`.)
- The data are full-rate shore-station AIS: Class A moving vessels report every 6–7 s (median), denser than DMA. Gaps over 180 s are rare (< 0.05%), so the V1–V3 gap rule works unchanged. Bergen approach traffic is close to Skagen's (222 vs 262 moving vessels on the same calendar day); Oslofjord carries about half.
- The position file has no static fields (ship type, dimensions). Feature sets without vessel attributes (A, C, E and the planned G, H) are unaffected; ship-group reporting needs another source (to ask Kystverket, ais@kystverket.no).
- Polars cannot read the file's Spark `geometry` column ("LogicalType union has no variant set"), so the reader loads the other columns with PyArrow.
- Added `morva.ingestion.kystverket` (format `kystverket_hais`) and a schema test. Ingesting the sample day: 2,074,280 Class A shore rows in the two boxes after removing 4,722 exact duplicates.
- Only this one map-period day has been inspected. The V4 training area, regions and split are not set yet.

## 2026-11-04 (Wed), V4 training area and draft split
- Decision (author): train V4 in Norwegian waters. Reason: only NorKyst v3 gives currents, and it covers Norway and Skagen but almost none of the Danish home area; the Bergen-approach count shows enough traffic to train on.
- Drafted `configs/v4/data.yaml` and `configs/v4/experiment.yaml`, guarded by `tests/test_v4_config.py`. Home `west_coast` 59.0–61.2° N, 4.4–6.0° E (Karmsund to Fedje/Mongstad), provisional until a one-day count on 24 Sep 2026; it contains the Bergen test box. Transfer: Oslofjord (box from the test order) and Skagen (V2/V3 box).
- Calendars: `no2026` uses the V3 dates in 2026 (train 19 Sep–6 Oct, val 7–11, calib 12–15, test 16–29 Oct); no Norwegian day has been used before. `dk2026b` for Skagen: 19 Sep–29 Oct builds the flow map only (those days include spent V2/V3 validation and test days, used here for traffic history, never for evaluation), then val 30 Oct–3 Nov, calib 4–7 Nov, test 8–21 Nov. Skagen's map history is therefore 41 days against 18 in Norway; reported as a difference.
- Feature sets A, C and E for now; B, D and F dropped (no static data in HAIS); G (wind) and H (wind + current) to be added with their readers. No spatial hold-out by longitude bands: the Norwegian home area runs north–south, and Oslofjord and Skagen provide the transfer tests.
- Next: author orders 24 Sep 2026 for the west_coast box to fix it; then the map, validation and calibration days (19 Sep–15 Oct) for both Norwegian boxes. Test days only after the V4 freeze.

## 2026-11-04 (Wed), deviation module (V4 RQ1, RQ2)
- Added `morva.anomaly.deviation`; no data run yet. Every detector is a score per window and horizon prefix (a running maximum over knots, so it can be computed once that much of the future has been observed), turned into a conformal p-value against normal calibration windows: p = (1 + #{calibration scores >= score}) / (n + 1). Flagging at p <= alpha then has a false-alarm rate of at most alpha per horizon for exchangeable windows; first-flag (any-horizon) false alarms are reported separately.
- Model score: excess of the true residual outside the V3 quantile box, in units of the box half-width, worse axis. Rule scores, calibrated the same way so all detectors are compared at the same false-alarm rate: distance from the constant-velocity forecast, largest course change, largest speed change.
- Injected deviations, applied to the observed future of real windows from a chosen onset step (history unchanged): turn (total angle at a set rate), stop (linear deceleration), speed change (factor) and position jump (fixed offset, random bearing; a data fault). Injection magnitudes and onsets are to be fixed before the V4 freeze.
- Tests: p-value formula and false-alarm control on exchangeable data, injection geometry, rule scores, detection summary.

## 2026-11-04 (Wed), deviation trial on V3 Danish validation windows (development only)
- Added the `deviation` command. Trial: `morva --data-config configs/v3/data.yaml --exp-config configs/v3/experiment.yaml deviation --split val --results-dir results/v4/trials` (E_fairway; 9 min 58 s). Quantile model fitted on V3 home train (316,680 windows); detectors calibrated on home calib 12–15 Oct (57,134 windows) and evaluated on home val 7–11 Oct (68,952 windows, 734 vessels), anchor speed >= 5 kn. No test windows were read. These are V3 development days, so this is a method check, not V4 evidence.
- First-flag uses p <= alpha / 7 (Bonferroni over horizons), added after a synthetic smoke run showed first-flag false alarms well above alpha with p <= alpha at every horizon.
- Calibration holds: per-horizon false alarms 4.5–5.4% at alpha 0.05 and 0.8–1.2% at 0.01 for every detector; first-flag false alarms 1.4–3.0% at 0.05.
- At the same false-alarm rate the model box score detects far more injected deviations than the rules. At 20 min (per-horizon, alpha 0.05): model 54% (turn 30°), 67% (turn 60°), 68% (stop), 58% (half speed), 61% (1.5× speed), 56% (500 m jump); distance from CV 4–8%; turn rule 2–17%; speed rule 5–8% except stop 50% and jump 49%. First flag (alpha 0.05 / 7): model 12–37% with a median delay of 0–10 min; rules 1–9%.
- Reading: in normal traffic, large CV distances, turns and speed changes are common at 20–60 min, so context-free thresholds calibrated on all traffic catch little. The model's box already expects fairway-following turns, so a deviation from the expected path stands out. The speed rule's jump result fits a data fault looking like an implausible speed.
- Limits: injected deviations are simple and of fixed size; real anomalies may look different. Magnitudes, onset and the 5 kn filter are provisional and must be fixed before the V4 freeze.

## 2026-11-04 (Wed), deviation trial in the Salish Sea (development only)
- Same command with `--split transfer_val --region salish_sea` (11 min). Model trained on the Danish home area only; detectors calibrated locally on Salish Sea transfer_calib (12–15 Oct 2025, 26,704 windows) and evaluated on transfer_val (7–11 Oct 2025, 24,689 windows, 364 vessels), anchor speed >= 5 kn. No test windows read.
- Calibration is slightly above nominal: per-horizon false alarms 5.3–6.2% at alpha 0.05 and 1.0–1.7% at 0.01. As in V3 validation, the calibration days here come after the evaluated days, which may account for some of the gap.
- The model box score still leads, at about half its home-area rate. At 20 min (alpha 0.05): model 27–36% across the six deviations (home 54–68%); rules 2–12%. First flag: model 4–15%, rules 1–4%.
- The speed rule no longer catches stops (12% vs 50% at home) or jumps (8% vs 49%). Likely cause, not checked: the US source reports about every 80 s and is resampled to one minute, so normal one-step speeds are noisier and the calibrated threshold is higher.
- Reading: deviation screening transfers to another country with local calibration, but loses sensitivity where forecasts are less certain (Salish Sea boxes are wider than at home). Development result only.

## 2026-11-04 (Wed), V4 deviation settings fixed; wind and current readers
- Deviation settings fixed in `configs/v4/experiment.yaml` before any V4 validation analysis: 80% box, alpha 0.01 and 0.05 (primary 0.05; first flag alpha / 7), onset 10 min into the forecast, anchor speed >= 5 kn (the moving-regime limit). Size ladders: turns 15/30/60/90° at 10°/min (half each way), stop over 5 min, speed ×0.5/0.75/1.25/1.5, position jumps 200/500/1000 m, plus an unchanged control copy whose detection rate must equal the false-alarm rate. Chosen from practice, not tuned on the V3 trials.
- Added `morva.context.environment` and the `environment` command. MEPS 10 m wind (`meps25epsarchive`, deterministic 2.5 km): each hour comes from the run started 3–5 h earlier, so only forecasts that existed before the valid time are used. NorKyst v3 surface current (`fou-hi/norkystv3_his_files`, `_m00_AN`, every second 800 m point): hourly analyses, which use same-day observations; stated as a limitation. Data are read over OPeNDAP ASCII (no new dependency), only around each region, and cached per day in `data/v4/env/` (git-ignored).
- Checks on 24 Sep 2026 around Bergen: MEPS 24 hourly fields, mean 5.1 m/s; NorKyst 24 hourly fields, mean |u| 0.10 and |v| 0.18 m/s (13 s per day). MEPS `wind_direction` is relative to true north: against the grid-relative direction it differs by −10.3° at 3.5° E and +1.7° at 17.0° E, matching the Lambert grid convergence (lon − 15°) × sin 63.3°. NorKyst packing: Int16, scale 0.001, fill −32767.
- Features at the forecast origin, relative to the vessel's course: wind speed, along-course and starboard components of the wind (towards which it blows), and the same for the surface current. New sets G_wind (E + wind) and H_wind_current (G + current). Not yet run: needs V4 windows.

## 2026-11-05 (Thu), V4 home box fixed from the west-coast check order
- Check order (placed 4 Nov, delivered 5 Nov): 24 Sep 2026, west-coast box. Stored as `data/raw/no/orders/2026-11-04_check_west_coast.zip` and `checks/hais_2026-09-24_check_west_coast.snappy.parquet` (an identical second extracted copy was removed); manifests written. The file covers exactly 59.0–61.2° N, 4.4–6.0° E: 3.07 M rows, 817 MMSIs, median reporting interval 6 s for moving Class A.
- Count (Class A, shore stations, > 5 kn, vessel-minutes): 439 moving vessels and 109,582 vessel-minutes (south of 60° N 230 / 47,830; north 284 / 61,752). The Danish V1–V3 home area on the same day: 397 and 104,756. Traffic is comparable, so the box is fixed unchanged (`configs/v4/data.yaml`). Only this map-period day was inspected; no model has been run on Norwegian data.
- Next: the author orders 19 Sep–15 Oct 2026 for west_coast and Oslofjord in one order (daily files to the top of `data/raw/no/`).

## 2026-11-06 (Fri), V4 main order, Skagen validation days and data preparation
- Main HAIS order (placed by the author 5 Nov, delivered 6 Nov, 3.14 GB): 27 daily files, 19 Sep–15 Oct 2026, west_coast and Oslofjord in one order; every day spans 00:00–23:59 UTC with both areas present; no day after 15 Oct. Stored as `orders/2026-11-05_main_west_coast_oslofjord_0919-1015.zip`, daily files extracted to the top of `data/raw/no/`, manifests written. Its 24 Sep west-coast row count equals the check order's (3,067,524).
- DMA files for Skagen validation (30 Oct–3 Nov 2026, 3.05 GB) downloaded on 6 Nov from aisdata.ais.dk with the author's approval; sizes match the server listing, `unzip -t` passes, manifests written. Calibration days 4–7 Nov were not yet published (latest DMA file: 3 Nov); no Skagen test day downloaded.
- `ingest` (73 files, 10 min), `clean` (15 min), `windows` (7 min), `fairway` (1 min). Windows: west_coast train 376,524 / val 101,559 / calib 89,511; Oslofjord context 81,386 / val 21,329 / calib 20,696; Skagen context 429,281 / val 59,505 (calib pending). Fairway features for 97–99% of windows. Clean: west_coast 7,825 segments from 1,349 vessels, Oslofjord 3,019 from 364, Skagen 8,211 from 2,942.
- `environment` needed two fixes: (1) two MEPS runs are missing from the archive (22 Sep 09Z, 30 Sep 21Z); their hours now come from the previous run (leads 6–8 h, still issued before the valid time; `lead_h` is stored). (2) THREDDS once returned a DAP `Error {` body with status 200 for a NorKyst request that succeeded on retry; requests are now retried up to four times on such errors, 5xx and timeouts. Cache: 202 region-days, 195 MB.
- Coverage: wind for 100% of windows in every region; surface current for 98.5% on the west coast, 84% in the Oslofjord (inner fjord outside the 1.6 km sampling) and 99.98% at Skagen. Mean current 0.21 / 0.16 / 0.36 m/s (90th percentile 0.46 / 0.35 / 0.70), 90th-percentile wind 11.0 / 9.4 / 12.8 m/s. No model has been run on V4 data.
- Skagen windows and features must be rebuilt once its calibration days are published and downloaded.

## 2026-11-06 (Fri), V4 validation runs (Norway home; Oslofjord and Skagen transfer)
- Chain (1 h 29 min): `baselines` and `gbm` on val, transfer_val oslofjord and transfer_val skagen; `intervals --sweep` for A_motion, E_fairway and H_wind_current; `deviation` with E on val and on Oslofjord transfer_val (local calibration), and with H on val. Validation, calibration and context windows only; no test file exists on disk.
- Point forecasts, FDE@60 (m): west_coast CV 11,674 / A 5,494 / C 3,935 / E 4,375 / G 4,393 / H 4,379; Oslofjord CV 9,486 / A 5,149 / C 6,364 / E 4,159 / G 4,114 / H 4,158; Skagen CV 4,481 / A 4,349 / C 9,630 / E 3,634 / G 3,647 / H 3,647. E − A: −1,119 (−1,315 to −959) home, −990 (−1,285 to −746) Oslofjord, −714 (−830 to −605) Skagen. C − A: +1,215 Oslofjord, +5,281 Skagen (CIs above zero). The V1–V3 pattern holds with training in another country.
- Wind and current add nothing measurable to point forecasts: G and H stay within ±45 m of E at 60 min in every region, inside the confidence intervals.
- Boxes (E): home-calibrated coverage at home 81.8 / 81.3% (80% box, 20 / 60 min) and 90.8 / 90.6% (90% box). Oslofjord with home calibration 68.0 / 70.7% and 82.1 / 85.1% (too narrow); local calibration 80.6 / 80.6% and 90.5 / 90.0%. Skagen with home calibration 82.0 / 76.6% and 90.0 / 86.4% (local calibration waits for its calib days). E's 80% box at 60 min is narrower than A's (along-track half-width 5.5 vs 7.1 km at home); H's matches E's.
- Deviation screening (E, alpha 0.05, per horizon at 20 min): the unchanged control is flagged at 4.6–4.8%, equal to the false-alarm rate, as it must be. Home (78,568 windows, 638 vessels): model detection grows with size, turns 15/30/60/90° 15/26/37/41%, stop 40%, speed ×0.5 31% and ×1.5 34%, jumps 200/500/1000 m 9/32/53%; rules are near the false-alarm rate except the speed rule on 1000 m jumps (69%). Oslofjord with local calibration (12,999 windows, 135 vessels): model 9–16% for the 500 m and larger scenarios; the speed rule does better on stops (20%) and 500 m jumps (30%). H gives the same detection as E.
- Compared with the V3 Danish trial (model 54–68% at 20 min), detection at the Norwegian home area is lower (26–42% for the same scenarios); the boxes here are wider relative to the injected deviations. Not investigated further; validation only.

## 2026-11-06 (Fri), paired CIs for V4-H4 and V4-H5
- `gbm` now also compares every feature set that adds groups to E_fairway with E_fairway (V4: G − E, H − E). `deviation` now reports the paired detection gap, model minus each rule, per window and horizon with a vessel-bootstrap CI. Re-ran `gbm` on val and both transfer_val regions, and `deviation` (E) on val (42 min); point results match the earlier runs.
- H − E at 60 min: home +3 m (−19 to +23), Oslofjord −1 (−24 to +25), Skagen +12 (+4 to +21). G − E: +18 (+2 to +32), −44 (−74 to −14), +13 (+8 to +18).
- Detection gap at 20 min, model minus each rule, home: all 18 lower bounds above 0 for the six V4-H4 scenarios (closest rule +21.6 to +36.0 points); control gaps span 0; the speed rule beats the model only for 1,000 m jumps (−16.0, −20.1 to −11.5).
- Draft V4-H4 now requires the model to beat each rule (18 checks) rather than the best rule chosen afterwards.

## 2026-11-06 (Fri), V4 decision script
- Added `scripts/v4_decide.py` (tests: `tests/test_v4_decide.py`), written before the V4 freeze and before any V4 test data exist. It reads run summaries only and applies the draft rules: H1 and H2 4 CI checks each, H3 12 coverage checks, H4 18 detection-gap checks plus the control band, H5 one equivalence check. For the test split it refuses more than one run per command and refuses `--latest`.
- On validation (`--latest`, `results/v4/tables/v4_decision_val.md`): H1, H2, H4 and H5 supported; H3 undecided because Skagen's local calibration needs its 4–7 Nov days. If the rules change at the freeze, the script changes in the same commit.

## 2026-11-07 (Sat), author's rewording of the V4 draft hypotheses
- The author rewrote the status note, the statements and decision rules of V4-H1 to V4-H5 in their own words, and added a closing paragraph on how the five hypotheses relate. The decision rules are unchanged in substance and still match `scripts/v4_decide.py` (checked: regions, horizons, the ±3-point coverage band, the 18 model − rule checks at 20 min and p <= 0.05 with the 4–6% control band, and the ±150 m equivalence margin). The hypotheses remain a draft until the freeze.

## 2026-11-10 (Tue), Skagen calibration days and V4-H3 on validation
- DMA files for Skagen calibration (4–7 Nov 2026, 2.72 GB) downloaded on 10 Nov from aisdata.ais.dk with the author's approval; sizes match the server listing, `unzip -t` passes, manifests written. No Skagen test day (8–21 Nov) is on disk.
- `ingest` (4 new files, 1 min), `clean` (9 min), `windows` (3 min), `fairway` (1 min), `environment` (2 min, new days only). Skagen: 9,028 segments from 3,096 vessels; transfer_calib 48,496 windows; transfer_val 59,514 (was 59,505: nine windows near the 3/4 Nov boundary now come from segments that continue into the calibration days). Other regions unchanged. Current coverage at Skagen 99.98%.
- `intervals --sweep` for E, A and H (22 min). E at Skagen with local calibration: 80.1 / 79.8% (80% box, 20 / 60 min) and 90.3 / 90.0% (90% box); A and H also within 1 point of nominal. With home calibration Skagen stays at 82.0 / 76.6% and 90.0 / 86.4%. Home and Oslofjord coverage match the 6 Nov runs.
- Decision script on validation (`--latest`): V4-H1 to V4-H5 all supported. The gbm and deviation runs it reads for Skagen are from 6 Nov (59,505 windows); the nine-window difference does not affect any decision. The hypotheses are ready for the author's final review and the freeze.

## 2026-11-10 (Tue), pre-freeze consistency pass and V4 freeze
- Reran `baselines` and `gbm` on Skagen transfer_val (code at `ebed8c6`, 12 min) so every validation run uses the rebuilt 59,514 windows. E − A unchanged (−107 m at 20 min, −714 m at 60 min, same CIs); C − A +1,701 m (+1,503 to +1,934) and +5,281 m (+4,667 to +6,006), previously +1,702 and +5,281; H − E +12 m (+4 to +21), unchanged. Home deviation (V4-H4) not rerun: home windows did not change. `v4_decision_val.md` regenerated: H1–H5 supported, every Skagen run now on the rebuilt windows.
- Protocol: replaced the stale V4-H3 Skagen sentence with the local-calibration results (80.1, 79.8, 90.3, 90.0%); added "V4 frozen implementation and test pass" with the pinned commit (`ebed8c6`), the data-preparation commands, the 13 ordered test commands with `--confirm-test`, and the rule that the test decision is made without `--latest`. Hypotheses, margins and decision rules unchanged.
- Checked before freezing: Norway raw and interim data end 15 Oct 2026, Skagen raw data end 7 Nov 2026, environment caches end 15 Oct (Norway) and 7 Nov (Skagen); the split summary has no test or transfer_test windows. No V4 test-period file has been ordered, downloaded or inspected.
- **V4 hypotheses frozen 2026-11-10.**

## 2026-11-10 (Tue), V4 Norway test order received
- HAIS test order placed by the author after the freeze (`3ad0019`, pushed), delivered the same day (1.47 GB), stored as `orders/2026-11-10_test_west_coast_oslofjord_1016-1029.zip`; `unzip -t` passes. 14 daily files, 16–29 Oct 2026, extracted to `data/raw/no/`; no day outside the test period; manifests written. Only delivery checks were run (rows, time span, areas and receiver type per hour); nothing has been ingested and no model has seen test data.
- 13 of 14 days are complete (2.96–3.72 million rows, all 24 hours, both areas). **Ground-station gap:** no ground-station (G) data from 23 Oct 19:00 UTC to 24 Oct 15:55 UTC, and none after 24 Oct 19:48 UTC; 24 Oct has 327,661 G rows (four hours) against 2.9–3.7 million on other days. Satellite (S) rows, which the pipeline discards, continue as normal (about 21,000 a day). The gap is in the data as delivered; whether it is in the HAIS archive itself has not been checked.
- Re-ordered 23–24 Oct once (same areas and settings, author's decision, delivered 10 Nov, stored as `orders/2026-11-10_retest_west_coast_oslofjord_1023-1024.zip`). Both days are row-for-row identical to the first delivery (all non-geometry columns; 2,958,855 and 348,730 rows; ground-station hours unchanged), so the gap is in the HAIS archive, not in the export. The first delivery's files are kept. The test days are used as delivered: the pipeline ends tracks at the gap, so the period simply yields fewer test windows. This is recorded as a deviation from the data-preparation check (24 Oct spans 00:16–23:59 UTC with both areas present, but ground-station data cover only about four hours); no protocol rule, model or threshold changes.

## 2026-12-01 (Tue), V4 Skagen test files downloaded
- DMA files for the Skagen test period (8–21 Nov 2026, 14 files, 8.09 GB) downloaded on 1 Dec with the author's approval, after the V4 freeze (`3ad0019`); every size matches the server listing and `unzip -t` passes; manifests written. Download only, at the author's request: nothing has been ingested, no window has been built and no command has been run on the test split. All 28 V4 test files (Norway 16–29 Oct, Skagen 8–21 Nov) are now on disk. Free disk space after the download: 29 GB.

## 2026-12-01 (Tue), V4 data rebuild and the single V4 test pass
- Run with the author's approval at commit `49b1dc1` (code and configuration unchanged since the freeze `3ad0019`; later commits only add manifests and log entries). Manifests for all 28 test files had been written on delivery, so preparation started at `ingest`. Console output, the runner script and the timeline are in `results/v4/test_pass_logs/`.
- Rebuild (all exit 0, times UTC): `ingest` 15:01–15:05, `clean` 15:05–15:42, `windows` 15:42–15:55, `fairway` 15:55–15:57, `environment` 15:57–16:13.
- Window counts before → after: west_coast train 376,524 → 376,524, val 101,559 → 101,559, calib 89,511 → 89,514 (+3); Oslofjord transfer_val 21,329, transfer_calib 20,696 and transfer_context 81,386 unchanged; Skagen transfer_val 59,514 and transfer_context 429,281 unchanged, transfer_calib 48,496 → 48,503 (+7). The +3 and +7 are calibration windows at the 15/16 Oct and 7/8 Nov boundaries whose segments now continue into the test days, as anticipated in the protocol. New: home test 270,125, Oslofjord transfer_test 56,855, Skagen transfer_test 148,973 windows. Excluded windows: 492 → 739, 107 → 137, 1,189 → 1,773.
- Test pass, 13 commands run once in the frozen order, each with `--confirm-test`, all exit 0, no rerun:

| # | Command | Start–end (UTC) | Run directory |
|---|---|---|---|
| 1 | baselines test | 16:13:54–16:14:15 | `20261201T161405Z_baselines_test` |
| 2 | baselines transfer_test oslofjord | 16:14:15–16:14:26 | `20261201T161425Z_baselines_transfer_test_oslofjord` |
| 3 | baselines transfer_test skagen | 16:14:26–16:14:41 | `20261201T161436Z_baselines_transfer_test_skagen` |
| 4 | gbm test | 16:14:41–16:27:40 | `20261201T162739Z_gbm_test` |
| 5 | gbm transfer_test oslofjord | 16:27:40–19:10:31 | `20261201T191031Z_gbm_transfer_test_oslofjord` |
| 6 | gbm transfer_test skagen | 19:10:31–19:21:52 | `20261201T192151Z_gbm_transfer_test_skagen` |
| 7 | intervals E_fairway --sweep | 19:21:52–19:29:46 | `20261201T192821Z_intervals_E_fairway_*` (5 runs) |
| 8 | intervals A_motion --sweep | 19:29:46–19:36:27 | `20261201T193519Z_intervals_A_motion_*` (5 runs) |
| 9 | intervals H_wind_current --sweep | 19:36:27–19:47:17 | `20261201T194550Z_intervals_H_wind_current_*` (5 runs) |
| 10 | deviation test | 19:47:17–19:56:32 | `20261201T195632Z_deviation_E_fairway_test` |
| 11 | deviation transfer_test oslofjord | 19:56:32–20:04:46 | `20261201T200445Z_deviation_E_fairway_transfer_test_oslofjord` |
| 12 | deviation transfer_test skagen | 20:04:46–20:12:27 | `20261201T201227Z_deviation_E_fairway_transfer_test_skagen` |
| 13 | `v4_decide.py --split test` | 20:12:27–20:12:27 | `results/v4/tables/v4_decision_test.md` |

- Command 5 took 2 h 43 min against about 11 min on validation because the computer slept during the run; the process was suspended, not restarted, and completed normally (one run directory). A keep-awake assertion was held for the rest of the pass.
- **V4 test decision: V4-H1, V4-H2, V4-H3, V4-H4 and V4-H5 all supported.**
  - H1, E − A: Oslofjord −310 m (−394 to −233) at 20 min, −951 m (−1,226 to −723) at 60 min; Skagen −112 m (−137 to −91), −694 m (−815 to −597).
  - H2, C − A: Oslofjord +574 m (+455 to +726), +1,058 m (+705 to +1,484); Skagen +1,703 m (+1,534 to +1,903), +5,220 m (+4,669 to +5,864).
  - H3, E coverage (80% box 20/60 min, 90% box 20/60 min): home 80.4, 80.1, 90.1, 89.9%; Oslofjord (local calibration) 79.9, 79.6, 90.0, 89.3%; Skagen (local calibration) 79.7, 78.5, 89.6, 88.7%.
  - H4: all 18 model − rule detection gaps at 20 min have 95% CI lower bounds above 0 (smallest gap +20.8 points, turn_30 against cv_distance and speed); control false alarms 4.8%.
  - H5, H − E at 60 min, home: +5 m (−13 to +22), inside ±150 m.
- Per-sample files of commands 1, 4 and 6 are 79, 94 and 52 MB (GitHub warns above 50 MB, refuses above 100 MB); all test `per_sample.parquet` files are kept on disk only (author's decision, 1 Dec; ignored in `.gitignore`). All further analyses of V4 test data are post-freeze and exploratory.

## 2026-12-01 (Tue), V4 documentation after the test pass
- Added V4 to the methods (sources, regions, calendars, G/H features, deviation screening, decisions), results
  (validation summary, test results, detection tables, findings), data card (final build, test access, the 23–24 Oct
  gap), limitations, open questions, plan status and README. Added a post-test record to the protocol; the frozen text
  is unchanged.
- Added `scripts/v4_figure.py` and `results/v4/figures/v4_summary_test.png`, drawn only from the saved test-pass
  summaries (post-test reporting; nothing refitted or recomputed). Descriptive comparisons outside the frozen checks
  (for example the "best rule" column in the detection table) are labelled as such. `paper/preliminary_summary.md`
  is left for the author to revise.
