# Physics-Informed Machine Learning for Multi-Second Aircraft Stall Early Warning and Cross-Mechanism Generalization

**Unapproved revision draft — 7 December 2026.** AI-assisted editorial preparation; author verification required. Original manuscript, PDF, dashboard and DOI record remain unchanged. Not submitted or peer reviewed.

:::authors
Bulusu Hanu Sharan
AeroGuard Project · Independent Research
`github.com/hanusharan/AeroGuard`
:::

:::abstract
**Abstract** — Aerodynamic stall is preceded in principle by a measurable approach to the critical angle of attack, but whether that approach leaves a *learnable, multi-second* signature depends on how the aircraft is flown into it. We investigate this inside a self-contained simulation study: a 2-D longitudinal point-mass flight-dynamics model with an emergent, smooth <span class="nw"><i>C</i><sub>L</sub>(α)</span> stall, three generations of synthetic trajectory datasets, and a temporal machine-learning early-warning model. The first evaluated dataset generation (v0.2; 1,000 trajectories, 1,753,615 rows) gave a median *physical* precursor — the direction-aligned transit from α = 8° to the 16.07° stall boundary — of only 0.54 s, and a model trained on it behaved accordingly: 100% event recall but a 0.53 s median credited lead time, with no event warned ≥4 s ahead. A physics diagnosis attributed the short precursor to control-input timing rather than to the dynamics. Leaving the physics engine untouched and re-timing only the elevator profile produced v0.3 (3,150 trajectories, 5,340,865 rows), median physical precursor 4.38 s; the same frozen model family then reached PR-AUC 0.890, 96.1% event recall (evaluated events) and a 4.72 s median lead among warned events. A zero-exposure regime-exclusion control collapsed to PR-AUC 0.552 and 0.73 s median lead, so we tested transfer to a structurally distinct single-pulse mechanism: the frozen model retained PR-AUC 0.835 with 100% event recall (46/46) and a 2.96 s median lead. A subsequent simulation replay and exploratory evaluation support a temporal discrimination advantage across selected held-out configurations, but do not establish consistently longer warning lead or lower warning burden. The original raw Phase 4 records were unavailable and exact historical reproduction cannot be claimed. The evidence supports bounded family-level generalization, not universal zero-shot prediction or real-aircraft performance.

**Index terms** — flight dynamics, aerodynamic stall, early warning, time-series classification, generalization, simulation.
:::

:::figure id=fig1 span=true src=figures/fig1_pipeline.png
**Figure 1.** AeroGuard end-to-end architecture. The physics engine (top left) is fixed after Stage 1; every subsequent dataset generation changes only the control-input profile. The v0.3 primary model is frozen before any transfer test. Compact redraw of the schematic at `outputs/final/figures/01_aeroguard_pipeline.png` — same stages, same flow [A1].
:::

## 1. Introduction

Aerodynamic stall occurs when the angle of attack α exceeds the value at which the lift coefficient peaks, after which lift falls with further increases in α [1]. Operationally the hazard is not the stall itself but how little time separates a recoverable state from an unrecoverable one. Conventional stall-warning devices are by construction *imminent-event detectors*: they fire when a measured quantity crosses a fixed margin ahead of the critical angle [10]. A system that instead recognised the multi-second *approach* would sit closer to the early-warning-signal literature on slow approaches to critical transitions [2] than to threshold alarms.

Whether such a system is learnable is contingent on a fact that is easy to overlook: **the precursor must exist in the data before a model can learn it.** A trajectory commanded abruptly through the boundary carries no multi-second signature, whatever model is applied — and that contingency became this investigation's central finding rather than a preliminary detail.

We ask two questions. First: *can a physics-based flight simulator produce trajectories with a genuine, multi-second precursor to aerodynamic stall, and — if so — can a machine-learning model learn to detect that precursor early enough to constitute a useful early-warning system, rather than an imminent-event detector reacting inside the final half-second before the event?* Second, reachable only once the first is answered affirmatively: *is the learned skill a transferable understanding of rising α with shrinking stall margin over several seconds, or a memorized fingerprint of one control-input shape?*

The contributions are a pipeline that measures the physical precursor duration directly rather than assuming it; a diagnosis attributing an early dataset's sub-second precursor to control-profile timing rather than to the dynamics, with an intervention that changed only the control input; and a two-direction transfer test that separates *family-level* generalization from the zero-shot claim the headline numbers might otherwise invite. All of it is simulation-internal: no real flight, wind-tunnel or validated-airframe data was used, and no claim about real aircraft is made or implied.

## 1a. Related work and research positioning

