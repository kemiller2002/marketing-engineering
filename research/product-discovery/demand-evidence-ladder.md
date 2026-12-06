# Demand-evidence ladder

Status: proposed instrument, 2026-12-06. It answers RQ-PD-01: how to distinguish audience interest from genuine market demand. The ladder is a **design inference** (EV-PD-016) grounded in the hypothetical-bias literature and the crowdfunding literature.

## Principle

A signal is informative about demand in proportion to the **cost the person bears** to give it (money, time, reputation, switching) and to its **closeness to the real purchase decision**. Evidence for this:

- Stated WTP overstates real WTP by 21% on average for consumer goods (EV-PD-006). Median hypothetical/actual ratio in stated-preference studies is 1.35, with a long right tail (EV-PD-005).
- Incentive-aligned elicitation passes validation against real purchases (EV-PD-007).
- Attention can rise several-fold without the downstream outcome moving (EV-CE-016).

## The ladder

| Level | Signal | Example instruments | Cost to person | What it can show | What it cannot show | Typical biases |
|---|---|---|---|---|---|---|
| L0 Attention | Saw/clicked | impressions, CTR, views | ~0 | Topic salience, hook effectiveness | Need, demand | Platform algorithm; curiosity; negativity bias (EV-CE-005) |
| L1 Engagement | Consumed/reacted | watch time, likes, shares, comments | seconds | Resonance, vocabulary (from comments) | Willingness to pay | Entertainment ≠ need; network/fan effects |
| L2 Opt-in | Gave contact/permission | newsletter sign-up, waitlist, follow | low (inbox, privacy) | Ongoing interest; reachable segment | Purchase | Free-content seekers; lead magnets inflate |
| L3 Stated intent | Said they would buy/use; stated WTP | survey, interview, Van Westendorp, Gabor-Granger, fake-door click | low | Price ranges, objections, vocabulary, relative preference | Absolute demand level | Hypothetical bias (EV-PD-005, EV-PD-006); politeness (EV-PD-011) |
| L4 Costly commitment (non-cash) | Gave time/reputation/data | 30-min call, beta with real data, LOI, referral, pilot with setup effort | medium | Problem severity; willingness to change workflow | Price acceptance | Novelty seekers; founder's network |
| L5 Payment / pre-order | Paid or deposited | pre-order, deposit, crowdfunding pledge, paid pilot, incentive-aligned WTP (BDM) | real money | Demand at a price | Repeat purchase; satisfaction | Network-driven backing (EV-PD-002); refundability |
| L6 Retention | Kept paying/using after delivery | renewal, repeat purchase, cohort usage, NPS-with-behaviour | ongoing | Product–market fit for the segment | Scale beyond segment | Survivorship in early cohort |

Rules for using the ladder:

1. **Report the highest level reached and its denominator.** For example: "L5: 38 pre-orders from 2,100 L2 opt-ins (1.8%)". Never report a lower level as if it were a higher one.
2. **Discount stated intent explicitly.** As a rough calibration prior, discount stated WTP by about 20% for consumer goods, more for high-value or specialty goods and within-subject designs (EV-PD-006), and much more at the long tail (EV-PD-005). Calibrate locally once L5 data exist.
3. **Count people, not money, when audience size varies.** Among successful campaigns, the number of backers (not dollars raised) was associated with later market performance (EV-PD-008).
4. **Check audience provenance.** Pre-existing network size strongly predicts crowdfunding success: 9% → 40% success as friends go from 10 → 1,000 (EV-PD-002). Signals from a creator's or founder's own audience must be compared with a cold-audience test before being read as market demand. This is the central risk in HY-ME-2026-010 and HY-ME-2026-011.
5. **Separate fan demand from product demand.** For audience-first businesses, ask whether an L5 signal would survive if the product were offered by an unknown brand. Test this with an unbranded or cold-traffic landing page.
6. **Delivery risk is part of demand evidence.** About 75% of funded hardware/design projects delivered late (EV-PD-003) and ~9% never delivered (EV-PD-004). L5 obtained via pre-orders creates obligations, so treat pre-orders as commitments, not free validation.
7. **Ethics gate for L3/L5 instruments.** Fake-door and pre-order tests must reveal promptly and refund fully (EV-PD-013). Do not collect payment for products with no credible delivery plan.

## Interest-vs-demand diagnostic

The diagnostic compares how far each audience gets up the ladder:

| Pattern | Interpretation |
|---|---|
| High L0–L2, low L3–L5 | Entertainment or curiosity audience: the "audience that enjoys content but won't buy" risk |
| High L3, low L5 | Hypothetical bias or price mismatch, so test price explicitly |
| High L5 from own audience, low L5 from cold traffic | Audience-driven (fan) demand, which may not scale |
| L5 good, L6 poor | Product does not deliver on the job (JTBD mismatch) |
| L4–L5 rising across independent segments | Converging evidence of market demand |

## Mapping to hypotheses

- **HY-ME-2026-013:** supported by the attention→outcome gaps (EV-CE-016, EV-PD-005, EV-PD-006).
- **HY-ME-2026-010:** qualified. Audiences can supply L1–L4 signals cheaply, but those signals must be calibrated against L5/L6.
- **HY-ME-2026-003:** qualified. Audiences raise L5 success (EV-PD-002), but this partly reflects the network rather than market demand.
