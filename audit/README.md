# Does the historical temporal forest beat physical forecasts?

16 December 2026 · AI-assisted exploratory simulation study · [Reproduction instructions](Reproduce.md) · [External aerodynamic checks](Aerodynamics.md)

**Yes for ranking in this simulation.** The refitted 23-feature forest ranked first by average precision (AP) in all 23 configurations. Its advantage in warning time over a held-command forecast remains uncertain in the six unfamiliar configurations. The methods reached different false-alarm rates.

## 1. What was rerun

We regenerated the full P0/D0 primary population of 6,900 trajectories and 7,538,279 usable rows. M_D was retrained on 560,348 strided observations from 2,323 trajectories. The split, seed and hyperparameters follow Phase 4. These are new model weights. The historical target and common first-crossing analysis answer different questions.

| Group | Historical target rows | Dec 1 replay AP | New fit AP | New minus replay |
|---|---:|---:|---:|---:|
| Seen test | 597,794 | 0.879784 | 0.879610 | −0.000173 |
| Held out | 1,318,736 | 0.889918 | 0.889823 | −0.000095 |
| Unfamiliar | 1,901,346 | 0.863092 | 0.863619 | +0.000527 |
| Reference | 320,415 | 0.904709 | 0.904607 | −0.000102 |

Counts matched. Differences use unrounded scores. This run used scikit-learn 1.8.0 on Linux and the December record used 1.9.0 on macOS. We cannot attribute the differences to a particular dependency. The [old aggregate](../reports/phase4_recovery_20261201/primary_regenerated.json) and [new counts](counts.csv) are separate.

## 2. Four forecasts on the same rows

We restricted the comparison to times before the first crossing. Each row required one second of history, five seconds of observed future and a numerically valid held-command simulation. The common test population comprised 3,746,824 rows. We excluded 777 test and 102 validation rows because the held forecast failed. All 879 were negative. Removing them changed no group's forest AP by more than 3 × 10⁻¹⁶. This does not rule out sensitivity of episode counts to gaps.

![First-crossing ranking by group](ranking.svg)

| Group | Positive rows | Angle AP | Rate AP | Held AP | Forest AP |
|---|---:|---:|---:|---:|---:|
| Seen test | 6.21% | 0.3446 | 0.2772 | 0.3593 | 0.6765 |
| Held out | 4.96% | 0.3331 | 0.2920 | 0.3484 | 0.6913 |
| Unfamiliar | 4.71% | 0.2875 | 0.3014 | 0.3370 | 0.6278 |
| Reference | 4.91% | 0.3787 | 0.3252 | 0.3620 | 0.6973 |

The angle score uses |α|. Rate extrapolates the latest backward difference for five seconds. Held propagates the simulator with observed controls fixed. The forest uses 23 inputs including control history and margin. The difference can reflect knowledge of scripted commands. It does not isolate a learned aerodynamic mechanism. The 23 configuration comparisons share the fitted model and generator.

## 3. What the warnings cost

We selected each threshold on validation data for the highest eligible first-event recall within 30 false episodes per simulated hour. This historical target has no operational justification. On unfamiliar configurations, 259 first crossings had at least one eligible positive row. The table reports these events only. A miss contributes zero lead.

| Method | Warned / 259 | Recall | Mean lead (s) | False starts per simulated hour |
|---|---:|---:|---:|---:|
| Angle | 131 | 50.6% | 0.298 | 5.85 |
| Rate | 185 | 71.4% | 0.566 | 24.45 |
| Held | 190 | 73.4% | 1.073 | 34.90 |
| Forest | 203 | 78.4% | 1.151 | 7.94 |

Forest minus held, paired 95% trajectory-bootstrap intervals from 2,000 draws

- Recall increased by 5.02 percentage points (0.74 to 9.92).
- Mean lead increased by 0.078 s (−0.134 to 0.278). The interval includes zero.
- False starts decreased by 26.96 per simulated hour (20.44 to 33.61 fewer).

The pattern varies. On held-out in-range configurations the forest produced 29.49 false starts per simulated hour versus 25.88 for held controls. Angle warned 152 of 179 there, compared with 151 for the forest. A ranking advantage alone does not guarantee a better alarm policy.

## 4. Time, memory and computational complexity

For N rows, T trees, maximum depth D and H steps, angle and constant-rate scoring take O(N) time. Held controls takes O(NH) with four right-hand-side evaluations per step. Forest inference takes O(NTD) worst case plus model storage proportional to the number of tree nodes. Each physics method uses constant working state per row when streamed. Array implementations also allocate batch outputs. A standard balanced-tree training estimate is O(T m n log n) for n training rows and m candidate features per split, with implementation-dependent sorting and depth. It is not a measured scaling law.

The fit used six workers and took 195.8 s wall time alongside other computation. The 200-tree model contained 265,738 nodes and occupied 21,340,537 serialized bytes (20.35 MiB). The held solver uses H = 500. In 110 sampled checks against Python, maximum absolute peak-score disagreement was 1.11 × 10⁻¹⁶ rad with zero binary disagreements.

| Single-thread implementation | One forecast, median | Batch of 2,048, median per row | Traced peak bytes per batch call |
|---|---:|---:|---:|
| NumPy angle | 0.50 µs | 0.00054 µs | 16,480 |
| NumPy rate | 5.55 µs | 0.00534 µs | 49,440 |
| Compiled RK4 held | 107.85 µs | 126.68 µs | 19,152 |
| scikit-learn forest | 15.08 ms | 25.86 µs | 96,096 |
| Python RK4 reference | 74.96 ms | Unmeasured | Unmeasured |

Scoring starts with prepared features. Single-row timings include library call overhead. The forest was slower than compiled integration for one row but faster per row in batches. A batch average cannot be used as single-forecast latency. The one-row forest median exceeded the simulator's 10 ms sampling interval on this host. No real-time performance or worst-case guarantee is established. Traced allocations exclude existing arrays, model storage and some native memory. No power measurement was made. See [timing quartiles](timings.txt), [execution record](execution.txt) and [benchmark code](benchmark.py).

## 5. What the evidence supports

The earlier small forest learned only from fixed commands. Its weaker pooled result under changed future commands remains valid for that design. This larger forest saw different training policies and features. Distinguishing those causes requires varying training policy and architecture separately. [Independent reference checks](Aerodynamics.md) show that matching a speed scale is insufficient to validate near-stall behavior.

[Analysis choices](Design.md) · [All thresholds and outcomes](metrics.csv) · [Per-configuration scores](config.csv) · [Paired differences](paired.csv) · [Exclusion analysis](exclusions.csv)

ChatGPT implemented and executed this extension and wrote this analysis. The calculations have been cross-checked in the same environment. They have not been independently replicated or reviewed.
