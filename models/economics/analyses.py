"""Analyses built on econ_model: base case, tornado, Monte Carlo, failure conditions,
hypothesis scenarios. All functions are pure and return tuples of plain dicts; the RNG
is created from an explicit seed and passed down. Outputs are model outputs only.
"""
from __future__ import annotations

import math
from typing import Mapping, Sequence

import numpy as np

from econ_model import (BusinessType, Config, Scenario, base_params, marginal_cost_ratio,
                        metrics, sample_params, simulate, tornado_values, with_overrides)
from power import detectable_lift, months_to_evidence

QS = (0.10, 0.50, 0.90)


def software(cfg: Config, tier: int) -> float:
    return cfg.software_cost.get(tier, 0.0)


def run_metrics(cfg: Config, p: Mapping, tier: int, scen: Scenario = Scenario()) -> Mapping:
    return metrics(simulate(p, tier, software(cfg, tier), cfg.months, scen))


def scalar(x) -> float:
    return float(np.asarray(x))


def evidence_tests(cfg: Config, p: Mapping, m: Mapping) -> dict:
    """Months to detect a cfg.mde_relative lift at month-6 traffic, two funnel stages."""
    top_p, top_units = scalar(p["capture_rate"]), scalar(m["visitors_m6"])
    bottom_p = scalar(p["new_audience_conversion"]) or scalar(p["stock_paid_share"])
    bottom_units = scalar(m["audience_new_m6"])
    f = lambda base, units: months_to_evidence(base, units, cfg.mde_relative, cfg.alpha, cfg.power)
    return dict(top_baseline=top_p, top_units_per_month=top_units, top_months=f(top_p, top_units),
                bottom_baseline=bottom_p, bottom_units_per_month=bottom_units,
                bottom_months=f(bottom_p, bottom_units) if bottom_p > 0 else math.inf,
                top_lift_detectable_3mo=detectable_lift(top_p, top_units, 3, cfg.alpha, cfg.power),
                bottom_lift_detectable_3mo=(detectable_lift(bottom_p, bottom_units, 3, cfg.alpha, cfg.power)
                                            if bottom_p > 0 else math.inf))


# ---------------------------------------------------------------- (a) base case

BASE_FIELDS = ("cum_contribution", "cum_cash", "cum_labour", "net_cash", "net_economic",
               "cash_payback_month", "economic_payback_month", "cash_operating_breakeven_month",
               "economic_operating_breakeven_month", "customers_acquired", "customers_active_end",
               "audience_end", "monthly_contribution_end", "cac_cash", "cac_full",
               "cost_per_audience_full", "labour_exceeds_contribution", "ai_cost_share_of_cash")


def base_case(cfg: Config) -> tuple[dict, ...]:
    def row(bt: BusinessType, tier: int) -> dict:
        p = base_params(bt)
        m = run_metrics(cfg, p, tier)
        return {"type": bt.key, "tier": tier, **{k: scalar(m[k]) for k in BASE_FIELDS},
                **evidence_tests(cfg, p, m)}
    return tuple(row(bt, t) for bt in cfg.types.values() for t in cfg.tiers)


# ---------------------------------------------------------------- (b) tornado

def outcome_metric(bt: BusinessType) -> str:
    return "net_economic" if bt.revenue else "audience_end"


def tornado(cfg: Config, tiers: Sequence[int]) -> tuple[dict, ...]:
    def rows(bt: BusinessType, tier: int):
        base = base_params(bt)
        key = outcome_metric(bt)
        b = scalar(run_metrics(cfg, base, tier)[key])
        for name, d in bt.dists.items():
            if not d.varies:
                continue
            lo_v, hi_v = tornado_values(d)
            lo = scalar(run_metrics(cfg, with_overrides(base, **{name: lo_v}), tier)[key])
            hi = scalar(run_metrics(cfg, with_overrides(base, **{name: hi_v}), tier)[key])
            yield dict(type=bt.key, tier=tier, metric=key, parameter=name, low_value=lo_v,
                       high_value=hi_v, base=b, at_low=lo, at_high=hi, swing=abs(hi - lo),
                       source=d.source)
    out = [r for bt in cfg.types.values() for t in tiers for r in rows(bt, t)]
    return tuple(sorted(out, key=lambda r: (r["type"], r["tier"], -r["swing"])))