Recent work addresses aerodynamic model identification from flight observations [13], hybrid physics/data-driven dynamic-load modelling [14], and stall-related representations from airfoil pressure distributions [15]. These studies motivate validation and physically informed modelling, but their targets differ from AeroGuard's future simulated boundary-crossing label. Temporal aviation-risk studies use approach energy and landing attitude prediction [16,17], alongside energy-based warning and reviews of QAR-based anomaly detection [18,19]. These tasks cannot be treated as matched stall-prediction benchmarks.

Xiang et al. [20] directly address interpretable stall precursor detection and cross-aircraft generalization. The accessible publisher record establishes this close related work; its full experimental details were not independently inspected. Consequently no priority claim for ML stall prediction, precursor identification, or cross-aircraft generalization is warranted. AeroGuard's narrower contribution is a documented simulation study of how precursor availability depends on the data-generating process and how bounded transfer behaves under selected distribution changes. No shared-data comparison establishes superiority over the cited work. Regulatory warning requirements and AI assurance guidance [12,21–23] provide context only, not evidence of certification or operational readiness. See the [expanded literature audit](../reports/LITERATURE_SURVEY_2026.md) for access limitations and selection scope.

## 2. Methods

### 2.1 Flight-Dynamics Model

The simulator (`aeroguard/`) integrates a 2-D longitudinal point-mass model with the five-element state <span class="nw"><b>x</b> = [<i>V</i>, γ, θ, <i>h</i>, <i>q</i>]</span> — airspeed, flight-path angle, pitch angle, altitude, pitch rate — by fixed-step fourth-order Runge–Kutta at Δ<i>t</i> = 0.01 s over a 20 s horizon. Angle of attack is derived, not stored: α = θ − γ. The equations of motion take the standard longitudinal form [3], [4]:

:::eq
<i>m</i> d<i>V</i>/d<i>t</i> = <i>T</i> cos α − <i>D</i> − <i>m g</i> sin γ (1)
<i>m V</i> dγ/d<i>t</i> = <i>L</i> + <i>T</i> sin α − <i>m g</i> cos γ (2)
d<i>h</i>/d<i>t</i> = <i>V</i> sin γ,   dθ/d<i>t</i> = <i>q</i> (3)
<i>I</i><sub>yy</sub> d<i>q</i>/d<i>t</i> = <i>M</i><sub>δ</sub> δ<sub>e</sub> − <i>M</i><sub>q</sub> <i>q</i> − <i>M</i><sub>α</sub> α (4)
:::

Equation (4) is a **linear short-period surrogate** for the pitching-moment equation, not a full aerodynamic moment model: the elevator has authority over pitch rate, damped by <i>q</i> and weakly restored by α. Drag follows the polar <span class="nw"><i>C</i><sub>D</sub> = <i>C</i><sub>D0</sub> + <i>k C</i><sub>L</sub><sup>2</sup></span>; thrust is linear in throttle.

Stall is emergent, not rule-based. The lift coefficient is a sigmoid blend — the technique standard for small fixed-wing UAV models [5] — between a linear pre-stall curve <span class="nw"><i>C</i><sub>L</sub> = <i>C</i><sub>L0</sub> + <i>C</i><sub>Lα</sub> α</span> and a post-stall branch decaying exponentially from that curve's value at α<sub>stall</sub>; no `if alpha > threshold` branch exists anywhere in the aerodynamics module. The **stall boundary** used for labeling is therefore not a hand-set constant but the numerically located argmax of the live <i>C</i><sub>L</sub>(α) function, α\* ≈ 16.07°. Air density is constant at sea level (ρ = 1.225 kg m<sup>−3</sup>), as is mass; the coefficients (<i>m</i> = 1200 kg, <i>S</i> = 16.2 m², <i>I</i><sub>yy</sub> = 1285 kg m²) are plausible defaults for a generic small fixed-wing aircraft, **not** values measured or fitted for any real airframe. Critically for what follows, the physics engine was frozen after Stage 1 and never modified again.

### 2.2 Dataset Generation and Labeling

Each dataset version simulates trajectories under randomized initial conditions and regime-specific elevator/throttle profiles. v0.2 comprises 1,000 trajectories (500 `normal`, 250 `stall`, 250 `near_boundary`; 1,753,615 rows; 19.2% crossing the boundary); v0.3 comprises 3,150 (500 `normal`, 250 `stall`, 2,400 `gradual_approach_v3`; 5,340,865 rows; 470 crossings), the last count sized from the Wilson 95% lower bound on the calibrated crossing rate so as to guarantee at least v0.2's crossing count.

