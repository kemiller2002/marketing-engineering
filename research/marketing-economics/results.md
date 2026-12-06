# Results (model outputs)

> Every number on this page is a **model output** from `models/economics/` (seed 20261206,
> 10,000 Monte Carlo draws, 36-month horizon) under the inputs in
> [assumptions.md](assumptions.md). These are not observations, forecasts for any real
> organization, or validation of any hypothesis (AGENTS.md §1.5). Full tables:
> `models/economics/output/`.

## 1. Payback probability by tier and business model

Cells: P(cash payback within 36 months) / P(economic payback, i.e. including founder labour
at opportunity cost). Cash payback is undefined at $0. Open source has no revenue.

| type | $0 | $100 | $500 | $1,000 | $5,000 | $10,000 | $50,000 |
|---|---|---|---|---|---|---|---|
| consumer_app | n/a / 0% | 78% / 1% | 36% / 1% | 22% / 1% | 7% / 1% | 4% / 1% | 2% / 1% |
| consumer_dtc | n/a / 3% | 98% / 5% | 84% / 5% | 74% / 6% | 50% / 15% | 43% / 21% | 31% / 26% |
| subscription | n/a / 3% | 98% / 5% | 84% / 5% | 73% / 7% | 51% / 17% | 44% / 23% | 32% / 28% |
| research_publication | n/a / 0% | 78% / 1% | 28% / 1% | 13% / 0% | 1% / 0% | 0% / 0% | 0% / 0% |
| b2b_saas | n/a / 47% | 100% / 53% | 99% / 52% | 95% / 50% | 69% / 42% | 54% / 37% | 31% / 28% |
| professional_services | n/a / 97% | 100% / 97% | 100% / 98% | 100% / 98% | 99% / 84% | 74% / 42% | 0% / 0% |
| open_core | n/a / 21% | 99% / 27% | 89% / 27% | 77% / 25% | 40% / 21% | 28% / 17% | 13% / 11% |
| open_source | n/a | n/a | n/a | n/a | n/a | n/a | n/a |

## 2. 36-month net including founder labour (USD): median (p10 to p90)

For open source the outcome is **active adopters at month 36**.

| type | $0 | $100 | $500 | $1,000 | $5,000 | $10,000 | $50,000 |
|---|---|---|---|---|---|---|---|
| consumer_app | -113k (-183k to -61k) | -113k (-184k to -60k) | -122k (-194k to -69k) | -134k (-206k to -78k) | -231k (-312k to -136k) | -360k (-461k to -200k) | -1,456k (-1,753k to -811k) |
| consumer_dtc | -98k (-170k to -42k) | -95k (-169k to -32k) | -97k (-172k to -30k) | -99k (-175k to -25k) | -121k (-229k to 38k) | -154k (-319k to 117k) | -494k (-1,149k to 631k) |
| subscription | -99k (-168k to -41k) | -95k (-167k to -31k) | -97k (-170k to -27k) | -99k (-175k to -21k) | -120k (-232k to 59k) | -153k (-328k to 159k) | -511k (-1,207k to 780k) |
| research_publication | -113k (-184k to -63k) | -114k (-185k to -63k) | -125k (-197k to -74k) | -140k (-212k to -88k) | -260k (-335k to -194k) | -414k (-495k to -326k) | -1,710k (-1,853k to -1,434k) |
| b2b_saas | -8k (-106k to 184k) | 8k (-98k to 223k) | 4k (-107k to 233k) | -1k (-117k to 244k) | -39k (-210k to 333k) | -97k (-336k to 420k) | -624k (-1,379k to 989k) |
| professional_services | 255k (67k to 485k) | 270k (84k to 497k) | 266k (87k to 491k) | 258k (81k to 484k) | 143k (-39k to 370k) | -32k (-215k to 197k) | -1,470k (-1,653k to -1,239k) |
| open_core | -65k (-145k to 66k) | -56k (-141k to 104k) | -64k (-152k to 107k) | -74k (-165k to 109k) | -157k (-279k to 126k) | -264k (-430k to 131k) | -1,184k (-1,697k to 60k) |
| open_source (adopters) | 1,411 (416 to 5,002) | 1,827 (527 to 6,553) | 2,061 (617 to 7,233) | 2,337 (720 to 7,881) | 4,214 (1,449 to 13,223) | 6,160 (2,205 to 18,763) | 17,428 (6,716 to 47,900) |

## 3. Headline model outputs

1. **Founder time, not cash, is the binding cost at ≤ $1,000/month** (EV-EC-020, EV-EC-021).
   Base founder labour (40 h × $79.70 × 36 ≈ $115k) is 3–30× cumulative cash at these tiers.
   Cash payback looks easy at $100/month (78–100% of draws), but economic payback including
   labour is ≤ 7% for consumer, DTC, subscription and publication models.
2. **Paid acquisition does not rescue models whose paid unit economics are < 1**
   (EV-EC-022). At base inputs, paid LTV/CAC ≈ 0.27 (app), 0.21 (paid newsletter), 0.91 (DTC),
   0.97 (consumer subscription), 1.45 (B2B SaaS), 7.9 (services), 8.7 (open-core, weak inputs).
   Raising cash lowers median 36-month net for app and publication models monotonically; DTC
   and subscription models acquire upside tails (p90 > 0 from $5k) but medians stay negative.
