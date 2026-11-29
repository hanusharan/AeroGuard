# Phase 4 reproducibility attempt — 2026-11-29

## Scope and preservation

This record is on branch `phase4/reproducibility-20261129`, created from `main` at `6896587a86354e1337e2583ecd62734ee8415319`. No changes were made to earlier research phases, the paper, dashboard, author statement, or existing Phase 4 results.

## Findings

- The frozen protocol is `experiments/phase4/PROTOCOL.md` (blob `be58b32c6346035e0699c2745fad535433d3c0fd`). It specifies D0 and D1 trajectory seeds, 23 configurations, dataset splits, five model seeds, thresholds, metrics, and bootstrap settings.
- The Phase 4 generation and analysis entry points are `scripts/phase4_generate.py` and `scripts/run_phase4.py`. Supporting simulator, model, metric, and uncertainty code is under `phase4/`.
- The tracked repository contains the historical aggregate reports and JSON/CSV results under `outputs/phase4/run_20261015T152932Z/`, but its tree has no Phase 4 parquet datasets, per-trajectory metadata, trained Phase 4 models, or score/uncertainty arrays. The existing frozen v0.3 model is present and is not a substitute for Phase 4 models.
- `reports/PHASE_A_FINAL_AUDIT.md` already records that the Phase 4 datasets, fitted models, and score arrays could not be found in the locations audited at that time; it concludes that the Phase 4 metrics cannot be recomputed from the archived artifacts.
- The most recent accessible GitHub Actions test run (run 45534212540) has no workflow artifacts. The release has no attached assets.
- This workspace does not contain an AeroGuard checkout. A read-only clone attempt failed because this environment could not resolve `github.com`. The GitHub connector can inspect repository text and create branch commits, but does not provide a way to execute the repository's Python scripts in this workspace.

## Reproduction status

**Not reproduced in this attempt.** No dataset, model, prediction, or metric was regenerated. No result has been inferred or replaced, and no regression test was run. The historical Phase 4 numbers remain stored claims backed by aggregate outputs, not results independently recalculated here.

The blocker is execution access to the repository and its Python environment. Once an AeroGuard checkout is available in a runtime that can install the pinned dependencies and run the scripts, follow the unchanged protocol; preserve new outputs separately from the historical run; calculate SHA-256 manifests for each generated dataset, model, prediction/score array, and report; compare regenerated aggregates against the historical JSON/CSV; and record every difference before drawing conclusions. Do not update published claims from a reproduction without review.

## Regression and integrity checks

- **Regression tests:** not run (no local checkout or executable test environment).
- **Artifact checksums:** not generated (the missing Phase 4 artifacts were not regenerated).
- **Existing historical artifact checksums:** untouched.
- **Branch state:** separate branch; not merged into `main`.