Per-timestep features are the state and controls, causal one-step derivatives, and <span class="nw">`stall_margin` = α\* − α</span>. The target is `future_stall_5s`: 1 if |α| exceeds α\* anywhere in the half-open window (<i>t</i>, <i>t</i> + 5 s], 0 if not, undefined where that window is incomplete — strictly causal, never inspecting the current row. Splitting is at the **trajectory** level with verified zero trajectory-ID overlap across train, validation and test, and integrity audits (no NaN/Inf, no duplicate IDs, monotonic timestamps, causal-derivative re-derivation, no sub-zero altitudes) passed at every version.

### 2.3 Machine-Learning Method

The primary model is a random forest [6] built with scikit-learn [7] over 23 features at a 1 s history window: 8 instantaneous state/control channels (<i>V</i>, α, γ, <i>q</i>, <i>h</i>, δ<sub>e</sub>, throttle, `stall_margin`), 5 causal derivatives, and 10 windowed summaries of the preceding second (α mean/min/max/range/slope/trend, and <i>V</i>, γ, <i>q</i> slopes plus elevator change). Hyperparameters, feature definitions, threshold selection and the event definition were fixed on v0.2 and reused **unchanged** for v0.3, the regime-exclusion control and the cross-mechanism experiment. The threshold is chosen on validation only; the test split is scored once.

### 2.4 Evaluation Protocol

Because positives are rare and the negative class dominates, we report **PR-AUC** as the primary row-level metric, precision–recall curves being more informative than ROC curves under class imbalance [8], [9]. Row-level metrics alone cannot support an early-warning claim, so we add two event-level measures: a discrete stall **event** counts as warned if an alarm is raised anywhere in the 5 s label horizon preceding the crossing, the **credited lead time** is the earliest such alarm's distance to the crossing (capped at that horizon), and **warning coverage at τ** is the fraction of events warned at least τ seconds ahead. Events are counted only within the evaluated rows, which require an available label (the last 5 s of each trajectory has no complete future window) and a full feature window. A crossing in the last 5 s of a trajectory is therefore outside the evaluation; it is neither warned nor missed. The median credited lead time is taken over warned events only, and missed events carry no lead time. An event is a maximal run of unsafe samples, so a trajectory that re-enters the unsafe region contributes more than one event.

Separately from the model, we measure each crossing's **physical precursor duration** from the trajectory itself: the direction-aligned, dip-aware time from an α = 8° onset to the crossing. This model-independent metric makes the diagnosis of §3.2 possible, since it bounds what any model could achieve on a given dataset.

## 3. Experimental Design and Results

### 3.1 v0.2: The Short-Precursor Problem

v0.1 (1,000 trajectories, 1,565,280 rows) established the generation machinery; v0.2 regenerated it with a recalibrated near-boundary regime and explicit ground-contact termination, and is the first version evaluated end to end. An instantaneous-state baseline on v0.2 set the reference point: a random forest on point-in-time features reached test PR-AUC 0.742 (precision 0.814, recall 0.604), against 0.599 for a tuned α-threshold rule. Adding temporal context improved row-level performance to PR-AUC 0.813 — but the early-warning picture told a different story. Row-level recall was 98.8% within 0.5 s of the crossing and then fell off a cliff, never exceeding 26% in any later bucket and reaching 0.0% at 4–5 s (Fig. 3a). All 14 discrete crossings in the usable test population were warned, but the **median credited lead time was 0.53 s** (Table 1). By the definition adopted in §1, this is an imminent-event detector, not an early-warning system.

### 3.2 Physics-Based Precursor Diagnosis

We next asked whether this ceiling was a property of the model or of the data. A direction-aligned analysis of the 5 s preceding every v0.2 crossing (Fig. 2a) showed median α essentially flat from <i>t</i> − 5 s to about <i>t</i> − 1 s in both regimes that ever cross, rising sharply only inside the final second: the median 8°→16° transit was 0.54 s in `near_boundary` and 0.33 s in `stall`. Single-variable separability between soon-to-cross and safe rows sat near chance (AUC 0.51–0.65) at every lead time beyond ~1 s in `stall`, and `near_boundary`'s higher separability traced to a *level* effect — crossing trajectories start at higher α — not a *trend* effect. Physical precursor coverage was ~4% at ≥2 s and 0% at ≥3 s (Fig. 2b).

The conclusion was therefore not "the model is too weak" but "**the precursor is not in the data**." The proximate cause was v0.2's large-magnitude, long-hold elevator pulses, aimed at an equilibrium α far past the boundary, which drove a fast transit through the precursor region — a control-profile timing artifact, not evidence that the dynamics cannot support a slower approach.