# ---------------------------------------------------------------- (c) Monte Carlo

def type_rngs(cfg: Config) -> Mapping[str, np.random.Generator]:
    seeds = np.random.SeedSequence(cfg.seed).spawn(len(cfg.types))
    return {k: np.random.default_rng(s) for k, s in zip(sorted(cfg.types), seeds)}


def draws(cfg: Config) -> Mapping[str, Mapping[str, np.ndarray]]:
    rngs = type_rngs(cfg)
    return {k: sample_params(cfg.types[k], rngs[k], cfg.mc_draws) for k in sorted(cfg.types)}


def nan_inf(x: np.ndarray) -> np.ndarray:
    """Map 'not applicable' (nan) to 'never' (inf) without touching existing infs."""
    return np.where(np.isnan(x), np.inf, x)


def q(x: np.ndarray) -> tuple[float, ...]:
    return tuple(float(v) for v in np.quantile(x, QS, method="nearest"))


MC_FIELDS = ("net_economic", "net_cash", "cum_contribution", "customers_active_end", "audience_end",
             "cac_full", "cash_payback_month", "economic_payback_month")


def monte_carlo(cfg: Config, samples: Mapping) -> tuple[dict, ...]:
    def row(key: str, tier: int) -> dict:
        m = run_metrics(cfg, samples[key], tier)
        cp = nan_inf(m["cash_payback_month"])
        rev, na = cfg.types[key].revenue, float("nan")
        r = {"type": key, "tier": tier, "draws": cfg.mc_draws,
             "p_cash_payback_36": float(np.mean(np.isfinite(cp))) if tier > 0 and rev else na,
             "p_economic_payback_36": float(np.mean(np.isfinite(m["economic_payback_month"]))) if rev else na,
             "p_labour_exceeds_contribution": float(np.mean(m["labour_exceeds_contribution"])) if rev else na,
             "p_net_economic_positive": float(np.mean(m["net_economic"] > 0))}
        for f in MC_FIELDS:
            x = nan_inf(m[f]) if "month" in f else m[f]
            r.update({f"{f}_p10": q(x)[0], f"{f}_p50": q(x)[1], f"{f}_p90": q(x)[2]})
        return r
    return tuple(row(k, t) for k in sorted(cfg.types) for t in cfg.tiers)


# ---------------------------------------------------------------- (d) failure conditions

def failure_regions(cfg: Config, samples: Mapping, tiers: Sequence[int]) -> tuple[dict, ...]:
    """For each varying input: P(success) in its bottom vs top tercile of draws.
    Success = cash payback within horizon (revenue types, tier>0) or economic payback ($0)."""
    def rows(key: str, tier: int):
        bt = cfg.types[key]
        if not bt.revenue:
            return
        m = run_metrics(cfg, samples[key], tier)
        target = m["economic_payback_month"] if tier == 0 else nan_inf(m["cash_payback_month"])
        ok = np.isfinite(target)
        for name, d in bt.dists.items():
            if not d.varies:
                continue
            x = samples[key][name]
            lo_cut, hi_cut = np.quantile(x, [1 / 3, 2 / 3])
            p_lo, p_hi = float(ok[x <= lo_cut].mean()), float(ok[x >= hi_cut].mean())
            yield dict(type=key, tier=tier, success="economic_payback" if tier == 0 else "cash_payback",
                       parameter=name, p_success_overall=float(ok.mean()), p_success_low_tercile=p_lo,
                       p_success_high_tercile=p_hi, gap=abs(p_hi - p_lo),
                       low_tercile_max=float(lo_cut), high_tercile_min=float(hi_cut))
    out = [r for k in sorted(cfg.types) for t in tiers for r in rows(k, t)]
    return tuple(sorted(out, key=lambda r: (r["type"], r["tier"], -r["gap"])))


