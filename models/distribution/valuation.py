#!/usr/bin/env python3
"""Distribution asset valuation: a small, deterministic, pure-functional model.

Status: model, not evidence. Every number this module prints is *model output*
(see AGENTS.md section 1.4-1.5). Example parameters are hypothetical and illustrative;
they are not estimates for any real organization.

Core idea (see research/distribution-engineering/valuation-framework.md):

    V = sum_{t=1..T} [ E_t * (I_t - M_t) ] / (1 + r)^t  +  terminal portability credit

    N_{t+1} = N_t * (1 - d - u(c)) + A_t                    audience stock
    u(c)    = u0 + phi * c^2                                 commercial-fatigue churn
    I_t     = N_t * rho * c * q * m * k                       incremental contribution
    E_t     = S_t + (1 - S_t) * (1 - sev * (1 - p))          expected reach retained
    S_t     = (1 - h)^t,  h = h_platform + h_regulatory      survival of access

where rho = reachable fraction per period (deliverability / organic reach), c = commercial
intensity in [0, 1] (share of periods/sends that carry an offer), q = conversion per reached
offer, m = margin per conversion, k = incrementality (share of conversions that would not
have happened without the asset), M_t = maintenance cost, d = natural decay, sev = share of
reach lost on a platform/regulatory event, p = portability (share of lost reach recoverable
because the relationship is held outside the platform).

Run:  python3 models/distribution/valuation.py   (writes nothing; prints a report)
"""
from __future__ import annotations

from dataclasses import dataclass, replace
from functools import reduce
from types import MappingProxyType
from typing import Mapping, Sequence


@dataclass(frozen=True)
class Asset:
    name: str
    audience: float            # N_0, reachable contacts/followers at t=0
    acquisition_cost: float    # sunk or planned cost to build N_0 (reported, not in V)
    adds_per_period: float     # A_t, organic + funded additions per period
    add_cost_per_contact: float
    reach_rate: float          # rho
    conversion: float          # q, per reached offer
    margin: float              # m, contribution per conversion
    incrementality: float      # k
    decay: float               # d, natural attrition per period (address churn, inactivity)
    base_unsub: float          # u0
    fatigue: float             # phi, churn sensitivity to commercial intensity
    maintenance: float         # M, fixed cost per period
    platform_hazard: float     # per-period probability of an adverse platform event
    regulatory_hazard: float   # per-period probability of an adverse regulatory event
    severity: float            # share of reach lost if an event occurs
    portability: float         # p, share of lost reach recoverable / movable off-platform
    transfer_fit: Mapping[str, float] = MappingProxyType({})  # product -> relevance x consent scope


@dataclass(frozen=True)
class Period:
    t: int
    audience: float
    survival: float
    expected_reach_factor: float
    contribution: float
    cost: float
    discounted_net: float


@dataclass(frozen=True)
class Valuation:
    asset: str
    intensity: float
    periods: tuple[Period, ...]
    pv: float                       # includes discounted terminal credit
    pv_ignoring_platform_risk: float
    terminal: float                 # replacement-cost credit for audience left at T
    final_audience: float


def churn(a: Asset, intensity: float) -> float:
    return min(1.0, a.decay + a.base_unsub + a.fatigue * intensity ** 2)


def next_audience(a: Asset, n: float, intensity: float) -> float:
    return max(0.0, n * (1.0 - churn(a, intensity)) + a.adds_per_period)


def survival(a: Asset, t: int) -> float:
    return (1.0 - min(1.0, a.platform_hazard + a.regulatory_hazard)) ** t


def reach_factor(a: Asset, t: int) -> float:
    s = survival(a, t)
    return s + (1.0 - s) * (1.0 - a.severity * (1.0 - a.portability))


def contribution(a: Asset, n: float, intensity: float) -> float:
    return n * a.reach_rate * intensity * a.conversion * a.margin * a.incrementality


def period_cost(a: Asset) -> float:
    return a.maintenance + a.adds_per_period * a.add_cost_per_contact