:::figure id=fig2 src=figures/fig2_precursor.png
**Figure 2.** The precursor is a property of the control profile, not of the physics. **(a)** Direction-aligned median α in the 5 s before a v0.2 stall crossing, by regime: α is flat until roughly the final second in both. **(b)** Physical precursor coverage at dataset scale for v0.2 (median 0.54 s) versus v0.3 (median 4.38 s, <i>n</i> = 194 usable crossings). Composed from recorded outputs only [A2], [A3]; no experiment was re-run.
:::

### 3.3 v0.3 Control-Profile Intervention

The intervention is deliberately narrow: **the physics engine, the aircraft parameters, the <i>C</i><sub>L</sub>(α) curve and the stall boundary were not modified**, nor were the features, the model family, the label definition or the evaluation procedure. Only the elevator input's timing and shape changed, introducing a new `gradual_approach_v3` regime.

That asymmetry is what makes the change a test of the hypothesis rather than a way of making the task easier. The classification problem is not relaxed — boundary, label horizon and metrics are identical, and a slow approach spends *longer* in the ambiguous region near the boundary — so what changes is only whether a multi-second precursor is physically present to detect. If §3.2's diagnosis holds, re-timing should lengthen the measured physical precursor and the model's lead time should follow; if the sub-second ceiling were intrinsic to the dynamics, re-timing would move neither.

The first attempt failed informatively: five single-pulse candidates with lengthened rise times only tripled the median transit to 0.90–1.76 s while flight-path-angle envelope terminations rose from 22.7% to 57–80%, and **none produced a single ≥3 s precursor event**. A two-stage, two-pulse design ("Candidate D") did far better, though its first-reported ≥3 s rate proved inflated ≈2.5× by a metric crediting dive-then-zoom recovery as precursor time (corrected: 33.3%). Two further rounds fixed the remainder: same-sign, zero-gap pulse sequencing eliminated dive/zoom-climb crossings (0/40), and a 7.0 s pulse-duration cap trimming hold time only cut non-crossing γ-termination to 28.6%, below the original 31.4% baseline.

At full scale, v0.3 delivered 194 usable crossings with a **median physical precursor of 4.38 s**: 66.0% ≥2 s, 59.3% ≥3 s, 55.7% ≥4 s. Physical classification of the 317 `gradual_approach_v3` crossings was 99.1% clean gradual/monotonic low-γ approaches, 0.9% runaway, and 0% dive-then-zoom.

### 3.4 Temporal ML Results

Re-running the *unchanged* v0.2 temporal procedure on v0.3 (538,034 evaluated test rows from 456 of the 473 test trajectories) produced PR-AUC **0.890** (precision 0.935, recall 0.736), event recall **96.1% (73/76 evaluated events)** and a **median credited lead time of 4.72 s among the 73 warned events** — roughly nine times v0.2's. Warning coverage at ≥4 s rose from 0.0% to 55.3%, and row-level recall in the 4–5 s bucket from 0.0% to 48.4% (Fig. 3, Table 1). The 76 evaluated events are 57 first crossings and 19 second episodes in trajectories that re-enter the unsafe region. Ten further test crossings (8 `stall`, 2 `gradual_approach_v3`), each the first crossing of a different trajectory, fall in the last 5 s of their trajectories and are outside the evaluation. Among the 57 first crossings, 54 were warned.

Two observations temper this. First, the false-positive *character* changed: in v0.2 every false positive lay on a trajectory that never stalls, whereas in v0.3 70% of unique false-positive trajectories do cross the boundary elsewhere in their own telemetry — ambiguous early rows on genuine approach shapes. Second, the population-median ML lead time (4.90 s) tracks the median physical precursor (4.39 s) closely, but the *per-event* correlation is only moderate (Pearson <i>r</i> = 0.337, <i>n</i> = 22): the model behaves more like "this resembles a gradual approach, warn now" than a per-trajectory timer.

:::figure id=fig3 src=figures/fig3_temporal_ml.png
**Figure 3.** Temporal early-warning performance, v0.2 versus v0.3, same model family and evaluation procedure throughout. **(a)** Row-level recall by time-to-crossing. **(b)** Event-level warning coverage at increasing lead-time thresholds. Composed from the two experiments' recorded metrics [A2], [A4].
:::

## 4. Cross-Mechanism Generalization

### 4.1 Regime-Exclusion Experiment

A model that has learned only "the `gradual_approach_v3` shape" and one that has learned "α rising toward a shrinking margin" are indistinguishable in distribution. Our first probe was a regime-exclusion control: retrain the identical model with **all 1,691** `gradual_approach_v3` training trajectories removed, then evaluate unchanged on the full test split.

