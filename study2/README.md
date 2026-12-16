# AeroGuard 2.0 · pre-manuscript evidence review

16 December 2026 · Exploratory simulation research · AI-assisted · No independent review

**What to defend.** Which forecast ranked simulated crossings best depended on the experiment. The historical temporal forest led on the scripted benchmark. In the controlled gradual maneuver, varying the commands seen during training improved the smaller forest, but the held-command forecast still led. The comparison across experiments cannot isolate architecture, training distribution or available information. Within the new experiment we changed training labels under matched inputs to test one of these factors.

[Plan recorded before execution](Protocol.md) · [Literature and data](Literature.md) · [Test histories](parents.csv) · [Scores](scores.csv) · [Intervals](paired.csv) · [Run log](log.txt)

## New experiment

Each of three seeds generated 600 training and 300 test histories. Both equations saw the same initial speeds and command histories. We trained separate forests within each equation and seed. Each forest saw 600 examples. The two fits used the same input rows, features, random state and hyperparameters. Their labels corresponded either to always holding the current command or to drawing one of three equally likely subsequent commands. The fourth command, a gradual elevator increase with falling throttle, was withheld from both training policies. No future command was supplied as a feature.

The diagnostic inputs were speed, angle of attack, flight-path angle, pitch rate, altitude, throttle, elevator and backward angle rate. These one-second histories use ramps. The previous 80-history example used steps. The 23-feature historical model remains a separate analysis. This study compares single forecast origins and cannot estimate warning episodes per hour.

![Average precision on the unseen gradual command](gradual.svg)

Dots show pooled average precision (AP). Lines span three seed estimates. They are not confidence intervals. The horizontal axis starts above zero.

| Gradual command | Original | Speed-dependent |
|---|---:|---:|
| Crossings | 534/900 | 440/900 |
| Absolute angle AP | 0.9744 | 0.9246 |
| Constant-rate AP | 0.9616 | 0.8232 |
| Held-command AP | **0.9768** | **0.9565** |
| Hold-trained AP | 0.9055 | 0.8824 |
| Mixed-trained AP | 0.9277 | 0.9268 |
| Mixed minus hold-trained AP | +0.0222 | +0.0444 |
| Paired 95% interval | +0.0024 to +0.0419 | +0.0218 to +0.0665 |
| Brier score, hold-trained → mixed | 0.2783 → 0.2279 | 0.2234 → 0.1991 |

A lower Brier score means smaller mean squared probability error. The mixed model improved AP in each seed on the gradual command but lost AP on the unchanged hold command in both pooled analyses. The return command produced zero crossings in both equations, so its AP is undefined. On hold, integration also generates the target, making its perfect ranking a consistency check. No comparable identity applies to gradual commands. The physical comparator knows the exact simulated parameters.

The paired intervals resample test histories within seed 2,000 times, with no refitting. All draws were valid. Pooling scores from three fitted models can be sensitive to their calibration. Per-seed rows remain in the score table. These results do not measure the uncertainty of training a model on entirely different aircraft or control distributions.

## Physics and numerical checks

The extension keeps the repository lift and drag expressions. At constant density the new pitch law scales elevator and angle terms by (V/45)² and damping by V/45, where V is in m/s. The second factor follows from multiplying dynamic pressure by a pitch rate normalized by speed. At the 45 m/s reference speed the terms equal the original gains. This is a structural sensitivity calculation, with no measured derivative identification. It cannot represent dynamic stall, a moment break, pilot feedback or six-degree-of-freedom motion.

- All 2,700 histories were retained per equation. The two equations reuse the histories. They do not double the independent sample size.
- At least two commands gave different binary outcomes for 621/900 original and 510/900 speed-dependent test histories.
- Halving the RK4 step from 0.01 to 0.005 s changed zero of 21,600 paired continuation labels across both equations, including training histories. Maximum absolute peak-excess change was below 0.000029 rad. This checks the crossing calculation only. It does not test convergence of each forest score.
- Trim residuals were below 10⁻⁶ in the coded state derivatives. Twelve original-equation hold forecasts were checked against the scalar implementation. The variant has no independent physical calibration.

## Evidence and limitations for the paper

| Question | Evidence | Claim limit |
|---|---|---|
| Does the original forest outperform physical scores? | [Historical comparison](../audit/README.md), [configuration rows](../audit/config.csv) | Highest AP on 23/23 tested configurations. No universal superiority. The unfamiliar-group lead interval versus held controls includes zero. |
| Does hidden intent matter? | [Single history](../revision2/run.txt), [80 histories](../revision2/continuations.csv), [new experiment](scores.csv) | Future commands change simulated outcomes. Their frequencies are design choices. |
| Is the crossing definition defensible? | [External checks](../audit/Aerodynamics.md), [boundary results](../audit/boundary.csv) | Changing the same 300 histories from 16.068° to 14° raised the count from 61 to 78. This is label sensitivity, not a fitted correction. |
| Is it practical onboard? | [Timing record](../audit/timings.txt) | Forest single-call median exceeded 10 ms. No onboard claim, pilot test or cost-benefit estimate. |
| Is the evidence preserved? | [Storage inventory](../audit/Archive.md) and [extension checksums](SHA256SUMS) | Private D0 checkpoint and GitHub extension. Permanent publication and older archive recovery remain open. |

## Reproduction and review

Use a fresh checkout and the [earlier environment notes](../audit/Reproduce.md). Verify the saved files before regenerating outputs. The new run needs no cached model or training parquet. Run from repository root.

```sh
(cd study2 && sha256sum -c SHA256SUMS)
python -m study2.verify_plot
OPENBLAS_NUM_THREADS=1 python -m study2.run
python -m study2.verify_plot
```

[Generator](run.py) · [Second calculation](verify_plot.py). The verifier checks unique test IDs and paired inputs, then reconstructs AP by grouping tied scores and recomputes Brier scores and counts across all 32 summary rows. It shares the generated outcomes and is not independent replication. The previous episode tests, continuation checks, saved-score verification and five-group output checks were run again. All three private D0 ZIPs matched their recorded hashes. The full historical regression suite was not rerun.

## Author review before presentation

Be prepared to derive the pitch scaling, explain why a held command is a privileged forecast, distinguish AP from alarm burden, and explain the loss on the hold condition. State why the controlled result and historical result can coexist. A convincing answer to what would change the conclusion should include independent flight histories and an unseen control policy.

**Contribution record.** The project owner reports initiating AeroGuard and credits Claude with the original development work. ChatGPT designed and executed this extension, wrote the code, prepared the plots, screened literature and drafted this review. Historical task-level attribution remains incomplete. The owner must verify this record and describe only personal work actually performed. No professor endorsement, peer review or independent reproduction is claimed. Earlier files are preserved. The final paper is a separate deliverable.
