"""Fresh-seed first-event evaluation. See ADDITIONAL_EVALUATION.md."""

import argparse
import json
import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from phase4 import BOOT_B, DT, HORIZON_S, MODEL_SEEDS
from phase4 import configs, metrics, models
from scripts.run_phase4 import load_seed, populations

NAMES = ("M_D", "M_A")
BUDGETS = (15, 30, 60)
SEED = 20261202


def first_event_rows(panel, meta):
    first_crossing = panel["trajectory_id"].map(meta["time_of_first_stall"])
    time = panel["time"]
    eligible = first_crossing.isna() | (time < first_crossing)
    if panel.loc[eligible, "is_unsafe"].any():
        raise ValueError("Unsafe row in the pre-first-event risk set")
    rows = panel.loc[eligible, ["trajectory_id", "config_id", "time"]].copy()
    lead = (first_crossing.loc[eligible] - rows["time"]).to_numpy()
    rows["positive"] = np.isfinite(lead) & (lead <= HORIZON_S + 1e-9)
    rows["lead_to_first_s"] = lead
    return eligible.to_numpy(), rows


def episode_counts(rows, score, threshold):
    predicted = score > threshold
    starts = ~rows["trajectory_id"].duplicated().to_numpy()
    previous = np.r_[False, predicted[:-1]]
    episode = predicted & (starts | ~previous)
    return int((episode & ~rows["positive"].to_numpy()).sum())


def exposure_hours(rows):
    endpoints = rows.groupby("trajectory_id")["time"].agg(["min", "max"])
    return float((endpoints["max"] - endpoints["min"]).sum() / 3600)


def choose_thresholds(validation):
    hours = exposure_hours(validation)
    if hours <= 0:
        raise ValueError("Validation has no pre-event exposure")
    thresholds, all_points = {}, []
    for name in NAMES:
        score = validation[name].to_numpy()
        grid = [(i / 100, episode_counts(validation, score, i / 100)) for i in range(101)]
        all_points.extend(
            {"model": name, "threshold": t, "false_episodes": n, "eligible_hours": hours}
            for t, n in grid
        )
        thresholds[name] = {}
        for budget in BUDGETS:
            count, threshold = max((n, t) for t, n in grid if n / hours <= budget)
            thresholds[name][budget] = {
                "threshold": threshold, "validation_false_episodes": count,
                "validation_hours": hours, "validation_rate": count / hours,
            }
    return thresholds, pd.DataFrame(all_points)


def first_events(rows, meta, threshold, name):
    crossing = meta.loc[meta["whether_stall_occurred"], ["config_id", "time_of_first_stall"]].copy()
    in_window = rows.loc[rows["positive"]]
    lead = in_window.loc[in_window[name] > threshold].groupby("trajectory_id")["lead_to_first_s"].max()
    crossing["evaluable"] = crossing.index.isin(in_window["trajectory_id"])
    crossing["lead_s"] = lead.reindex(crossing.index)
    crossing["warned"] = crossing["lead_s"].notna()
    crossing["lead_with_misses_zero_s"] = crossing["lead_s"].fillna(0.0)
    return crossing


def event_metrics(events):
    lead = events["lead_with_misses_zero_s"].to_numpy()
    return {
        "events": len(events), "evaluable": int(events["evaluable"].sum()),
        "warned": int(events["warned"].sum()), "missed": int((~events["warned"]).sum()),
        "missed_evaluable": int((events["evaluable"] & ~events["warned"]).sum()),
        "recall": float(events["warned"].mean()),
        "median_warned_lead_s": events["lead_s"].median() if events["warned"].any() else None,
        "mean_zero_credited_lead_s": float(lead.mean()),
        "coverage_ge_2s": float((lead >= 2 - 1e-9).mean()),
        "coverage_ge_4s": float((lead >= 4 - 1e-9).mean()),
    }


def discrimination(rows):
    label = rows["positive"].to_numpy(np.int8)
    return {name: metrics.row_metrics(label, rows[name].to_numpy()) for name in NAMES}