The multi-second capability collapsed. PR-AUC fell 0.890 → **0.552**, event recall 96.1% → **64.5%**, median credited lead time 4.72 s → **0.73 s**, coverage at ≥4 s 55.3% → **11.8%**. Near-immediate (0–0.5 s) detection degraded only modestly, 97.2% → 81.2%, but every bucket beyond ~0.5 s fell by a factor of 20–40 (Fig. 4a) — a dataset-shift failure [11] consistent with a meaningful share of the headline capability being regime-shape memorization.

### 4.2 Alternative Mechanism (Candidate F)

The exclusion control answers a blunt question — "can the model learn a multi-second precursor from *zero* exposure to any slow approach?" (no) — but cannot separate memorizing Candidate D's two-pulse *staircase* from learning something transferable. We therefore built a structurally distinct mechanism, "**Candidate F**": a **single**, duration-capped elevator pulse (cap 6.0 s) giving one smooth monotonic α rise to a single plateau, against Candidate D's staircase of rise → partial fall → rise → fall. Both reach the same physics-defined boundary through the same aircraft and pitch model by a different temporal path, and the new module touches neither the physics engine, the shared configuration, nor either Candidate D module. Its 150-trajectory calibration passed cleanly: 0% dive-then-zoom, 0% runaway, 100% clean crossings, 100% ≥2 s and 62.5% ≥3 s precursor coverage.

### 4.3 Forward and Reverse Transfer

**Forward.** The frozen v0.3 model — never refit — was evaluated on 259,025 usable rows from 293 held-out Candidate F trajectories (46 events), none seen during training in any form. It retained PR-AUC **0.835**, 94% of its in-distribution value, with **100% event recall (46/46)** and a **2.96 s** median credited lead time; ≥2 s coverage, at 89.1%, exceeds the in-distribution figure itself.

**Reverse.** One fresh forest, trained only on Candidate F trajectories and never shown a single `gradual_approach_v3` example, was evaluated on the frozen v0.3 test split's held-out `gradual_approach_v3` rows: PR-AUC **0.708**, event recall **87.0% (47/54)**, median credited lead time **5.00 s** (at the horizon cap).

Table 1 places all five evaluation conditions side by side.

:::table id=tab1
**Table 1.** The five evaluation conditions. "Cov. ≥τ" is the fraction of stall events warned at least τ s before the crossing; lead times are capped at the 5 s label horizon. All values reproduced from the frozen experiment reports [A2], [A4], [A5]. Event recall and median lead time are over the evaluated events (see §2.4); the median lead time is over warned events only.

| Condition | PR-AUC | Event recall | Lead (s) | ≥2 s | ≥4 s |
|---|---|---|---|---|---|
| v0.2 temporal | 0.813 | 100.0% (14/14) | 0.53 | 14.3% | 0.0% |
| v0.3 in-distribution | **0.890** | 96.1% (73/76) | **4.72** | 64.5% | **55.3%** |
| Regime exclusion | 0.552 | 64.5% (49/76) | 0.73 | 22.4% | 11.8% |
| Forward D → F | 0.835 | **100%** (46/46) | 2.96 | **89.1%** | 37.0% |
| Reverse F → D | 0.708 | 87.0% (47/54) | 5.00 | 72.2% | 46.3% |
:::

:::figure id=fig4 src=figures/fig4_generalization.png
**Figure 4.** Cross-mechanism generalization. **(a)** Row-level recall by time-to-crossing for the in-distribution model, the same frozen model on the novel Candidate F mechanism, and the zero-exposure regime-exclusion control. **(b)** Headline metrics across all four learned conditions. Transfer to a structurally distinct mechanism preserves multi-second performance; removing the phenomenon class from training does not. Composed from recorded outputs [A2], [A5].
:::

## 4a. Subsequent simulation reproducibility and exploratory evaluation

The December 1, 2026 recovery report [A6] documents regenerated D0 and D1 historical-seed data and exploratory D2 data, each comprising 6,900 simulated trajectories across 23 configurations. Historical row and event counts matched; temporal average precision differed by at most 0.000607, but lead times and false-warning rates changed. Missing original raw records, fitted models, predictions and a complete dependency lock prevent proof of byte identity. The replay used Python 3.12/macOS for the primary analysis and Python 3.13/Linux for JSBSim.

Across 20 seed/partition combinations the temporal classifier retained a positive PR-AUC difference over the instantaneous classifier in both held-out and unfamiliar configuration groups. Under the frozen persistence criteria, the held-out lead-time result changed from not supported to fragile, unfamiliar-configuration lead time remained unsupported, and the unfamiliar-configuration stall-margin benefit changed from persists to fragile. Event-recall comparisons against the angle-of-attack rule remain mixed. These are conditional simulation findings, not evidence of operational safety or warning superiority.

