# Small-sample and incomplete-data methods

Status: proposed methodology, 2026-12-06. All numbers below are **model outputs**
from [`models/measurement/scenarios.py`](../../models/measurement/scenarios.py)
(hypothetical inputs, seeded); see `scenarios_output.txt` there.

## 1. The power problem is the central fact

| Scenario (hypothetical) | Detectable effect at 80% power, α=0.05 | Source |
|---|---|---|
| 5,000-subscriber list, 80/20 holdout, 2% 8-week purchase rate | +1.39pp absolute (≈ +70% relative) | EV-CM-024 |
| Same, to detect 2.0% → 2.5% (+25% relative) | 13,807 per arm needed | EV-CM-024 |
| Creative arm with ~$150 (≈15k impressions, 150 clicks), 4 arms, Bonferroni | CTR: +0.37pp on 1%; landing conversion: +11pp on 10% | EV-CM-025 |
| B2B: 100 vs 100 accounts, 4% 90-day meeting rate | +7.8pp | scenarios |
| Partner placement, 6 organic signups/day, 28-day baseline vs 7-day window | rate ratio ≥ 1.51 | scenarios |

Large-advertiser experiments already face ROI intervals > 100pp wide (EV-CM-002). A
small organization should therefore assume that **most single tests will be
inconclusive on commercial outcomes** and design for that.

Consequences:

1. **Screen for large effects only.** Set MDEs at the effect size that would change the
   decision (often 30-100% relative), and accept that smaller true effects are invisible.
2. **Beware winners from underpowered tests.** At 18% power a "significant" result
   overstates the true effect ~2.4x (Type M; EV-CM-010). Shrink before acting
   (section 4) and re-test before generalizing (HY-ME-2026-005).
3. **Use variance reduction** — CUPED with pre-period behaviour (EV-CM-019), paired or
   blocked randomization (e.g. by signup cohort), and outcome trimming pre-registered.
4. **Prefer owned-channel randomization**, where n is the whole list and cost is ~0.

## 2. Sequential testing without peeking bias

Checking a fixed-horizon test repeatedly and stopping at the first p < 0.05 inflates
false positives to ~14% with 5 looks and ~25% with 20 looks (EV-CM-009 [M]).
Approved options:

| Option | Use when | Notes |
|---|---|---|
| **Group-sequential, Lan-DeMets O'Brien-Fleming-type spending** (EV-CM-027) | Planned number of looks (e.g. weekly) | 4 equal looks: |Z| ≥ 3.92, 2.78, 2.30, 2.04. Early stops only for very large effects. |
| **mSPRT / always-valid p-values** (EV-CM-008; `always_valid_pvalues`) | Continuous monitoring, unknown horizon | Valid at any stopping time; costs power at a fixed n. Choose mixing variance τ² ≈ squared plausible effect. |
| **Confidence sequences** (SRC-CM-010) | Need intervals, not only tests | Time-uniform coverage. |
| **Bayesian monitoring with pre-registered decision thresholds** | Decision-focused tests (Test & Roll style) | Not Type-I controlled; control comes from the loss function and a maximum n. State that plainly. |

Futility stopping is always allowed (stopping for futility does not inflate Type I
error); it must be pre-registered (e.g. stop if P(lift > MDE) < 10% at ≥ 50% information).

## 3. Decision-theoretic sizing

- **Test & Roll** (Feit & Berman; EV-CM-007): per-arm
  n* = sqrt(N/4·(s/σ)² + (3/4·(s/σ)²)²) − 3/4·(s/σ)², with population N, response SD s,
  prior SD of arm means σ. Example: N=5,000, s=$15, σ=$0.50 → n* ≈ 583/arm vs 13,807
  for the hypothesis test above (EV-CM-024). It optimizes *which variant to deploy*, not
  *knowledge*; use it for deployment choices, not for claims in the evidence register.
- **Value of information:** with incremental annual value θ ~ N(μ, sd²), EVPI =
  μΦ(μ/sd) + sd·φ(μ/sd) − max(μ, 0). Example: per-subscriber 8-week margin ~N($0.10,
  $0.30) on 5,000 subscribers → EVPI ≈ $2.5k/yr; a test with SE $0.45 has EVSI ≈ $0.9k
  (EV-CM-024). **Cash + labor cost of a test must be below EVSI**, otherwise decide on
  priors and move on.
- **Lean portfolios:** if idea quality is fat-tailed, run many cheap tests rather than
  a few big ones (EV-CM-011).

## 4. Sequential Bayesian updating and partial pooling

- **Conjugate updating** (`beta_posterior`, `normal_update`): carry each experiment's
  posterior forward as the next prior for the same question. Priors must be written down
  before the first test and include a sceptical component (centred on zero lift).
- **Partial pooling across experiments** (`empirical_bayes_shrink`, DerSimonian-Laird):
  estimates from related tests (e.g. subject lines across issues, hooks across
  products) are shrunk toward their mean in proportion to their noise. Demo: lifts
  (0.30, −0.05, 0.12, 0.45, 0.02) with SEs (0.20, 0.15, 0.10, 0.25, 0.12) pool to
  μ≈0.10, τ≈0.05, and the 0.45 "winner" shrinks to ≈0.12. With < 5 experiments τ is
  poorly identified — report it and prefer a weakly informative hierarchical prior.
- **Pooling is also the test of knowledge transfer** (HY-ME-2026-005): large τ across
  contexts means patterns do not transfer.

## 5. Incomplete data

| Problem | Method |
|---|---|
| Unknown source for many conversions | Report "unknown" as its own category; never redistribute it proportionally |
| Opens unreliable (privacy proxies) | Use clicks, replies or downstream actions as engagement; treat opens as attention only |
| Late-arriving outcomes (purchases after window) | Pre-register the window; report a sensitivity analysis with a longer window |
| Attrition / unsubscribes in arms | Intention-to-treat on assigned population; never analyse only remaining subscribers |
| Missing covariates | Do not impute the outcome; CUPED only with complete pre-period data |
| Few units for DiD/synthetic control | Placebo-in-time and placebo-in-space tests; report pre-period fit; treat as rung 5-6 |

## 6. Integrating qualitative evidence

Qualitative evidence (replies, interviews, HDYHAU text, sales-call notes) is used to
(1) generate hypotheses and priors, (2) explain mechanisms behind measured effects, and
(3) detect harms metrics miss (confusion, distrust). It **never** substitutes for a
measured outcome in a SCALE decision. Practical rules:

- Code qualitative data with a pre-defined codebook by a reviewer blind to arm.
- Record disconfirming quotes with the same care as confirming ones.
- Convert recurring themes into explicit priors (e.g. "expect deposit conversion < 3%")
  that the next experiment can falsify.

## 7. Minimum detectable effect planning checklist

1. Baseline rate/mean and its source (observed or assumed — label it).
2. Decision-relevant effect: the smallest effect that changes the action.
3. Achievable n within the time box and budget.
4. Compute MDE at that n. If MDE ≫ decision-relevant effect: redesign (owned channel,
   longer time box, variance reduction, pooled programme) or skip and decide on priors.
5. Record MDE in the protocol; report it with every null result.