def payback_grid(cfg: Config, tier: int, n: int = 7) -> tuple[dict, ...]:
    """Deterministic churn x conversion grid (others at base): cash payback month."""
    def conv_key(bt: BusinessType) -> str:
        return "stock_paid_share" if bt.dists["stock_paid_share"].varies else "new_audience_conversion"

    def rows(bt: BusinessType):
        ck = conv_key(bt)
        cd, vd = bt.dists["churn_monthly"], bt.dists[ck]
        base = base_params(bt)
        for churn in np.linspace(cd.low, cd.high, n):
            for conv in np.linspace(vd.low, vd.high, n):
                m = run_metrics(cfg, with_overrides(base, churn_monthly=churn, **{ck: conv}), tier)
                yield dict(type=bt.key, tier=tier, churn_monthly=float(churn), conversion_param=ck,
                           conversion=float(conv), cash_payback_month=scalar(m["cash_payback_month"]),
                           economic_payback_month=scalar(m["economic_payback_month"]))
    return tuple(r for bt in cfg.types.values() if bt.revenue for r in rows(bt))


# ---------------------------------------------------------------- hypothesis scenarios

def bisect_penalty(f, lo=0.0, hi=0.99, k=40) -> float:
    """Largest AI quality penalty at which f(penalty) >= 0 (f decreasing); nan if none / inf if all."""
    if f(lo) < 0:
        return float("nan")
    if f(hi) >= 0:
        return float("inf")
    def go(a, b, k):
        if k == 0:
            return a
        mid = (a + b) / 2
        return go(mid, b, k - 1) if f(mid) >= 0 else go(a, mid, k - 1)
    return go(lo, hi, k)


def hy004_ai_vs_traditional(cfg: Config, samples: Mapping, tiers: Sequence[int]) -> tuple[dict, ...]:
    def row(key: str, tier: int) -> dict:
        bt = cfg.types[key]
        metric = outcome_metric(bt)
        base = base_params(bt)
        trad = Scenario(ai_native=False)
        ai_b, tr_b = run_metrics(cfg, base, tier), run_metrics(cfg, base, tier, trad)
        gap = lambda pen: scalar(run_metrics(cfg, with_overrides(base, ai_quality_penalty=pen), tier)[metric]) \
            - scalar(tr_b[metric])
        ai_mc, tr_mc = run_metrics(cfg, samples[key], tier), run_metrics(cfg, samples[key], tier, trad)
        return dict(type=key, tier=tier, metric=metric,
                    ai_base=scalar(ai_b[metric]), traditional_base=scalar(tr_b[metric]),
                    ai_cost_per_audience=scalar(ai_b["cost_per_audience_full"]),
                    traditional_cost_per_audience=scalar(tr_b["cost_per_audience_full"]),
                    ai_cac_full=scalar(ai_b["cac_full"]), traditional_cac_full=scalar(tr_b["cac_full"]),
                    ai_compute_share_of_cash=scalar(ai_b["ai_cost_share_of_cash"]),
                    breakeven_quality_penalty=bisect_penalty(lambda x: gap(x)),
                    p_ai_better_mc=float(np.mean(ai_mc[metric] > tr_mc[metric])))
    return tuple(row(k, t) for k in sorted(cfg.types) for t in tiers)


COMPOUNDING_OFF = dict(audience_referral=0.0, customer_referral=0.0, evergreen_yield=0.0)


