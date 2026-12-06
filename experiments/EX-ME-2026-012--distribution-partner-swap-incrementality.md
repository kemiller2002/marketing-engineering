---
id: EX-ME-2026-012
title: Distribution partner (creator / newsletter swap) incrementality test
status: proposed
tests_hypotheses: [HY-ME-2026-002, HY-ME-2026-011, HY-ME-2026-007, HY-ME-2026-013]
requires_authorization: [partner-contact, spend, publication]
max_cash_budget_usd: 300
duration_weeks: 12
evidence_ladder_rung: 4
created: 2026-12-06
---

# EX-ME-2026-012: Distribution partner swap incrementality

**Proposed only.** Contacting creators/newsletter partners, paying for placements and
publishing require owner authorization.

## Hypothesis

H1 (HY-ME-2026-002/-011): partner placements (newsletter swaps or small paid mentions)
cause incremental *activated* subscribers, and partner-sourced subscribers activate at
≥ 70% of the organic rate.
H2 (HY-ME-2026-013): tracked-link attribution misstates placement incrementality
(ratio attributed ÷ incremental outside 0.67-1.5).

Falsifiers: no detectable lift (rate ratio interval includes 1 and excludes 1.5 across
pooled placements) or partner-sourced 30-day activation < 50% of organic.

## Population

Readers of 4-6 partner newsletters/creators of comparable niche (selected by owner);
the programme's own signup flow.

## Design

**Randomized timing (switchback):** each partner provides two candidate weeks; the
placement week is chosen at random (seeded) and the non-chosen week serves as a matched
control period. Analysis: Poisson/negative-binomial time-series of daily activated
signups with partner-week indicators (rung 4), plus a Bayesian structural time-series
counterfactual (CausalImpact-style, rung 5) as sensitivity (EV-CM-015). Unique links +
HDYHAU recorded for H2 and EX-ME-2026-008.

## Randomization unit

Partner placement week.

## Metrics

- **Primary:** incremental activated subscribers per placement (7-day window + 7-day
  carry-over).
- **Secondary:** 30-day activation rate by source; cost per incremental activated
  subscriber (paid placements); attributed vs incremental ratio.
- **Guardrails:** partner-sourced unsubscribes > 2× organic in first 2 issues;
  complaints; disclosure compliance.

## MDE and power (model output)

Baseline 6 organic signups/day, 28 pre-days vs 7 placement days: detectable rate ratio
**≥ 1.51** per placement; at 2/day baseline **≥ 1.93**. Pool placements (hierarchical
model) to estimate average lift; individual partner estimates will be noisy.

## Duration and looks

12 weeks (placements spread so windows do not overlap). Analysis after all placements.

## Stopping rules

Stop working with a partner on guardrail breach. Cash stop at $300.

## Decision thresholds

- **SCALE** partner channel: pooled rate ratio > 1 with P ≥ 0.95, cost per incremental
  activated subscriber ≤ pre-registered ceiling (owner sets), activation ≥ 70% of organic.
- **REVISE:** lift present but low activation → change partner selection criteria.
- **TERMINATE:** pooled P(lift) < 0.6 or activation < 50% of organic.

## Ethics and compliance

All paid or reciprocal placements clearly disclosed as sponsored/swap per advertising
disclosure rules (e.g. FTC endorsement guidance in the US — owner/counsel to confirm);
no list sharing between partners (each audience opts in themselves); written terms.

## Cost

≤ $300 for paid placements (swaps cost $0 cash). Labor ~12 h.

## Confounders and threats

Coincident shocks (posts going viral in placement week — BSTS sensitivity and placebo
weeks); partner audience overlap; carry-over across weeks; partners choosing favourable
weeks (prevented by randomized timing).

## What falsifies the hypothesis

No pooled lift, or partner-sourced subscribers fail to activate.

## Evidence basis

EV-CM-015 (synthetic control/BSTS), EV-CM-003 (attributed vs incremental), EV-CM-020.
