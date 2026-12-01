"""Retain original-run predictions and compare recomputed aggregates to frozen files."""

import argparse
import csv
import json
import math
import sys
from pathlib import Path

import joblib
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from phase4 import FROZEN_THRESHOLD, PROTOCOL_RELPATH, PROTOCOL_SHA256, configs, metrics, models
from scripts import run_phase4

HISTORICAL = ROOT / "outputs/phase4/run_20261015T152932Z"


def index_primary(data, output):
    """Attach stable trajectory/time/label keys and event records to the frozen runner's score arrays."""
    recorded = json.loads((output / "primary.json").read_text())
    design, panel, _ = run_phase4.load_seed(data, "D0")
    pops, _ = run_phase4.populations(panel, configs.partition(design, "P0"))
    del panel, _
    records = data / "primary_records"
    records.mkdir(exist_ok=True)
    thresholds = recorded["thresholds"]
    for group, pop in pops.items():
        index = pop[["trajectory_id", "config_id", "time", "is_unsafe", "future_stall_5s"]]
        index.to_parquet(records / f"rows_{group}.parquet", index=False)
        traj, t, unsafe = (index[key].to_numpy() for key in ("trajectory_id", "time", "is_unsafe"))
        with np.load(data / f"scores_P0_D0_{group}.npz") as scores:
            for name in scores.files:
                score = scores[name]
                if len(score) != len(index):
                    raise ValueError(f"Score and row index lengths differ for {group}/{name}")
                if name == "F_v03":
                    threshold = FROZEN_THRESHOLD
                else:
                    key = name if "|" in name or name in run_phase4.RULES else f"{name}|{run_phase4.PRIMARY_SEED}"
                    threshold = thresholds[key]
                event = metrics.event_table(traj, t, unsafe, score, threshold)
                suffix = name.replace("|", "_")
                event.to_csv(records / f"events_{group}_{suffix}.csv", index=False)


def replay(stage, data, output):
    """Run the original stage with extra I/O around fits and event evaluation."""
    records = data / f"{stage}_records"
    records.mkdir(parents=True, exist_ok=False)
    original_fit, original_evaluate = models.fit_rf, metrics.evaluate

    def audit_fit(name, train, val, seed, **kwargs):
        fitted = original_fit(name, train, val, seed, **kwargs)
        run = sys._getframe(1).f_locals
        context = f"{run['pname']}_{run['dname']}" if stage == "robust" else "native"
        joblib.dump(fitted, records / f"{context}_{name}_{seed}.joblib")
        return fitted

    evaluations = []

    def audit_evaluate(panel, score, threshold, *args, **kwargs):
        index = len(evaluations)
        frame = panel[["trajectory_id", "config_id", "time", "is_unsafe", "future_stall_5s"]].copy()
        frame["score"] = np.asarray(score)
        frame.to_parquet(records / f"score_{index:03d}.parquet", index=False)
        event = metrics.event_table(frame["trajectory_id"], frame["time"], frame["is_unsafe"], score, threshold)
        event.to_csv(records / f"event_{index:03d}.csv", index=False)
        run = sys._getframe(1).f_locals
        entry = {key: run[key] for key in ("pname", "dname", "g", "name", "n", "s", "pop_name", "r")
                 if key in run and isinstance(run[key], (int, str))}
        evaluations.append({"index": index, "threshold": float(threshold), **entry})
        return original_evaluate(panel, score, threshold, *args, **kwargs)

    if stage != "primary":
        models.fit_rf, metrics.evaluate = audit_fit, audit_evaluate
    output.mkdir(exist_ok=True, parents=True)
    try:
        getattr(run_phase4, stage)(data, output)
    finally:
        models.fit_rf, metrics.evaluate = original_fit, original_evaluate
        (records / "index.json").write_text(json.dumps(evaluations, indent=2) + "\n")


def changes(before, after, path, rows):
    if isinstance(before, dict) and isinstance(after, dict):
        for key in sorted(before.keys() | after.keys()):
            if key not in before or key not in after:
                rows.append((f"{path}/{key}", "missing key", before.get(key), after.get(key), ""))
            else:
                changes(before[key], after[key], f"{path}/{key}", rows)
        return
    if isinstance(before, list) and isinstance(after, list):
        if len(before) != len(after):
            rows.append((path, "length", len(before), len(after), len(after) - len(before)))
        for i, (old, new) in enumerate(zip(before, after)):
            changes(old, new, f"{path}/{i}", rows)
        return
    if type(before) is bool or type(after) is bool:
        equal = type(before) is type(after) and before == after
    elif isinstance(before, (int, float)) and isinstance(after, (int, float)):
        equal = math.isclose(before, after, rel_tol=1e-9, abs_tol=1e-12) or (
            math.isnan(before) and math.isnan(after)
        )
    else:
        equal = before == after
    if not equal:
        delta = after - before if type(before) in (int, float) and type(after) in (int, float) else ""
        rows.append((path, "value", before, after, delta))


def compare(output):
    rows = []
    for name in ("primary.json", "jsbsim.json", "robustness.json", "item50.json"):
        regenerated = output / name
        if regenerated.exists():
            changes(json.loads((HISTORICAL / name).read_text()), json.loads(regenerated.read_text()), name, rows)
        else:
            rows.append((name, "missing regenerated file", "", "", ""))
    with (output / "historical_discrepancies.csv").open("w", newline="") as sink:
        writer = csv.writer(sink)
        writer.writerow(("path", "difference", "historical", "regenerated", "regenerated_minus_historical"))
        writer.writerows(rows)
    (output / "historical_comparison.json").write_text(json.dumps(
        {"numerical_relative_tolerance": 1e-9, "numerical_absolute_tolerance": 1e-12,
         "reported_discrepancies": len(rows)}, indent=2
    ) + "\n")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=("primary", "index-primary", "jsbsim", "robust", "compare"))
    parser.add_argument("data", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if models.sha256(ROOT / PROTOCOL_RELPATH) != PROTOCOL_SHA256:
        raise SystemExit("Phase 4 protocol hash differs")
    if args.stage == "compare":
        compare(args.output)
    elif args.stage == "index-primary":
        index_primary(args.data, args.output)
    else:
        replay(args.stage, args.data, args.output)


if __name__ == "__main__":
    main()
