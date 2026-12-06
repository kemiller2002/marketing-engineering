# Failure conditions (model outputs)

> Model outputs from `models/economics/` under the assumptions in
> [assumptions.md](assumptions.md); not observations. Full detail:
> `models/economics/output/failure_conditions.md`, `failure_regions.csv`, `payback_grid.csv`.

Failure definitions (36-month horizon):

- **F1 — no cash payback**: cumulative contribution never reaches cumulative cash spend.
- **F2 — no economic payback**: as F1, but founder labour (hours × opportunity wage) is added
  to cost.
- **F3 — founder time cost exceeds contribution**: cumulative valued founder labour >
  cumulative contribution margin.

## 1. Failure probability (10,000 draws)

Cells: P(F1) / P(F2) / P(F3). F1 is undefined at $0; open source has no revenue (its outcome is
adopters, see results.md).

| type | $0 | $100 | $1,000 | $10,000 | $50,000 |
|---|---|---|---|---|---|
| consumer_app | n/a / 100% / 100% | 22% / 99% / 99% | 78% / 99% / 98% | 96% / 99% / 50% | 98% / 99% / 5% |
| consumer_dtc | n/a / 97% / 97% | 2% / 95% / 95% | 26% / 94% / 87% | 57% / 79% / 4% | 69% / 74% / 0% |
| subscription | n/a / 97% / 97% | 2% / 95% / 95% | 27% / 93% / 86% | 56% / 77% / 6% | 68% / 72% / 0% |
| research_publication | n/a / 100% / 100% | 22% / 99% / 99% | 87% / 100% / 99% | 100% / 100% / 80% | 100% / 100% / 24% |
| b2b_saas | n/a / 53% / 53% | 0% / 47% / 45% | 5% / 50% / 37% | 46% / 63% / 7% | 69% / 72% / 0% |
| professional_services | n/a / 3% / 3% | 0% / 3% / 2% | 0% / 2% / 1% | 26% / 58% / 0% | 100% / 100% / 0% |
| open_core | n/a / 79% / 79% | 1% / 73% / 72% | 23% / 75% / 65% | 72% / 83% / 27% | 87% / 89% / 3% |

Pattern: F3 (founder time) dominates at low tiers; F1 (cash) dominates at high tiers. Between
them there is no tier at which consumer-app or research-publication models avoid both.

## 2. Parameter regions associated with failure

From Monte Carlo terciles (`failure_regions.csv`): success probability in the bottom vs top
third of each input's draws, holding the joint distribution of everything else.

| Model @ tier | Success measure (overall) | Inputs whose low/high third moves success most |
|---|---|---|
| consumer_app @ $1k | cash payback (22%) | install→paid conversion 4% → 46% (bottom third: < 3.2%); organic yield 11% → 40%; price 13% → 32%; churn 31% → 15% (top third: churn > 19%/mo) |
| consumer_app @ $10k | cash payback (4%) | install→paid 0% → 12%; nearly all draws fail |
| consumer_dtc @ $10k | cash payback (43%) | capture rate 18% → 68%; first-purchase conversion 23% → 63%; CPC 57% → 30% |
| subscription @ $10k | cash payback (44%) | price 20% → 68%; capture rate 20% → 68%; CPC 59% → 30% |
| research_publication @ $1k | cash payback (13%) | organic yield 4% → 27%; paid share 5% → 23%; price 5% → 22% |
| b2b_saas @ $0 | economic payback (47%) | ACV price 21% → 71% (bottom third: ARPA < $660/mo); organic yield 26% → 71%; evergreen yield 32% → 64%; founder wage 60% → 35% |
| b2b_saas @ $10k | cash payback (54%) | price 20% → 86%; organic yield 39% → 72%; capture rate 41% → 66% |
| professional_services @ $10k | cash payback (74%) | price 31% → 100% (bottom third: retainer < $4.9k/mo); gross margin 57% → 87% |
| open_core @ $10k | cash payback (28%) | price 11% → 46%; organic yield 15% → 46%; capture rate 15% → 43% |

## 3. Deterministic boundaries (other inputs at base, $1,000/month)

- **Consumer app**: cash payback within 36 months requires install→paid conversion ≥ ~5.9%
  at 8% monthly churn, ≥ ~9% at 15% churn, ≥ ~10.7% at 19% churn; none at churn ≥ ~23%.
  The retrieved median (2.0%, SRC-EC-001) lies inside the failure region; only hard-paywall-like
  conversion (median 10.7%) escapes it.
- **Research publication**: no combination of paid share (0.3–2.85%) and churn (5–13.3%) pays
  back cash within 36 months at base organic reach — failure is driven by audience size, not
  conversion; the free list would need to be several times larger.
- **B2B SaaS**: every churn × conversion combination in range pays back cash in 15–27 months;
  failure instead comes from ACV and organic reach (section 2) and from founder labour (F2/F3).
- **Professional services**: never cash-fails below $5k; fails with certainty at $50k because
  6-client delivery capacity caps revenue.

## 4. Structural failure modes the model encodes

1. **Labour subsidy illusion**: cash payback at $0–500 is achieved by unpaid founder time; F2/F3
   reveal it. Applies to every revenue model except services and (partly) B2B.
2. **Scaling a sub-1 LTV/CAC channel**: raising cash raises losses (consumer app, publication).
3. **Capacity ceiling**: spend beyond delivery capacity (services) or sales capacity (B2B with
   no bought sales hours) is waste.
4. **Saturation**: at $10k+, captured audience growth slows as reach approaches assumed market
   size, removing the compounding effect (EV-EC-025).
5. **Evidence starvation**: at ≤ $1k, bottom-funnel experiments cannot detect plausible lifts
   within the horizon (EV-EC-023), so optimization toward the escape regions above cannot be
   driven by A/B testing alone.

## 5. Caveats

Boundaries are conditional on unsourced inputs (organic yield, evergreen yield, referral,
market size, AI parameters). Treat them as hypotheses about *which measurements matter*,
not as thresholds to plan against.
