#!/usr/bin/env python3
"""Run all EC economics analyses and write models/economics/output/.

    python3 models/economics/run.py            # from the repository root

I/O lives only here (read YAML, write CSV/Markdown); everything else is pure.
Outputs are MODEL OUTPUTS under stated assumptions, not observations.
"""
from __future__ import annotations

import csv
import io
import math
import sys
import time
from pathlib import Path
from typing import Iterable, Mapping, Sequence

import yaml

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True  # keep the repository free of __pycache__
sys.path.insert(0, str(HERE))

from analyses import (base_case, draws, failure_regions, hy002_compounding, hy003_pre_launch,  # noqa: E402
                      hy004_ai_vs_traditional, monte_carlo, paid_unit_economics, payback_grid, tornado)
from econ_model import config_from_dict  # noqa: E402

OUT = HERE / "output"
HEADER = ("> Model output (scenario simulation) from `models/economics/`. Not an observation and "
          "not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.\n\n")


# ---------------------------------------------------------------- formatting (pure)

def fmt(v) -> str:
    if isinstance(v, float):
        if math.isnan(v):
            return "n/a"
        if math.isinf(v):
            return ">36" if v > 0 else "-inf"
        return f"{v:,.0f}" if abs(v) >= 100 else (f"{v:.3g}" if v != 0 else "0")
    return str(v)


