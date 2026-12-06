---
id: EX-ME-2026-004
title: Pre-product audience to demand ladder test (waitlist vs refundable deposit, ethical disclosure)
status: proposed
tests_hypotheses: [HY-ME-2026-003, HY-ME-2026-010, HY-ME-2026-013]
requires_authorization: [spend, publication, payment-collection, legal-review]
max_cash_budget_usd: 600
duration_weeks: 6
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-004: Pre-product demand ladder test

**Proposed only.** Collecting payments, running ads and publishing require owner
authorization and legal review.

## Hypothesis

H1 (HY-ME-2026-003/-013): free intent signals (waitlist sign-ups) overstate demand;
the ratio of refundable-deposit conversion to waitlist conversion is < 0.25, and
pre-product audience (warm, from owned channel) converts to deposit at ≥ 2× the rate of
cold paid traffic.

Falsifiers: deposit/waitlist ratio ≥ 0.5 (free signals are good demand proxies —
contradicts HY-ME-2026-013 for this context); or warm deposit rate ≤ cold (contradicts
HY-ME-2026-003).

## Population

(a) Warm: subscribers of an owned audience (e.g. from EX-ME-2026-001).
(b) Cold: visitors from a small paid campaign (≤ $500) targeted to the same persona.

## Design

2 × 2: visitor randomized (at landing, cookie + email-level dedup) to **Ask**
{waitlist-only, refundable deposit ($10-$25, owner sets)} × stratified by **Source**
{warm, cold}. Landing page states plainly: product not yet built, expected date
uncertain, deposit fully refundable at any time on request, automatic refund if not
shipped by a stated date.

Ladder stages recorded: visit → scroll/read → waitlist or deposit → survey WTP
(Van Westendorp style, secondary) → reply to founder email.

## Randomization unit

Visitor (deduplicated person).

## Metrics

- **Primary:** deposit conversion rate per unique visitor (deposit arm), by source.
- **Key ratio:** deposit rate (deposit arm) ÷ waitlist rate (waitlist arm).
- **Guardrails:** refund requests > 30% within 14 days (signals regret/misunderstanding);
  any complaint alleging deception → stop; payment disputes > 0.
- **Secondary:** survey WTP; reply rate; qualitative objections (coded, blind to arm).

## MDE and power (model output)

- Deposit 1% vs 3%: **766 visitors per arm**.
- With 600 visitors per arm: MDE on deposit (2% base) **±2.3pp**; on waitlist (10% base)
  **±4.9pp**.
- Budget implication: cold traffic at ~$0.50-$1.00/visit (assumption) buys ~500-1,000
  visitors — enough only for large differences. Results reported with intervals and
  pooled Bayesian estimates (beta-binomial, sceptical prior).

## Duration and looks

6 weeks; weekly looks with O'Brien-Fleming-type spending on the warm-vs-cold deposit
contrast (|Z| ≥ 3.92, 2.78, 2.30, 2.04 at 25/50/75/100% information).

## Stopping rules

Harm/ethics stop on any deception complaint or payment dispute. Futility: at 50%
information, if P(deposit rate > 1%) < 0.1 in both sources, TERMINATE (no demand at
this offer).

## Decision thresholds

- **SCALE** (proceed to build/MVP decision with owner): warm deposit rate ≥ 3% with
  P ≥ 0.9 and refund rate < 20%.
- **REVISE** (offer/positioning): waitlist ≥ 10% but deposit < 3%.
- **TERMINATE:** deposit < 1% in both sources at end, or guardrail breach.

## Ethics and compliance

Mandatory: clear "pre-order/deposit for an unbuilt product" disclosure, refund-anytime
policy, automatic refund deadline, no countdown timers or fake scarcity, no fabricated
testimonials. Owner/counsel must confirm consumer-protection rules for pre-orders and
shipping-time representations in each target jurisdiction, payment-processor terms and
tax treatment of deposits before launch.

## Cost

Ads ≤ $500; payment-processor fees and refunds ≤ $100 (refunds are pass-through).
Labor ~15 h.

## Confounders and threats

Warm/cold differ in more than "pre-product audience" (selection: warm people self-selected
by interest — that is part of the hypothesis but limits generalization); ad-platform
optimization shifting cold audience mid-test (freeze targeting); deposit amount effects
(fixed per test).

## What falsifies the hypothesis

Deposit/waitlist ratio ≥ 0.5, or warm ≤ cold on deposit rate.

## Evidence basis

Engagement ≠ demand: EV-CM-001, EV-CM-003, EV-CM-025; sequential rules: EV-CM-027.
