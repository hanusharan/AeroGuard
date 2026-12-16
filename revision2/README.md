> **December 16 research update** · [Current exploratory manuscript](Manuscript.md) · [Build record and seven-day checklist](Review.md)  
> The material below predates the controlled continuation study. Historical results and plans are preserved. The new diagnostic forest showed no ranking advantage over the simple forecasts in that study.

# AeroGuard 2.0 · scientific revision record

16 December 2026 · [Working manuscript](Manuscript.md) · [Code](checks.py) · [Run log](run.txt)

**Decision.** Present this as an AI-assisted investigation of a simulation benchmark. The strongest open question is whether history improves first-crossing forecasts beyond physical extrapolation when future controls vary independently of the past. No current result establishes that advantage. The project has no demonstrated operational use. A null result is worth reporting.

## What was checked before adding code

The parent is [b2ae1c5](https://github.com/hanusharan/AeroGuard/commit/b2ae1c5b7d5d8c43a252d505ebbc6b5af14d5f5b), one commit beyond the Phase 4 replay branch and 28 ahead of main at review. The literature branch has separate history. No histories were merged or rewritten. This is a targeted source and evidence audit, not an exhaustive review of every file or a fresh model fit.

| Evidence | Finding and consequence |
|---|---|
| December 7 GitHub manuscript and subsequent professional Word draft | The Word draft already narrowed the title and recorded Claude’s development role. Retain that disclosure. The old headline mixes approach duration, classification, and warning lead. Retire claims of intrinsic predictability, exclusive causal attribution and operational utility. |
| [Provenance](../PROVENANCE.md), [reproduction guide](../REPRODUCIBILITY.md), [generator](../scripts/generate_dataset_v3.py) | Existing calibration and conflicting candidate work predate this revision. A retrospective reconstruction cannot serve as a contemporaneous build plan. Keep old candidates, rejected analyses and their dates. |
| [Equations](../aeroguard/dynamics.py), [lift](../aeroguard/aerodynamics.py), [peak search](../scripts/validate_physics.py), [labels](../aeroguard_dataset/events.py) | Pitch is a state. Fixed moment gains, constant within-run density, a prescribed static polar and symmetric labeling constrain interpretation. Check positive and negative crossings separately. |
| [Panel](../phase4/panel.py), [models](../phase4/models.py), [runner](../scripts/run_phase4.py) | Existing instantaneous and temporal forests, no-margin variant, frozen forest, angle and margin rules. Earlier removal of control inputs did not establish a difference. State history can still encode intent. No rate extrapolation or held-command scorer found in these comparison paths or targeted default-branch searches. |
| [Legacy events](../ml/events.py), [Phase 4 metrics](../phase4/metrics.py), [D2 code](../experiments/phase4_recovery/additional_evaluation.py) | Distinguish overlap credit from episode-start precision. Historical coverage uses changing denominators. D2 already includes pre-first-event evaluation, paired trajectory intervals and validation budgets of 15, 30 and 60. The forest fit still uses the historical future-unsafe label. Do not describe it as retrained on first crossings. |
| [December evidence record](../reports/PHASE4_EVIDENCE_AND_EVALUATION_20261201.md) and [measured replay](../reports/PHASE4_MEASURED_REPLAY_20261201.md) | The former lists analyses as pending. The latter records their completion. D2 estimates in this revision come from the latter summary. Raw D2 predictions and individual bootstrap draws were not checked. Matching counts coexist with 3,329 differing fields, many dependent. Preserve both verdict changes. |
| [JSBSim](../phase4/jsbsim_sim.py) and [protocol](../experiments/phase4/PROTOCOL.md) | A c172p simulator comparison and reference checks already exist. Do not call a second simulator independent experimental validation. The transferred feature set excludes actuator channels. Document axes, trim, normalization and envelope before extending it. |
| [Survey](../reports/LITERATURE_SURVEY_2026.md) | The narrative survey covers aerodynamic learning, temporal prediction and assurance. Wang and Xiang remain limited to indexed evidence in that audit. Retain those restrictions. No priority claim or systematic-review label. |

## Response to scientific and authorship concerns

Private correspondence is excluded. These are work items, not endorsements or peer-review reports. Technical suggestions relayed with AI assistance were treated as hypotheses to check.

### 1. Comparator design and experimental circularity · December 16–20

**Existing work.** Slow-profile calibration, exclusion, single-pulse transfer and actuator ablation test related questions. None randomizes future intent conditional on identical histories. The new [illustration](run.txt) establishes the ambiguity of one origin. It is a deliberately selected example, not a test population.

**Prospective build plan.** Before drawing a new test sample, the author should specify the population, what information is available, a practically relevant effect and a tolerable alarm difference. Commit a dated protocol and seeds. Treat D0–D2 as development material. Keep the final generator and held-out decisions frozen until evaluation.

1. Reuse the existing feature builder and aircraft-specific peak search. Compare persistence (current absolute angle minus boundary), the historical signed angle and margin rules, backward-rate extrapolation, held-input integration, instantaneous forest and temporal forest. Include a history model without controls and a controls-only diagnostic. Check signed versus absolute rules because the outcome uses both signs.
2. For the rate rule use (α[t] − α[t−1])/0.01 within trajectory. The forecast is affine, so its greatest absolute value on the forecast grid occurs at either endpoint. For the held-input rule reconstruct θ = α + γ, freeze current throttle and elevator, then advance the original RK4 engine using the configuration density. Use excess above α* for ranking and strict excess above zero as the physical rule. Also calibrate scores on validation alone. Never supply recorded future inputs. Label exact-parameter integration as privileged and repeat with nominal parameters and estimated boundary.
3. Check row ordering, gaps, radians, aircraft mappings, threshold ties, terminal conditions and no-lookahead by perturbing future rows. Compare any accelerated implementation to the scalar reference on a fixed sample, recording crossing disagreements and maximum score error. Record invalid rollouts separately. Benchmark runtime, memory and per-forecast cost against simpler rules before recommending complexity.
4. Draw origins without consulting future labels. Keep each parent and all its continuations in one split. Vary subsequent holds, releases, reversals and gradual commands under a documented distribution independent of the original profile name. Include near misses and non-crossings. Hold out whole policy families, then cross those with unseen configurations. Report discordant outcomes per parent and compare predicted risk with empirical branch fractions. Equal branch weights describe the experiment only.
5. Evaluate the original continuous trajectories separately for episode rates. Isolated branches do not provide uninterrupted alarm exposure. For continuous tests, generate a policy independently of the generator used for fitting and preserve chronological samples. An oracle using actual future commands may diagnose integration error only. Exclude it from predictive comparisons.

**Gate.** With no reproducible benefit against the strongest validation-selected physical comparator, report that result. With unequal test burden, present the trade-off and withhold an equal-burden claim.

### 2. Fidelity and practical purpose · December 20–24

- Preserve the original engine. In a separate variant use M = ½ρV² S c̄ [Cm0 + Cmα α + Cmq q c̄/(2V) + Cmδ δe], with stated units and sign convention. Obtain defensible geometry, coefficient sources and validity ranges first. Multiplying existing dimensional gains by pressure would double-count units. Establish trim across the speed range, moment signs, convergence after halving the step, and low-speed domain handling.
- Add gradual power reduction with bounded altitude feedback, actuator rate limits and saturation. Log altitude error, controller effort, speed and angle. Include recoveries and benign decelerations. Compare entry modes at fixed initial states. Avoid tuning the controller to manufacture a desired precursor duration.
- Extend the existing JSBSim comparison with documented lateral disturbances, cross-axis responses and recovery cases. Verify that the selected model actually represents the effects studied. A six-degree-of-freedom solver alone does not validate the stall polar. Dynamic stall, hysteresis and a pitching-moment break require independent time-resolved reference data. Defer them without such evidence.
- Seek licensed published measurements with documented aircraft, configuration, sensor rates, uncertainties and event definition. Reserve validation cases before fitting. Compare peak angle, lift curve, pitch response and transient timing with stated tolerances. If only static section data are available, limit conclusions to that section and condition. Scarce flight records cannot be replaced by more simulations.
- Describe existing warning and envelope protection by aircraft and control law. Separate sensing, warning, pilot response and active intervention. No onboard recommendation, certification claim or blanket statement about AI legality. Fixed inference can be repeatable while assurance, worst-case timing, fault behavior and nuisance alerts remain unresolved.

### 3. Statistical evaluation · December 24–27

Primary proposed endpoint is paired difference in mean lead with misses assigned zero at a predeclared validation allowance. The author must justify the allowance and minimum useful difference before testing. Use the existing 30 target only for continuity unless justified. Keep 15 and 60 as sensitivities. Choose a comparator and tie rule on validation, lock them, then report actual test rates. Never select a threshold on test outcomes.

- Report trajectories, first crossings, eligible crossings, missed and warned counts, censored tails, positives, prevalence, eligible hours, false episodes per hour and per trajectory, alarm duration, AP, calibration, recall, conditional median lead, zero-credit mean and coverage at 2 and 4 s. Use one denominator across coverage levels. Report both all-crossing and opportunity-conditional recall. Also score a sensitivity analysis with a full observable history and complete warning window.
- Resample entire parent trajectories with their branches, paired across models within configuration. Recompute episode-rate ratios from summed counts and exposure. Provide percentile 95% intervals, valid replicate counts and seed. Record undefined replicates. Report each configuration and a leave-one-configuration-out analysis. Four and six configurations support limited generalization. The 20 runs share data and are not 20 independent replications.
- Recover event records for 73/76 and 46/46 before adding clustered intervals. Repeated events invalidate a simple independent-event calculation. Do not infer certainty from perfect observed recall. Use development data to estimate precision against the author’s meaningful effect and set sample size before testing.
- Show sensitivity to smaller time steps, derivative smoothing, sensor lag/noise, uncertain α*, profile mix, trimming and event definition. Document exclusions before scoring. Label secondary analyses exploratory and publish adverse results.

### 4. Literature, novelty and reproducibility · December 27–30

The [manuscript references](Manuscript.md#sources) connect the rate predictor to earlier warning designs, distinguish recurrent prediction from glider prevention, and contrast NASA envelope reachability with observation-based forecasting. A patent documents prior design, a preprint documents a study, and a manufacturer article describes a particular system. None establishes comparative efficacy here. Read full methods before claiming a gap. Record data origin, target, horizon, control access, split unit, baseline and false-alarm denominator for each close paper. Search citations in both directions for angle-rate warning, flight-envelope prediction and loss-of-control forecasting. Preserve unresolved access restrictions.

The potential contribution is a transparent comparison under hidden future commands with explicit alarm costs. A longer engineered precursor, another forest or a DOI does not establish novelty. If prior studies already answer the question, position this as a replication or educational benchmark.

Run from the repository root in an environment with the [project dependencies](../REPRODUCIBILITY.md).

```sh
python -m revision2.checks
```

This runs two focused tests, a simulated command sweep and a CSV summary. The scalar integration is a reference implementation. It has no full-panel adapter or operational validity checks. This revision used selected files fetched from GitHub because a full clone failed TLS verification. The full regression suite, dataset generation and model fits were not run. For a release, capture source SHA, dependency lock, seeds, raw and processed manifests, fitted models, per-row scores, event tables, thresholds, bootstrap draws and command logs. Follow the [custody checklist](../reports/PHASE4_ARCHIVE_STATUS_20261207.md) for the three large GitHub artifacts and 12 local bundles. Verify downloaded hashes and durable retrieval before claiming archive closure. Do not silently replace missing historical bytes.

## Who does what before December 31

| AI-assisted engineering | Project owner personally | Independent evaluation |
|---|---|---|
| Implement adapters, test invariants, regenerate labeled experiments, compute intervals, prepare figures and edit text. Only the linked checks and revision are complete here. | Read Anderson’s *Introduction to Flight* on lift, moments, trim and stability. Derive α̇ = q − γ̇ and the two predictors unaided. Explain the role of unknown commands and why a future-unsafe label differs from a first crossing. | A qualified reviewer can challenge assumptions and reproduce the work under an agreed arrangement. Informal correspondence is not technical sign-off. |
| Prepare a claim-to-source ledger and preserve commits, rejected candidates and discrepancies. | Keep a dated notebook of your choices, including what would change your mind. Independently implement one predictor, inspect a false warning and a miss, reproduce a table and explain the denominator without a script. Record actual assistance. | Seek formal review through a suitable conference only after checking scope, authorship, disclosure and eligibility. No acceptance or review date is assumed. |
| Flag unsupported wording and missing evidence. | Verify your identity and accurate school affiliation privately through appropriate official channels. Obtain permission before naming collaborators or implying an institutional relationship. Approve only claims you can defend. | No name, forwarded introduction, praise or affiliation should appear as an endorsement. |

**December 31 decision.** If the scientific gates remain open, use a dated learning portfolio with the negative findings, exact contribution statement and runnable example. Keep the manuscript marked draft. Do not claim solo development, independent replication, validated warning performance or peer review. If you cannot yet explain a claim, leave it out of the application.
