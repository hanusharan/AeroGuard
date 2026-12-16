# One flight history, three possible futures

## How hidden elevator commands affect five-second forecasts in a longitudinal simulator

Bulusu Hanu Sharan · AeroGuard · 16 December 2026  
AI-assisted research draft for author review. Simulation only. No peer review.

## Abstract

How well can a model predict a crossing of an angle-of-attack boundary when it cannot observe the next control command? We simulated 80 one-second histories and continued each under three elevator commands. In 58 histories, changing the command changed whether the aircraft crossed the boundary within five seconds. When the command stayed fixed, a random forest trained on that condition achieved average precision of 0.998. Across all three equally weighted continuations, it achieved 0.620. Ranking by current absolute angle of attack alone achieved 0.638 on the same pooled sample. The paired difference for the forest minus angle was −0.018 (95% bootstrap interval −0.031 to −0.010). The forest offered no ranking advantage in this small experiment. In a separate replay of 6,900 trajectories, a refitted 23-feature forest ranked above three physical scores in all 23 configurations. On unfamiliar configurations its mean lead advantage over held controls was 0.078 s (95% interval −0.134 to 0.278). These contrasting results show why the training policy and evaluation population must be specified. It does not measure operational stall-warning performance.

## 1. Why vary the next command?

An aircraft in a simulation can approach the same angle of attack along exactly the same path and then follow different commands. A classifier that recognizes the beginning of a scripted maneuver may score well if the script usually continues. What happens when that assumption changes?

Earlier AeroGuard experiments found that recent state history improved ranking relative to a forest observing only the current state. They did not show whether a simpler physical forecast would suffice. The present experiment makes the next command the only difference between continuations of a given history. The contribution is a controlled comparison with a known source of ambiguity. We make no claim of priority.

Rate-sensitive warning predates modern machine learning [1]. Saniat and colleagues studied recurrent stall prediction [2], and Hein and colleagues investigated detection and prevention for gliders [3]. Envelope estimation asks which states can be reached or maintained [4]. Aircraft protection can actively constrain a maneuver, depending on control law [5]. Here the forest learns only from continuations that hold the current command. It neither models a flight-control computer nor evaluates a pilot response, horn, stick shaker or protection law. The simulation represents a generic small fixed-wing configuration without a specified UAV or transport application.

## 2. Simulation and prediction target

The model describes motion in a vertical plane with two translational degrees of freedom and pitch. It omits horizontal position from the integrated state. The five variables are speed V, flight-path angle γ, pitch θ, altitude h and pitch rate q. Angle of attack is α = θ − γ. The simulator advances these equations by fourth-order Runge–Kutta at 0.01 s intervals [6].

- m dV/dt = T cos α − D − mg sin γ
- mV dγ/dt = L + T sin α − mg cos γ
- dh/dt = V sin γ and dθ/dt = q
- Iyy dq/dt = Kδ δe − Kq q − Kα α

Here m is mass, g is gravitational acceleration, T is thrust, D is drag, L is lift, Iyy is pitch inertia and δe is elevator deflection. The K terms are fixed gains within a configuration. Lift and drag depend on dynamic pressure. The pitch equation lacks that dependence, so a given elevator increment produces the same direct pitch acceleration at different speeds. There is no aerodynamic memory or explicit pitching-moment break.

The simulator blends a rising lift curve with a declining branch. For each configuration, the code samples 2,000 angles between 0° and 40° and takes the angle of greatest modeled lift coefficient as α*. The default is approximately 16.07°. The label uses |α| > α*. Applying the positive peak to negative angles is a convention. The calculation does not establish a symmetric physical stall boundary.

## 3. Experiment

### Histories and continuations

We drew initial speed uniformly from 40 to 55 m/s and solved for level trim at 1,000 m using the default aircraft and a fixed density of 1.225 kg/m³. We added an elevator increment drawn uniformly from 0° to 7° and maintained it for one second at trim throttle. All 200 histories stayed within the boundary. The first 120 formed the training sample. The remaining 80 formed the test sample. The generator seed was 20261216.

At the one-second mark we computed all scores from information available at that instant. We defined a positive outcome as at least one sample with |α| > α* during the next 500 steps. Each test history continued three ways at unchanged throttle.

- **Hold** kept the current elevator setting.
- **Return** restored the original trim elevator setting. This did not reset the aircraft state.
- **Increase** added 3° to the current elevator setting.

We assigned each continuation equal weight to expose sensitivity to the command. No pilot data informed those weights. We recorded the [protocol](Protocol.md) before running this comparison, after examining a [single-history example](run.txt). This is an exploratory study.

### Forecasts

