"""Pure-function helpers for small-sample marketing measurement.

Workstream J (causal measurement, CM). Every function is pure: explicit inputs,
no global state, deterministic seeds for anything stochastic. Standard library +
numpy only. Outputs are MODEL OUTPUTS (planning aids), never real-world evidence.

Formulas and their provenance (see data/sources/cm.yaml):
- Two-sample normal-approximation power/MDE: textbook (z_{1-a/2} + z_{1-b}).
- Lan-DeMets alpha-spending functions: Lan & DeMets (1983), SRC-CM-015.
- Normal-mixture mSPRT / always-valid p-values: Johari et al., SRC-CM-008 (eq. 7-8);
  the closed form for a normal mixing distribution is derived here and checked
  numerically against quadrature in test_measurement.py.
- Test & Roll profit-maximizing sample size: Feit & Berman (2019), SRC-CM-009,
  Proposition A.2.
- Type S / Type M errors: Gelman & Carlin (2014), SRC-CM-017.
- EVPI for a two-action normal decision: standard Bayesian decision analysis.
"""
from __future__ import annotations

import math
from statistics import NormalDist
from typing import Iterable, Sequence

import numpy as np

_N = NormalDist()


def z(q: float) -> float:
    """Standard normal quantile."""
    return _N.inv_cdf(q)


def _z_alpha(alpha: float, two_sided: bool) -> float:
    return z(1 - alpha / 2) if two_sided else z(1 - alpha)


# ---------------------------------------------------------------- power / MDE

def n_per_arm_proportions(p_control: float, p_treat: float, alpha: float = 0.05,
                          power: float = 0.8, ratio: float = 1.0,
                          two_sided: bool = True) -> tuple[int, int]:
    """Sample sizes (control, treatment) to detect p_treat vs p_control.

    ratio = n_treat / n_control. Unpooled-variance normal approximation.
    """
    delta = abs(p_treat - p_control)
    if delta == 0:
        raise ValueError("p_treat must differ from p_control")
    k = _z_alpha(alpha, two_sided) + z(power)
    var = p_control * (1 - p_control) + p_treat * (1 - p_treat) / ratio
    n_c = math.ceil(k ** 2 * var / delta ** 2)
    return n_c, math.ceil(n_c * ratio)


def mde_proportions(p_control: float, n_control: int, n_treat: int,
                    alpha: float = 0.05, power: float = 0.8,
                    two_sided: bool = True) -> float:
    """Absolute minimum detectable effect for a proportion (baseline variance)."""
    k = _z_alpha(alpha, two_sided) + z(power)
    return k * math.sqrt(p_control * (1 - p_control) * (1 / n_control + 1 / n_treat))


def n_per_arm_means(sd: float, delta: float, alpha: float = 0.05, power: float = 0.8,
                    two_sided: bool = True) -> int:
    """Per-arm n for a difference in means with common SD."""
    k = _z_alpha(alpha, two_sided) + z(power)
    return math.ceil(2 * (k * sd / delta) ** 2)


def mde_means(sd: float, n_control: int, n_treat: int, alpha: float = 0.05,
              power: float = 0.8, two_sided: bool = True) -> float:
    k = _z_alpha(alpha, two_sided) + z(power)
    return k * sd * math.sqrt(1 / n_control + 1 / n_treat)


def power_proportions(p_control: float, p_treat: float, n_control: int, n_treat: int,
                      alpha: float = 0.05, two_sided: bool = True) -> float:
    se = math.sqrt(p_control * (1 - p_control) / n_control + p_treat * (1 - p_treat) / n_treat)
    return _N.cdf(abs(p_treat - p_control) / se - _z_alpha(alpha, two_sided))


def design_effect(cluster_size: float, icc: float) -> float:
    """Variance inflation for cluster-randomized designs: 1 + (m - 1) * ICC."""
    return 1 + (cluster_size - 1) * icc


def one_sample_proportion_n(p0: float, p1: float, alpha: float = 0.05,
                            power: float = 0.8, two_sided: bool = True) -> int:
    """n to detect a true proportion p1 against null p0 (e.g. blinded paired
    preference p0 = 0.5, or prediction accuracy against chance)."""
    k_a, k_b = _z_alpha(alpha, two_sided), z(power)
    num = k_a * math.sqrt(p0 * (1 - p0)) + k_b * math.sqrt(p1 * (1 - p1))
    return math.ceil((num / (p1 - p0)) ** 2)


def poisson_rate_ratio_detectable(baseline_rate: float, exposure_control: float,
                                  exposure_treat: float, alpha: float = 0.05,
                                  power: float = 0.8) -> float:
    """Smallest detectable rate ratio for counts (log-rate Wald approximation),
    e.g. daily signups before vs during a placement window."""
    k = _z_alpha(alpha, True) + z(power)
    # var(log rate ratio) ~ 1/E_c + 1/E_t with E = expected counts; solve iteratively
    rr = 1.5
    for _ in range(100):
        ec, et = baseline_rate * exposure_control, baseline_rate * rr * exposure_treat
        rr = math.exp(k * math.sqrt(1 / ec + 1 / et))
    return rr


