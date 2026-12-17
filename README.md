# AeroGuard 2.0

[Read the preprint](dashboard/public/research/AeroGuard-2.0-Final.pdf) · [Evidence and analysis](dashboard/public/research/AeroGuard-2.0-Evidence.zip) · [Code license](dashboard/public/research/AeroGuard-Code-License.pdf)

**How much can one second of flight history tell us about the next five seconds?**

[Research portfolio](portfolio/README.md) · [Experiments](study2/README.md) · [Data and methods](audit/README.md) · [Contributions](portfolio/Contributions.md)

AeroGuard is an independent, AI-assisted simulation study by project owner Bulusu Hanu Sharan. It investigates how future control inputs affect forecasts of an angle-of-attack boundary crossing. The boundary comes from a modeled lift curve. Aircraft performance and pilot safety remain unvalidated.

**Research status** · Exploratory results available. The December 2026 preprint and analysis supplement are included above. No formal peer review is claimed.

## Main finding

The best forecast depended on the experiment. A temporal random forest ranked crossings most accurately in the historical simulations. When two smaller forests faced a new gradual maneuver, integrating the equations with controls held fixed gave the best pooled ranking under both pitch equations.

| Experiment | Observation | Evidence |
|---|---|---|
| 80 histories, three futures each | In 58 histories the next command changed whether a crossing occurred. | [Controlled continuations](revision2/continuations.csv) |
| 6,900 trajectories, 23 configurations | The historical forest ranked first by average precision in 23/23 configurations. Its warning-time advantage over held controls remained uncertain on unfamiliar configurations. | [Replay](audit/README.md) |
| 900 test histories reused across two pitch equations | Training on varied commands improved the smaller forest on the new maneuver in all six seed-by-equation comparisons. | [Paired experiment](study2/README.md) |
| 300 reference trajectories | Changing the assumed threshold from 16.068° to 14° increased crossing counts from 61 to 78. | [Boundary sensitivity](audit/Aerodynamics.md) |

![Five forecasts evaluated on a gradual maneuver using two pitch models](study2/gradual.svg)

Dots show pooled average precision, a measure of ranking quality. Lines show the range across three seeds. The horizontal axis is truncated. The historical and controlled experiments used different models and populations. [How to interpret the results](portfolio/README.md)

## Check the evidence

The quickest check uses the Python standard library to recompute rankings from the first saved experiment. Run from the repository root.

```bash
python3 -m revision2.verify
```

For the extended experiment, use Python 3.12 and the [recorded environment](audit/execution.txt). The first command checks the saved scores and regenerates the figure. The second regenerates the simulation results. Use a clean working copy to preserve the recorded outputs.

```bash
python3 -m study2.verify_plot
python3 -m study2.run
```

[Full replay instructions](audit/Reproduce.md) · [Benchmark timings](audit/timings.txt) · [Literature and data search](study2/Literature.md) · [Archive status](audit/Archive.md)

## Scope and authorship

The simulator uses a simplified longitudinal model, prescribed commands and a static lift curve. Its results do not establish real-aircraft accuracy, certification or suitability for flight use.

Bulusu Hanu Sharan conceived AeroGuard, designed the original methodology, evaluated results and directed the revision. Claude implemented the original software and website and assisted with writing. ChatGPT designed and ran follow-up experiments, analyzed results, prepared figures, drafted the revision and updated the website. [Contributions](portfolio/Contributions.md)

## Earlier work and reuse

The [earlier research record](https://doi.org/10.5281/zenodo.22724022) predates this revision. Version 2.0 DOI identifier: `10.5281/zenodo.25314508`.

[Historical README and setup](https://github.com/hanusharan/AeroGuard/blob/e3edafc72a5b2354c51198049f11deda15dbb8e8/README.md) · [Original reproduction guide](REPRODUCIBILITY.md) · [Provenance](PROVENANCE.md) · [Historical citation metadata](CITATION.cff) · [Previously published dashboard](https://hanusharan.github.io/AeroGuard/)

## License


The software in this repository is released under the [MIT License](LICENSE)
(Copyright (c) 2026 Bulusu Hanu Sharan). The license is intended to cover the
source code (`aeroguard/`, `aeroguard_dataset/`, `ml/`, `scripts/`, `tests/`,
`dashboard/` source). It does **not** grant rights to the research paper, report
text, figures, or other documents, and it makes no statement about the validity
of the research or the suitability of the software for any aviation use. See the relevant deposit for terms covering the manuscript.
