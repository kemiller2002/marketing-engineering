---
id: EX-ME-2026-005
title: Randomized holdout test for email / owned-channel incrementality
status: proposed
tests_hypotheses: [HY-ME-2026-012, HY-ME-2026-013, HY-ME-2026-002]
requires_authorization: [email-send, data-access]
max_cash_budget_usd: 0
duration_weeks: 8
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-005: Email / owned-channel holdout incrementality

**Proposed only.** Requires an existing list with purchasable offer and owner
authorization for sending and data access.

## Hypothesis

H1 (HY-ME-2026-012): promotional email to an owned list causes positive incremental
contribution margin per subscriber over 8 weeks (vs. no promotional email).
H2 (HY-ME-2026-013): email-attributed revenue (clicked-then-bought) differs materially
from experimental incremental revenue (ratio outside 0.5-2.0).

Falsifiers: incremental margin per subscriber ≤ 0 with P ≥ 0.9 (H1); attributed ÷
incremental within 0.8-1.25 (H2 contradicted: attribution adequate here).

## Population

All active subscribers of one product list at start (frozen roster).

## Design

Individual randomized holdout. Two options, chosen by owner before launch:
- **Knowledge design:** 50/50 split.
- **Decision design (default for small lists):** Test & Roll allocation (≈ 583 per arm for
  N = 5,000) then roll out the winner (EV-CM-007, EV-CM-024).
Holdout receives editorial (non-promotional) content only, so the contrast is
"promotional emails" not "any email" — keeps relationship guardrail intact.
Stratify by signup cohort and prior purchase (CUPED covariate: pre-period spend).

## Randomization unit

Subscriber (household dedup where addresses share payment details, to reduce
interference).

## Metrics

- **Primary:** contribution margin per assigned subscriber over 8 weeks (all channels,
  intention-to-treat).
- **Guardrails:** unsubscribe rate in treatment > 2× holdout or > 1% per send; spam
  complaints > 0.1%.
- **Secondary:** purchase incidence; email-attributed revenue (for H2); 90-day retention
  follow-up.

## MDE and power (model output)

List 5,000, 2% 8-week purchase rate:
- 80/20 split: MDE **+1.39pp** (≈ +70% relative).
- 50/50 split: MDE **+1.11pp**.
- To detect 2.0% → 2.5%: **13,807 per arm** (infeasible).
- Test & Roll (s = $15, prior SD of arm means $0.50): **583 per arm**.
- Value of information: EVPI ≈ **$2.5k/yr**; EVSI for a test with SE $0.45 ≈ **$0.9k/yr**
  (priors hypothetical). The test is worth running only because its cash cost is ~$0.

## Duration and looks

8 weeks; always-valid p-values (mSPRT) monitored weekly for harm; efficacy analysis at
week 8 only.

## Stopping rules

Harm stop on guardrails. No efficacy early stop (purchases are lumpy).

## Decision thresholds

- **SCALE** (keep/increase promotional cadence): P(incremental margin > 0) ≥ 0.95.
- **REVISE** (change offer/cadence; see EX-ME-2026-009): 0.6-0.95.
- **TERMINATE** promotional emails: P(margin > 0) < 0.6 or guardrail breach.

## Ethics and compliance

Holdout members still receive what they subscribed for (editorial content); no
deceptive offers; privacy notice covers analytics; data minimization.

## Cost

$0 cash; ~8 h analysis.

## Confounders and threats

Cross-channel exposure (social, site) equal across arms by randomization; forwarding
(minor interference); purchase lumpiness (use margin with winsorization pre-registered at
99th percentile); seasonality (equal across arms).

## What falsifies the hypothesis

Incremental margin ≤ 0 with P ≥ 0.9; attributed ≈ incremental (H2).

## Evidence basis

EV-CM-006 (emailed offers incremental, mostly outside redemption), EV-CM-007,
EV-CM-019, EV-CM-024.