The fresh D2 analysis was exploratory, using a first-event evaluation and paired trajectory bootstrap intervals. Its results must not be conflated with the historical all-row metrics or described as preregistered.

| Group | First crossings (evaluable) | Temporal PR-AUC | Instantaneous PR-AUC | Paired difference (95% interval) |
| --- | ---: | ---: | ---: | --- |
| Seen | 102 (78) | 0.7065 | 0.6422 | +0.0643 [0.0297, 0.0982] |
| Held-out | 225 (175) | 0.6598 | 0.5596 | +0.1002 [0.0734, 0.1247] |
| Unfamiliar | 372 (285) | 0.6093 | 0.5008 | +0.1085 [0.0831, 0.1370] |
| C00 | 65 (51) | 0.7292 | 0.6062 | +0.1230 [0.0745, 0.1694] |

Equal validation warning budgets did not necessarily yield equal test false-warning burdens, preventing a blanket matched-burden superiority claim. The cross-simulator JSBSim replay reproduced the recorded denominator counts; small numerical differences were retained. It is an additional simulation check, not independent flight validation. Regression records report 361 passing tests in a fixture-backed run and one isolated passing clean-tree check; initial missing-fixture failures and skipped tests are documented, not erased.

Full operating-point results, uncertainty intervals, discrepancies and manifests are linked in [A6]. Persistent hosting and independent byte-level verification of all archives remain outstanding [A7].

## 5. Discussion

Two capabilities must be kept apart. The first is **multi-second early warning**: on v0.3 the model warns 96.1% of events at a 4.72 s median lead against 0.53 s on v0.2, under an identical procedure. Because only the control-input timing differed, the gain is attributable to a physical precursor now being present in the data, not to a stronger model or a relaxed task (§3.3).

The second is **generalization**, where the two probes answer different questions and must not be conflated. The zero-exposure check (§4.1) shows the capability is not inferred from the dynamics: a model that has never seen a slow approach does not derive one from "α rising, margin shrinking," and its lead time falls back to the sub-second regime (0.73 s). Removing the phenomenon class removes the skill. Against that, the frozen model transfers to Candidate F — whose α trajectory is a single smooth hump, not a staircase — retaining 94% of in-distribution PR-AUC and warning 46 of 46 events, with the reverse direction also holding (PR-AUC 0.708, 87.0% recall).

These bound the claim on both sides. What the model learned is not a memorized fingerprint of one control-input shape, since a structurally distinct shape transfers; but neither is it a shape-independent grasp of approach-to-stall physics, since zero exposure collapses it. The defensible description is **family-level generalization** across realizations of a slow α-rise toward the boundary — **not zero-shot generalization** to arbitrary unseen regimes, which this work neither tests nor claims.

## 6. Limitations and Threats to Validity

**Simulation only.** The model is a simplified 2-D longitudinal point-mass simulator: no roll, yaw or sideslip, constant sea-level air density, a linear pitch-response surrogate (Eq. 4), a linear throttle-to-thrust map. It is **not a validated model of any real aircraft** — every coefficient is a plausible default, not measured or fitted data — and nothing here supports a claim about real-aircraft behaviour or about deployment in any aviation system.

**Family-level, not zero-shot, generalization.** §4.3's transfer required prior exposure to some slow-approach mechanism; §4.1 shows the capability does not emerge without it. Candidate F, though structurally distinct from Candidate D, reuses an already-calibrated elevator specification and the same duration-cap concept, so it tests transfer *within* the broad slow, elevator-driven approach family — not to a qualitatively different stall-inducing mechanism (turbulence-induced, asymmetric or non-elevator-driven), none of which this simulator models.

**The `stall` regime remains an imminent-only detector.** Its physical precursor is ≈0.3 s in both dataset versions and recall beyond ~1 s is 0% in both; nothing here extended its warning time.

**Weak per-event timing calibration.** Population-median lead time tracks the population-median physical precursor closely, but the per-event correlation is only <i>r</i> = 0.337 (<i>n</i> = 22); warning times are not per-trajectory time-to-stall estimates.

**Small absolute event counts.** 76 events in the v0.3 primary test population, 46 and 54 in the two transfer directions. The percentages support the qualitative conclusions but carry real sampling uncertainty; small differences between conditions should not be over-read. The evaluated events exclude ten test crossings that occur in the last 5 s of their trajectories, mostly in the `stall` regime (8 of 25 `stall` crossings versus 2 of 42 `gradual_approach_v3`); the effect of these events on recall was not measured.

