---
id: EX-ME-2026-006
title: Creative hook testing with sequential stopping
status: proposed
tests_hypotheses: [HY-ME-2026-013, HY-ME-2026-006, HY-ME-2026-005]
requires_authorization: [spend, publication, account-creation]
max_cash_budget_usd: 600
duration_weeks: 4
evidence_ladder_rung: 2
created: 2026-12-06
---

# EX-ME-2026-006: Creative hook testing with sequential stopping

**Proposed only.** Ad account creation, spend and publication require owner
authorization.

## Hypothesis

H1 (HY-ME-2026-013): the hook ranking by CTR does not match the ranking by downstream
qualified signup per impression (Spearman ρ < 0.5 across hooks, pooled with future
replications).
H2 (HY-ME-2026-006): an a-priori human "best hook" prediction is no more accurate than
chance.

Falsifier for H1: CTR ranking matches signup ranking (ρ ≥ 0.8 in this and a replication).

## Population

Cold audience on one paid social platform, fixed targeting, same landing page.

## Design

4 hooks (same body, offer and landing page), platform A/B split (randomized at user
level where the platform supports it; otherwise even-budget split). Outcome tracked to
the landing page with server-side event (not platform-modelled conversions).
Pre-registered predictions of the best hook by 3 people (sealed) for H2.

## Randomization unit

Platform user (via platform split test), ~$150 per hook.

## Metrics

- **Primary:** qualified signups (email confirmed) per 1,000 impressions.
- **Leading only:** CTR.
- **Guardrails:** spend cap; negative-comment rate (> 5% of comments flagged abusive/
  complaint → pause hook); CPM explosion (> 3× expected).

## MDE and power (model output)

Per hook ~15,000 impressions, ~150 clicks (assumed $10 CPM, $1 CPC), Bonferroni α/3:
- CTR (1% base): MDE **±0.37pp** — detectable.
- Landing conversion (10% base): MDE **±11.2pp** — only very large differences.
- Always-valid p-values for a true 10% → 16% conversion gap reach only **p ≈ 0.17** after
  400 clicks per arm (τ = 0.05), so this test will usually *not* settle the primary;
  results feed a pooled hook library (partial pooling) across repeated tests.

## Duration and looks

≤ 4 weeks or budget exhausted. Continuous monitoring via mSPRT always-valid p-values on
the primary; pairwise vs best-by-prior control, Holm-adjusted.

## Stopping rules

- Efficacy: stop a losing hook when its always-valid p-value vs the leader < 0.05/3.
- Futility/cost: stop all when $600 spent.
- Harm: guardrails above.

## Decision thresholds

- **SCALE** a hook into the evergreen set: wins on primary (always-valid p < 0.0167) and
  after shrinkage still ≥ 30% better than median hook.
- **REVISE:** wins on CTR only — label "attention winner", do not scale on it.
- **TERMINATE** the hook line: no hook achieves ≥ 2 qualified signups per 1,000
  impressions.

## Ethics and compliance

Platform ad policies; truthful claims; no dark patterns on landing page; disclosure of
data use; no targeting on sensitive characteristics.

## Cost

≤ $600 ad spend. ~10 h labor.

## Confounders and threats

Platform delivery optimization sends different audiences to different hooks (selection
within "A/B" — prefer platform's randomized split-test feature; record if unavailable,
which drops rung to 5); creative fatigue/novelty (analyse by week); small n (Type M —
EV-CM-010).

## What falsifies the hypothesis

High concordance of CTR and qualified-signup rankings across replications; human
predictions significantly better than chance across pooled tests.

## Evidence basis

EV-CM-008, EV-CM-009 (sequential), EV-CM-010 (Type M), EV-CM-025 (proxy pressure).
