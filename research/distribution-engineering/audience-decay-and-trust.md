# Audience decay and trust damage

Status: evidence review, 2026-12-06. Evidence kinds are labelled; see `data/evidence/de.yaml`.

## 1. Decay of permission-based lists

| Figure | Provenance | Status |
|---|---|---|
| ~22.5%/yr email database decay | HubSpot page; footnote to MarketingSherpa B2B estimate of 2.1%/month, no method (EV-DE-003) | Folklore-grade; B2B-specific |
| ~28% (2024), ~23% (2025) annual decay | ZeroBounce customer-list validation (EV-DE-018) | Vendor, unrepresentative sample |
| 0.22% unsubscribe per campaign | Mailchimp all-users average, Dec 2023 (EV-DE-004) | Self-reported ESP data, large base |
| ~10%/yr unsubscribe-only loss at weekly cadence | Our arithmetic on 0.22% (EV-DE-005) | Inference |

Conclusion: plan for **20-30% annual gross decay** as a scenario range for a B2B list, not as
a measured constant; measure your own cohort curves. Decay has at least four components that
need separate measurement: address invalidation (job change, abandonment), unsubscribes,
spam complaints, and silent disengagement. Open rates are no longer a reliable engagement
signal because of Apple Mail Privacy Protection (EV-DE-004); use clicks, replies and
conversions.

Deliverability converts behaviour into reach: Google's 2024 rules make spam-complaint rate
(<0.3%, ideally <0.1%) and one-click unsubscribe conditions of inbox access (EV-DE-006).
An over-mailed list therefore loses reach on the remaining contacts, not only the
contacts who leave.

## 2. Decay of platform-controlled reach

- Facebook page organic reach reported at ~16% (2012) to ~6% (Feb 2014), ~2% for large pages
  (EV-DE-007, low confidence).
- Policy shock: Meta's Canadian news block cut national outlets' engagement ~64% and local
  ~85%; almost half of local outlets stopped posting; audiences stayed on the platform
  (EV-DE-008).
- Search: ~58.5% of US Google searches end without a click; 360 open-web clicks per 1,000
  searches (EV-DE-002). Pages with AI summaries saw 8% vs 15% traditional-result clicks
  (EV-DE-001, observational).
- Legal removal risk: TikTok divest-or-ban law upheld (EV-DE-009).

Pattern: platform reach decays by **step changes** decided by the gatekeeper, not by smooth
attrition - hence modelling it as a hazard with severity, not as a decay rate.

## 3. Trust damage from excessive commercialization

| Mechanism | Evidence | Strength |
|---|---|---|
| Ad load reduces usage; long-run effect ~3x short-run | Pandora 21-month RCT, ~35M listeners (EV-DE-010) | Strong (experimental, large) |
| Learned ad blindness from low-quality ads | Google long-term experiments (EV-DE-011) | Moderate (abstract-level) |
| Frequency is the most-stated unsubscribe reason | Vendor surveys, 20-67% (EV-DE-015) | Weak (stated preference) |
| Most readers fail to recognise native ads; explicit "sponsored"/"advertising" labels help | Wojdynski & Evans (EV-DE-012) | Moderate |
| Higher ad load increased paid ad-free subscriptions | Pandora (EV-DE-010) | Strong - commercialization pressure can also push users to pay |

Implications (inference):

1. **Short tests understate fatigue.** Any frequency or sponsorship test shorter than a few
   months will overestimate the optimal commercial intensity (EV-DE-010).
2. **Disclosure is a trust-preserving control, not only compliance.** Low recognition of native
   ads means sponsorship damage is deferred until discovered; clear labels cost some
   short-term response but protect the asset (EV-DE-012).
3. **Commercial intensity is a budget.** In the valuation model it is the variable `c`; the
   PV-maximizing value still shrinks the audience and falls as the horizon lengthens
   (EV-DE-020, model output). Organizations should set a cap per asset and monitor
   complaint rate, unsubscribe per send and click-per-recipient trends against it.
4. **Mixed motives:** a two-tier model (free with sponsorship, paid without) converts
   commercialization pressure into revenue for some users (EV-DE-010), but free-to-paid
   conversion for newsletters is typically low (EV-DE-014, low confidence).

## 4. Open questions

- Cohort retention curves by acquisition source (organic, referral, giveaway, paid) - expected
  to differ strongly (cf. referral premium, EV-DE-013) but not found in public data.
- Whether sponsorship by a portfolio sibling is perceived as advertising (affects
  cross-promotion; see `research/portfolio-marketing/`).
- Post-2024 organic reach data for LinkedIn, Instagram, YouTube and newsletters on platforms
  with recommendation networks.