1. **Angle** ranked histories by current |α|.
2. **Constant rate** estimated α̇ from the last two samples 0.01 s apart. Its score was the largest |α + τ α̇| on the forecast grid minus α*. The maximum occurs at the first or last grid point because the absolute value of a straight line is convex.
3. **Held controls** integrated the original simulator for five seconds using current commands and exact aircraft parameters. The score was the maximum simulated |α| minus α*. This same integration supplied the hold outcome. Perfect separation in that condition follows by construction.
4. **Random forest** used 100 trees and a minimum of three observations per leaf. Its inputs were V, α, γ, q, h, throttle, elevator and backward angle rate. It learned from 47 positives among 120 hold continuations. We used the positive-class probability as a ranking score. The seed was 20261216. This small diagnostic forest differs from the earlier 23-feature model.

### Analysis

Average precision (AP) weights precision at each distinct score by the corresponding increase in recall. It measures ranking. It does not tell us how many alarms a pilot would hear. We calculated AP separately by command and then for all 240 outcomes together. The three continuations of each history share a score. We kept tied scores together.

For paired differences we resampled 80 test histories with replacement 2,000 times, carrying their three outcomes and all scores together. We report the 2.5th and 97.5th percentiles using seed 20261217. These intervals condition on the fitted forest, the simulator and the three chosen commands. They exclude variation from retraining. The three comparisons are exploratory.

## 4. Results

| Continuation | Crossings | Angle AP | Constant rate AP | Held controls AP | Forest AP |
|---|---:|---:|---:|---:|---:|
| Hold | 35/80 | 0.9985 | 1.0000 | 1.0000 | 0.9977 |
| Return | 0/80 | — | — | — | — |
| Increase | 58/80 | 0.9757 | 0.9702 | 0.9722 | 0.9294 |
| Equally pooled | 93/240 | 0.6380 | 0.6363 | 0.6371 | 0.6197 |

The return condition had no positives, so AP was undefined. The pooled AP is computed from the pooled ranking. It is not an average of the command-specific AP values. Prevalence also changes across conditions, so the drop in AP alone cannot quantify the effect of hidden intent.

### How much ambiguity did the commands create?

For 58 of 80 histories (72.5%), at least one continuation crossed and at least one did not. Consider one such history. A predictor issuing a single yes-or-no answer must be wrong on at least one of the three continuations. Across all 240 outcomes, even a predictor that knew the majority outcome for every history would make at least 58 errors. Its maximum accuracy would be 182/240 (75.8%). This bound applies to binary decisions under this specific weighting. It is neither an AP ceiling nor a bound on accuracy in flight.

### Did learning improve the pooled ranking?

| Forest minus comparator | AP difference | Paired 95% interval |
|---|---:|---:|
| Angle | −0.0183 | −0.0309 to −0.0096 |
| Constant rate | −0.0166 | −0.0282 to −0.0083 |
| Held controls | −0.0174 | −0.0294 to −0.0090 |

All three differences favored simpler scores on this sample. Angle alone requires a single absolute value. Held controls requires 500 integration steps. The forest requires training and evaluation of 100 trees. The 100-tree diagnostic model was not timed. Section 6 reports timings for the historical architecture. There is no observed ranking gain here to justify the additional complexity of the forest.

## 5. Relation to earlier AeroGuard results

The earlier D2 experiment compared two different forests on continuous trajectories [7,8]. On six unfamiliar configurations the temporal forest achieved AP of 0.6093 versus 0.5008 for the instantaneous forest. Its paired advantage was 0.1085 (95% interval 0.0831 to 0.1370). That result concerns the value of history relative to another learned model. The current experiment changes the training target, features, populations and comparator. It cannot determine whether the original forest beats the simple forecasts.

A separate [historical replay](../reports/phase4_recovery_20261201/primary_regenerated.json) illustrates why ranking alone is insufficient. Over 5.277 simulated hours in the unfamiliar group, the temporal forest warned 271 of 276 events and produced 109 false episodes. The angle rule warned 276 of 276 and produced 110 false episodes. Median lead among warned events was 1.50 s for the forest and 0.665 s for the rule. The comparison uses different warned subsets and recorded thresholds. It cannot establish that the forest warned the same events earlier or improved safety.

