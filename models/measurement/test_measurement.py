"""Self-checks for measurement.py (run: python3 models/measurement/test_measurement.py)."""
import math
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import measurement as m  # noqa: E402


def test_msprt_closed_form_matches_quadrature():
    sigma2, tau2, n, xbar = 0.5, 0.01, 400, 0.04
    theta = np.linspace(-1.5, 1.5, 200_001)
    prior = np.exp(-theta ** 2 / (2 * tau2)) / math.sqrt(2 * math.pi * tau2)
    loglr = n * (theta * xbar - theta ** 2 / 2) / sigma2
    numeric = float(np.trapezoid(prior * np.exp(loglr), theta))
    assert abs(numeric / m.msprt_normal_lr(xbar, n, sigma2, tau2) - 1) < 1e-4


def test_one_sample_n():
    assert 150 < m.one_sample_proportion_n(0.5, 0.6) < 250


def test_power_roundtrip():
    nc, nt = m.n_per_arm_proportions(0.10, 0.12)
    assert abs(m.power_proportions(0.10, 0.12, nc, nt) - 0.8) < 0.01


def test_spending_monotone():
    sched = m.spending_schedule((0.25, 0.5, 0.75, 1.0))
    assert abs(sched[-1][1] - 0.05) < 1e-9 and all(x[2] >= 0 for x in sched)


def test_peeking_inflates():
    assert m.peeking_false_positive_rate(10, 50) > 0.1


def test_evpi_nonnegative():
    assert m.evpi_normal(-1.0, 2.0) > 0 and m.evsi_normal(0, 1, 1) < m.evpi_normal(0, 1)


def test_test_and_roll_matches_paper_bound():
    # Prop A.2 implies n* <= sqrt(N) * s / (2 sigma)
    n = m.test_and_roll_n(100_000, 0.466, 0.03)
    assert n <= math.sqrt(100_000) * 0.466 / (2 * 0.03) + 1


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn()
            print("ok", name)