**Limited regime coverage.** Only three broad regimes (`normal`, `stall`, slow approach) and one aircraft configuration were simulated; behaviour outside them is untested.

**Process threats.** Conflicting v0.3 calibration results arose partway through the project and were reconciled with a corrected, direction-aligned precursor metric; this paper cites the reconciled figures throughout [A1].

**Additional Phase 4 limitations.** The follow-up analyses are conditional on selected simulated configurations, feature and event definitions, and validation-selected operating points. Original historical raw evidence could not be retrieved. The regenerated evidence is not a byte-identical substitute; its long-term accessibility remains unverified. The D2 analysis is exploratory. The literature review is narrative rather than systematic, and two directly relevant full texts remain inaccessible. No independent replication, formal peer review, flight validation or regulatory compliance has been established.

## 7. Conclusion

Answering §1 directly: within this simulator a multi-second stall precursor is achievable through control-input timing alone (median 0.54 s → 4.38 s), a standard temporal model learns to exploit it (96.1% event recall over evaluated events, 4.72 s median lead among warned events), and that skill transfers in both directions to a structurally distinct control mechanism — but does not survive removal of the phenomenon class from training. Stated precisely: **the evidence supports multi-second stall early warning and transfer across structurally distinct control-input mechanisms producing the same underlying physical phenomenon, but does not establish universal zero-shot stall prediction across arbitrary unseen flight regimes.**

The methodological takeaway cost the most to learn: the dominant constraint on lead time was a property of the *data-generating process*, measurable independently of any model, and measuring it first turned an apparent modelling ceiling into a dataset-design problem. Natural extensions, none pursued here, are transfer to a non-elevator-driven stall mechanism, better per-event lead-time calibration, and dynamics beyond 2-D longitudinal motion — a prerequisite before any real-aircraft-relevant claim.

The follow-up replay further supports temporal discrimination under the stated simulated evaluation conditions, but does not demonstrate reliable lead-time superiority or a safety benefit. These limitations should govern interpretation of all headline results.

## References

