# External aerodynamic checks

**Outcome.** The default static lift curve reproduces some published scales. Its peak and high-angle behavior depend strongly on the reference chosen. The evidence cannot establish a validated aerodynamic model for a particular aircraft. No coefficients were fitted here.

## Independent published numbers

[Table 3 of Vahora, Ananda and Selig, AIAA 2018-1277](https://m-selig.web.engr.illinois.edu/pubs/VahoraAnandaSelig-2018-AIAA-Paper-2018-1277-DesMethodforAirfoilScaling.pdf#page=12) summarizes experimental NACA 2412 section data at Reynolds number 3.1 million. We used the NACA experimental column, excluding the VAS1715 and XFOIL columns. The table is a secondary presentation of measurements. The model curve represents a generic aircraft and has no Reynolds-number dependence.

| Quantity | Published | Model | Difference |
|---|---:|---:|---:|
| Maximum lift coefficient | 1.610 | 1.736 | +7.84% |
| Lift slope per radian | 6.000 | 5.637 | −6.06% |
| Zero-lift angle | −2.00° | −2.036° | −0.036° |

The model slope is an ordinary linear fit to seven samples from −4° through 8° in 2° steps. The reported reference fit window may differ. We found the zero by root solving and used the repository peak search. A section slope cannot directly validate a finite wing. No aspect ratio or span efficiency was estimated to force agreement. No formal Phase 4 acceptance verdict is assigned.

## Aircraft scale check

The [Cessna 172R manual, Figure 5-3, p. 5-12, NTSB copy](https://data.ntsb.gov/Docket/Document/docBLOB?FileExtension=.PDF&FileName=Extract+Cessna+172R+Skyhawk+Information+Manual-Master.PDF&ID=40165981#page=2) lists 51 and 52 KCAS at the rearward and forward center-of-gravity limits respectively, flaps up, power off, wings level, 2,450 lb. The [172R manual](https://wayman.edu/files/172R-POH.pdf) gives a 174 ft² wing. The earlier repository listed only the 51-knot reference.

We computed the static one-g speed scale √(2mg/(ρ S CLmax)) at ρ = 1.225 kg/m³, retaining the AeroGuard peak. The generic defaults give 50.81 knots. Substituting the reference mass and wing area gives 48.95 knots, 4.02% below the rearward and 5.86% below the forward figure. This sea-level calculation approximates the calibrated speed scale. It has no center-of-gravity dependence, air-data model or actual Cessna trim solution. The near match at the original mass partly reflects the choice of loading. It cannot verify stall dynamics.

## Diagnostic figure only

![Default lift curve compared with approximate clean and grit readings](lift.svg)

The [NASA report](https://ntrs.nasa.gov/citations/19950002355) describes NACA 2412 wind-tunnel tests at Reynolds number 2.2 million and Mach 0.13. We reused the [earlier extraction and its restrictions](https://github.com/hanusharan/AeroGuard/blob/research/nasa2412-figure6-digitization-20261111/experiments/physical_validation/data/DIGITIZATION_NOTES.md). The two Wichita State series both turn down near 14° on the sampled grid. The model peaks near 16.07°. The discrepancy is most apparent at high angles. Bars indicate assumed graph-reading tolerances of ±0.20° and ±0.025, not measurement intervals. The plotted series are distinct from the two literature curves in the same CSV.

The [calculation log](section.txt) includes diagnostic residuals for checking transcription and code only. These are provisional and unsuitable for formal error estimates. The original scan was not independently redigitized. A second calibrated reading and the experimental uncertainty record are needed before quantitative use of those points. Do not combine these data with Table 3 as independent replicates.

## What is still unvalidated

There is no same-aircraft set of independent lift, drag, pitch moment and time-resolved maneuver measurements in this analysis. A convincing validation would specify the actual geometry, trim, center of gravity, surface condition and measurement uncertainty, freeze the model, and test it against withheld measurements including near-stall trajectories. The external checks above do not certify warning performance, and the JSBSim replay cannot supply that evidence.

[Source code](section.py) · [Approximate readings](section.csv) · [Plot code](plot.py)

## Direct check against reported flow observations

The [original report text, discussion of Figure 8 and Table 2, pp. 8–9](https://scispace.com/pdf/experimental-studies-of-flow-separation-of-the-naca-2412-3zgzjhu1tz.pdf) supplies evidence independent of the provisional graph readings. At nominal 14° the authors describe stall, and at nominal 16°, 18° and 20° they describe post-stall flow. The default model peak is 16.068°. Its strict post-peak rule is false at 14° and 16° and true at 18° and 20°. Thus it misses the nominal 16° post-stall condition on a direct angle comparison. A nominal tunnel setting and the effective flow angle need not coincide.

Table 2 separately reports separation at 92.5%, 80% and 40% of chord for 12.4°, 14.4° and 16.4°. The model has no separation-location output. At 16.4° it does classify the state as post-peak. These different angle conventions make it inappropriate to assign an exact 2.07° physical bias. Separation can begin before maximum lift. Neither the separation location nor the nominal angle is a ground-truth aircraft label.

### Boundary sensitivity in the reference configuration

We regenerated all 300 C00 histories under D0. The script checked equality of all 320,415 usable panel rows against the local replay and agreement of first crossings with generator metadata. We changed the outcome definition alone, keeping trajectories, model scores and original margin features frozen. Candidate angles come from the observations above. They are diagnostic scenarios, not fitted corrections or statistical bounds. The original absolute-angle convention is retained even though the observations are positive-angle only.

| Strict absolute-angle threshold | Histories crossing | Additional histories | Median advance among the original 61 | Changed row labels | Forest AP |
|---|---:|---:|---:|---:|---:|
| Original 16.068° | 61 | 0 | 0 s | 0 | 0.6300 |
| 16° | 62 | 1 | 0.01 s | 478 | 0.6522 |
| 14.4° | 74 | 13 | 0.14 s | 2,110 | 0.6570 |
| 14° | 78 | 17 | 0.18 s | 3,557 | 0.6289 |

Crossing counts use the complete recorded histories, including cases without an eligible prediction window. AP and label comparisons use 284,754 rows strictly before the earliest crossing under any scenario, with full history and future. This differs from the four-method comparison, which also requires a valid held-command rollout and uses the original boundary alone. Positive prevalence changes with the threshold. Similar AP at 14° and 16.068° masks substantial changes in which trajectories count as crossing. No threshold was selected by AP. These are descriptive results for C00 only.

After [regenerating the cache](Reproduce.md), run `python -m audit.boundary`. [Code](boundary.py) · [Results](boundary.csv) · [Run log](boundary.txt)

### Why the remaining evidence gap matters

A published [Citation II flight-test study](https://pure.tudelft.nl/ws/files/40912474/aiaa_2018_stall_postprint.pdf) and the [ETH Zurich EasyGlider dataset](https://projects.asl.ethz.ch/datasets/deepstall/) concern different aircraft. We did not use them as matched validation data. No independent operator re-extracted Figure 6, and no external researcher replicated this calculation. This update was written and run by ChatGPT.
