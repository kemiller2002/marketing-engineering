---
id: EX-ME-2026-009
title: Audience-decay / commercialization load test
status: proposed
tests_hypotheses: [HY-ME-2026-002, HY-ME-2026-012, HY-ME-2026-014]
requires_authorization: [email-send]
max_cash_budget_usd: 0
duration_weeks: 12
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-009: Audience-decay / commercialization load test

**Proposed only.**

## Hypothesis

H1: increasing the share of promotional content raises short-run revenue but erodes the
audience asset: relative to low load, high load produces higher 12-week revenue per
subscriber but ≥ 3pp higher cumulative unsubscribes and ≥ 7pp lower 12-week active rate,
such that projected 12-month contribution margin is not higher.

Falsifier (for audience-decay claims in HY-ME-2026-002/-014): high load increases
12-month projected margin with no guardrail-level decay (unsubscribe and active-rate
differences within ±2pp).

## Population

Active subscribers of one list with a sellable offer (≥ 3,000 assumed).

## Design

3-arm individual RCT, 12 weeks, same editorial base:
- **Low:** 0 of 4 issues promotional (one promo footer only).
- **Medium:** 1 of 4 issues promotional.
- **High:** 2 of 4 issues promotional.
Dose-response analysed as ordered (trend test) plus pairwise Holm.

## Randomization unit

Subscriber (~1,000 per arm).

## Metrics

- **Primary:** projected 12-month contribution margin per assigned subscriber =
  observed 12-week margin + (active-rate-based) retention projection; projection model
  pre-registered (simple geometric retention fitted per arm).
- **Co-primaries (asset health):** cumulative unsubscribe rate; 12-week active rate
  (≥ 1 click in last 4 issues).
- **Guardrails:** spam complaints > 0.1%/send; unsubscribe > 1.5%/send in any arm.

## MDE and power (model output)

1,000 per arm, α = 0.025 (Holm first step):
- Cumulative unsubscribes (6% base): MDE **±3.3pp**.
- Active rate (45% base): MDE **±6.9pp**.
Revenue per subscriber is likely underpowered; report Bayesian posterior and EVPI.

## Duration and looks

12 weeks; guardrails weekly; looks at weeks 6 and 12 for asset-health metrics
(OBF-type 2-look spending).

## Stopping rules

Stop High arm on guardrail breach (reassign to Medium; ITT analysis retains assignment).

## Decision thresholds

- **SCALE** high load: margin higher with P ≥ 0.9 and asset-health differences within
  guardrails.
- **REVISE:** choose Medium if it dominates on margin with acceptable decay.
- **TERMINATE** commercialization increase: High worse on projected margin or breaches
  guardrails.

## Ethics and compliance

All arms receive content subscribers signed up for; promotions clearly labelled;
easy unsubscribe.

## Cost

$0; ~10 h.

## Confounders and threats

Projection model uncertainty (sensitivity analysis with 3 retention assumptions);
offer seasonality (equal across arms); novelty of promotions early on (analyse by month).

## What falsifies the hypothesis

High load improves projected margin without decay.

## Evidence basis

EV-CM-017 (time-varying effects), EV-CM-023 (retention/CLV models), decision-criteria.md.
