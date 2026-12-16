"""Run from repository root with python -m revision2.continuations."""
import csv
import sys
import numpy as np
import sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score
from .checks import (Aircraft, Controls, DT, alpha_of, equations_of_motion,
                     held_score, linear_score, resolve_stall_boundary, rk4_step,
                     trim_level_flight)


def experiment():
    rng = np.random.default_rng(20261216)
    aircraft = Aircraft()
    bound = resolve_stall_boundary(aircraft).alpha_at_cl_peak
    rows, rejected = [], 0
    while len(rows) < 200:
        speed = rng.uniform(40, 55)
        angle, throttle, trim = trim_level_flight(aircraft, speed)
        step = rng.uniform(0, 7)
        u = Controls(throttle, trim + np.deg2rad(step))
        x = np.array([speed, 0., angle, 1000., 0.])
        for i in range(100):
            last = alpha_of(x)
            x = rk4_step(equations_of_motion, i*DT, x, DT, u, aircraft, 1.225)
            if abs(alpha_of(x)) > bound:
                break
        else:
            alpha = alpha_of(x)
            rate = (alpha-last)/DT
            features = [x[0], alpha, x[1], x[4], x[3], throttle, u.elevator, rate]
            def excess(elevator):
                return held_score(x, Controls(throttle, elevator), aircraft, 1.225, bound)[0]
            held = excess(u.elevator)
            scores = [abs(alpha), linear_score(alpha, rate, bound), held]
            outcomes = [int(held > 0)]
            if len(rows) >= 120:
                outcomes.extend([int(excess(trim) > 0),
                                 int(excess(u.elevator+np.deg2rad(3)) > 0)])
            rows.append((speed, step, features, scores, outcomes))
            continue
        rejected += 1
    print(sys.version.split()[0], np.__version__, sklearn.__version__, "rejected", rejected)
    train, test = rows[:120], rows[120:]
    model = RandomForestClassifier(n_estimators=100, min_samples_leaf=3, random_state=20261216)
    model.fit([r[2] for r in train], [r[4][0] for r in train])
    prob = model.predict_proba([r[2] for r in test])[:, 1]
    scores = np.column_stack(([r[3] for r in test], prob))
    y = np.array([r[4] for r in test])
    with open("continuations.csv", "x", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow("id split speed step_deg angle linear held forest y_hold y_trim y_add".split())
        for i, (v, d, _, s, labels) in enumerate(rows):
            writer.writerow([i, "train" if i < 120 else "test", v, d, *s,
                             "" if i < 120 else prob[i-120], *labels, *(["",""] if i<120 else [])])
    print("train positives", sum(r[4][0] for r in train))
    print("discordant", np.count_nonzero(y.max(1) != y.min(1)))
    print("minimum errors", np.minimum(y.sum(1), 3-y.sum(1)).sum())
    print("positives, AP angle linear held forest")
    for target in [*y.T, y.flatten()]:
        s = np.repeat(scores, len(target)//len(test), axis=0)
        print(target.sum(), [round(float(average_precision_score(target, col)), 6)
                             for col in s.T] if np.unique(target).size == 2 else "undefined")
    draws = np.random.default_rng(20261217).integers(80, size=(2000, 80))
    reps = []
    for ids in draws:
        target = y[ids].flatten()
        if np.unique(target).size < 2:
            continue
        ap = np.array([average_precision_score(target, col)
                       for col in np.repeat(scores[ids], 3, axis=0).T])
        reps.append(ap[-1]-ap[:-1])
    print(len(reps), "paired percentile intervals, forest minus angle, linear, held")
    print(np.percentile(reps, [2.5, 97.5], axis=0))


if __name__ == "__main__":
    experiment()