In the JSBSim c172p replay, the transferred forest and angle rule each warned 30 of 30 counted events. The forest produced 47.96 false episodes per simulated hour versus 6.85 for the rule [7]. A second simulator does not establish aerodynamic validity. The [earlier analysis](https://github.com/hanusharan/AeroGuard/blob/54608f7c228384e89bdd3f84744bf37b8346fe2b/revision2/Manuscript.md) documents censoring, repeat events and differences between historical and replayed results. The original raw evidence was incomplete.

## 6. Historical model versus physical forecasts

We regenerated the primary Phase 4 D0 sample and refitted the 200-tree M_D model using its original parameters, split and seed. The fit used 560,348 rows. All four evaluation groups matched the previous replay's row counts. Average precision for the original future-unsafe target differed by at most 0.000527. This was a numerical replay with newly fitted weights [10].

We then scored the same four methods on 3,746,824 test rows before first crossing with complete observation windows and valid held-command forecasts. We excluded 777 test rows with invalid rollouts, all negative. This analysis reuses the historical model's training target. The forest did not train directly on the restricted first-crossing population.

![Ranking performance on the common test populations](../audit/ranking.svg)

In the six unfamiliar configurations, AP was 0.6278 for the temporal forest, 0.3370 for held controls, 0.3014 for constant rate and 0.2875 for absolute angle. Using a validation allowance of 30 false starts per simulated hour, the forest warned 203 of 259 eligible first crossings versus 190 for held controls. The achieved rates were 7.94 and 34.90 false starts per simulated hour, respectively. The forest's mean lead including zero for misses was 1.151 s versus 1.073 s. A paired bootstrap of whole trajectories with 2,000 draws gave a difference of 0.078 s (95% interval −0.134 to 0.278). The data support better ranking in these simulations. They leave the lead advantage uncertain.

### Computational cost

For H integration steps, the held forecast requires four derivative evaluations per step. Traversing T trees of maximum depth D requires at most T × D split comparisons per forecast. On one CPU thread with features prepared, the median time for one forecast was 15.08 ms for the forest and 0.108 ms for compiled integration. In batches of 2,048 the corresponding per-row times were 25.86 and 126.68 µs. The forest's single-row median exceeded the 10 ms sampling interval in this implementation. Batch throughput does not establish real-time readiness [10].

### External aerodynamic evidence

A published NACA 2412 section summary at Reynolds number 3.1 million gives a peak lift coefficient of 1.61. The default model peaks at 1.736. Earlier approximate readings of a separate wind-tunnel study suggest larger deviations at high angles. A section measurement cannot validate a whole-aircraft polar. Substituting the Cessna 172R reference mass and area into the model's one-g speed equation gave 48.95 knots, compared with handbook values of 51–52 KCAS. The model omits the center-of-gravity dependence represented in the manual. Sources, conditions and limitations appear in the [external comparison](../audit/Aerodynamics.md) [11].

### How sensitive are the results to the boundary?

The wind-tunnel report [11] describes stall at nominal 14° and post-stall flow at nominal 16°. The model still places 16° below its 16.068° peak. The report separately gives flow measurements at 16.4°, which lies above the model peak. These observations concern a section under specific test conditions. They do not identify a universal stall angle.

We therefore repeated the labeling calculation on all 300 simulated reference trajectories without changing the dynamics or retraining. Lowering the crossing threshold to 14° increased the number of histories with a crossing from 61 to 78. On 284,754 common pre-crossing rows, 3,557 labels changed while forest AP moved from 0.6300 to 0.6289. The similar ranking scores obscure a material change in event counts. Intermediate scenarios and the exact eligibility rules appear in [11]. This exploratory check tests dependence on the outcome definition. It cannot validate the forecast against flight data.

## 7. Limits and conclusion

The controlled continuation experiment uses one aircraft, short histories, an idealized lift curve and abrupt commands. A simulator that systematically misrepresents stall can produce consistent labels and excellent prediction scores. We lack matched measurements to estimate that error for the modeled aircraft. The model does not resolve flow separation, dynamic stall or uncertainty in real sensors. Flight data with reliable event labels and documented controls would be needed to test transfer.

Training only on holds deliberately exposes the model to a change of policy. Training on a mixture could change the ranking, but it could not distinguish identical histories without additional information. A useful follow-up would compare both training policies on unseen gradual maneuvers, using the original forest and physical scores on the same continuous trajectories. It should report misses, lead and false episodes together at validation-selected operating points.

This study provides no evidence for replacing a stall horn, stick shaker or flight-envelope protection. It tested no pilot response, conflicting alert, timing guarantee or fault condition. Repeatable software output would establish none of these properties.

The simple angle score outperformed the small forest in the pooled continuation experiment. The historical forest ranked first in the primary replay. Both training policy and model specification changed, so these results cannot identify which change explains the difference. The clearest result is the count of histories with conflicting outcomes. It shows exactly where an unobserved command changes the answer to a five-second prediction question.

## Contributions and reproducibility

The project owner reported initiating AeroGuard and stated on 11 December 2026 that Claude performed the original development work. The historical division of intellectual and writing contributions has not been independently established. ChatGPT designed and ran this exploratory experiment, implemented the analysis, checked the saved scores with a second AP calculation and drafted this text. The owner has yet to verify and defend this revision. No independent replication is claimed.

The [build and review record](Review.md) links the test data, code and checks. ChatGPT also implemented and ran the primary historical refit, physics comparison, timing measurements and external reference checks, including the boundary sensitivity analysis. Original weights and historical results were left unchanged.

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
10. [Primary D0 comparison, methods, timings and machine-readable results](../audit/README.md).
11. [External references and calculations](../audit/Aerodynamics.md), including [Vahora et al., Table 3](https://doi.org/10.2514/6.2018-1277), [NASA CR-197497](https://ntrs.nasa.gov/citations/19950002355) and [Cessna 172R manual, Figure 5-3](https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=.PDF&FileName=Extract+Cessna+172R+Skyhawk+Information+Manual-Master.PDF&ID=40165981#page=2).