def csv_text(rows: Sequence[Mapping]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows({k: (round(v, 6) if isinstance(v, float) and math.isfinite(v) else v) for k, v in r.items()}
                for r in rows)
    return buf.getvalue()


def md_table(rows: Iterable[Mapping], cols: Sequence[str], headers: Sequence[str] | None = None) -> str:
    rows = tuple(rows)
    head = "| " + " | ".join(headers or cols) + " |\n|" + "---|" * len(cols) + "\n"
    return head + "".join("| " + " | ".join(fmt(r[c]) for c in cols) + " |\n" for r in rows)


def pct(v: float) -> str:
    return "n/a" if v != v else f"{100 * v:.0f}%"


# ---------------------------------------------------------------- report sections (pure)

def base_md(rows) -> str:
    cols = ("type", "tier", "cum_contribution", "cum_cash", "cum_labour", "net_economic",
            "cash_payback_month", "economic_payback_month", "customers_active_end", "audience_end",
            "cac_full", "top_months", "bottom_months")
    hdr = ("type", "cash/mo", "36-mo contribution", "36-mo cash", "36-mo founder labour", "net incl. labour",
           "cash payback mo", "economic payback mo", "paying customers m36", "audience m36",
           "CAC incl. labour", "months to evidence (top funnel)", "months to evidence (bottom funnel)")
    return ("# Base case (deterministic, all inputs at mode/median)\n\n" + HEADER
            + "Cash payback = first month cumulative contribution >= cumulative cash. Economic payback adds "
              "founder labour at opportunity cost. `>36` = not within horizon. Months to evidence: time to "
              "detect a 20% relative lift (alpha 0.05 two-sided, power 0.8) at month-6 traffic.\n\n"
            + md_table(rows, cols, hdr))


def mc_md(rows) -> str:
    def r2(r):
        return dict(type=r["type"], tier=r["tier"], pc=pct(r["p_cash_payback_36"]),
                    pe=pct(r["p_economic_payback_36"]), pl=pct(r["p_labour_exceeds_contribution"]),
                    net=f"{fmt(r['net_economic_p10'])} / {fmt(r['net_economic_p50'])} / {fmt(r['net_economic_p90'])}",
                    cust=f"{fmt(r['customers_active_end_p10'])} / {fmt(r['customers_active_end_p50'])} / {fmt(r['customers_active_end_p90'])}",
                    aud=f"{fmt(r['audience_end_p10'])} / {fmt(r['audience_end_p50'])} / {fmt(r['audience_end_p90'])}",
                    cpm=f"{fmt(r['cash_payback_month_p10'])} / {fmt(r['cash_payback_month_p50'])} / {fmt(r['cash_payback_month_p90'])}")
    return ("# Monte Carlo summary\n\n" + HEADER
            + f"{rows[0]['draws']:,} joint draws per business type (independent marginals, fixed seed); the "
              "same draws are reused across tiers. Cells show p10 / p50 / p90.\n\n"
            + md_table(map(r2, rows), ("type", "tier", "pc", "pe", "pl", "cpm", "net", "cust", "aud"),
                       ("type", "cash/mo", "P(cash payback<=36)", "P(economic payback<=36)",
                        "P(labour > contribution)", "cash payback month", "net incl. labour (USD)",
                        "paying customers m36", "audience m36")))


def tornado_md(rows, top: int = 6) -> str:
    groups = {}
    for r in rows:
        groups.setdefault((r["type"], r["tier"]), []).append(r)
    parts = [f"## {t} @ ${tier:,}/mo (metric: {g[0]['metric']}, base {fmt(g[0]['base'])})\n\n"
             + md_table(g[:top], ("parameter", "low_value", "high_value", "at_low", "at_high", "swing", "source"))
             for (t, tier), g in groups.items()]
    return "# One-way sensitivity (tornado)\n\n" + HEADER + "\n".join(parts)


def failure_md(mc_rows, regions, grid) -> str:
    fail = md_table(({"type": r["type"], "tier": r["tier"],
                      "nc": pct(1 - r["p_cash_payback_36"]),
                      "ne": pct(1 - r["p_economic_payback_36"]),
                      "lab": pct(r["p_labour_exceeds_contribution"])} for r in mc_rows),
                    ("type", "tier", "nc", "ne", "lab"),
                    ("type", "cash/mo", "P(no cash payback in 36 mo)", "P(no economic payback in 36 mo)",
                     "P(founder labour cost > contribution)"))
    groups = {}
    for r in regions:
        groups.setdefault((r["type"], r["tier"]), []).append(r)
    reg = "\n".join(
        f"### {t} @ ${tier:,}/mo — success = {g[0]['success']} (overall {pct(g[0]['p_success_overall'])})\n\n"
        + md_table(({**x, "lo": pct(x["p_success_low_tercile"]), "hi": pct(x["p_success_high_tercile"])}
                    for x in g[:5]),
                   ("parameter", "low_tercile_max", "lo", "high_tercile_min", "hi"),
                   ("parameter", "bottom-tercile upper bound", "P(success) bottom tercile",
                    "top-tercile lower bound", "P(success) top tercile"))
        for (t, tier), g in groups.items())
    gg = {}
    for r in grid:
        gg.setdefault((r["type"], r["tier"]), []).append(r)
    grids = []
    for (t, tier), g in gg.items():
        convs = sorted({r["conversion"] for r in g})
        churns = sorted({r["churn_monthly"] for r in g})
        cell = {(r["churn_monthly"], r["conversion"]): r["cash_payback_month"] for r in g}
        head = f"| churn \\ {g[0]['conversion_param']} | " + " | ".join(f"{c:.3g}" for c in convs) + " |\n"
        head += "|---|" + "---|" * len(convs) + "\n"
        body = "".join(f"| {ch:.3g} | " + " | ".join(fmt(cell[(ch, c)]) for c in convs) + " |\n" for ch in churns)
        grids.append(f"### {t} @ ${tier:,}/mo — cash payback month\n\n" + head + body)
    return ("# Failure conditions\n\n" + HEADER
            + "## Probability of failure by tier\n\n" + fail
            + "\n## Parameter regions (Monte Carlo terciles)\n\nInputs with the largest gap in success "
              "probability between their bottom and top thirds of draws.\n\n" + reg
            + "\n## Deterministic churn x conversion grids (other inputs at base)\n\n" + "\n".join(grids))


def hyp_md(h4, h2, h3, base) -> str:
    s4 = md_table(h4, ("type", "tier", "metric", "ai_base", "traditional_base", "ai_cost_per_audience",
                       "traditional_cost_per_audience", "ai_compute_share_of_cash",
                       "breakeven_quality_penalty", "p_ai_better_mc"),
                  ("type", "cash/mo", "metric", "AI-native", "traditional", "AI cost/audience",
                   "trad. cost/audience", "AI compute share of cash", "break-even quality penalty",
                   "P(AI better) MC"))
    s2 = md_table(h2, ("type", "tier", "ratio_base", "ratio_base_no_compounding", "ratio_p10", "ratio_p50",
                       "ratio_p90", "p_ratio_below_1", "p_ratio_below_1_no_compounding"),
                  ("type", "cash/mo", "ratio base", "ratio base, compounding off", "p10", "p50", "p90",
                   "P(ratio<1)", "P(ratio<1), compounding off"))
    s3 = md_table(h3, ("type", "tier", "early_net_economic", "late_net_economic", "early_customers_end",
                       "late_customers_end", "early_economic_payback", "late_economic_payback",
                       "p_early_better_net_economic", "p_early_more_customers"),
                  ("type", "cash/mo", "net (marketing from m1)", "net (marketing from launch)",
                   "customers m36 early", "customers m36 late", "econ payback early", "econ payback late",
                   "P(early better net)", "P(early more customers)"))
    s8 = md_table(base, ("type", "tier", "top_baseline", "top_units_per_month", "top_months",
                         "top_lift_detectable_3mo", "bottom_baseline", "bottom_units_per_month",
                         "bottom_months", "bottom_lift_detectable_3mo"),
                  ("type", "cash/mo", "top baseline rate", "visitors/mo (m6)", "months to detect +20% (top)",
                   "relative lift detectable in 3 mo (top)", "bottom baseline rate", "new audience/mo (m6)",
                   "months to detect +20% (bottom)", "relative lift detectable in 3 mo (bottom)"))
    return ("# Hypothesis scenarios\n\n" + HEADER
            + "## HY-ME-2026-004 — AI-native vs traditional production\n\nSame budget and founder hours; "
              "traditional = no AI time saving, no AI cost, no quality penalty. Break-even quality penalty = "
              "the organic-yield reduction at which AI-native and traditional outcomes are equal (`>36` "
              "printed as inf means AI-native stays ahead even at 99% penalty).\n\n" + s4
            + "\n## HY-ME-2026-002 — Does marginal audience cost fall?\n\nRatio = fully-loaded cost per newly "
              "captured audience member in month 36 / month 6. < 1 means it fell. 'Compounding off' sets "
              "audience referral, customer referral and evergreen yield to zero — showing the result is "
              "produced by those assumed mechanisms.\n\n" + s2
            + "\n## HY-ME-2026-003 — Pre-launch audience building\n\nProduct sellable from month "
              f"{h3[0]['launch_month']}. Early = marketing (cash + labour) from month 1; late = marketing "
              "starts at launch. 36-month horizon for both.\n\n" + s3
            + "\n## HY-ME-2026-008 — Experiment velocity by budget (time to evidence)\n\n" + s8)


def assumptions_md(cfg) -> str:
    def val(d):
        if d.kind == "fixed":
            return fmt(d.mode), "fixed"
        if d.kind == "lognormal":
            return fmt(d.mode), f"lognormal sigma {d.sigma:g} (p10 {fmt(d.low)}, p90 {fmt(d.high)})"
        return fmt(d.mode), f"triangular {fmt(d.low)} - {fmt(d.high)}"
    glob = next(iter(cfg.types.values())).dists
    gnames = [k for k in glob if all(k in bt.dists and bt.dists[k] == glob[k] for bt in cfg.types.values())
              and k not in {n for bt in cfg.types.values() for n in bt.dists if n in ("price_monthly",)}]
    def rows(names, dists):
        return [{"parameter": n, "value": val(dists[n])[0], "range": val(dists[n])[1],
                 "source": dists[n].source.replace("|", "/"), "note": dists[n].note} for n in names]
    parts = ["# Assumption table (generated from parameters.yaml)\n\n" + HEADER
             + "`source` is a SRC-EC ID from `data/sources/ec.yaml` or 'assumption'. Value = base case "
               "(triangular mode / lognormal median).\n\n## Global\n\n"
             + md_table(rows(gnames, glob), ("parameter", "value", "range", "source", "note"))
             + f"\n| software_cost_by_tier | {dict(cfg.software_cost)} | fixed | {cfg.software_source} | |\n"]
    for bt in cfg.types.values():
        names = [k for k in bt.dists if k not in gnames]
        parts.append(f"\n## {bt.key} — {bt.label}\n\n"
                     + md_table(rows(names, bt.dists), ("parameter", "value", "range", "source", "note")))
    return "".join(parts)


# ---------------------------------------------------------------- main (edge)

def main() -> int:
    t0 = time.time()
    cfg = config_from_dict(yaml.safe_load((HERE / "parameters.yaml").read_text(encoding="utf-8")))
    OUT.mkdir(exist_ok=True)
    samples = draws(cfg)
    key_tiers = (1000, 10000)
    base = base_case(cfg)
    mc = monte_carlo(cfg, samples)
    tor = tornado(cfg, key_tiers)
    reg = failure_regions(cfg, samples, (0,) + key_tiers)
    grid = payback_grid(cfg, 1000)
    h4 = hy004_ai_vs_traditional(cfg, samples, (0, 1000, 10000))
    h2 = hy002_compounding(cfg, samples, (0, 1000, 10000))
    h3 = hy003_pre_launch(cfg, samples, (0, 1000, 10000))
    ue = paid_unit_economics(cfg)
    files = {
        "assumption_table.md": assumptions_md(cfg),
        "paid_unit_economics.csv": csv_text(ue),
        "paid_unit_economics.md": ("# Paid-channel unit economics (closed form)\n\n" + HEADER
            + "CAC = CPC / (capture rate x conversion). LTV = (price / churn + first-order value) x gross margin, "
              "undiscounted, no horizon cap. 'Optimistic'/'pessimistic' put every input at its favourable / "
              "unfavourable bound simultaneously — an extreme envelope, not a confidence interval. For "
              "stock-converting types (publication, open-core) the steady-state paid share is used as conversion.\n\n"
            + md_table(ue, tuple(ue[0].keys()))),
        "base_case.csv": csv_text(base), "base_case.md": base_md(base),
        "monte_carlo_summary.csv": csv_text(mc), "monte_carlo_summary.md": mc_md(mc),
        "tornado.csv": csv_text(tor), "tornado.md": tornado_md(tor),
        "failure_regions.csv": csv_text(reg), "payback_grid.csv": csv_text(grid),
        "failure_conditions.md": failure_md(mc, reg, grid),
        "hy004_ai_vs_traditional.csv": csv_text(h4), "hy002_compounding.csv": csv_text(h2),
        "hy003_pre_launch.csv": csv_text(h3), "hypothesis_scenarios.md": hyp_md(h4, h2, h3, base),
    }
    for name, text in files.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"wrote {len(files)} files to {OUT.relative_to(HERE.parent.parent)} in {time.time() - t0:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
