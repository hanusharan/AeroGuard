# AeroGuard 2.0 | Evidence deposit plan

**Status:** Private D0 checkpoint verified. No public deposit or DOI for this dataset is claimed.

## 1. Define the deposit

Suggested title: **AeroGuard 2.0 — Simulated boundary-crossing forecasts, controlled continuations and primary replay data**

Create a separate dataset record. Keep the [earlier paper](https://doi.org/10.5281/zenodo.22724022) intact. Link the new paper and the dataset as related research outputs once both identifiers exist. Use a new dataset version when updating the same deposited dataset.

Suggested description for review

> Simulated flight histories and model outputs for a five-second angle-of-attack boundary forecast. The collection documents controlled changes to future commands, a primary replay across 23 configurations, physical comparators, numerical sensitivity checks and paired statistical summaries. The trajectories are synthetic. The collection does not contain measured flight validation. The accompanying contribution record identifies AI involvement in design, implementation, analysis and documentation.

## 2. Assemble and verify

| Item | What to include |
|---|---|
| Primary replay | Three private D0 ZIPs listed in [Archive.md](../audit/Archive.md). Preserve names and original bytes. |
| Controlled experiments | [Earlier table](../revision2/continuations.csv), [new parent data](../study2/parents.csv), [protocol](../study2/Protocol.md), [scores](../study2/scores.csv), [intervals](../study2/paired.csv) and [checksums](../study2/SHA256SUMS). |
| Analysis | Exact source commit, environment record, reproduction instructions, figures and aggregate tables for the claims that will appear in the paper. |
| Documentation | Data dictionary, units, group names, access terms, AI contribution record, list of missing evidence and checksums for every distributed file. |

The private bundles total 583,824,580 bytes. They contain processed panels and serialized models. Never load untrusted pickle or joblib artifacts. Include a warning and provide accessible tabular results. Remove private communications, personal identifiers and credentials. Review redistribution rights separately for data, figures, code and third-party material. The repository MIT license concerns code.

Use the [D0 checksums](D0-SHA256SUMS.txt) in the same directory as the three ZIPs. On macOS run `shasum -a 256 -c D0-SHA256SUMS.txt`. On Linux run `sha256sum -c D0-SHA256SUMS.txt`. A failed check means the file needs investigation before release.

The older artifacts listed in the [December custody report](../reports/PHASE4_ARCHIVE_STATUS_20261207.md) have a scheduled expiry of March 1, 2027. Download and verify them separately before expiry if preserving those analyses. Do not describe D0 as containing the complete historical archive. A scoped release can list exclusions explicitly.

## 3. Create a private draft and reserve the identifier

1. Sign in to [Zenodo](https://zenodo.org/) and start a [new upload](https://help.zenodo.org/docs/deposit/create-new-upload/). Select Dataset.
2. Enter verified creator details, version, description and keywords. Add only an accurate affiliation. Review the license and file visibility. Save the draft.
3. [Reserve a DOI](https://help.zenodo.org/docs/deposit/describe-records/reserve-doi/) for the dataset so it can be cited while preparing the paper. Keep the draft unpublished until the files and credits have been reviewed.
4. Upload the verified files. Record the release commit, file sizes and hashes. Check the public metadata preview and ensure the description matches the actual contents.
5. After the author approves publication, publish the record. Download the files from the published record and recheck each checksum. Record the version-specific DOI and verification date here and in the paper.

A DOI identifies a research output. It does not certify the science or establish peer review. Consult [Zenodo versioning](https://help.zenodo.org/docs/deposit/manage-versions/) for subsequent releases.
