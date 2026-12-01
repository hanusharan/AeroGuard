# Phase 4 measured replay checkpoint — 2026-12-01

Status at 13:56 India time: D0, D1 and the exploratory D2 datasets were regenerated, the local primary replay finished, and the additional evaluation finished. The robustness and JSBSim replay jobs are still underway. This note records new measurements without editing the published manuscript, dashboard, author statement, source experiment protocol or original result directory.

## Evidence recovered and environment

Replay used the experimental source tree at `6896587a86354e1337e2583ecd62734ee8415319` (no changes to the original replay code paths relative to `edf768c`), on arm64 macOS, Python 3.12.16, scikit-learn 1.9.0, NumPy 2.5.4, pandas 3.0.6, SciPy 1.18.1, pyarrow 26.0.0 and joblib 1.6.0. All 1,000 bootstrap replicates were retained in the statistical design. The protocol and frozen v0.3 model SHA-256 digests matched their recorded values. The historical run recorded Python 3.13 but no complete dependency lock, dataset hashes, fitted Phase 4 models or scores. The regenerated files cannot establish byte identity with that run.

| Data seed | Configurations | Simulated trajectories | Usable rows |
|---|---:|---:|---:|
| D0 | 23 | 6,900 | 7,538,279 |
| D1 | 23 | 6,900 | 7,488,030 |
| D2 (exploratory) | 23 | 6,900 | 7,504,610 |

## Historical primary replay

| Group | Historical → replay M_D PR-AUC | Historical → replay median lead (s) | Historical → replay false-warning episodes/simulated hour | Warned / usable events in both |
|---|---:|---:|---:|---:|
| SEEN | 0.880039 → 0.879784 | 2.345 → 2.365 | 31.342 → 25.917 | 104/105 |
| IDH | 0.890524 → 0.889918 | 1.980 → 1.940 | 36.884 → 32.513 | 201/202 |
| OOD | 0.863213 → 0.863092 | 1.380 → 1.500 | 23.309 → 20.656 | 271/276 |
| C00 | 0.904968 → 0.904709 | 4.005 → 4.015 | 31.486 → 24.739 | 52/54 |

All evaluation row counts and event counts matched. M_D average precision moved by at most 0.000607. The frozen-model and AoA baseline headline measures agreed within numerical precision, while retrained models had measurable warning-rate and lead-time shifts. The IDH generalization decision and all abstention and uncertainty decisions in items 46–47 agreed. Primary paired replay M_D versus M_A PR-AUC differences were +0.03625 IDH and +0.04749 OOD. The primary OOD stall-margin ablation interval moved from entirely above zero in the historical result to [−0.000032, +0.009726] in the replay. The frozen persistence rule requires the primary interval to be entirely in favor, so the recorded persistence claim cannot pass that criterion on this replay even if its sign holds across runs.

## Additional evaluation on the fresh D2 seed

| Group | First crossings (evaluable) | M_D first-event PR-AUC | M_A first-event PR-AUC | Paired difference [95% trajectory-bootstrap interval] |
|---|---:|---:|---:|---:|
| SEEN | 102 (78) | 0.7065 | 0.6422 | +0.0643 [0.0297, 0.0982] |
| IDH | 225 (175) | 0.6598 | 0.5596 | +0.1002 [0.0734, 0.1247] |
| OOD | 372 (285) | 0.6093 | 0.5008 | +0.1085 [0.0831, 0.1370] |
| C00 | 65 (51) | 0.7292 | 0.6062 | +0.1230 [0.0745, 0.1694] |

At the 30-episode validation budget, the OOD temporal and instantaneous models achieved 12.27 and 13.53 false episodes per simulated hour, respectively. First-event recall was 58.87% vs 56.45% (paired +2.42 percentage points, 95% interval +0.47 to +4.58). Mean lead with misses credited zero was 0.679 vs 0.534 s (paired +0.145 s, interval +0.085 to +0.202). At the 15-episode budget its OOD mean lead difference was +0.032 s (−0.021 to +0.078). At the 60-episode budget its OOD lead difference was +0.388 s (+0.297 to +0.491), with 26.43 versus 19.03 achieved false episodes/hour. Thresholds were fixed from validation, so equal target budgets do not guarantee equal test burden. The analysis is exploratory and intervals are conditional on these simulated configurations.

## Regression checks so far

The focused suite passed 20/20. An initial run with only a subset of older test data produced 346 passed, 8 skipped, 2 failed and 6 setup errors. One failure was the intentional Phase 3 clean-tree check in the fixture-populated checkout. The other failure and all setup errors needed the old prepared ML train/validation/test parquet fixtures. The clean CI-selection run gave 333 passed, 11 skipped, 11 deselected, one failure and six setup errors from those missing fixtures. The latter seven cases all passed in a separate 13/13 baseline run after linking the original prepared fixture files. With all needed fixtures, 361 tests passed. The sole intentionally isolated clean-tree assertion passed separately on an empty data tree, giving 362 tests passed across the two runs.


## JSBSim and reference replay

The Python 3.13/Linux replay completed successfully using JSBSim 1.3.2. The c172p met all four feasibility checks. The trajectory and row denominators matched the original: 1,000 simulations, 906 usable trajectories and 768,056 rows overall, with 128 usable test trajectories, 105,222 test rows and 30 events. Stall, gradual, and normal crossing rates were 32.00%, 28.52%, and 1.87%.

| Test model | Historical → replay PR-AUC | Replay event recall | Replay median lead | Replay false-warning episodes/hour |
|---|---:|---:|---:|---:|
| Cross-simulator X_D | 0.780200292 → 0.780200301 | 30/30 | 1.20 s | 47.96 |
| Cross-simulator X_D without stall margin | 0.783431375 → 0.783431375 | 30/30 | 1.20 s | 41.11 |
| AoA rule | 0.749806743 → 0.749806743 | 30/30 | 0.44 s | 6.85 |
| JSBSim-native X_D | 0.936886070 → 0.936886070 | 30/30 | 4.79 s | 95.91 |

Six numeric values differed beyond the comparison tolerance. All five Item 50 comparisons agreed within tolerance and preserve the recorded source limitations. The archive includes the panels, metadata, 10 cross-simulator fits, 10 native fits, prediction and event records, diagnostics and a verified per-file checksum manifest. The [GitHub artifact](https://github.com/hanusharan/AeroGuard/actions/runs/46607226848/artifacts/15468631184) is 1,385,721,189 bytes and expires March 1, 2027. Its ZIP SHA-256 is `f4ce8090e8397149bb66b61634375181e12b7f91e18162a2693fc758c5771b65`.

## In progress

Local robustness with retained fitted models, row scores and event tables. The Python package registry download was blocked on the laptop, so JSBSim 1.3.2 is running on GitHub Actions with Python 3.13. The workflow has installed the pinned dependency successfully. The individual replay runs are [46604688383](https://github.com/hanusharan/AeroGuard/actions/runs/46604688383) and [46605251819](https://github.com/hanusharan/AeroGuard/actions/runs/46605251819).
