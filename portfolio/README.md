# AeroGuard | Research portfolio

**Bulusu Hanu Sharan** · Independent student project · Simulation study · December 2026

[Results and code](../study2/README.md) · [Literature review](../study2/Literature.md) · [Contributions](Contributions.md) · [Evidence inventory](../audit/Archive.md)

[Read the preprint](../dashboard/public/research/AeroGuard-2.0-Final.pdf) · [Evidence and analysis](../dashboard/public/research/AeroGuard-2.0-Evidence.zip) · [Code license](../dashboard/public/research/AeroGuard-Code-License.pdf)

## Can a forecast anticipate a change in the controls?

Imagine observing one second of simulated flight. The elevator has moved and the angle of attack is rising. For the next five seconds the elevator might stay where it is, return to its original setting, or move further. At the instant of prediction all three histories look identical.

AeroGuard asks how reliably a model can predict whether the angle of attack will cross the simulator’s lift-peak boundary during those five seconds. The experiments separate two questions. Does recent history help on familiar kinds of maneuvers? What happens when the next command changes?

## Three pieces of evidence

### 1 · One observed history can have several outcomes

In an initial [controlled experiment](../revision2/Protocol.md), 58 of 80 test histories produced both a crossing and a non-crossing across three continuations. A deterministic yes-or-no forecast sees the same input for each set of three. Even if it knew the majority outcome for each history, it would have to miss at least 58 of the 240 cases.

That gives an accuracy ceiling of 75.8% for this equally weighted exercise. It says nothing about real pilot behavior. It also does not limit average precision (AP), which measures how well a score ranks positive observations.

[Inspect the histories](../revision2/continuations.csv) · [Check the calculation](../revision2/verify.py)

### 2 · The historical forest ranked simulated crossings well

A replay generated 6,900 trajectories across 23 parameter configurations. The 23-feature temporal random forest ranked first by AP in each configuration on the common pre-crossing rows. The six unfamiliar configurations also illustrate why a useful comparison needs more than one metric.

| Forecast | AP | First crossings warned | Mean lead including misses | False episodes per simulated hour |
|---|---:|---:|---:|---:|
| Absolute angle | 0.2875 | 131/259 | 0.298 s | 5.85 |
| Constant angle rate | 0.3014 | 185/259 | 0.566 s | 24.45 |
| Held controls | 0.3370 | 190/259 | 1.073 s | 34.90 |
| Temporal forest | 0.6278 | 203/259 | 1.151 s | 7.94 |

The 259 crossings each had at least one eligible positive observation. A miss received zero seconds of lead. Thresholds were chosen on validation data, and the test alarm rates differed. The forest's mean lead advantage over held controls was 0.078 s. The paired 95% interval ranged from −0.134 to +0.278 s, leaving the direction uncertain.

[Full comparison](../audit/README.md) · [Configuration results](../audit/config.csv) · [Paired intervals](../audit/paired.csv)

### 3 · A simpler forecast won on a new maneuver

The next experiment held the eight diagnostic inputs and forest design fixed. One forest learned from futures with unchanged controls. A second learned from a mixture of three commands. Both faced a fourth maneuver involving a gradual elevator increase and falling throttle.

![Average precision for gradual maneuvers under two pitch equations](../study2/gradual.svg)

Each panel pools 900 test histories across three seeds. Dots are pooled AP, and lines span the seed estimates. The two panels reuse the same initial conditions. The horizontal axis is truncated.

The mixed training policy improved AP in all six seed-by-equation comparisons. Yet the held-control forecast ranked first on the pooled gradual cases under both equations. It had access to the simulator's parameters. The smaller forests, available history, training population and evaluation unit all differ from the historical replay. The experiments answer different questions.

[Before-run plan](../study2/Protocol.md) · [Simulation code](../study2/run.py) · [Scores](../study2/scores.csv) · [Independent calculation method using the same data](../study2/verify_plot.py)

## What could change the interpretation?

**The boundary itself.** Lowering the reference threshold from 16.068° to 14° changed crossing counts from 61 to 78 among 300 simulations. AP on common rows changed from 0.6300 to 0.6289. Similar scores can conceal a large change in the events being counted. The 14° case is a sensitivity test. [External measurements and limitations](../audit/Aerodynamics.md)

**The cost of one prediction.** The forest's median single-call time was 15.08 ms on the benchmark host, exceeding the 10 ms simulation step. Batch scoring was faster per observation. No onboard timing or safety claim follows. [Benchmark](../audit/timings.txt)

**The next test.** A stronger transfer study would use independently labeled flight histories with known aircraft configuration and sensor uncertainty. It would keep entire flights out of training and compare forecasts at similar realized alarm rates. This project has no such validation.

## Research record

Bulusu Hanu Sharan conceived AeroGuard, designed the original methodology, evaluated results and directed the revision. Claude implemented the original software and website and assisted with writing. ChatGPT designed and ran follow-up experiments, analyzed results, prepared figures, drafted the revision and updated the website. [Contributions](Contributions.md)

[Repository guide](../README.md) · [Archive plan](Archive.md) · [Notebook template](Notebook.md)
