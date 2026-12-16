# What does recent flight history tell us about a simulated angle-of-attack crossing?

Bulusu Hanu Sharan · AeroGuard · 16 December 2026  
AI-assisted working manuscript for author verification. No peer review or flight validation.

## Abstract

Two random forests estimated whether a simulated aircraft would cross a prescribed aerodynamic boundary within five seconds. One used the current state and controls. The other also used derivatives and summaries of the preceding second. In an exploratory evaluation on six unfamiliar parameter configurations, the temporal model achieved average precision of 0.6093 compared with 0.5008 for the instantaneous model. The paired difference was 0.1085 (95% trajectory bootstrap interval 0.0831 to 0.1370). The advantage in warning time depended on the chosen false-alarm allowance. A separate calculation with identical past observations produced both crossing and non-crossing futures by varying the next elevator command. These results describe how reliably the models rank risk under particular simulated control policies. Whether the forest improves on simple physical forecasts remains unresolved.

## 1. Question and prior work

How much information does one second of history add to the current simulated state? A rising angle of attack may indicate that a crossing is near. It may also reveal which control sequence the data generator has selected. A classifier can exploit either association.

Rate-sensitive warning predates modern machine learning [1]. Saniat and colleagues studied recurrent stall prediction [2], and Hein and colleagues investigated detection and prevention for gliders [3]. Envelope estimation asks which states can be reached or maintained [4]. Aircraft protection can actively constrain a maneuver, depending on control law [5]. Our classifier makes a forecast under the sampled commands. It neither models a flight-control computer nor evaluates a pilot response, horn, stick shaker or protection law. The simulation represents a generic small fixed-wing configuration without a specified UAV or transport application.

## 2. Simulation and prediction target

The model describes motion in a vertical plane with two translational degrees of freedom and pitch. It omits horizontal position from the integrated state. The five variables are speed V, flight-path angle γ, pitch θ, altitude h and pitch rate q. Angle of attack is α = θ − γ. The simulator advances these equations by fourth-order Runge–Kutta at 0.01 s intervals [6].

- m dV/dt = T cos α − D − mg sin γ
- mV dγ/dt = L + T sin α − mg cos γ
- dh/dt = V sin γ and dθ/dt = q
- Iyy dq/dt = Kδ δe − Kq q − Kα α

Here m is mass, g is gravitational acceleration, T is thrust, D is drag, L is lift, Iyy is pitch inertia and δe is elevator deflection. The K terms are fixed gains within a configuration. Lift and drag depend on dynamic pressure. The pitch equation lacks that dependence, so a given elevator increment produces the same direct pitch acceleration at different speeds. There is no aerodynamic memory or explicit pitching-moment break.

The simulator blends a rising lift curve with a declining branch. For each configuration, the code samples 2,000 angles between 0° and 40° and takes the angle of greatest modeled lift coefficient as α*. The default is approximately 16.07°. The label uses |α| > α*. Applying the positive peak to negative angles is a convention. The calculation does not establish a symmetric physical stall boundary.

For a trajectory with first crossing time T₁, the exploratory target is one when t < T₁ ≤ t + 5 s. Eligible rows precede T₁ and have one second of history and five seconds of observed future. A trajectory with no crossing contributes negative rows. The instantaneous forest uses V, α, γ, q, h, elevator, throttle and α* − α. The temporal forest adds five derivatives and ten history summaries. At a fixed α*, the margin duplicates information in α. Across configurations it also reveals information about the boundary.

## 3. Experimental design

The original study changed the elevator profiles and the mixture of trajectories between v0.2 and v0.3. It measured the elapsed time from a direction-aligned 8° approach to crossing. This interval depends on the chosen onset and can be shorter than the warning credited to a model that responds to earlier controls.

Phase 4 varied 15 parameters across 23 configurations. In the primary partition, 12 configurations supplied training trajectories, four were held out within the design range (IDH), six lay outside it (OOD), and C00 represented the reference case. The exploratory D2 evaluation used new trajectory draws in those same configurations, with models fit on D0 and thresholds chosen on D0 validation data [7,8]. Training used a 0.05 s stride. Evaluation used the full eligible grid. Reusing the configurations limits the scope of inference.