def group_analysis(pop, meta, fitted, thresholds, out_dir, group, boot_count):
    keep, rows = first_event_rows(pop, meta)
    for name, model in fitted.items():
        pop[name] = models.score_rf(model, pop)
        rows[name] = pop.loc[keep, name].to_numpy()
    evidence = pop[["trajectory_id", "config_id", "time", "is_unsafe", "future_stall_5s", *NAMES]].copy()
    evidence["first_event_eligible"] = keep
    evidence["first_event_label"] = rows["positive"].astype("Int8")
    evidence.to_parquet(out_dir / f"rows_{group}.parquet", index=False)

    order = meta.index
    labels = rows["positive"].to_numpy(np.int8)
    row_codes = order.get_indexer(rows["trajectory_id"])
    if (row_codes < 0).any():
        raise ValueError("Scored trajectory absent from full split manifest")
    classification = discrimination(rows)
    aps = {name: metrics.SortedScores(labels, rows[name]) for name in NAMES}
    event_records = []
    hours = exposure_hours(rows)
    comparisons, event_vectors = {}, {}
    for budget in BUDGETS:
        comparisons[budget], event_vectors[budget] = {}, {}
        for name in NAMES:
            selection = thresholds[name][budget]
            threshold = selection["threshold"]
            events = first_events(rows, meta, threshold, name)
            event_records.append(events.assign(budget=budget, model=name))
            count = episode_counts(rows, rows[name].to_numpy(), threshold)
            comparisons[budget][name] = {
                **selection, **event_metrics(events),
                "test_false_episodes": count, "test_hours": hours, "test_rate": count / hours,
            }
            event_vectors[budget][name] = (
                order.get_indexer(events.index), events["warned"].to_numpy(float),
                events["lead_with_misses_zero_s"].to_numpy(),
            )

    ap_reps = np.full((boot_count, 2), np.nan)
    event_reps = np.full((boot_count, len(BUDGETS), 2, 2), np.nan)
    for i, weight in enumerate(metrics.boot_weights(len(order), B=boot_count, seed=SEED)):
        for j, name in enumerate(NAMES):
            ap_reps[i, j] = aps[name].ap(weight[row_codes])
            for k, budget in enumerate(BUDGETS):
                indices, recall, lead = event_vectors[budget][name]
                event_weight = weight[indices]
                if event_weight.sum():
                    event_reps[i, k, j] = [np.average(recall, weights=event_weight),
                                           np.average(lead, weights=event_weight)]
    for j, name in enumerate(NAMES):
        classification[name]["pr_auc_ci95"] = metrics.ci(ap_reps[:, j])
        for k, budget in enumerate(BUDGETS):
            comparisons[budget][name]["recall_ci95"] = metrics.ci(event_reps[:, k, j, 0])
            comparisons[budget][name]["mean_zero_credited_lead_s_ci95"] = metrics.ci(event_reps[:, k, j, 1])
    for k, budget in enumerate(BUDGETS):
        first, second = (comparisons[budget][name] for name in NAMES)
        comparisons[budget]["M_D_minus_M_A"] = {
            "recall": first["recall"] - second["recall"],
            "recall_ci95": metrics.ci(event_reps[:, k, 0, 0] - event_reps[:, k, 1, 0]),
            "mean_zero_credited_lead_s": first["mean_zero_credited_lead_s"] - second["mean_zero_credited_lead_s"],
            "mean_zero_credited_lead_s_ci95": metrics.ci(event_reps[:, k, 0, 1] - event_reps[:, k, 1, 1]),
            "test_rate": first["test_rate"] - second["test_rate"],
        }
    pd.concat(event_records).to_csv(out_dir / f"events_{group}.csv")
    np.savez_compressed(out_dir / f"bootstrap_{group}.npz", ap=ap_reps, events=event_reps)
    return {
        "simulated_trajectories": len(order), "raw_rows": int(meta["n_steps"].sum()),
        "rows_with_incomplete_future": int(meta["n_steps"].clip(upper=round(HORIZON_S / DT)).sum()),
        "additional_rows_excluded_before_full_feature_window": int(
            meta["n_steps"].sum() - meta["n_steps"].clip(upper=round(HORIZON_S / DT)).sum() - len(pop)
        ),
        "usable_rows": len(pop), "usable_rows_at_or_after_first_crossing": int((~keep).sum()),
        "by_model": classification,
        "by_configuration": {key: discrimination(part) for key, part in rows.groupby("config_id", observed=True)},
        "pr_auc_M_D_minus_M_A": classification["M_D"]["pr_auc"] - classification["M_A"]["pr_auc"],
        "pr_auc_M_D_minus_M_A_ci95": metrics.ci(ap_reps[:, 0] - ap_reps[:, 1]),
        "matched_validation_budgets": comparisons,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("data_dir", type=Path)
    parser.add_argument("out_dir", type=Path)
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    design, panel, meta = load_seed(args.data_dir, "D0")
    partition = configs.partition(design, "P0")
    _, fit = populations(panel, partition)
    validation = panel.loc[panel["config_id"].isin(partition["TRAIN"]) & (panel["split"] == "val")]
    keep, rows = first_event_rows(validation, meta.set_index("trajectory_id"))
    fitted = {}
    for name in NAMES:
        path = args.data_dir / "models_P0_D0" / f"{name}_{MODEL_SEEDS[0]}.joblib"
        model = joblib.load(path) if path.exists() else models.fit_rf(
            name, fit["train"], fit["val"], MODEL_SEEDS[0], n_jobs=4
        )
        joblib.dump(model, args.out_dir / f"{name}_{MODEL_SEEDS[0]}.joblib")
        fitted[name] = model
        rows[name] = models.score_rf(model, validation.loc[keep])
    del panel, validation, fit
    thresholds, grid = choose_thresholds(rows)
    rows.to_parquet(args.out_dir / "validation_rows.parquet", index=False)
    grid.to_csv(args.out_dir / "validation_threshold_grid.csv", index=False)
    del rows

    fresh_design, panel, meta = load_seed(args.data_dir, "D2")
    if fresh_design != design:
        raise ValueError("D2 configuration definitions differ from D0")
    pops, _ = populations(panel, partition)
    del panel, _
    train = meta["config_id"].isin(partition["TRAIN"])
    masks = {"SEEN": train & (meta["split"] == "test"),
             "IDH": meta["config_id"].isin(partition["IDH"]),
             "OOD": meta["config_id"].isin(partition["OOD"]),
             "C00": meta["config_id"] == "C00"}
    result = {name: group_analysis(pop, meta.loc[masks[name]].set_index("trajectory_id"),
                                   fitted, thresholds, args.out_dir, name, BOOT_B)
              for name, pop in pops.items()}
    (args.out_dir / "additional_evaluation.json").write_text(json.dumps(
        {"data_seed": 20261201, "bootstrap_seed": SEED, "bootstrap_replicates": BOOT_B,
         "groups": result}, indent=2, default=lambda n: n.item()
    ) + "\n")


if __name__ == "__main__":
    main()
