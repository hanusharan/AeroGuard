"""Simulation-only reference calculations. Run from repository root with
python -m revision2.checks. No training, future commands or dataset writes.
"""
import csv
from pathlib import Path
import unittest
import numpy as np
from aeroguard.aircraft import Aircraft
from aeroguard.dynamics import Controls, equations_of_motion, alpha_of
from aeroguard.integrator import rk4_step
from aeroguard_dataset.events import resolve_stall_boundary
from aeroguard_dataset.paths import trim_level_flight

DT = 0.01


def linear_score(alpha, rate, boundary):
    """Maximum absolute predicted angle minus peak angle (rad), safe origin.
    Strictly positive means crossing. Rate must use past observations only.
    """
    if not np.isfinite([alpha, rate, boundary]).all() or boundary <= 0 or abs(alpha) > boundary:
        raise ValueError("Need finite pre-event state and positive boundary")
    return max(abs(alpha + DT * rate), abs(alpha + 5 * rate)) - boundary


def held_score(state, controls, aircraft, rho, boundary):
    """Return signed peak excess (rad) and first crossing time (s or None).
    Oracle aircraft parameters. No clipping or substitution for invalid runs.
    """
    x = np.array(state, dtype=float, copy=True)
    if (x.shape != (5,) or not np.isfinite(x).all() or x[0] <= 0 or x[3] <= 0
            or not np.isfinite([controls.throttle, controls.elevator, boundary, rho]).all()
            or not 0 <= controls.throttle <= 1 or rho <= 0 or boundary <= 0
            or abs(alpha_of(x)) > boundary):
        raise ValueError("Invalid forecast origin")
    peak, first = -np.inf, None
    for i in range(1, 501):
        x = rk4_step(equations_of_motion, (i-1)*DT, x, DT, controls, aircraft, rho)
        if not np.isfinite(x).all() or x[0] <= 0 or x[3] <= 0:
            raise ValueError("Invalid simulated continuation")
        peak = max(peak, abs(alpha_of(x)) - boundary)
        if peak > 0 and first is None:
            first = i * DT
    return float(peak), first


def fork():
    """Shared one-second history. Alternative command begins after forecast."""
    a = Aircraft()
    boundary = resolve_stall_boundary(a).alpha_at_cl_peak
    alpha, throttle, elevator = trim_level_flight(a, 45.)
    u = Controls(throttle, elevator)
    x = np.array([45., 0., alpha, 1000., 0.])
    for i in range(100):
        last = alpha_of(x)
        x = rk4_step(equations_of_motion, i*DT, x, DT, u, a, 1.225)
    rate = (alpha_of(x) - last) / DT
    print("alpha*, alpha, rate, linear excess (rad, rad/s):", boundary,
          alpha_of(x), rate, linear_score(alpha_of(x), rate, boundary))
    hold = held_score(x, u, a, 1.225, boundary)
    # Counterfactual outcome only. Never supply this command to the predictor.
    print("hold (excess rad, first s):", hold)
    outcomes = []
    for change in range(1, 11):
        changed = held_score(x, Controls(throttle, elevator + np.deg2rad(change)),
                             a, 1.225, boundary)
        outcomes.append(changed)
        print(change, "deg added:", changed)
    return hold, outcomes[-1]


def configuration_audit():
    path = Path(__file__).resolve().parents[1] / "reports/phase4_recovery_20261201/per_config_regenerated.csv"
    with path.open() as f:
        rows = list(csv.DictReader(f))
    for group in ("IDH", "OOD"):
        selected = [r for r in rows if r["group"] == group]
        for metric, reference in (("pr_auc", "M_A"), ("recall", "R_AoA")):
            d = [float(r["M_D_"+metric])-float(r[reference+"_"+metric]) for r in selected]
            print(group, metric, reference, "positive / total, min, max:",
                  sum(x > 0 for x in d), len(d), min(d), max(d))


class Checks(unittest.TestCase):
    def test_linear(self):
        for sign in (-1, 1):
            self.assertEqual(linear_score(0., sign*.125, .625), 0.)
            self.assertGreater(linear_score(0., sign*.126, .625), 0.)
            self.assertLess(linear_score(sign*.25, 0., .625), 0.)
        with self.assertRaises(ValueError):
            linear_score(0., np.nan, .25)

    def test_fork(self):
        hold, changed = fork()
        self.assertIsNone(hold[1])
        self.assertIsNotNone(changed[1])
        self.assertLess(hold[0], 0.)
        self.assertGreater(changed[0], 0.)


if __name__ == "__main__":
    configuration_audit()
    unittest.main()