Average precision (AP) summarizes precision as recall increases over ranked rows. Longer trajectories can contribute more rows. A warning episode starts when the score first exceeds the threshold after an inactive sample or at the start of a trajectory. An episode starting on a negative row counts as false, even if it later overlaps a positive window. Exposure sums the time from first to last eligible row within each trajectory. Rates refer to simulated hours of that exposure.

A first crossing counts as warned if any eligible positive row exceeds threshold. Lead is the largest time to crossing among those rows. The D2 mean assigns zero to misses, including crossings with no eligible positive row. Recall uses all first crossings. The paired bootstrap resampled trajectories 1,000 times with both models evaluated on the same draws. Intervals condition on the sampled configurations and fitted models.

## 4. Results

### 4.1 How the dataset shaped the result

The median 8°-to-boundary interval increased from 0.54 s to 4.38 s between v0.2 and v0.3. The latter model warned 73 of 76 evaluated events with a median credited lead of 4.72 s among warned events. Those 76 included 57 first crossings and 19 repeat events. Ten additional first crossings fell outside the evaluation window. The reported false-warning rate was 18.8 episodes per simulated hour (95% interval 11.6–26.8) over 1.49 hours [6]. The model warned 46/46 evaluated events in a single-pulse transfer test, yet removing slow approaches from training reduced AP to 0.552 in the exclusion experiment. Neither test isolates an effect of elevator timing from all other changes.

### 4.2 Exploratory first-crossing evaluation

D2 contained 6,900 simulated trajectories before population selection [7]. Counts in parentheses are crossings with at least one eligible positive row.

| Group | First crossings (eligible) | Temporal AP | Instantaneous AP | Paired AP difference (95% interval) |
|---|---:|---:|---:|---:|
| Seen test split | 102 (78) | 0.7065 | 0.6422 | 0.0643 (0.0297–0.0982) |
| IDH | 225 (175) | 0.6598 | 0.5596 | 0.1002 (0.0734–0.1247) |
| OOD | 372 (285) | 0.6093 | 0.5008 | 0.1085 (0.0831–0.1370) |
| C00 | 65 (51) | 0.7292 | 0.6062 | 0.1230 (0.0745–0.1694) |

For OOD, 87 of 372 first crossings had no eligible positive row. Even a perfect classifier on the retained rows could therefore reach only 285/372 (76.6%) recall under this definition.

At a validation allowance of 30 false episodes per simulated hour, temporal and instantaneous models produced 12.27 and 13.53 on OOD. Recall was 58.87% and 56.45%, respectively (difference 2.42 percentage points, 95% interval 0.47–4.58). Mean lead including misses was 0.679 and 0.534 s (difference 0.145 s, 95% interval 0.085–0.202). At an allowance of 15, the difference was 0.032 s (−0.021 to 0.078). At 60 it was 0.388 s (0.297–0.491), with actual rates of 26.43 and 19.03. Equal validation allowances did not produce equal test burdens.

### 4.3 Checks against simpler explanations

We re-tabulated the historical replay CSV [9]. Temporal AP exceeded instantaneous AP in all four IDH configurations and all six OOD configurations. Differences ranged from 0.0262 to 0.0409 and 0.0281 to 0.0807, respectively. At the recorded thresholds, temporal recall never exceeded the angle-only rule in those ten configurations. This comparison uses the historical evaluation, which includes already unsafe rows in classification. It cannot establish parity at equal false-warning rates.

The separate JSBSim c172p replay counted 30 events across 128 usable test trajectories. Both the transferred forest and the angle rule warned all 30. Their median leads were 1.20 and 0.44 s, with 47.96 and 6.85 false episodes per simulated hour [7]. The extra lead came with a much higher alarm burden. The two simulators share assumptions about scenario design and outcome definition.

