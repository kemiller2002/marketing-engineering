# Distribution asset valuation framework

Status: framework and model (inference + model output), 2026-12-06. Answers RQ-DE-01
provisionally. Nothing here is empirical validation (AGENTS.md section 1.5).

Two layers: a **scorecard** for comparing heterogeneous assets quickly, and a **PV model** for
assets with enough data to estimate parameters. The scorecard is a screening device; the PV
model is the decision device. Both are implemented in
[`models/distribution/valuation.py`](../../models/distribution/valuation.py).

## 1. Scorecard (11 dimensions)

Score each dimension 1-5 where **5 is always better for the owner** (so "platform
dependency 5" means *low* dependency). Default weights are equal; change weights per business,
and record the reason.

| Dimension | What 5 means | How to estimate | Main evidence |
|---|---|---|---|
| Acquisition cost | Low cost per relevant contact acquired | Spend / net new reachable contacts, by source | gap |
| Maintenance cost | Low cost per period to keep the asset usable | Content, moderation, tooling, hygiene costs | gap |
| Audience relevance | Audience matches the product's buyers | Share of audience in ICP; conversion on relevant offers | gap |
| Portability | Relationship survives a gatekeeper change | Share of audience reachable off-platform (contacts held with consent) | EV-DE-019 |
| Trust | Audience believes and acts on messages | Reply/forward rates, complaint rates, survey trust | EV-DE-012 |
| Conversion potential | High conversion per reached offer | Holdout-measured conversion, not attributed | EV-DE-010 (method) |
| Engagement durability | Low decay and fatigue churn | Cohort retention curves; churn vs send frequency | EV-DE-003, EV-DE-005 |
| Revenue potential | High margin per conversion and multiple monetization paths | Contribution margin; sponsorship/paid tiers | EV-DE-014 |
| Platform dependency | Little exposure to unilateral reach changes | Share of reach mediated by one ranking system | EV-DE-001, EV-DE-002, EV-DE-008 |
| Regulatory exposure | Low exposure to consent, disclosure or platform-legality rules | Jurisdiction map; consent scope | EV-DE-009, EV-PM-005 |
| Transferability | Can be used for other products without dilution or consent breach | Adjacency + consent scope per target product | EV-PM-005, EV-PM-006 |

Rules: score with evidence or mark `unknown`; never average an `unknown` as 3. Scores for
platform dependency and regulatory exposure should be capped at 2 for any asset whose reach
depends on a single ranking system or a platform under active legal threat.

## 2. Quantitative model

Per period `t = 1..T` (months), for one asset:

```
N[t+1] = N[t] * (1 - d - u(c)) + A                 audience stock
u(c)   = u0 + phi * c^2                             fatigue churn rises with commercial intensity c in [0,1]
I[t]   = N[t] * rho * c * q * m * k                 incremental contribution
S[t]   = (1 - h)^t,  h = h_platform + h_regulatory  probability access survives
E[t]   = S[t] + (1 - S[t]) * (1 - sev * (1 - p))    expected share of reach retained
C[t]   = M + A * a                                  maintenance + cost of additions
V      = sum_t (E[t] * I[t] - C[t]) / (1+r)^t  +  N[T] * a * E[T] / (1+r)^T
```

Symbols: `rho` reachable fraction (deliverability or organic reach), `q` conversion per
reached offer, `m` margin per conversion, `k` **incrementality** (share of conversions that
would not have happened otherwise - measure with holdouts; attribution overstates it),
`d` natural decay, `u0` baseline unsubscribe, `phi` fatigue sensitivity, `sev` share of reach
lost in a platform/regulatory event, `p` portability, `a` cost per added contact, `M` fixed
maintenance, `r` discount rate. The terminal term values the remaining audience at its
replacement cost, haircut by expected reach.

Design choices and why:

- **Fatigue is convex in commercial intensity** (`phi * c^2`): consistent in direction with
  ad-load experiments (EV-DE-010, EV-DE-011) and stated unsubscribe reasons (EV-DE-015); the
  functional form is an assumption.
- **Hazard enters as survival times severity times (1 - portability)**: a platform event only
  destroys the non-portable part, which is the mechanism behind HY-ME-2026-012.
- **Terminal value is required.** Without it, any finite-horizon optimizer rewards liquidating
  the audience (EV-DE-020). This is the formal version of "over-commercialization".
- **Acquisition cost of the existing stock is sunk** and excluded from V; compare V to the
  cost of building an equivalent asset when deciding whether to build.

### Transfer across products

`V_j <= V * f_j`, with `f_j = relevance_j x consent_scope_j` in [0,1]. This is an upper bound:
it ignores cross-product fatigue (sends for product j raise `u(c)` for everyone) and brand
dilution. A conservative estimate subtracts the PV loss to the home product from the added
commercial intensity: run the model at `c_home + c_j` and attribute the difference.

### Estimation protocol (minimum)

1. Cohort retention by acquisition source and month (gives `d`, `u0`).
2. Randomized send-frequency or offer-intensity test with a long horizon (gives `phi`; short
   tests understate it by up to ~3x per EV-DE-010).
3. Holdout groups for offers (gives `q * k`).
4. Hazard `h` and severity `sev`: no good estimator; use scenario ranges (e.g. 0-4% per month
   for a single platform) and report sensitivity, as in the example output.

## 3. Example (model output, hypothetical parameters)

See [`models/distribution/example_output.md`](../../models/distribution/example_output.md).
In the illustrative parameters, an owned list with modest reach dominates a larger follower
account with 5% organic reach, but this ranking is an artefact of the assumed parameters, not
a finding. The robust model properties are directional: PV falls with hazard when portability
is low; PV-maximizing intensity shrinks the audience and falls with horizon length.

## 4. Can distribution be built pre-launch and reused across a portfolio?

- **Build pre-launch:** yes in principle - most asset types above do not require a product
  (lists, research, community, creator relationships). Evidence that it pays: correlational only
  (EV-DE-016); no independent evidence retrieved that pre-launch audiences lower launch CAC
  (EV-DE-021). Treat HY-ME-2026-003 as unresolved; an experiment should compare launch
  outcomes for a pre-built audience against matched cold acquisition with holdouts.
- **Reuse across a portfolio:** the transferable fraction `f_j` is high only for adjacent
  products under the same consent scope; for unrelated products, method and infrastructure
  transfer, audiences mostly do not (see
  [sharing-decision-rules.md](../portfolio-marketing/sharing-decision-rules.md)).
