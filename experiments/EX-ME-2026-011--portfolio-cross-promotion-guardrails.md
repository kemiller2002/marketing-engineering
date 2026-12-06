---
id: EX-ME-2026-011
title: Portfolio shared-audience cross-promotion test with guardrails
status: proposed
tests_hypotheses: [HY-ME-2026-009, HY-ME-2026-002, HY-ME-2026-012]
requires_authorization: [email-send]
max_cash_budget_usd: 0
duration_weeks: 8
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-011: Portfolio cross-promotion with guardrails

**Proposed only.** Uses hypothetical portfolio products A and B.

## Hypothesis

H1 (HY-ME-2026-002): cross-promoting product B to product A's list yields incremental B
sign-ups at near-zero marginal cost (≥ +0.5pp over organic leakage).
H2 (HY-ME-2026-009): cross-promotion harms A's own relationship (A-list engagement drop
≥ 15% relative or unsubscribe increase ≥ 0.3pp/send) — centralizing audiences destroys
product-specific value.

Falsifiers: H1 — incremental B signups ≤ 0.1pp with interval excluding 0.5pp. H2 — no
A-list harm (engagement and unsubscribes non-inferior within margins).

## Population

Product A subscribers (≥ 4,000 assumed), excluding existing B subscribers.

## Design

Individual RCT on A's list: **Promo** (2 cross-promo blocks for B over 8 weeks) vs
**Control** (no cross-promo). B sign-ups matched by hashed email. Interference: A
subscribers who share households/companies may forward — cluster by email domain for
company domains (EV-CM-018).

## Randomization unit

Subscriber (company-domain clusters for business addresses).

## Metrics

- **Primary (benefit):** B sign-ups per assigned A subscriber (8 weeks + 2-week tail).
- **Primary (harm, non-inferiority):** A unsubscribes per send; A active rate.
- **Guardrails:** spam complaints > 0.1%; A unsubscribes > 1%/send → stop.

## MDE and power (model output)

2,000 per arm, B organic leakage 0.3%: MDE **+0.48pp** (benefit) — adequate for H1.
Non-inferiority on A unsubscribes (0.4%/send base, margin +0.3pp, one-sided α 0.05):
**5,474 per arm** — infeasible; harm is therefore judged by Bayesian posterior
(P(increase > 0.3pp) ≥ 0.8 ⇒ harm) and pooled over sends, with that limitation stated.

## Duration and looks

8 weeks + 2-week tail. Harm monitored continuously (mSPRT, no correction needed for
harm-stop asymmetry); benefit analysed once.

## Stopping rules

Stop on guardrail breach.

## Decision thresholds

- **SCALE** cross-promotion as portfolio practice: benefit ≥ +0.5pp (P ≥ 0.9) and no
  harm signal.
- **REVISE:** benefit present with harm signal → reduce frequency/relevance targeting.
- **TERMINATE:** no benefit, or harm with P ≥ 0.8.

## Ethics and compliance

A-list consent scope must cover related products (check privacy notice; if not, do not
run). Clear labelling of cross-promotion.

## Cost

$0; ~6 h.

## Confounders and threats

B organic leakage via other channels (equal across arms); A/B audience overlap pre-
existing (excluded); interference via forwarding (cluster).

## What falsifies the hypothesis

Benefit absent; or (for H2) no measurable harm.

## Evidence basis

EV-CM-018 (interference), EV-CM-024 (small-list power).
