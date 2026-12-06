"""Core marketing-economics model (Workstream G / EC).

Functional design: parameters are frozen dataclasses / read-only mappings; every
function is pure (no I/O, no global state, no mutation of inputs). Randomness comes
only from a numpy Generator passed in explicitly. The simulation is vectorized: any
parameter may be a scalar (deterministic case) or an array of Monte Carlo draws, and
the outputs broadcast accordingly.

This is a scenario model. Its outputs are consequences of the stated assumptions and
are NOT real-world observations or validation.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from types import MappingProxyType
from typing import Mapping

import numpy as np

Z90 = 1.2815515655446004  # standard normal 90th percentile


# ---------------------------------------------------------------- parameters

@dataclass(frozen=True)
class Dist:
    """One uncertain (or fixed) input with its provenance."""
    name: str
    kind: str          # triangular | lognormal | fixed
    low: float
    mode: float        # triangular mode, lognormal median, or fixed value
    high: float
    sigma: float
    source: str
    note: str = ""

    @property
    def varies(self) -> bool:
        return self.kind != "fixed" and not (self.kind == "triangular" and self.low == self.high)


def dist_from_spec(name: str, spec: Mapping) -> Dist:
    kind = spec["dist"]
    src, note = str(spec.get("source", "assumption")), str(spec.get("note", ""))
    if kind == "triangular":
        return Dist(name, kind, float(spec["low"]), float(spec["mode"]), float(spec["high"]), 0.0, src, note)
    if kind == "lognormal":
        med, sig = float(spec["median"]), float(spec["sigma"])
        return Dist(name, kind, med * math.exp(-Z90 * sig), med, med * math.exp(Z90 * sig), sig, src, note)
    if kind == "fixed":
        v = float(spec["value"])
        return Dist(name, kind, v, v, v, 0.0, src, note)
    raise ValueError(f"unknown dist kind {kind!r} for {name}")


def base_value(d: Dist) -> float:
    return d.mode


def tornado_values(d: Dist) -> tuple[float, float]:
    """Low/high values used for one-way sensitivity (tri: bounds; lognormal: p10/p90)."""
    return d.low, d.high


def sample(d: Dist, rng: np.random.Generator, n: int) -> np.ndarray:
    if d.kind == "triangular" and d.varies:
        return rng.triangular(d.low, d.mode, d.high, size=n)
    if d.kind == "lognormal":
        return rng.lognormal(math.log(d.mode), d.sigma, size=n)
    return np.full(n, d.mode)


@dataclass(frozen=True)
class BusinessType:
    key: str
    label: str
    revenue: bool
    dists: Mapping[str, Dist]   # global + type-specific inputs, read-only


@dataclass(frozen=True)
class Config:
    months: int
    mc_draws: int
    seed: int
    tiers: tuple[int, ...]
    software_cost: Mapping[int, float]
    software_source: str
    mde_relative: float
    alpha: float
    power: float
    launch_month: int
    types: Mapping[str, BusinessType]


def config_from_dict(raw: Mapping) -> Config:
    g = raw["global"]
    global_dists = {k: dist_from_spec(k, v) for k, v in g["parameters"].items()}
    types = {
        key: BusinessType(key, t["label"], bool(t["revenue"]),
                          MappingProxyType({**global_dists,
                                            **{k: dist_from_spec(k, v) for k, v in t["parameters"].items()}}))
        for key, t in raw["types"].items()
    }
    sw = g["software_cost_by_tier"]
    return Config(int(g["months"]), int(g["mc_draws"]), int(g["seed"]), tuple(int(x) for x in g["tiers"]),
                  MappingProxyType({int(k): float(v) for k, v in sw["values"].items()}), str(sw["source"]),
                  float(g["experiment"]["mde_relative"]), float(g["experiment"]["alpha"]),
                  float(g["experiment"]["power"]), int(g["pre_launch"]["launch_month"]),
                  MappingProxyType(types))


def base_params(bt: BusinessType) -> Mapping[str, float]:
    return MappingProxyType({k: base_value(d) for k, d in bt.dists.items()})


def with_overrides(p: Mapping, **over) -> Mapping:
    return MappingProxyType({**p, **over})


def sample_params(bt: BusinessType, rng: np.random.Generator, n: int) -> Mapping[str, np.ndarray]:
    """Draw n joint samples (independent marginals, fixed order for reproducibility)."""
    return MappingProxyType({k: sample(bt.dists[k], rng, n) for k in sorted(bt.dists)})


# ---------------------------------------------------------------- simulation

@dataclass(frozen=True)
class Scenario:
    ai_native: bool = True      # AI-assisted production (cost + time saving + quality penalty)
    marketing_start: int = 1    # first month with marketing activity, cash and labour
    launch_month: int = 1       # first month customers can buy


@dataclass(frozen=True)
class Trajectory:
    """Monthly series, shape (months, *draws)."""
    visitors: np.ndarray
    audience_new: np.ndarray
    audience: np.ndarray
    customers_new: np.ndarray
    customers_active: np.ndarray
    contribution: np.ndarray
    cash: np.ndarray
    labour: np.ndarray
    ai_cost: np.ndarray
    content_units: np.ndarray


def monthly_inputs(p: Mapping, budget: float, software: float, scen: Scenario) -> dict:
    """Steady monthly allocation of cash and founder time (pure)."""
    a = lambda k: np.asarray(p[k], dtype=float)
    software = min(float(budget), software)
    content_hours = a("founder_hours_month") * a("content_hours_share")
    if scen.ai_native:
        full = a("ai_time_multiplier")
        units_full = content_hours / (a("hours_per_unit_manual") * full)
        need = a("ai_baseline_monthly") + units_full * a("ai_cost_per_unit")
        funded = need <= (budget - software)
        ai_cost = np.where(funded, need, 0.0)
        mult = 1.0 - (1.0 - full) * np.where(funded, 1.0, a("free_ai_fraction"))
        quality = 1.0 - a("ai_quality_penalty")
    else:
        ai_cost, mult, quality = np.zeros_like(content_hours), np.ones_like(content_hours), 1.0
    rest = np.maximum(budget - software - ai_cost, 0.0)
    alloc_sales = np.asarray(p.get("alloc_sales", 0.0), dtype=float)
    shares = np.stack(np.broadcast_arrays(a("alloc_paid"), a("alloc_creator"), a("alloc_freelance"), alloc_sales))
    shares = shares / np.maximum(shares.sum(axis=0), 1e-12)
    paid, creator, freelance, sales = (rest * shares[i] for i in range(4))
    units = (content_hours / (a("hours_per_unit_manual") * mult)
             + freelance / (a("freelance_per_word") * a("words_per_unit")))
    return dict(
        software=software, ai_cost=ai_cost, units=units, quality=quality,
        paid_visits=paid / a("cpc"),
        creator_visits=creator / a("creator_cost_per_1k") * 1000.0 * a("creator_follower_to_visit"),
        sales_hours=a("founder_hours_month") - content_hours + sales / a("sales_hour_cost"),
        labour=a("founder_hours_month") * a("founder_wage"),
    )


def simulate(p: Mapping, budget: float, software: float, months: int,
             scen: Scenario = Scenario()) -> Trajectory:
    """Run the monthly stock-flow model. Pure: returns new arrays, mutates nothing passed in."""
    a = lambda k: np.asarray(p[k], dtype=float)
    m = monthly_inputs(p, budget, software, scen)
    shape = np.broadcast(*(np.asarray(v) for v in p.values())).shape
    z = np.zeros(shape)
    churn, decay = a("churn_monthly") + z, a("audience_decay") + z
    m_stock = a("stock_conversion") + a("stock_paid_share") * churn
    hpc = a("hours_per_customer")
    hours_cap = np.where(hpc > 0, m["sales_hours"] / np.maximum(hpc, 1e-12), np.inf) + z
    capacity, delay = a("capacity") + z, int(np.max(a("sales_delay")))
    organic_unit = a("organic_yield") * m["quality"]
    evergreen = a("evergreen_yield") * m["quality"]

    def step(state: tuple, t: int) -> tuple:
        stock, aud, active, pipeline, reached = state
        on, sell = t >= scen.marketing_start, t >= scen.launch_month
        units = m["units"] * on + z
        e = a("content_returns_exponent")
        visitors = (m["paid_visits"] + m["creator_visits"] + units ** e * organic_unit) * on + stock ** e * evergreen
        saturation = np.maximum(1.0 - reached / a("market_size"), 0.0)
        a_new = (visitors * a("capture_rate") + aud * a("audience_referral")
                 + active * a("customer_referral")) * saturation
        raw = (a_new * a("new_audience_conversion") + aud * m_stock) * sell
        won = np.minimum(np.minimum(raw, hours_cap), np.maximum(capacity - active, 0.0))
        pipeline = pipeline + (won,)
        added = pipeline[-1 - delay] if len(pipeline) > delay else z
        active_next = active * (1.0 - churn) + added
        aud_next = np.maximum(aud * (1.0 - decay) + a_new - won, 0.0)
        revenue = active_next * a("price_monthly") + added * a("upfront_revenue")
        row = (visitors, a_new, aud_next, added, active_next, revenue * a("gross_margin"),
               (budget + z) * on, m["labour"] * on + z, m["ai_cost"] * on + z, units)
        return (stock + units, aud_next, active_next, pipeline, reached + a_new), row

    state, rows = (z, z, z, (), z), []
    for t in range(1, months + 1):
        state, row = step(state, t)
        rows.append(row)
    cols = tuple(np.stack(c) for c in zip(*rows))
    return Trajectory(*cols)


# ---------------------------------------------------------------- metrics

def first_month(cond: np.ndarray) -> np.ndarray:
    """1-based first month where cond holds; inf where it never does."""
    return np.where(cond.any(axis=0), cond.argmax(axis=0) + 1.0, np.inf)


def metrics(tr: Trajectory) -> Mapping[str, np.ndarray]:
    cc, ccash, clab = (np.cumsum(x, axis=0) for x in (tr.contribution, tr.cash, tr.labour))
    acquired = tr.customers_new.sum(axis=0)
    adopted = tr.audience_new.sum(axis=0)
    cash_pos = ccash[-1] > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        out = dict(
            cum_contribution=cc[-1], cum_cash=ccash[-1], cum_labour=clab[-1],
            net_cash=cc[-1] - ccash[-1], net_economic=cc[-1] - ccash[-1] - clab[-1],
            cash_payback_month=np.where(cash_pos, first_month((cc >= ccash) & (ccash > 0)), np.nan),
            economic_payback_month=first_month((cc >= ccash + clab) & (ccash + clab > 0)),
            cash_operating_breakeven_month=np.where(
                cash_pos, first_month((tr.contribution >= tr.cash) & (tr.cash > 0)), np.nan),
            economic_operating_breakeven_month=first_month(
                (tr.contribution >= tr.cash + tr.labour) & (tr.cash + tr.labour > 0)),
            customers_acquired=acquired, customers_active_end=tr.customers_active[-1],
            audience_end=tr.audience[-1], audience_acquired=adopted,
            monthly_contribution_end=tr.contribution[-1],
            cac_cash=np.where(acquired > 0, ccash[-1] / acquired, np.inf),
            cac_full=np.where(acquired > 0, (ccash[-1] + clab[-1]) / acquired, np.inf),
            cost_per_audience_full=np.where(adopted > 0, (ccash[-1] + clab[-1]) / adopted, np.inf),
            labour_exceeds_contribution=(clab[-1] > cc[-1]).astype(float),
            visitors_m6=tr.visitors[min(5, tr.visitors.shape[0] - 1)],
            audience_new_m6=tr.audience_new[min(5, tr.audience_new.shape[0] - 1)],
            ai_cost_share_of_cash=np.where(ccash[-1] > 0, tr.ai_cost.sum(axis=0) / ccash[-1], 0.0),
        )
    return MappingProxyType(out)


def marginal_cost_ratio(tr: Trajectory, early: int = 6, late: int = 36) -> np.ndarray:
    """Fully-loaded cost per newly captured audience member, month `late` / month `early`.
    < 1 means the marginal cost of audience acquisition fell (HY-ME-2026-002 framing)."""
    cost = tr.cash + tr.labour
    with np.errstate(divide="ignore", invalid="ignore"):
        c_e = cost[early - 1] / tr.audience_new[early - 1]
        c_l = cost[late - 1] / tr.audience_new[late - 1]
        return c_l / c_e