def audiences(a: Asset, intensity: float, horizon: int) -> tuple[float, ...]:
    def build(acc: tuple[float, ...], _: int) -> tuple[float, ...]:
        return acc + (next_audience(a, acc[-1], intensity),)
    # length horizon + 1; index t is audience at start of period t+1
    return reduce(build, range(horizon), (a.audience,))


def value(a: Asset, intensity: float, horizon: int = 36, rate: float = 0.01) -> Valuation:
    ns = audiences(a, intensity, horizon)

    def period(t: int) -> Period:
        n = ns[t - 1]
        e = reach_factor(a, t)
        c = contribution(a, n, intensity)
        k = period_cost(a)
        return Period(t, n, survival(a, t), e, c, k, (e * c - k) / (1.0 + rate) ** t)

    ps = tuple(period(t) for t in range(1, horizon + 1))
    disc = (1.0 + rate) ** horizon
    # Terminal credit: audience remaining at T valued at its replacement cost, haircut by the
    # expected reach retained. Without it, finite-horizon optimization rewards burning the list.
    terminal = ns[-1] * a.add_cost_per_contact * reach_factor(a, horizon) / disc
    terminal_no_risk = ns[-1] * a.add_cost_per_contact / disc
    no_risk = sum((p.contribution - p.cost) / (1.0 + rate) ** p.t for p in ps) + terminal_no_risk
    return Valuation(a.name, intensity, ps, sum(p.discounted_net for p in ps) + terminal, no_risk,
                     terminal, ns[-1])


def intensity_curve(a: Asset, grid: Sequence[float] = (0.0, 0.25, 0.5, 0.75, 1.0),
                    horizon: int = 36, rate: float = 0.01) -> tuple[Valuation, ...]:
    return tuple(value(a, c, horizon, rate) for c in grid)


def hazard_sweep(a: Asset, hazards: Sequence[float] = (0.0, 0.005, 0.01, 0.02, 0.04),
                 intensity: float = 0.5, horizon: int = 36, rate: float = 0.01) -> tuple[Valuation, ...]:
    return tuple(value(replace(a, platform_hazard=h), intensity, horizon, rate) for h in hazards)


def best_intensity(a: Asset, grid: Sequence[float] = tuple(i / 20 for i in range(21)),
                   horizon: int = 36, rate: float = 0.01) -> Valuation:
    """Grid search for the commercial intensity that maximizes PV (deterministic)."""
    return max((value(a, c, horizon, rate) for c in grid), key=lambda v: (round(v.pv, 6), -v.intensity))


def transfer_values(a: Asset, v: Valuation) -> Mapping[str, float]:
    """Upper bound of PV if the same asset were pointed at another product.

    Assumes PV scales with relevance x consent scope (transfer_fit); ignores brand-dilution
    and cross-product fatigue, so it overstates value. Treat as a ceiling, not an estimate.
    """
    return MappingProxyType({k: round(max(0.0, v.pv) * f, 2) for k, f in sorted(a.transfer_fit.items())})


# ---------- qualitative scorecard (pure) ----------

DIMENSIONS = ("acquisition_cost", "maintenance_cost", "audience_relevance", "portability", "trust",
              "conversion_potential", "engagement_durability", "revenue_potential",
              "platform_dependency", "regulatory_exposure", "transferability")
# Scores are 1..5 where 5 is always *better for the owner* (e.g. low cost, low dependency).
DEFAULT_WEIGHTS = MappingProxyType({d: 1.0 for d in DIMENSIONS})


def score(scores: Mapping[str, int], weights: Mapping[str, float] = DEFAULT_WEIGHTS) -> float:
    missing = [d for d in DIMENSIONS if d not in scores]
    if missing:
        raise ValueError(f"missing dimensions: {missing}")
    total = sum(weights[d] for d in DIMENSIONS)
    return round(sum(scores[d] * weights[d] for d in DIMENSIONS) / total, 2)


# ---------- hypothetical examples ----------

BASE = Asset(
    name="base", audience=10_000, acquisition_cost=20_000, adds_per_period=300,
    add_cost_per_contact=2.0, reach_rate=0.9, conversion=0.01, margin=120.0,
    incrementality=0.5, decay=0.015, base_unsub=0.004, fatigue=0.08, maintenance=800.0,
    platform_hazard=0.0, regulatory_hazard=0.0, severity=0.0, portability=1.0)

