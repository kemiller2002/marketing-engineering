# Marketing economics (Workstream G / EC)

Research question: **RQ-EC-01** — What are the economics of building marketing capability
from zero at different budget levels and business types? Also feeds RQ-04 and RQ-08.

Status (2026-12-06): first model pass complete. **All results are model outputs under
stated assumptions; none is an observation or real-world validation.**

## Contents

| File | What it holds |
|---|---|
| [assumptions.md](assumptions.md) | Benchmark ranges retrieved, how they map to model inputs, what is pure assumption, source-quality caveats |
| [results.md](results.md) | Model outputs per tier × business type, sensitivities, hypothesis assessments |
| [failure-conditions.md](failure-conditions.md) | Parameter regions where break-even does not occur within 36 months or founder time exceeds contribution |
| [`models/economics/`](../../models/economics/README.md) | Code, `parameters.yaml`, generated outputs, how to run |

Records: sources `SRC-EC-001`…`SRC-EC-027` in `data/sources/ec.yaml`; evidence
`EV-EC-001`…`EV-EC-012` (source-reported claims / inference) and `EV-EC-020`…`EV-EC-029`
(model outputs) in `data/evidence/ec.yaml`.

## Scope

- Tiers (monthly cash, founder labour valued separately): $0, $100, $500, $1,000, $5,000,
  $10,000, $50,000.
- Business models: consumer subscription app, DTC physical product, B2B SaaS (sales-assisted),
  founder-led professional services, consumer subscription/membership, research publication
  (free newsletter + paid tier), open-source initiative (adoption outcome), commercial
  open-core.
- Cost lines: founder labour (opportunity cost), AI compute, freelance content, software,
  paid distribution, creator sponsorship, bought sales capacity.
- Outcome lines: visitors, owned audience, customers, retention, contribution margin, cash and
  economic payback, time to statistically meaningful evidence.

## Method notes

Deterministic base case (modes/medians), one-way tornado at $1k and $10k, 10,000-draw Monte
Carlo (seed 20261206, triangular/lognormal inputs; same draws across tiers), tercile analysis
of failure regions, churn × conversion grids, and three hypothesis-specific scenario
comparisons (AI-native vs traditional; marginal audience cost over time with and without
compounding mechanisms; marketing before vs at product launch). Runtime ~12 s.

## Biggest gaps

1. No retrieved benchmark for organic content yield, evergreen traffic per published unit,
   referral coefficients or market size — these drive several top-five sensitivities.
2. No retrieved measurement of AI time savings or AI-content quality/trust penalties in
   marketing production (central to HY-ME-2026-004).
3. No authoritative open-source adoption or open-core conversion benchmark.
4. Several benchmark pages (WordStream, Hinge, EFA, AppsFlyer, KeyBanc, Benchmarkit) were seen
   only via search summaries; web-search budget was exhausted before primary retrieval.
