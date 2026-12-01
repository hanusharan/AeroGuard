# AeroGuard Phase 4 regression execution record

Local replay, macOS arm64, Python 3.12.16. The old fixture files were read through symlinks in the isolated copy.

## Completed full coverage in two runs

Fixture-backed suite (Phase 3 empty-tree assertion isolated):
........................................................................ [ 19%]
........................................................................ [ 39%]
........................................................................ [ 59%]
........................................................................ [ 79%]
........................................................................ [ 99%]
.                                                                        [100%]
361 passed, 1 deselected in 56.97s

Empty-tree assertion on the clean checkout:
.                                                                        [100%]
1 passed in 0.72s

Phase 4 focused suite:
....................                                                     [100%]
20 passed in 1.94s

Prepared ML fixture retest:
.............                                                            [100%]
13 passed in 2.80s

## Preliminary runs and failed cases

pytest:
ERROR tests/test_ml_baseline.py::test_scaler_fit_only_on_training_data - File...
ERROR tests/test_ml_baseline.py::test_scaler_unaffected_by_val_test_distribution
ERROR tests/test_ml_baseline.py::test_model_fit_ignores_test_set_contents - F...
ERROR tests/test_ml_baseline.py::test_prediction_length_matches_input_length
ERROR tests/test_ml_baseline.py::test_probability_outputs_in_unit_interval - ...
ERROR tests/test_ml_baseline.py::test_random_forest_reproducible_with_fixed_seed
FAILED tests/test_ml_baseline.py::test_trajectory_split_intact_in_ml_baseline_files
FAILED tests/test_phase3_population.py::test_the_test_tree_contains_no_real_dataset_files
2 failed, 346 passed, 8 skipped, 6 errors in 69.59s (0:01:09)

pytest-ci:
ERROR tests/test_ml_baseline.py::test_scaler_fit_only_on_training_data - File...
ERROR tests/test_ml_baseline.py::test_scaler_unaffected_by_val_test_distribution
ERROR tests/test_ml_baseline.py::test_model_fit_ignores_test_set_contents - F...
ERROR tests/test_ml_baseline.py::test_prediction_length_matches_input_length
ERROR tests/test_ml_baseline.py::test_probability_outputs_in_unit_interval - ...
ERROR tests/test_ml_baseline.py::test_random_forest_reproducible_with_fixed_seed
FAILED tests/test_ml_baseline.py::test_trajectory_split_intact_in_ml_baseline_files
1 failed, 333 passed, 11 skipped, 11 deselected, 6 errors in 57.08s
