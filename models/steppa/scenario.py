#!/usr/bin/env python3
"""Steppa case economics: an explicitly labelled SCENARIO model.

STATUS: MODEL OUTPUT, NOT EVIDENCE (AGENTS.md 1.4-1.5). Every range below is either an
anchor taken from a public source (cited by SRC id) or an ASSUMPTION with a stated reason.
Nothing here is an estimate of Steppa's actual financials; the model shows which
quantities the public evidence constrains, which it does not, and how conclusions about
"pre-existing audience access" move with assumptions that no public data identifies.

Structure (cumulative, launch 2025-12-08 to ~2026-12-06):

  stake_volume      = paid_out / (1 - legacy_share * legacy_take)
  entries           = finished_entries / completion_rate
  avg_stake         = stake_volume / entries                 (derived; checked vs screenshots)
  payers            = entries / entries_per_payer             (checked: payers <= players)
  fee_revenue       = upfront_entries * (fee_flat + fee_pct * avg_stake) * (1 - pro_waiver)
                      + legacy_share * stake_volume * legacy_take
  pro_net_revenue   = pro_gross * (1 - apple_cut)
  variable_cost     = processing * gross_charges + promo_cost_per_payer * payers
                      + creator_spend + paid_ads
  network_value     = network_posts * views_per_post / 1000 * network_cpm   (imputed, non-cash)
  from_zero_cost    = network_value * no_relationship_markup  (cost to buy the same reach)
  network_share_of_acquisition = network_value / (network_value + creator_spend + paid_ads
                                                    + promo_cost_per_payer * payers)

Pure functions, immutable inputs, fixed seed. Python stdlib only.
Run:  python3 models/steppa/scenario.py   -> prints report; with --write also writes
      models/steppa/output.md
"""
from __future__ import annotations

import random
import sys
from dataclasses import dataclass, fields
from pathlib import Path
from statistics import quantiles
from types import MappingProxyType
from typing import Callable, Mapping, Sequence

SEED = 20261206
DRAWS = 20_000


@dataclass(frozen=True)
class Range:
    low: float
    high: float
    basis: str  # "anchor: SRC-..." or "assumption: ..."


# ---------------------------------------------------------------- parameter ranges
RANGES: Mapping[str, Range] = MappingProxyType({
    # anchors from public sources (self-reported unless stated)
    "players": Range(215_000, 250_000, "anchor: SRC-BC-203 215k+ players signed up; SRC-BC-210 250K+ downloads"),
    "paid_out": Range(5.4e6, 6.0e6, "anchor: SRC-BC-203 '$5.4M+ paid out'; upper bound assumption"),
    "finished_entries": Range(85_000, 95_000, "anchor: SRC-BC-203 '85k+ challenges finished', ASSUMED to mean completed player-entries (ambiguous)"),
    "completion_rate": Range(0.55, 0.90, "anchor+assumption: Big Spenders screenshot 903/1017=0.89 (EV-BC-211); lower bound assumed"),
    "legacy_share": Range(0.15, 0.45, "assumption: share of stake volume settled under legacy model (pre 2026-06-18, SRC-BC-208)"),
    "legacy_take": Range(0.05, 0.15, "anchor: SRC-BC-208 legacy platform fee curve 5%-15% of pool"),
    "fee_flat": Range(0.50, 0.99, "anchor: SRC-BC-205 $0.50 (Oct 2026); SRC-BC-204 $0.99 (Dec 2026)"),
    "fee_pct": Range(0.04, 0.05, "anchor: SRC-BC-205 4%; SRC-BC-204 5%"),
    "pro_waiver": Range(0.00, 0.30, "assumption: share of up-front entries by Pro subscribers (fee waived, SRC-BC-208)"),
    "pro_gross": Range(0.3e6, 1.0e6, "anchor+assumption: SRC-BC-206 tracker ~US$90K/month (Sep 2026) store revenue; cumulative ramp assumed"),
    "apple_cut": Range(0.15, 0.30, "assumption: App Store commission tier unknown"),
    "processing": Range(0.03, 0.06, "assumption: card processing + payout costs on gross charges (Whop/PayPal/Mercury rates not retrieved)"),
    "entries_per_payer": Range(2.0, 8.0, "assumption: no retention data published"),
    "promo_cost_per_payer": Range(3.0, 12.0, "anchor+assumption: SRC-BC-208 starter tasks $0.50-$3, free entry up to $15; redemption unknown"),
    "creator_spend": Range(10_000, 150_000, "anchor+assumption: SRC-BC-217 $489 budget; SRC-BC-218 $5K+ on Trybe; Post Rewards spend unknown"),
    "paid_ads": Range(0, 500_000, "assumption: no ad-library data retrieved; SRC-BC-218 implies some ad use of UGC"),
    "network_posts": Range(20, 150, "assumption: number of BrainCandy owned/partner placements for Steppa unknown"),
    "views_per_post": Range(2e5, 2e6, "anchor+assumption: SRC-BC-213 one partner-style post ~1.6M views"),
    "network_cpm": Range(2.0, 10.0, "assumption: market CPM-equivalent for meme-page placements (BrainCandy prices per 1K views, rate not retrieved)"),
    "no_relationship_markup": Range(1.0, 2.0, "assumption: premium a newcomer pays without existing page relationships"),
})