EXAMPLES: tuple[Asset, ...] = (
    replace(BASE, name="owned email list (hypothetical)", platform_hazard=0.002, severity=0.3,
            portability=0.8, transfer_fit=MappingProxyType({"adjacent product, same consent": 0.6,
                                                             "unrelated product": 0.1})),
    replace(BASE, name="platform follower account (hypothetical)", audience=40_000,
            adds_per_period=1_200, add_cost_per_contact=0.5, reach_rate=0.05, decay=0.01,
            base_unsub=0.002, fatigue=0.04, platform_hazard=0.01, regulatory_hazard=0.003,
            severity=0.7, portability=0.05,
            transfer_fit=MappingProxyType({"adjacent product, same consent": 0.5,
                                           "unrelated product": 0.15})),
    replace(BASE, name="search content library (hypothetical)", audience=8_000, adds_per_period=0,
            reach_rate=1.0, decay=0.03, base_unsub=0.0, fatigue=0.01, maintenance=1_200.0,
            conversion=0.006, platform_hazard=0.008, severity=0.4, portability=0.2,
            transfer_fit=MappingProxyType({"adjacent product, same consent": 0.3,
                                           "unrelated product": 0.02})),
)


def fmt_row(v: Valuation) -> str:
    return (f"| {v.asset} | {v.intensity:.2f} | {v.pv:,.0f} | {v.pv_ignoring_platform_risk:,.0f} | "
            f"{v.final_audience:,.0f} |")


def report(assets: Sequence[Asset] = EXAMPLES, horizon: int = 36, rate: float = 0.01) -> str:
    fixed = tuple(value(a, 0.5, horizon, rate) for a in assets)
    best = tuple(best_intensity(a, horizon=horizon, rate=rate) for a in assets)
    heavy = tuple(value(a, 1.0, horizon, rate) for a in assets)
    curve = intensity_curve(assets[0], horizon=horizon, rate=rate)
    sweep = hazard_sweep(assets[1], horizon=horizon, rate=rate)
    long_best = best_intensity(assets[0], horizon=120, rate=rate)
    head = ("| Asset | Commercial intensity c | PV (risk-adjusted) | PV ignoring platform risk | "
            "Audience at T |\n|---|---|---|---|---|")
    transfers = "\n".join(f"- {v.asset}: " + ", ".join(f"{k} <= {x:,.0f}"
                                                         for k, x in transfer_values(a, v).items())
                          for a, v in zip(assets, best))
    return "\n".join((
        "# Distribution valuation model: example output (MODEL OUTPUT, hypothetical parameters)",
        "", f"Horizon {horizon} periods (months), discount rate {rate:.2%}/period.", "",
        "## At moderate commercial intensity (c = 0.5)", "", head, *map(fmt_row, fixed), "",
        "## At PV-maximizing commercial intensity (grid 0..1 step 0.05)", "", head, *map(fmt_row, best), "",
        "## At maximum commercial intensity (c = 1.0)", "", head, *map(fmt_row, heavy), "",
        "## Commercialization curve: first asset", "",
        "| c | PV | Audience at T |", "|---|---|---|",
        *(f"| {v.intensity:.2f} | {v.pv:,.0f} | {v.final_audience:,.0f} |" for v in curve), "",
        f"PV-maximizing c for the first asset over a 120-period horizon: {long_best.intensity:.2f} "
        f"(vs {best[0].intensity:.2f} over {horizon}).", "",
        "## Platform-hazard sweep: second asset (c = 0.5)", "",
        "| platform hazard h (regulatory hazard held at 0.003) | survival at T | PV |", "|---|---|---|",
        *(f"| {h:.3f} | {v.periods[-1].survival:.2f} | {v.pv:,.0f} |"
          for h, v in zip((0.0, 0.005, 0.01, 0.02, 0.04), sweep)), "",
        "## Transfer ceilings (max(PV, 0) at best intensity x transfer fit)", "", transfers, "",
    ))


if __name__ == "__main__":
    print(report())
