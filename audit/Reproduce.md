# Reproduce the primary comparison

Use a fresh checkout of this branch. The cache directory is for regenerated files only. Run these commands from the repository root. Use trusted locally generated cache files only. Python pickle and joblib can execute code when loading data.

```sh
mkdir cache
export OPENBLAS_NUM_THREADS=1
g++ -O3 -fno-math-errno -fopenmp -shared -fPIC audit/hold.cpp -o cache/hold.so
python -m audit.generate
OMP_NUM_THREADS=7 python -m audit.physics
python -m audit.learn
export OMP_NUM_THREADS=1
python -m audit.tests
python -m audit.benchmark
python -m audit.compare
python -m audit.check_outputs
python -m audit.section
python -m audit.plot
```

The run here pipelined generation, forward simulation and training, so the training wall time includes competing work. Running sequentially avoids races between file creation and loading. Benchmark scoring was scheduled after the last configuration scores were saved. Timing results depend on the machine. No claim of byte identity with historical environments is made.

## Inputs and scope

- [Original Phase 4 protocol](../experiments/phase4/PROTOCOL.md), [simulation code](../phase4/sim.py), [feature panel](../phase4/panel.py), [forest parameters](../ml/temporal_config_v03.py). The primary partition P0 uses D0 seed 20261015 and the original configuration index. M_D uses seed 20260817, 200 trees, maximum depth 12, minimum leaf size 5 and balanced subsample weights.
- [New comparison choices](Design.md). The forest fits the historical future-unsafe target at every fifth usable training row. At scoring time the angle score is absolute angle. This differs from the older signed-angle rule. The constant-rate score uses the two endpoints of the absolute linear extrapolation over 0.01 to 5 s, minus the configuration boundary. The held score uses the maximum absolute angle over 500 RK4 steps minus that boundary. The latter two receive the true simulated boundary. The forest receives margin as one of 23 features.
- The simulator uses full-precision reconstructed state from stored float32 inputs. Pitch is recovered as γ + α. Propagation fixes current throttle and elevator. The compiled loop uses double arithmetic. Invalid means nonpositive altitude or speed, or nonfinite angle during propagation. These checks do not enforce the generator's stricter speed and flight-path envelope. The extrapolation may leave that envelope. A valid numerical forecast is not a physically validated trajectory.
- The compiled implementation checks up to five evenly spaced rows per configuration against the [Python reference](../revision2/checks.py), skipping already-unsafe origins. The comparison fails if an examined peak differs by at least 10⁻⁸ rad or if the binary verdict differs. This is a sample check, not an exhaustive proof.
- [Source of the prior aggregate scores](../reports/phase4_recovery_20261201/primary_regenerated.json). Compare the historical target column before applying the prospective risk-set filter. Legacy already-unsafe rows and repeat episodes do not enter the new first-crossing comparison.
- [Paired analysis](compare.py) resamples the same trajectory counts for each method within a group (2,000 multinomial draws, seed 20261218). Percentile limits condition on fitted models and selected thresholds. The groups contain few distinct configurations. These are not intervals for a new aircraft population. [Separate checks](check_outputs.py) reconstruct episode starts by shifted series and lead by grouped maxima. [Unit checks](tests.py) cover gap resets, strict threshold ties and recall.
- No new aircraft data, D1 robustness matrix, D2 fresh seed, independent simulator run or v0.3 artifact refit is included. The scope is the entire primary D0 comparison, including all 23 configurations. The model and working panels are locally regenerated, not permanently archived by these scripts.
