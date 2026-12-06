---
id: EX-ME-2026-001
title: Zero-audience owned-audience build test (newsletter from zero)
status: proposed
tests_hypotheses: [HY-ME-2026-002, HY-ME-2026-012, HY-ME-2026-011, HY-ME-2026-001]
requires_authorization: [spend, publication, account-creation]
max_cash_budget_usd: 120
duration_weeks: 16
evidence_ladder_rung: 4
created: 2026-12-06
---

# EX-ME-2026-001: Zero-audience owned-audience build test

**Proposed only.** No account may be created, nothing published and nothing spent
without owner authorization.

## Hypothesis

H1: Starting from zero subscribers, a pre-registered, process-driven newsletter
programme (fixed weekly cadence, research-artifact-based issues, two organic acquisition
tactics) reaches ≥ 300 *activated* subscribers (≥ 1 click in first 30 days) within 16
weeks at ≤ 6 founder-hours/week and ≤ $120 cash, and the marginal hours per activated
subscriber falls between weeks 1-8 and 9-16 (compounding, HY-ME-2026-002).

H0 / falsifier: fewer than 100 activated subscribers at week 16, or hours per activated
subscriber in weeks 9-16 ≥ weeks 1-8 (no compounding). Either result counts as evidence
*for* HY-ME-2026-011 (results depend on pre-existing audience, not process).

## Population

People who encounter the programme's public outputs (topic: a hypothetical niche chosen
by the owner). No purchased lists, no imported contacts.

## Design

- Single-programme time series with **randomized weekly tactic schedule** (switchback):
  each week is randomly assigned (seeded, blocked in pairs of weeks) to tactic A
  (community answers linking to issue) or tactic B (atomized social posts, see
  EX-ME-2026-002). Comparison within the programme gives rung-4 evidence on tactics.
- Programme-level growth has no counterfactual (rung 7) — reported descriptively.
- Each subscriber's source captured by UTM + HDYHAU field (feeds EX-ME-2026-008).

## Randomization unit

Calendar week (16 weeks, 8 per tactic). Subscriber cohorts are analysed by week of
acquisition.

## Metrics

- **Primary:** activated subscribers (≥ 1 click within 30 days of signup), cumulative.
- **Tactic comparison primary:** activated subscribers acquired per week (Poisson rate).
- **Guardrails:** unsubscribe rate per send > 1%; spam complaints > 0.1%; founder hours
  > 6/week for 3 consecutive weeks.
- **Secondary:** 30-day activation rate by source; 90-day retention (follow-up);
  hours per activated subscriber by half.

## MDE and power (model output, `models/measurement/scenarios.py`)

- Tactic weeks: 8 vs 8 weeks of counts → only large rate ratios (≈ 1.5-2×) detectable;
  this is a screening comparison.
- Activation rate by tactic: with 150 signups per tactic, MDE on a 50% activation rate is
  **±16.2pp**; with 300 per tactic, **±11.4pp** (α=0.05, power 0.8).
- Programme target (300 activated) is a pre-registered *threshold*, not a hypothesis test.

## Duration and looks

16 weeks. Descriptive weekly dashboard; tactic comparison analysed once at week 16
(no interim efficacy looks). Harm guardrails monitored weekly.

## Stopping rules

- Harm stop: any guardrail breach for two consecutive sends.
- Futility review at week 8: if < 25 activated subscribers, REVISE (change tactic set) or
  TERMINATE per decision-criteria.md.

## Decision thresholds

- **SCALE** (continue programme, add paid test EX-ME-2026-006): ≥ 300 activated and
  hours/activated falling.
- **REVISE:** 100-299 activated, or falling cost but < 300.
- **TERMINATE:** < 100 activated at week 16 or cash/hour ceiling breached.

## Ethics and compliance

Double opt-in; clear sender identity and physical/business address as required by
anti-spam law (CAN-SPAM, CASL, GDPR/PECR depending on audience — owner to confirm with
counsel); privacy notice; no purchased lists; disclose AI assistance where used; no
fabricated social proof.

## Cost

Cash ≤ $120 (domain/email service tier if the free tier is insufficient). Labor ≤ 6
h/week (≤ 96 h), valued at the owner's shadow rate for margin calculations.

## Confounders and threats

Seasonality and platform algorithm changes (time-series confounds); one viral post
dominating (report with and without top week); founder's pre-existing personal network
(record any signups from it separately — this is the HY-ME-2026-011 confound); carry-over
between tactic weeks.

## What falsifies the hypothesis

< 100 activated subscribers at week 16 with the protocol followed, or no decline in
hours per activated subscriber across halves.

## Evidence basis

Owned-channel emphasis and HDYHAU capture: measurement-framework.md; small-sample
limits: EV-CM-024, EV-CM-026.
