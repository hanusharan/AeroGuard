# AeroGuard 2.0

[![Preprint DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25314508.svg)](https://doi.org/10.5281/zenodo.25314508)
[![Live dashboard](https://img.shields.io/badge/live%20dashboard-open-2ea44f)](https://hanusharan.github.io/AeroGuard/)
[![License: MIT (code)](https://img.shields.io/badge/license-MIT%20(code)-blue.svg)](LICENSE)
[![Tests](https://github.com/hanusharan/AeroGuard/actions/workflows/tests.yml/badge.svg)](https://github.com/hanusharan/AeroGuard/actions/workflows/tests.yml)

**Evaluating Machine Learning for Early Aircraft Stall Prediction in Simulation**

An independent simulation research project by Bulusu Hanu Sharan examining whether machine learning can anticipate an angle-of-attack boundary crossing within five seconds when future control commands are unknown.

**[Read the preprint](dashboard/public/research/AeroGuard-2.0-Final.pdf) · [Zenodo record](https://doi.org/10.5281/zenodo.25314508) · [Evidence supplement](dashboard/public/research/AeroGuard-2.0-Evidence.zip) · [Interactive research dashboard](https://hanusharan.github.io/AeroGuard/)**

Published on Zenodo on 17 December 2026 as an openly accessible preprint (version 2.0). The underlying research is simulation-based and AI-assisted. It has not undergone formal peer review or independent replication.

## Research question

Can a warning system make useful predictions from recent flight history without knowing what the pilot or controller will command next? AeroGuard compares a temporal random forest with three physics-based forecasting methods: the current absolute angle of attack, constant-rate extrapolation, and numerical integration under held controls.

The simulator uses simplified longitudinal aircraft dynamics and a modeled lift curve. The prediction target is a modeled angle-of-attack threshold crossing within five seconds, not a flight-validated stall event.

## Scale and evidence

| Experiment | Scope | Evidence |
|---|---|---|
| Historical benchmark replay | 6,900 simulated trajectories, 7,538,279 usable time-step rows, 23 aircraft parameter configurations | [Replay methods and results](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/audit/README.md) |
| Controlled continuations | 80 test histories, three future commands per history | [Continuation data](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/revision2/continuations.csv) |
| Paired training-policy experiment | 2,700 histories (1,800 training, 900 test) reused across two pitch equations and three seeds | [Controlled study](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/study2/README.md) |
| Numerical consistency | 21,600 paired continuation-label comparisons at two integration step sizes | [Numerical checks](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/study2/README.md) |
| Aerodynamic sensitivity | 300 reference trajectories evaluated at two assumed crossing thresholds | [Aerodynamic checks](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/audit/Aerodynamics.md) |

Time-step rows are not independent flights or independent experiments. The controlled studies and the historical benchmark have different populations and model definitions; their counts and scores should not be combined.

## Findings

- The refitted temporal forest ranked crossings first by average precision (AP) in all 23 historical configurations. AP measures ranking quality, not classification accuracy or warning reliability.
- Changing only the next command changed the crossing outcome in 58 of 80 controlled test histories.
- In the six unfamiliar configurations, the forest's mean credited lead advantage over held controls was 0.078 s (95% paired bootstrap interval −0.134 to 0.278 s); the interval includes zero.
- On the four held-out in-range configurations, the angle rule warned of 152/179 crossings with 4.51 false starts per eligible simulated hour; the forest warned of 151/179 with 29.49 false starts per eligible simulated hour, while providing longer mean credited lead. Alarm-policy performance therefore depends on the operating point.
- Training the smaller forest on varied future commands improved its ranking on the unseen gradual maneuver under both tested pitch equations. The held-command physics forecast still had the highest pooled AP under both equations.

See the [version 2.0 preprint](dashboard/public/research/AeroGuard-2.0-Final.pdf) for matched false-alarm comparisons, calibration, computational costs, uncertainty intervals and limitations.

## Reproduce or inspect the work

The complete December research extension is preserved at the [research revision commit](https://github.com/hanusharan/AeroGuard/tree/de227b2d031018ac3f0d038998166b6cde94fa09). The main branch hosts the published paper, evidence package and live dashboard along with the original simulator and earlier research history.

- [Research portfolio](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/portfolio/README.md)
- [Historical benchmark and physical baselines](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/audit/README.md)
- [Reproduction instructions](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/audit/Reproduce.md)
- [Controlled experiment](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/study2/README.md)
- [Aerodynamic reference checks](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/audit/Aerodynamics.md)
- [Archive inventory](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/audit/Archive.md)

To check saved scores, clone the repository and check out the recorded research revision in a clean working copy:

```bash
git clone https://github.com/hanusharan/AeroGuard.git
cd AeroGuard
git checkout de227b2d031018ac3f0d038998166b6cde94fa09
python3 -m revision2.verify
python3 -m study2.verify_plot
```

The second verification requires the research environment described in the reproduction guide. Rerunning simulations requires additional dependencies and, for some historical stages, regenerated or archived data. Verification of the recorded results is not independent replication.

## Scope, contributions and limitations

This exploratory project uses simplified longitudinal dynamics, scripted commands and a static lift curve. It does not establish real-aircraft accuracy, operational safety, certification or readiness for flight use.

Bulusu Hanu Sharan conceived the project, designed its original methodology, evaluated results and directed the revision. Claude implemented the original software and website and assisted with writing; ChatGPT designed and ran follow-up experiments, analyzed results, prepared figures, drafted the revision and updated the website. Informal external academic feedback informed the work. See the [version 2.0 contribution record](https://github.com/hanusharan/AeroGuard/blob/de227b2d031018ac3f0d038998166b6cde94fa09/portfolio/Contributions.md) for details.

## Citation

Bulusu, H. S. (2026). *AeroGuard 2.0: Evaluating Machine Learning for Early Aircraft Stall Prediction in Simulation* (Version 2.0). Zenodo. https://doi.org/10.5281/zenodo.25314508

Machine-readable citation: [CITATION.cff](CITATION.cff). For a specific version, cite its version-specific DOI; the [all-versions DOI](https://doi.org/10.5281/zenodo.22724021) resolves to the latest version.

## Earlier work

The original experiments and results are retained; their older event recall and lead-time figures refer to a different evaluated population and are not the headline results of the 2.0 study.

- [Version 1.0 preprint](https://doi.org/10.5281/zenodo.22724022)
- [Previous README and original setup](https://github.com/hanusharan/AeroGuard/blob/69b4d4b1822cf85dedd38ab71d4a3b40e0d134db/README.md)
- [Original reproduction guide](REPRODUCIBILITY.md) · [Original provenance](PROVENANCE.md) · [Experiment log](experiments/EXPERIMENT_LOG.md)
- [Historical author statement](AUTHOR_STATEMENT.md)

## License

Repository source code is licensed under the [MIT License](LICENSE). The [version 2.0 Zenodo deposit](https://doi.org/10.5281/zenodo.25314508) lists CC BY 4.0; see the deposit and its accompanying code-license document for reuse terms. Neither license endorses the research or establishes suitability for aviation use.