### 4.4 One history with different futures

We checked two reference forecasts at one simulated state [9]. The first extrapolates α at its backward-difference rate. The second integrates the same equations with throttle and elevator held at their current values. Both use the maximum forecast |α| over the next 500 samples minus α* as a score. Positive scores predict a crossing.

The default aircraft began in level trim at 45 m/s and 1,000 m with density 1.225 kg/m³. After one second at trim, α was 0.06850 rad and α* was 0.28044 rad. Both forecasts predicted no crossing. We then varied only the subsequent elevator command while holding throttle fixed.

| Elevator increment (degrees) | Time to first crossing (s), in order |
|---|---|
| 0 through 4 | None within five seconds |
| 5, 6, 7 | 4.63, 3.73, 2.71 |
| 8, 9, 10 | 1.34, 0.81, 0.66 |

The 10° example was examined first, then the integer sweep was added. These deliberately chosen steps illustrate ambiguity at a single origin. They provide no estimate of command frequencies or comparative model performance. Any deterministic predictor seeing only this shared history must issue the same forecast for all continuations.

## 5. Interpretation and evidence limits

History helped rank simulated rows. A forest could learn the timing of the generator’s commands, changes in the physical state, or both. The existing experiments cannot separate these explanations. The next discriminating test is to hold the past fixed, vary future commands independently and compare all models at a common alarm allowance on unseen control policies. A physical forecast that performs as well would weaken the case for the forest.

The historical replay reproduced row and event counts but changed some operating points. Across 20 overlapping seed and partition combinations the temporal AP advantage persisted. The IDH lead-time and OOD margin-ablation conclusions became fragile under the project’s own criteria [7]. These combinations are dependent. Missing historical raw files prevent exact reconstruction. No measured flight, wind-tunnel or pilot-response data establish validity outside the simulation.

## Contributions and status

The prior author disclosure states that Bulusu Hanu Sharan initiated the project and reported on 11 December 2026 that Claude performed the development work. The division of design, analysis and writing has not been independently established. ChatGPT prepared this revision, wrote and ran the illustrative checks and re-tabulated the configuration CSV. The earlier model fits and full experiments were not rerun for this revision. The project owner must verify the text and contributions before claiming authorship or submitting it.

## Sources

1. [US3839699A, Aircraft stall warning indicator system based on rate of change of angle of attack](https://patents.google.com/patent/US3839699A/en). Prior design disclosure only.
2. Saniat, Goni and Galib (2020). [LSTM recurrent neural network assisted aircraft stall prediction for enhanced situational awareness](https://arxiv.org/abs/2012.04876). Preprint.
3. Hein et al. (2022). [Towards Stall Detection and Learning-Based Stall Prevention for Glider Aircraft](https://eurognc.ceas.org/archive/EuroGNC2022/html/CEAS-GNC-2022-005.html). EuroGNC.
4. [On-Line Safe Flight Envelope Determination for Impaired Aircraft](https://ntrs.nasa.gov/citations/20150022358). NASA NTRS 20150022358.
5. Airbus. [Control Your Speed, Safety First special edition](https://safetyfirst.airbus.com/app/themes/mh_newsdesk/pdf/safety_first_special_edition_-_control_your_speed.pdf#page=36). High-angle-of-attack protection discussion.
6. AeroGuard [historical results](../README.md), [December draft](../paper/AeroGuard_Research_Paper_revision_draft_20261207.md), [dynamics](../aeroguard/dynamics.py) and [event definition](../aeroguard_dataset/events.py).
7. [Measured replay and D2 results](../reports/PHASE4_MEASURED_REPLAY_20261201.md).
8. [Frozen protocol](../experiments/phase4/PROTOCOL.md) and [exploratory analysis code](../experiments/phase4_recovery/additional_evaluation.py).
9. [Configuration CSV](../reports/phase4_recovery_20261201/per_config_regenerated.csv), [check code](checks.py) and [recorded output](run.txt).