# --------------------------------------------------- group-sequential (Lan-DeMets)

def obrien_fleming_spend(t: float, alpha: float = 0.05) -> float:
    """Cumulative alpha spent at information fraction t (two-sided OBF-type)."""
    if t <= 0:
        return 0.0
    return min(alpha, 2 - 2 * _N.cdf(z(1 - alpha / 2) / math.sqrt(min(t, 1.0))))


def pocock_spend(t: float, alpha: float = 0.05) -> float:
    """Cumulative alpha spent at information fraction t (Pocock-type)."""
    return alpha * math.log(1 + (math.e - 1) * min(max(t, 0.0), 1.0))


def spending_schedule(fractions: Sequence[float], alpha: float = 0.05,
                      kind: str = "obf") -> tuple[tuple[float, float, float], ...]:
    """(t, cumulative alpha, incremental alpha) per planned look."""
    f = obrien_fleming_spend if kind == "obf" else pocock_spend
    cum = tuple(f(t, alpha) for t in fractions)
    inc = tuple(c - p for c, p in zip(cum, (0.0,) + cum[:-1]))
    return tuple(zip(fractions, cum, inc))


def obf_boundaries_mc(fractions: Sequence[float], alpha: float = 0.05,
                      sims: int = 1_000_000, seed: int = 7) -> tuple[float, ...]:
    """Two-sided |Z| boundaries matching OBF-type spending, by Monte Carlo on the
    canonical Brownian-motion joint distribution of interim Z statistics."""
    rng = np.random.default_rng(seed)
    t = np.asarray(fractions, dtype=float)
    incr = rng.standard_normal((sims, len(t))) * np.sqrt(np.diff(np.concatenate(([0.0], t))))
    zs = np.cumsum(incr, axis=1) / np.sqrt(t)
    alive = np.ones(sims, dtype=bool)
    bounds: list[float] = []
    spent_prev = 0.0
    for j, tj in enumerate(t):
        target = obrien_fleming_spend(float(tj), alpha) - spent_prev
        a = np.abs(zs[alive, j])
        # choose c so that P(alive and |Z_j| > c) = target (as fraction of all sims)
        k = int(round(target * sims))
        if j == 0:  # exact for the first look: P(|Z| > c) = target
            c = z(1 - target / 2) if target > 0 else float("inf")
        else:
            c = float(np.sort(a)[::-1][k - 1]) if 0 < k <= a.size else float("inf")
        bounds.append(c)
        crossed = np.zeros(sims, dtype=bool)
        crossed[alive] = np.abs(zs[alive, j]) >= c
        alive = alive & ~crossed
        spent_prev += target
    return tuple(bounds)


# -------------------------------------------------- always-valid inference (mSPRT)

def msprt_normal_lr(mean_diff: float, n: float, sigma2: float, tau2: float,
                    theta0: float = 0.0) -> float:
    """Mixture likelihood ratio Lambda_n for i.i.d. N(theta, sigma2) observations
    (e.g. paired differences) with mixing prior N(theta0, tau2).

    Lambda_n = sqrt(s2/(s2+n t2)) * exp(n^2 t2 (mean-theta0)^2 / (2 s2 (s2+n t2)))
    """
    v = sigma2 + n * tau2
    return math.sqrt(sigma2 / v) * math.exp(n ** 2 * tau2 * (mean_diff - theta0) ** 2 / (2 * sigma2 * v))


def always_valid_pvalues(mean_diffs: Iterable[float], ns: Iterable[float], sigma2: float,
                         tau2: float, theta0: float = 0.0) -> tuple[float, ...]:
    """p_n = min(1, p_{n-1}, 1/Lambda_n): may be monitored continuously."""
    out: list[float] = []
    p = 1.0
    for m, n in zip(mean_diffs, ns):
        p = min(p, 1.0 / msprt_normal_lr(m, n, sigma2, tau2, theta0))
        out.append(p)
    return tuple(out)


def two_sample_msprt_inputs(conv_t: int, n_t: int, conv_c: int, n_c: int) -> tuple[float, float, float]:
    """Reduce a balanced two-arm Bernoulli test to (mean_diff, n_pairs, sigma2)
    for msprt_normal_lr, using a plug-in variance (Johari et al. treat the
    two-stream case via pairs; this is the usual approximation)."""
    n = min(n_t, n_c)
    pt, pc = conv_t / max(n_t, 1), conv_c / max(n_c, 1)
    sigma2 = pt * (1 - pt) + pc * (1 - pc)
    return pt - pc, float(n), max(sigma2, 1e-12)


# ------------------------------------------------------- peeking (model output)

def peeking_false_positive_rate(looks: int, n_per_look: int, alpha: float = 0.05,
                                sims: int = 20_000, seed: int = 11) -> float:
    """Simulated type-I error when a fixed-horizon z-test is checked at every look
    and stopped at the first |z| > z_{1-a/2}. Null true. MODEL OUTPUT."""
    rng = np.random.default_rng(seed)
    diffs = rng.standard_normal((sims, looks * n_per_look))
    cum = np.cumsum(diffs, axis=1)
    idx = np.arange(1, looks + 1) * n_per_look - 1
    zs = cum[:, idx] / np.sqrt(idx + 1)
    return float(np.mean(np.any(np.abs(zs) > z(1 - alpha / 2), axis=1)))


