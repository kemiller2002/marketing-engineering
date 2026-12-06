"""Statistical power / time-to-evidence calculator (pure functions).

Two-sided two-proportion z-test, normal approximation (pooled variance under H0,
unpooled under H1). Time to evidence = total units needed for a 50/50 A/B split
divided by eligible units per month.

`simulated_power` checks the closed form by brute-force simulation with an explicit
seeded generator (used in tests). Nothing here is an empirical claim.
"""
from __future__ import annotations

import math
from statistics import NormalDist

import numpy as np

_N = NormalDist()


def n_per_arm(p1: float, mde_relative: float, alpha: float = 0.05, power: float = 0.8) -> float:
    """Units per arm to detect p1 -> p1*(1+mde_relative)."""
    p2 = p1 * (1.0 + mde_relative)
    if not (0.0 < p1 < 1.0 and 0.0 < p2 < 1.0) or p1 == p2:
        return math.inf
    za, zb = _N.inv_cdf(1.0 - alpha / 2.0), _N.inv_cdf(power)
    pbar = (p1 + p2) / 2.0
    num = za * math.sqrt(2.0 * pbar * (1.0 - pbar)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    return math.ceil(num ** 2 / (p2 - p1) ** 2)


def months_to_evidence(p1: float, units_per_month: float, mde_relative: float,
                       alpha: float = 0.05, power: float = 0.8) -> float:
    n = n_per_arm(p1, mde_relative, alpha, power)
    return math.inf if units_per_month <= 0 or math.isinf(n) else 2.0 * n / units_per_month


def detectable_lift(p1: float, units_per_month: float, months: float,
                    alpha: float = 0.05, power: float = 0.8) -> float:
    """Smallest relative lift detectable with the traffic available in `months` (bisection)."""
    budget = units_per_month * months / 2.0
    if budget <= 0 or not 0 < p1 < 1:
        return math.inf
    hi_cap = (1.0 / p1) - 1.0 - 1e-9
    if n_per_arm(p1, hi_cap, alpha, power) > budget:
        return math.inf

    def go(lo: float, hi: float, k: int) -> float:
        if k == 0:
            return hi
        mid = (lo + hi) / 2.0
        return go(lo, mid, k - 1) if n_per_arm(p1, mid, alpha, power) <= budget else go(mid, hi, k - 1)
    return go(1e-6, hi_cap, 60)


def simulated_power(p1: float, mde_relative: float, n: int, rng: np.random.Generator,
                    alpha: float = 0.05, sims: int = 20000) -> float:
    p2 = p1 * (1.0 + mde_relative)
    x1, x2 = rng.binomial(n, p1, sims), rng.binomial(n, p2, sims)
    pooled = (x1 + x2) / (2.0 * n)
    se = np.sqrt(2.0 * pooled * (1 - pooled) / n)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = (x2 / n - x1 / n) / se
    return float(np.mean(np.abs(z) > _N.inv_cdf(1 - alpha / 2)))