3. **Models with high price per customer tolerate zero-cash starts**: B2B SaaS has ~50%
   economic payback at $0–1,000 (median net ≈ break-even, very wide range); founder-led
   services ~97% — but services are capacity-capped, so spend above ~$5k destroys value
   (EV-EC-027).
4. **Time to evidence is the hidden constraint on small budgets** (EV-EC-023). Detecting a 20%
   relative lift in first-purchase conversion at month-6 traffic takes 38–128 months (DTC),
   141–500 (app), > 700 (B2B, services, publications, open-core) at ≤ $1,000/month. Only
   top-funnel tests on high-baseline steps (install 35%, newsletter signup 25%) resolve in
   ~2–8 months. At $50,000/month bottom-funnel tests take ~1–4 months for consumer models but
   still 64–374 months for B2B/services.
5. **Open source**: adopters scale sub-linearly with cash (≈ 1.4k at $0 vs ≈ 17k at $50k;
   ~12× adopters for unbounded× cash), fully-loaded cost ≈ $50–66 per adopter acquired in the
   base case (EV-EC-029; very low confidence, almost all inputs assumed).

## 4. Dominant sensitivities (tornado, `output/tornado.md`; EV-EC-028)

| Model | $1,000/month top drivers | $10,000/month top drivers |
|---|---|---|
| consumer_app | founder hours, founder wage, install→paid conversion | install→paid conversion, founder hours, founder wage, price |
| consumer_dtc | founder hours, founder wage, capture rate, organic yield | capture rate, first-purchase conversion, CPC, first-order value |
| subscription | founder hours, founder wage, capture rate, price | price, capture rate, conversion, CPC |
| research_publication | founder hours, founder wage, paid share, price | founder hours, founder wage, paid share, price |
| b2b_saas | price (ACV), organic yield, content-returns exponent, founder wage | price, content-returns exponent, organic yield, capture rate |
| professional_services | price, gross margin, founder hours, founder wage | price, gross margin, founder wage |
| open_core | founder hours, founder wage, capture rate, price | capture rate, price, paid share |
| open_source (adopters) | capture rate, content-returns exponent, evergreen yield | content-returns exponent, capture rate, evergreen yield |

Unsourced inputs (organic yield, evergreen yield, content-returns exponent) are top-four
drivers in B2B SaaS, DTC and open-source models — the results are least trustworthy there.

## 5. Hypothesis assessments (model-based only; for the synthesis function)

| Hypothesis | Model reading | Evidence | Suggested effect |
|---|---|---|---|
| HY-ME-2026-004 (AI-native lower cost) | Under assumed 0.3–0.9 time multiplier, AI-native beats traditional in 72–94% of draws at $0–1k; compute ≤ 2.6% of cash; advantage vanishes if AI content loses > ~21–39% of organic yield; little or no advantage when paid spend or delivery capacity dominates. Cash cost of compute is negligible (EV-EC-006); the hypothesis therefore turns entirely on labour saved vs quality lost, which the model cannot measure. | EV-EC-006, EV-EC-024, EV-EC-020 | Qualifies; no change in status. Defines the falsification threshold: a measured quality/trust penalty > ~20–40% of organic yield would erase the advantage. |
| HY-ME-2026-008 (small-org advantage via experimentation) | Small budgets cannot run statistically meaningful bottom-funnel experiments in reasonable time (years to decades for 20% lifts); only large-effect or top-funnel tests are feasible. Small orgs' modelled advantages come from low cash burn and high-ACV/niche models, not experimentation velocity. | EV-EC-023, EV-EC-021, EV-EC-022, EV-EC-027 | Qualifies (leans against the experimentation mechanism at ≤ $1k/month); not a test against incumbents. |
| HY-ME-2026-002 (distribution compounds) | Marginal audience cost falls in 96–100% of draws at ≤ $1k only because referral/evergreen mechanisms are assumed; switching them off gives 0%; with saturation at $10k the fall occurs in 45–97% of draws. The model shows *what compounding would require*, not that it exists. | EV-EC-025, EV-EC-022 | Qualifies; measurement need: evergreen yield per unit and referral coefficient. |
| HY-ME-2026-003 (pre-product audience) | Six months of pre-launch marketing yields more customers at month 36 in ≥ 94% of draws for most models, but better 36-month net in only 0–55% (consumer ≤ 16%), because pre-launch audience decays and pre-launch founder time is costly. Discovery value of early audiences is not modelled. | EV-EC-026 | Qualifies: the "reduces acquisition cost" half is not supported under these assumptions; the "launch risk" half is outside the model. |

## 6. Comparison against retrieved benchmarks (sanity checks, not validation)

- B2B SaaS modelled paid CAC at base ($22k for $6k ACV → ~45-month payback at 78% margin) is
  slower than the ~20-month median payback reported for established private SaaS companies
  (SRC-EC-021) — consistent with zero-base firms lacking brand/organic demand, but also with
  our inputs being pessimistic.
- Consumer-app paid CAC ≈ $156 vs RevenueCat median D60 revenue per install of $0.34
  (SRC-EC-001) implies ≈ $3 CPI would need > 10 months of median RPI growth to recoup — the
  model's negative app economics are directionally consistent with that benchmark.
