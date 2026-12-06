---
id: EX-ME-2026-010
title: Small-business B2B credibility content test (pipeline outcome)
status: proposed
tests_hypotheses: [HY-ME-2026-001, HY-ME-2026-013, HY-ME-2026-008]
requires_authorization: [spend, publication, outreach, legal-review]
max_cash_budget_usd: 250
duration_weeks: 16
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-010: B2B credibility content → pipeline test

**Proposed only.** Any contact with businesses requires owner authorization and
compliance review.

## Hypothesis

H1: sharing a substantive research artifact (credibility content) with target accounts
that have *opted in* to receive industry research raises qualified meetings within 90 days
versus the standard follow-up (no artifact), by ≥ 5pp on a ~4% base.
H2 (HY-ME-2026-013): content engagement (downloads, reads) is a weak predictor of
meetings at the account level (AUC < 0.65).

Falsifier: meeting-rate difference ≤ 0 with the 90% interval excluding +5pp.

## Population

Accounts (small businesses) that opted in via the programme's owned channels or
inbound inquiries; no purchased lists; no cold bulk email.

## Design

Account-level (cluster) randomized trial: eligible accounts randomized 1:1 to
**Content** (artifact + one founder note) vs **Standard** (standard follow-up only),
stratified by company size band. Multiple contacts per account possible (cluster).

## Randomization unit

Account (cluster); design effect 1 + (m−1)·ICC (e.g. m = 3 contacts, ICC 0.1 → 1.2).

## Metrics

- **Primary:** qualified meeting booked within 90 days (pre-defined qualification).
- **Secondary:** opportunity created; pipeline value (gross margin weighted); content
  engagement (for H2).
- **Guardrails:** opt-out rate > 5%; any complaint → review.

## MDE and power (model output)

Baseline 4% meetings:
- 100 vs 100 accounts: MDE **+7.8pp** (before design effect).
- 250 vs 250 accounts: MDE **+4.9pp**.
Inflate n by design effect (≈ 1.2) if analysing contacts. Realistically, a small
business will have ≤ 200 eligible accounts → only large effects detectable; pooled
over successive cohorts with Bayesian updating.

## Duration and looks

16 weeks (4 weeks enrolment + 90-day follow-up). Single analysis.

## Stopping rules

Complaint/opt-out guardrail.

## Decision thresholds

- **SCALE** content-led motion: P(meeting lift > 0) ≥ 0.95 and gross-margin pipeline per
  account ≥ cost of content production.
- **REVISE:** positive but inconclusive → second cohort, pooled.
- **TERMINATE:** P(lift > 0) < 0.6 after pooled cohorts totaling ≥ 300 accounts.

## Ethics and compliance

Only opted-in or inbound contacts; comply with CAN-SPAM/GDPR/PECR as applicable
(owner/counsel); clear unsubscribe; no fabricated case studies or testimonials; no
client-confidential data in content.

## Cost

≤ $250 (design/hosting of artifact); labor logged.

## Confounders and threats

Sales follow-up intensity differing by arm (script and log follow-ups; blind sales to
arm where feasible); seasonality of buying; contamination (accounts sharing content).

## What falsifies the hypothesis

No meeting lift with interval excluding +5pp across pooled cohorts.

## Evidence basis

EV-CM-002, EV-CM-018 (clustered designs), EV-CM-026.