# ----------------------------------------------------------- Bayesian helpers

def beta_posterior(successes: int, trials: int, a0: float = 1.0, b0: float = 1.0) -> tuple[float, float]:
    return a0 + successes, b0 + trials - successes


def prob_b_beats_a(post_a: tuple[float, float], post_b: tuple[float, float],
                   min_lift: float = 0.0, draws: int = 200_000, seed: int = 3) -> dict:
    """P(p_B - p_A > min_lift) and expected loss of choosing B (Monte Carlo)."""
    rng = np.random.default_rng(seed)
    a = rng.beta(*post_a, size=draws)
    b = rng.beta(*post_b, size=draws)
    d = b - a
    return {
        "p_b_better": float(np.mean(d > min_lift)),
        "expected_loss_choose_b": float(np.mean(np.maximum(a - b, 0))),
        "expected_loss_choose_a": float(np.mean(np.maximum(b - a, 0))),
        "diff_mean": float(np.mean(d)),
        "diff_90ci": (float(np.quantile(d, 0.05)), float(np.quantile(d, 0.95))),
    }


def normal_update(prior_mean: float, prior_sd: float, est: float, se: float) -> tuple[float, float]:
    """Conjugate normal update of an effect estimate (sequential Bayesian updating)."""
    w0, w1 = 1 / prior_sd ** 2, 1 / se ** 2
    return (w0 * prior_mean + w1 * est) / (w0 + w1), math.sqrt(1 / (w0 + w1))


def empirical_bayes_shrink(estimates: Sequence[float], ses: Sequence[float]) -> dict:
    """Normal-normal partial pooling across experiments (method-of-moments tau^2).

    Returns grand mean, between-experiment SD tau and shrunk estimates.
    With few experiments tau is poorly estimated: report it, do not hide it.
    """
    y = np.asarray(estimates, float)
    s2 = np.asarray(ses, float) ** 2
    w = 1 / s2
    mu_fe = float(np.sum(w * y) / np.sum(w))
    q = float(np.sum(w * (y - mu_fe) ** 2))
    k = y.size
    c = float(np.sum(w) - np.sum(w ** 2) / np.sum(w))
    tau2 = max(0.0, (q - (k - 1)) / c) if c > 0 else 0.0  # DerSimonian-Laird
    wr = 1 / (s2 + tau2)
    mu = float(np.sum(wr * y) / np.sum(wr))
    shrink = s2 / (s2 + tau2) if tau2 > 0 else np.ones_like(s2)
    return {"mu": mu, "tau": math.sqrt(tau2), "Q": q,
            "shrunk": tuple(float(v) for v in shrink * mu + (1 - shrink) * y)}


# ------------------------------------------------------- design analysis

def type_s_m(true_effect: float, se: float, alpha: float = 0.05,
             draws: int = 400_000, seed: int = 5) -> dict:
    """Gelman & Carlin (2014) retrodesign: power, Type S rate, exaggeration ratio."""
    rng = np.random.default_rng(seed)
    est = true_effect + se * rng.standard_normal(draws)
    sig = np.abs(est) > se * z(1 - alpha / 2)
    pw = float(np.mean(sig))
    type_s = float(np.mean(np.sign(est[sig]) != np.sign(true_effect))) if sig.any() else float("nan")
    exag = float(np.mean(np.abs(est[sig])) / abs(true_effect)) if sig.any() else float("nan")
    return {"power": pw, "type_s": type_s, "exaggeration": exag}


# ------------------------------------------------------- decision value

def test_and_roll_n(population: int, s: float, sigma: float) -> int:
    """Feit & Berman (2019) Prop. A.2: profit-maximizing per-arm n with symmetric
    normal priors (s = response SD, sigma = prior SD of arm means)."""
    r = (s / sigma) ** 2
    return math.ceil(math.sqrt(population / 4 * r + (0.75 * r) ** 2) - 0.75 * r)


def evpi_normal(mu: float, sd: float, scale: float = 1.0) -> float:
    """Expected value of perfect information for adopt(theta)/reject(0) decision
    with theta ~ N(mu, sd^2); scale converts per-unit value to total value."""
    if sd <= 0:
        return 0.0
    u = mu / sd
    return scale * (mu * _N.cdf(u) + sd * _N.pdf(u) - max(mu, 0.0))


def evsi_normal(mu: float, sd: float, se_study: float, scale: float = 1.0) -> float:
    """Expected value of sample information: preposterior SD of the posterior mean
    is sd^2 / sqrt(sd^2 + se^2); value = E[max(post_mean, 0)] - max(mu, 0)."""
    pre_sd = sd ** 2 / math.sqrt(sd ** 2 + se_study ** 2)
    return evpi_normal(mu, pre_sd, scale)
