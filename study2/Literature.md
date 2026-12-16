# Literature and data screen · 16 December 2026

This is a focused update to the [earlier narrative review](../reports/LITERATURE_SURVEY_2026.md). Evidence levels distinguish a record or abstract from a checked methods passage. A missing detail below means it was not verified here.

Searches combined aircraft stall prediction with random forest, flight controls, angle rate, early warning and 2025–26, followed by flight-test data searches for high-angle maneuvers at ETH and Delft. Excluded compressor stall, duplicate mirrors, and simulation results represented as aircraft measurements. The search did not exhaust subscription databases or citation chains.

| Source and access | What it contributes | Why its results cannot be substituted |
|---|---|---|
| [Rate-sensitive warning patent](https://patents.google.com/patent/US3839699A/en), prior design | Angle rate already appears in warning design. | A patent establishes prior disclosure. It cannot supply comparative accuracy. |
| [Saniat et al., 2020](https://arxiv.org/abs/2012.04876), preprint abstract | Recurrent prediction using simulator histories, timed relative to a warning trigger. | Their trigger, horizon and accuracy differ from first-crossing AP. |
| [Hein et al., EuroGNC 2022](https://eurognc.ceas.org/archive/EuroGNC2022/html/CEAS-GNC-2022-005.html), conference record | Glider detection and learning-based prevention. | Intervention changes outcomes. AeroGuard scores passive forecasts. |
| [NASA safe-envelope research](https://ntrs.nasa.gov/citations/20150022358), technical abstract | Reachable states and trim under impairment. | A set of possible states differs from a probability under a sampled policy. |
| [Vahora et al., Table 3](https://doi.org/10.2514/6.2018-1277), published comparison | NACA 2412 coefficient scale at Reynolds number 3.1 million. | Section results omit full-aircraft moments. |
| [NASA CR-197497](https://ntrs.nasa.gov/citations/19950002355), flow observations and Table 2 | Static separation varies with angle. The nominal 16° case challenges the default peak rule. | Separation location and lift maximum are different observables. See [angle conventions](../audit/Aerodynamics.md). |
| [TU Delft Citation II study](https://pure.tudelft.nl/ws/files/40912474/aiaa_2018_stall_postprint.pdf), abstract | Recorded stall and buffet behavior. | Different airframe and observable. No raw trajectories from this study entered training. |
| [Van Wezel et al., 2025](https://doi.org/10.2514/6.2025-1252), flight-test methods excerpt | Citation II pitching moment identification under wings-level and accelerated entries. | Speed-dependent static gains cannot reproduce unsteady moment history. |
| [ETH dataset](https://www.research-collection.ethz.ch/items/f4cf7947-c548-4e30-b09b-4fe2181b9863) and [project](https://projects.asl.ethz.ch/datasets/deepstall/), metadata | EasyGlider 4 pressure, airflow, tunnel and flight observations. | A candidate for a separate transfer study. Raw channels, synchronization and equivalent event labels were not verified. |
| [Yuvaraj, 2026](https://zenodo.org/records/20280636), repository description | Recent fly-by-wire stall automation proposal. | No comparable paired test or performance estimate was verified. |

**Defensible contribution.** A reproducible simulation comparison asks what happens when the same observed history admits different future commands. It pairs that diagnostic with a historical replay, tests training-policy dependence at fixed architecture and measures sensitivity to the pitch equation and outcome threshold. No first-ever claim, superiority to aircraft systems, or real-world risk estimate follows.

Before any transfer study, identify geometry, reference frames, air-data calibration, surface settings, timestamps, independently annotated events and licensing. Split by flight before fitting. Preserve an untouched evaluation cohort. Do not infer an experimental stall label by applying AeroGuard's own assumed threshold to measured angles.