def hy002_compounding(cfg: Config, samples: Mapping, tiers: Sequence[int]) -> tuple[dict, ...]:
    def row(key: str, tier: int) -> dict:
        bt = cfg.types[key]
        base = base_params(bt)
        sim = lambda p: simulate(p, tier, software(cfg, tier), cfg.months)
        mc = marginal_cost_ratio(sim(samples[key]))
        off = with_overrides(samples[key], **{k: np.zeros(cfg.mc_draws) for k in COMPOUNDING_OFF})
        return dict(type=key, tier=tier,
                    ratio_base=scalar(marginal_cost_ratio(sim(base))),
                    ratio_base_no_compounding=scalar(marginal_cost_ratio(sim(with_overrides(base, **COMPOUNDING_OFF)))),
                    ratio_p10=q(mc)[0], ratio_p50=q(mc)[1], ratio_p90=q(mc)[2],
                    p_ratio_below_1=float(np.mean(mc < 1.0)),
                    p_ratio_below_1_no_compounding=float(np.mean(marginal_cost_ratio(sim(off)) < 1.0)))
    return tuple(row(k, t) for k in sorted(cfg.types) for t in tiers)


def hy003_pre_launch(cfg: Config, samples: Mapping, tiers: Sequence[int]) -> tuple[dict, ...]:
    L = cfg.launch_month
    early, late = Scenario(marketing_start=1, launch_month=L), Scenario(marketing_start=L, launch_month=L)

    def row(key: str, tier: int) -> dict:
        bt = cfg.types[key]
        base = base_params(bt)
        eb, lb = run_metrics(cfg, base, tier, early), run_metrics(cfg, base, tier, late)
        em, lm = run_metrics(cfg, samples[key], tier, early), run_metrics(cfg, samples[key], tier, late)
        return dict(type=key, tier=tier, launch_month=L,
                    early_net_economic=scalar(eb["net_economic"]), late_net_economic=scalar(lb["net_economic"]),
                    early_customers_end=scalar(eb["customers_active_end"]),
                    late_customers_end=scalar(lb["customers_active_end"]),
                    early_audience_end=scalar(eb["audience_end"]), late_audience_end=scalar(lb["audience_end"]),
                    early_economic_payback=scalar(eb["economic_payback_month"]),
                    late_economic_payback=scalar(lb["economic_payback_month"]),
                    p_early_better_net_economic=float(np.mean(em["net_economic"] > lm["net_economic"])),
                    p_early_more_customers=float(np.mean(em["customers_active_end"] > lm["customers_active_end"])))
    return tuple(row(k, t) for k in sorted(cfg.types) for t in tiers)


# ---------------------------------------------------------------- paid-channel unit economics

def paid_unit_economics(cfg: Config) -> tuple[dict, ...]:
    """Closed-form paid-channel CAC vs contribution LTV at base and at the tornado bounds
    most favourable / least favourable to the business (one draw of each, not a CI)."""
    def calc(p: Mapping) -> tuple[float, float]:
        conv = p["new_audience_conversion"] + p["stock_paid_share"] * (p["capture_rate"] > 0)
        cac = p["cpc"] / (p["capture_rate"] * conv) if conv > 0 else math.inf
        ltv = (p["price_monthly"] / p["churn_monthly"] + p["upfront_revenue"]) * p["gross_margin"] \
            if p["churn_monthly"] > 0 else 0.0
        return cac, ltv

    def row(bt: BusinessType) -> dict:
        base = base_params(bt)
        good = {k: (d.low if k in ("cpc", "churn_monthly") else d.high) for k, d in bt.dists.items()}
        bad = {k: (d.high if k in ("cpc", "churn_monthly") else d.low) for k, d in bt.dists.items()}
        (c0, l0), (c1, l1), (c2, l2) = calc(base), calc(good), calc(bad)
        return dict(type=bt.key, paid_cac_base=c0, ltv_base=l0, ltv_to_cac_base=l0 / c0,
                    paid_cac_optimistic=c1, ltv_optimistic=l1, ltv_to_cac_optimistic=l1 / c1,
                    paid_cac_pessimistic=c2, ltv_pessimistic=l2, ltv_to_cac_pessimistic=l2 / c2)
    return tuple(row(bt) for bt in cfg.types.values() if bt.revenue)
