# Phase 4 evidence and evaluation checkpoint — 2026-12-01

**Status: partial.** Simulation-only academic evidence audit, AI-assisted (ChatGPT). No new model was trained, no new simulated trajectory was generated, and no claim about operational aviation performance is made. This supplements, rather than replaces, the original reports.

## Evidence recovery

The branch `phase4/reproducibility-20261129` was compared against main at `6896587a86354e1337e2583ecd62734ee8415319`. Before this checkpoint it differed only by `reports/PHASE4_REPRODUCIBILITY_20261129.md`, an explicit blocked-attempt report, not regenerated evidence. The branch `research/evidence-reproducibility-20261125` contains audit documentation, code, tests and a draft follow-up protocol, but its changed-file list contains no regenerated Phase 4 datasets, models or prediction arrays. GitHub Actions run 45534212540 was rechecked and returned no artifacts. The October Phase A audit records its earlier, wider archive search; this checkpoint does not claim to have repeated that filesystem search.

The stored report and aggregate primary JSON are accessible. The prior reproducibility attempt documented an unavailable executable checkout; this checkpoint used the GitHub connector for text access and aggregate arithmetic, not a repository execution environment. Missing raw records have not been recovered or recreated. The original run's stored aggregates cannot substitute for row-level scores and labels, event-level records, or fitted models. No regression suite was executed and no checksum manifest for regenerated artifacts exists. The published paper and all frozen records remain untouched.

## Additional aggregate audit (executed)

Input: `outputs/phase4/run_20261015T152932Z/primary.json`, Git blob ID `4bb34c3cd9c38f9c1df69fb741ea33c3df7bcfd4`. This is a Git blob identifier, not a SHA-256 digest. For the six stored model/rule summaries in each of the four groups, checked event recall against warned events divided by total events and false-warning rate against false episode count divided by eligible hours, with absolute tolerance 1e-9. All 48 arithmetic comparisons passed. This is a consistency check of stored aggregates, not an independent reproduction.

| Group | Stored events | First events | Repeat events | Repeat fraction | Instantaneous/temporal false-warning-rate ratio at historical operating points |
|---|---:|---:|---:|---:|---:|
| SEEN | 105 | 78 | 27 | 25.71% | 3.154 |
| IDH | 202 | 152 | 50 | 24.75% | 1.667 |
| OOD | 276 | 211 | 65 | 23.55% | 4.154 |
| C00 | 54 | 38 | 16 | 29.63% | 2.357 |

Repeat fractions are derived from stored counts; rate ratios are calculated from the stored M_A and M_D rates, which were obtained at different historical operating points. They establish a comparison confound, not a matched-burden result.

The coverage fields in the primary JSON sometimes increase between the 2 s and 4 s targets. Reading `phase4/metrics.py` confirms that their eligibility denominators differ with the amount of recorded history; consequently these fields are not directly comparable cumulative coverage over one fixed population. This is a reporting clarification, not evidence of a numerical defect. Actual eligible-event denominators cannot be reconstructed from this aggregate record.

## Requested additional evaluations: not completed

- Pre-event-only discrimination cannot be recomputed without the underlying sample-level eligibility labels and scores. Existing all-row PR-AUC is not a substitute.
- Matched false-warning comparisons cannot be recovered from a single operating point per model. Historical ratios above must not be used to imply matched performance.
- The draft follow-up protocol on `research/evidence-reproducibility-20261125` already identifies these methodological issues. It is unexecuted. No new experimental design is represented as preregistered and no new superiority claim is made.

## Disposition

Literature citation checking was committed separately to `research/literature-survey-2026` (commit `97d1033d96d7557c04da92d2f51c7aacce360519`); publisher access limits are recorded there. Phase 4 evidence closure and both requested additional evaluations remain open. Do not proceed as though those experiments were completed. No manuscript revision, publication, merge or expert outreach was performed.