:::refs
[1] J. D. Anderson, *Fundamentals of Aerodynamics*, 6th ed. New York, NY, USA: McGraw-Hill Education, 2017.
[2] M. Scheffer *et al.*, "Early-warning signals for critical transitions," *Nature*, vol. 461, no. 7260, pp. 53–59, 2009, doi: 10.1038/nature08227.
[3] B. Etkin and L. D. Reid, *Dynamics of Flight: Stability and Control*, 3rd ed. New York, NY, USA: Wiley, 1996.
[4] B. L. Stevens, F. L. Lewis, and E. N. Johnson, *Aircraft Control and Simulation: Dynamics, Controls Design, and Autonomous Systems*, 3rd ed. Hoboken, NJ, USA: Wiley, 2015.
[5] R. W. Beard and T. W. McLain, *Small Unmanned Aircraft: Theory and Practice*. Princeton, NJ, USA: Princeton Univ. Press, 2012.
[6] L. Breiman, "Random forests," *Machine Learning*, vol. 45, no. 1, pp. 5–32, 2001, doi: 10.1023/A:1010933404324.
[7] F. Pedregosa *et al.*, "Scikit-learn: Machine learning in Python," *J. Machine Learning Research*, vol. 12, pp. 2825–2830, 2011.
[8] J. Davis and M. Goadrich, "The relationship between precision-recall and ROC curves," in *Proc. 23rd Int. Conf. Machine Learning (ICML)*, 2006, pp. 233–240, doi: 10.1145/1143844.1143874.
[9] T. Saito and M. Rehmsmeier, "The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets," *PLoS ONE*, vol. 10, no. 3, e0118432, 2015, doi: 10.1371/journal.pone.0118432.
[10] Federal Aviation Administration, *Airplane Flying Handbook*, FAA-H-8083-3C. Washington, DC, USA: U.S. Dept. of Transportation, 2021.
[11] J. Quiñonero-Candela, M. Sugiyama, A. Schwaighofer, and N. D. Lawrence, Eds., *Dataset Shift in Machine Learning*. Cambridge, MA, USA: MIT Press, 2009.
[12] US Government. *14 CFR §25.207 — Stall warning*, 2025 CFR edition. [Official CFR text](https://www.govinfo.gov/content/pkg/CFR-2025-title14-vol1/xhtml/CFR-2025-title14-vol1-chapI.html). Regulatory context, not an empirical ML paper.
[13] de Visser, C. C., & Pool, D. M. (2023). Stalls and Splines: Current Trends in Flight Testing and Aerodynamic Model Identification. *Journal of Aircraft*, 60(5), 1480–1502. https://doi.org/10.2514/1.C037283. [TU Delft institutional record](https://resolver.tudelft.nl/uuid:30d2348f-ab43-428a-9ba9-3bcee5307fb4).
[14] Wang, X., Kou, J., Zhang, W., & Liu, Z. (2022). Incorporating Physical Models for Dynamic Stall Prediction Based on Machine Learning. *AIAA Journal*, 60(7), 4428–4439. https://doi.org/10.2514/1.J061210. Indexed abstract and corroborating bibliographic records; full publisher text inaccessible.
[15] Saetta, E., Tognaccini, R., & Iaccarino, G. Machine Learning to Predict Aerodynamic Stall. *International Journal of Computational Fluid Dynamics*, 36(7), 641–654 (2022 volume; online publication 2023). https://doi.org/10.1080/10618562.2023.2171021. [2022 preprint record](https://arxiv.org/abs/2207.03424).
[16] Hu, Y., Yan, J., Cao, E., Yu, Y., Tian, H., & Huang, H. (2024). Approach and Landing Energy Prediction Based on a Long Short-Term Memory Model. *Aerospace*, 11(3), 226. https://doi.org/10.3390/aerospace11030226.
[17] Lu, F., Jing, T., Xie, C., & Chen, H. (2025). Civil Aircraft Landing Attitude Ultra-Limit Warning System Based on mRMR-LSTM. *Aerospace*, 12(7), 581. https://doi.org/10.3390/aerospace12070581.
[18] Ma, S., Guo, W., Zhao, G., Sun, X., & Yu, Y. (2026). Research on Flight Stability Assessment and Real-Time Early Warning System Based on Energy Management. *Aerospace*, 13(7), 615. https://doi.org/10.3390/aerospace13070615.
[19] Wang, F., Zhang, Y., Wang, Y., Liu, T., Wei, Z., & He, H. (2026). QAR Data-Driven Flight Anomaly Detection and Risk Warning: A Review of Statistical Learning and Machine Learning Methods in Aviation Safety. *Aerospace*, 13(8), 693. https://doi.org/10.3390/aerospace13080693.
[20] Xiang, Z., Gao, Z., Liu, J., & Wang, Y. (2026). Causal Meta Multiple-Instance Learning for Interpretable Stall Precursor Detection. *Journal of Aerospace Engineering*, 39(6), November 2026. https://doi.org/10.1061/JAEEEZ.ASENG-7057. Indexed abstract only; article number and full text not independently checked.
[21] EASA (2023). *Artificial Intelligence Roadmap 2.0: A human-centric approach to AI in aviation*. https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-roadmap-20.
[22] EASA (2024). *Artificial Intelligence Concept Paper Issue 2: Guidance for Level 1 & 2 machine-learning applications*. https://www.easa.europa.eu/en/document-library/general-publications/easa-artificial-intelligence-concept-paper-issue-2.
[23] FAA. *Technical Discipline: Artificial Intelligence – Machine Learning*. Official programme page including the FAA Roadmap for Artificial Intelligence Safety Assurance. https://www.faa.gov/aircraft/air_cert/step/disciplines/artificial_intelligence. Accessed 1 December 2026.
:::

:::sources
**Primary sources (this repository).** Original results are reproduced from the frozen artifacts A1–A5; follow-up results are transcribed from the December 1 measured replay A6. No experiment was rerun for this editorial draft. **[A1]** *AeroGuard — Final Research Report* (frozen), `outputs/final/`, with `PROVENANCE.md`, `REPRODUCIBILITY.md`. **[A2]** v0.2 temporal experiment, `outputs/ml_temporal/`. **[A3]** Precursor diagnosis, v0.3 generation, audit and calibration: `outputs/precursor_diagnosis/`, `outputs/dataset_audit_v3/`, `outputs/v03_calibration/`. **[A4]** v0.3 temporal ML and regime exclusion, `outputs/ml_v03/`. **[A5]** Cross-mechanism transfer, `outputs/ml_v03_generalization/`. **[A6]** [December 1 measured replay](../reports/PHASE4_MEASURED_REPLAY_20261201.md) and [measured records](../reports/phase4_recovery_20261201/). **[A7]** [Evidence inventory](../reports/PHASE4_ARCHIVE_STATUS_20261207.md).

<span class="disclaimer">Unapproved draft; original version remains published on the AeroGuard project website. <b>Not peer-reviewed, not flight-tested, and not a certified aviation safety tool.</b> All results are internal to the simulator described in §2.1.</span>
:::
