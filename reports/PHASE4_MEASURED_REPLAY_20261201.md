# Phase 4 evidence recovery and additional evaluation — 2026-12-01

Completed: regenerated D0, D1 and exploratory D2 data, replayed original primary, JSBSim, reference and robustness analyses, evaluated first-event warning performance, and ran all regression tests. This note records new measurements without editing the published manuscript, dashboard, author statement, source experiment protocol or original result directory.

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

## Robustness replay

All 20 seed-and-partition combinations completed. The [run matrix](phase4_recovery_20261201/robustness_runs_regenerated.csv) has 40 distinct rows (IDH and OOD for every run). All 45 newly fitted robustness models, 120 scored panels, 120 event tables, and the prediction index were retained and verified in three local archive parts. Primary P0/D0 fitted models and predictions are in the primary archives. The resume reused complete files from the interrupted execution of this same replay. Two of the D1/P1 seeds used three worker threads during fitting; the other fits used four. Sources used to resume from scratch were matched by Git blob ID, with the original protocol SHA-256 rechecked at entry.

| Claim | Group | Historical favorable signs | Replay favorable signs | Replay primary difference [95% CI] | Historical → replay verdict |
|---|---|---:|---:|---|---|
| K1 Temporal PR-AUC > instantaneous | IDH | 20/20 | 20/20 | +0.03625 [+0.02637, +0.04609] | persists → persists |
| K1 Temporal PR-AUC > instantaneous | OOD | 20/20 | 20/20 | +0.04749 [+0.03504, +0.06025] | persists → persists |
| K2 Higher temporal median lead | IDH | 9/20 | 10/20 | −1.540 s [−2.500, −0.460] | not supported → fragile |
| K2 Higher temporal median lead | OOD | 9/20 | 8/20 | −0.725 s [−2.230, −0.390] | not supported → not supported |
| K3 Temporal event recall ≥ AoA rule | IDH | 14/20 | 15/20 | −0.00495 [−0.01571, 0.00000] | fragile → fragile |
| K3 Temporal event recall ≥ AoA rule | OOD | 2/20 | 3/20 | −0.01812 [−0.03611, −0.00369] | not supported → not supported |
| K4 Stall margin improves PR-AUC | OOD | 20/20 | 20/20 | +0.00502 [−0.000032, +0.00973] | persists → fragile |

The frozen runner uses the fallback label “fragile” when at least half the signs agree and the persistence gate fails. This explains the K4 label even with 20/20 positive signs. The IDH lead-time result crossed the 50% sign-count boundary while the primary interval still favored the instantaneous model at the historical operating-point selection rule.

## Evidence index and limitations

- [All historical differences](phase4_recovery_20261201/all_historical_discrepancies.csv) includes 3,329 field-level differences at relative tolerance 1e-9 and absolute tolerance 1e-12: 2,989 primary JSON fields, 84 per-configuration CSV fields, 22 robustness summary fields, 228 robustness matrix fields, and six JSBSim values. The fields include thresholds, point metrics, interval endpoints, and nested diagnostics. They are correlated comparisons, so this count should not be read as the number of independent findings. Item 50 matched byte-for-byte.
- [Measured results and regression records](phase4_recovery_20261201/) include the complete primary and JSBSim metrics, all fresh-seed operating points and intervals, the full robustness matrix, preliminary test failures and completed regression results.
- The local D0, D1, D2, primary and D2 evaluation ZIPs have a [ZIP manifest](phase4_recovery_20261201/local_archive_SHA256SUMS.txt) and a [273-file manifest](phase4_recovery_20261201/local_files_SHA256SUMS.txt). The three robustness ZIPs have their own [archive manifest](phase4_recovery_20261201/robustness_archive_SHA256SUMS.txt). All local ZIP members were independently rehashed after packaging. The upload of the local bundles to a separate persistent file store failed, so those particular bytes are available as local ZIPs. The GitHub JSBSim archive was uploaded and verified against its internal manifest on a separate job.
- Original per-row historical files were unavailable. The local and JSBSim replays used Python 3.12/macOS and Python 3.13/Linux respectively. The original report did not record a complete environment, so small differences cannot be attributed uniquely to a runtime component. The replay validates software behavior under the stated simulation assumptions and supplies no real-flight validation.
- All repository writes went to the existing `phase4/reproducibility-20261129` branch. Published and previous-phase paths were preserved. Manuscript revision and peer review have not begun.