def draw(rng: random.Random, ranges: Mapping[str, Range]) -> Mapping[str, float]:
    """One uniform draw per parameter (uniform = maximal ignorance within the range)."""
    return MappingProxyType({k: rng.uniform(r.low, r.high) for k, r in sorted(ranges.items())})


@dataclass(frozen=True)
class Outcome:
    stake_volume: float
    entries: float
    avg_stake: float
    payers: float
    payer_share_of_players: float
    fee_revenue: float
    pro_net_revenue: float
    net_revenue: float
    variable_cost: float
    contribution_cash: float
    network_value: float
    contribution_after_network_value: float
    from_zero_extra_cost: float
    cash_acquisition_cost_per_payer: float
    full_acquisition_cost_per_payer: float
    revenue_per_payer: float
    network_share_of_acquisition: float


def evaluate(p: Mapping[str, float]) -> Outcome:
    stake_volume = p["paid_out"] / (1 - p["legacy_share"] * p["legacy_take"])
    entries = p["finished_entries"] / p["completion_rate"]
    avg_stake = stake_volume / entries
    payers = entries / p["entries_per_payer"]
    upfront_entries = entries * (1 - p["legacy_share"])
    fee_revenue = (upfront_entries * (p["fee_flat"] + p["fee_pct"] * avg_stake) * (1 - p["pro_waiver"])
                   + p["legacy_share"] * stake_volume * p["legacy_take"])
    pro_net = p["pro_gross"] * (1 - p["apple_cut"])
    net_revenue = fee_revenue + pro_net
    gross_charges = stake_volume + fee_revenue
    promo = p["promo_cost_per_payer"] * payers
    cash_acq = promo + p["creator_spend"] + p["paid_ads"]
    variable_cost = p["processing"] * gross_charges + cash_acq
    network_value = p["network_posts"] * p["views_per_post"] / 1000 * p["network_cpm"]
    return Outcome(
        stake_volume=stake_volume,
        entries=entries,
        avg_stake=avg_stake,
        payers=payers,
        payer_share_of_players=payers / p["players"],
        fee_revenue=fee_revenue,
        pro_net_revenue=pro_net,
        net_revenue=net_revenue,
        variable_cost=variable_cost,
        contribution_cash=net_revenue - variable_cost,
        network_value=network_value,
        contribution_after_network_value=net_revenue - variable_cost - network_value,
        from_zero_extra_cost=network_value * p["no_relationship_markup"],
        cash_acquisition_cost_per_payer=cash_acq / payers,
        full_acquisition_cost_per_payer=(cash_acq + network_value) / payers,
        revenue_per_payer=net_revenue / payers,
        network_share_of_acquisition=network_value / (network_value + cash_acq),
    )


def simulate(seed: int, n: int, ranges: Mapping[str, Range]) -> tuple[tuple[Mapping[str, float], Outcome], ...]:
    rng = random.Random(seed)
    return tuple((p, evaluate(p)) for p in (draw(rng, ranges) for _ in range(n)))


def pct(values: Sequence[float]) -> tuple[float, float, float]:
    q = quantiles(values, n=20)
    return q[0], q[9], q[18]  # p5, p50, p95


def share(pred: Callable[[Outcome], bool], runs) -> float:
    return sum(1 for _, o in runs if pred(o)) / len(runs)


def conditional(runs, key: str, lo: float, hi: float, metric: Callable[[Outcome], float]) -> tuple[float, float, float]:
    return pct(tuple(metric(o) for p, o in runs if lo <= p[key] <= hi))


def money(x: float) -> str:
    return f"${x/1e6:,.2f}M" if abs(x) >= 1e6 else f"${x/1e3:,.0f}K" if abs(x) >= 1e3 else f"${x:,.2f}"


