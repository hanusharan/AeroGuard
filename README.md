# AeroGuard 2.0

**How much can one second of flight history tell us about the next five seconds?**

[Research portfolio](portfolio/README.md) · [Experiments](study2/README.md) · [Data and methods](audit/README.md) · [Contributions](portfolio/Contributions.md)

AeroGuard is an independent, AI-assisted simulation study by project owner Bulusu Hanu Sharan. It investigates how future control inputs affect forecasts of an angle-of-attack boundary crossing. The boundary comes from a modeled lift curve. Aircraft performance and pilot safety remain unvalidated.

**Research status** · Exploratory results available. The 2.0 manuscript is in preparation. No formal peer review is claimed.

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

The project owner reports originating the question and credits Claude Code with the original development. ChatGPT designed and ran follow-up experiments, prepared figures, analyzed results and drafted these materials. The [contribution statement](portfolio/Contributions.md) records what remains to be verified.

## Earlier work and reuse

The [earlier research record](https://doi.org/10.5281/zenodo.22724022) predates this revision. For the 2.0 results, identify the exact Git commit until a version-specific release is available.

[Historical README and setup](https://github.com/hanusharan/AeroGuard/blob/e3edafc72a5b2354c51198049f11deda15dbb8e8/README.md) · [Original reproduction guide](REPRODUCIBILITY.md) · [Provenance](PROVENANCE.md) · [Historical citation metadata](CITATION.cff) · [Previously published dashboard](https://hanusharan.github.io/AeroGuard/)

## License


The software in this repository is released under the [MIT License](LICENSE)
(Copyright (c) 2026 Bulusu Hanu Sharan). The license is intended to cover the
source code (`aeroguard/`, `aeroguard_dataset/`, `ml/`, `scripts/`, `tests/`,
`dashboard/` source). It does **not** grant rights to the research paper, report
text, figures, or other documents, and it makes no statement about the validity
of the research or the suitability of the software for any aviation use. Those
materials have no separate license yet; contact the author for reuse.
