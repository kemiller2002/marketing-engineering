# Marketing-economics models (Workstream G / EC)

Scenario models for an organization building marketing capability from zero, across seven
monthly cash tiers ($0, $100, $500, $1,000, $5,000, $10,000, $50,000) and eight business
models. **Everything produced here is model output under stated assumptions. It is not an
observation, a forecast for any real company, or real-world validation** (AGENTS.md §1.5).

## How to run

```bash
python3 models/economics/run.py          # ~12 s; writes models/economics/output/
python3 models/economics/test_model.py   # self-checks (power formula vs simulation, purity, determinism)
```

Requires Python 3 with `numpy` and `pyyaml` only. Seed and draw count live in
`parameters.yaml` (`seed: 20261206`, `mc_draws: 10000`); outputs are byte-for-byte
reproducible.

## Files

| File | Role |
|---|---|
| `parameters.yaml` | Every input with distribution, base value and `source` (SRC-EC ID or `assumption`) |
| `econ_model.py` | Frozen dataclasses for inputs; pure, vectorized 36-month stock-flow simulation; metrics |
| `power.py` | Two-proportion power / time-to-evidence calculator (+ simulation check) |
| `analyses.py` | Base case, tornado, Monte Carlo, failure regions, payback grids, hypothesis scenarios, paid unit economics |
| `run.py` | The only I/O: reads YAML, writes CSV/Markdown |
| `output/` | `base_case`, `monte_carlo_summary`, `tornado`, `failure_conditions` (+ `failure_regions.csv`, `payback_grid.csv`), `hypothesis_scenarios` (+ `hy00*.csv`), `paid_unit_economics`, `assumption_table.md` |

## Model structure (per month, t = 1..36)

1. **Cash** B is spent every month: software (tier table) → AI compute (if fundable) → the
   remainder split by business-type shares into paid media, creator sponsorship, freelance
   content and (B2B/open-core) bought sales hours.
2. **Founder labour**: H hours/month valued at wage w, reported separately from cash.
   60% of hours make content; the rest sell/onboard (caps deals when `hours_per_customer` > 0).
3. **Content units** = founder hours / (hours per unit × AI multiplier) + freelance units.
   AI-native mode cuts hours per unit, costs `ai_cost_per_unit`, and reduces organic yield by
   `ai_quality_penalty`. At $0, AI is unfunded and only `free_ai_fraction` of the saving applies.
4. **Visitors** = paid clicks (spend / CPC) + creator visits + organic (units^e × yield) +
   evergreen (published stock^e × yield). e = `content_returns_exponent` (diminishing returns).
5. **Audience** (owned: list, free users, leads, adopters) grows by visitors × capture rate +
   referrals (audience and customers), × market saturation (1 − reached / market size), and
   decays monthly.
6. **Customers** = new audience × first conversion + audience stock × stock conversion
   (publications/open-core: steady-state paid share × churn), limited by sales hours and
   delivery capacity, recognized after `sales_delay` months; churn monthly.
7. **Contribution** = (active × price + new × first-order value) × gross margin.

Break-even definitions: *cash payback* = first month cumulative contribution ≥ cumulative cash
(n/a at $0); *economic payback* adds cumulative founder labour; *operating* versions compare
single months. Failure = no payback within 36 months, or cumulative founder labour >
cumulative contribution.

**Time to evidence**: months for a 50/50 test to detect a 20% relative lift (α = 0.05
two-sided, power 0.8) using month-6 eligible units, at two stages: top funnel (visitors →
audience, baseline = capture rate) and bottom funnel (new audience → paying, baseline = first
conversion or paid share). The normal-approximation formula is checked against binomial
simulation in `test_model.py` (simulated power 0.80 ± 0.02).

## Assumption table

The full generated table (all ~30 inputs × 8 business types, with ranges and sources) is
`output/assumption_table.md`. Key inputs:

| Input | Base | Range | Source |
|---|---|---|---|
| Founder hours on marketing | 40 h/mo | 20–80 | assumption |
| Founder opportunity cost | $79.70/h | $30–120 | SRC-EC-017 (BLS median); range assumption |
| Hours per content unit, no AI | 4 | 2–8 | assumption |
| AI time multiplier | 0.5 | 0.3–0.9 | assumption (no source found) |
| AI compute per unit | $0.50 | $0.05–3 | assumption informed by SRC-EC-004 list prices |
| AI quality penalty on organic yield | 5% | 0–25% | assumption |
| Freelance $/word | $0.15 | $0.05–0.40 | SRC-EC-010, SRC-EC-011 |
| Content-returns exponent | 0.8 | 0.5–1.0 | assumption |
| Creator $ per 1k followers per post | $10 | $2–40 | assumption informed by SRC-EC-009 |
| Meta CPC (consumer types) | $1.09 | $0.70–1.92 | SRC-EC-008, SRC-EC-027 |
| B2B CPC | $9.39 | $5.26–11.02 | SRC-EC-002, SRC-EC-006 |
| App install → paid (D35) | 2.0% | 1.0–10.7% | SRC-EC-001 |
| App price | $8/mo | $5–15 | SRC-EC-001 |
| B2B visitor → lead | 1.4% | 0.7–2.2% | SRC-EC-007 |
| B2B lead → customer | 3% | 1.5–5% | SRC-EC-007 (stage products) |
| B2B monthly churn | 1.2% | 0.7–4% | assumption informed by SRC-EC-022, SRC-EC-014 |
| Newsletter paid share of free list | 0.62% | 0.3–2.85% | SRC-EC-018, SRC-EC-003 |
| Newsletter price / churn | $10 / 8% | $7–27 / 5–13.3% | SRC-EC-018, SRC-EC-020 |
| Consumer subscription churn | 6.8% | 4–12% | SRC-EC-014 |
| Audience (list) decay | 2%/mo | 1.2–3% | assumption informed by SRC-EC-016 |
| Organic yield, evergreen yield, referral rates, market size, capture rates for DTC/services/OSS | — | lognormal/triangular | **assumption** (no benchmark retrieved) |

## Limitations

- **Not validation.** Many decisive inputs (organic yield, evergreen yield, referral rates,
  AI time saving and quality penalty, market size, capacity) have no retrieved source.
- **Vendor benchmarks are biased samples**: RevenueCat, beehiiv, Metadata.io, First Page Sage,
  Recurly, Mailchimp report on their own customers (survivorship, self-selection, tool users).
  Several were seen only via search summaries (`verification: partially-verified`).
- **Independent marginals**: Monte Carlo draws inputs independently; real inputs correlate
  (e.g. price and conversion, CPC and conversion), which would widen or narrow tails.
- **Base case uses modes**; right-skewed triangulars (e.g. B2B price $200/500/2,000) make
  the base case more pessimistic than the Monte Carlo median.
- **Fixed allocation shares** and constant monthly budgets; no optimization, learning,
  creative fatigue, CPC rising with spend, seasonality, discounting or taxes.
- **Founder labour is counted entirely as marketing cost.** For research publications and
  open source, much of that time also produces the product, so economic outcomes are
  understated for those models.
- **Professional services** values marketing time but not founder delivery time; capacity is a
  hard cap of 6 clients.
- **Open-source** outcome is adopters only (no value per adopter); open-core conversion
  inputs rest on a single low-quality source (SRC-EC-023).
- **Power calculator** assumes fixed-horizon frequentist tests on independent units;
  sequential or Bayesian designs, CUPED, or pooled priors change numbers but not orders of
  magnitude.