def report(runs) -> str:
    rows = (
        ("Stake volume (derived)", "stake_volume", money),
        ("Entries (derived)", "entries", lambda x: f"{x:,.0f}"),
        ("Average stake (derived)", "avg_stake", money),
        ("Paying users", "payers", lambda x: f"{x:,.0f}"),
        ("Payers / signed-up players", "payer_share_of_players", lambda x: f"{x:.0%}"),
        ("Entry-fee revenue", "fee_revenue", money),
        ("Pro subscription net revenue", "pro_net_revenue", money),
        ("Net revenue", "net_revenue", money),
        ("Variable + cash acquisition cost", "variable_cost", money),
        ("Contribution (cash basis)", "contribution_cash", money),
        ("Imputed network value (non-cash)", "network_value", money),
        ("Contribution after imputed network value", "contribution_after_network_value", money),
        ("Extra cost to buy same reach from zero", "from_zero_extra_cost", money),
        ("Cash acquisition cost per payer", "cash_acquisition_cost_per_payer", money),
        ("Acquisition cost per payer incl. network value", "full_acquisition_cost_per_payer", money),
        ("Net revenue per payer", "revenue_per_payer", money),
        ("Network share of acquisition inputs", "network_share_of_acquisition", lambda x: f"{x:.0%}"),
    )
    lines = ["# Steppa scenario model output", "",
             "**MODEL OUTPUT - NOT EVIDENCE.** Generated by `models/steppa/scenario.py` "
             f"(seed {SEED}, {len(runs):,} uniform draws). Ranges and their basis are listed below; "
             "most are assumptions. Do not cite these numbers as estimates of Steppa's actual results.", "",
             "## Outputs (p5 / p50 / p95)", "", "| Quantity | p5 | p50 | p95 |", "|---|---|---|---|"]
    for label, attr, fmt in rows:
        lo, mid, hi = pct(tuple(getattr(o, attr) for _, o in runs))
        lines.append(f"| {label} | {fmt(lo)} | {fmt(mid)} | {fmt(hi)} |")
    infeasible = share(lambda o: o.payer_share_of_players > 1, runs)
    lines += ["", "## Consistency checks", "",
              f"- Draws where implied payers exceed signed-up players (infeasible): {infeasible:.1%}.",
              f"- Draws with derived average stake outside the $10-$500 range allowed by the Terms: "
              f"{share(lambda o: not 10 <= o.avg_stake <= 500, runs):.1%}.",
              f"- Draws with positive cash contribution: {share(lambda o: o.contribution_cash > 0, runs):.0%}; "
              f"positive after imputed network value: {share(lambda o: o.contribution_after_network_value > 0, runs):.0%}.",
              "", "## Sensitivity: what drives the 'network dependence' answer", ""]
    for key, bands in (("paid_ads", ((0, 50_000), (450_000, 500_000))),
                       ("network_posts", ((20, 40), (130, 150))),
                       ("network_cpm", ((2, 3), (9, 10)))):
        for lo, hi in bands:
            a, b, c = conditional(runs, key, lo, hi, lambda o: o.network_share_of_acquisition)
            lines.append(f"- {key} in [{lo:,}, {hi:,}]: network share of acquisition inputs p5/p50/p95 = {a:.0%} / {b:.0%} / {c:.0%}")
    for key, bands in (("paid_ads", ((0, 50_000), (450_000, 500_000))), ("pro_gross", ((3e5, 4e5), (9e5, 1e6)))):
        for lo, hi in bands:
            a, b, c = conditional(runs, key, lo, hi, lambda o: o.contribution_after_network_value)
            lines.append(f"- {key} in [{lo:,.0f}, {hi:,.0f}]: contribution after network value p5/p50/p95 = {money(a)} / {money(b)} / {money(c)}")
    lines += ["", "## Parameter ranges", "", "| Parameter | Low | High | Basis |", "|---|---|---|---|"]
    lines += [f"| {k} | {r.low:,} | {r.high:,} | {r.basis} |" for k, r in sorted(RANGES.items())]
    lines += ["", "Excluded (no basis for any range): fixed costs (salaries, engineering, legal/compliance), "
              "fraud losses, chargebacks, taxes, sponsor revenue, Solo Goal (Me vs Me) revenue, retention curves, "
              "and incrementality of any channel."]
    return "\n".join(lines) + "\n"


def main(argv: Sequence[str]) -> int:
    text = report(simulate(SEED, DRAWS, RANGES))
    print(text)
    if "--write" in argv:
        Path(__file__).with_name("output.md").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
