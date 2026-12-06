---
id: EX-ME-2026-007
title: Cross-product knowledge-transfer test (pattern prediction scored in a second context)
status: proposed
tests_hypotheses: [HY-ME-2026-005, HY-ME-2026-009]
requires_authorization: [email-send, publication]
max_cash_budget_usd: 0
duration_weeks: 12
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-007: Cross-product knowledge-transfer test

**Proposed only.**

## Hypothesis

H1 (HY-ME-2026-005): patterns learned in context A (e.g. subject-line and hook
principles extracted from completed tests on product A) predict the winner of paired
variants in context B (a different product/audience) at ≥ 65% accuracy.

Falsifier: accuracy ≤ 55% with the 90% interval excluding 65%, or no better than a
naive baseline predictor (e.g. "shorter subject wins").

## Population

Subscribers of product B's owned list (≥ 2,000 assumed) — distinct from A.

## Design

1. Freeze a written "pattern library" from context A (with each pattern's pooled effect
   and uncertainty).
2. For each of ≥ 40 product-B sends, create a variant pair where the library predicts a
   winner; predictions sealed and timestamped (hash committed in the record) before send.
3. Each send is an A/B split of B's list; winner determined on clicks per recipient
   (attention level — appropriate for this *transfer* question) with a demand-level
   secondary (signups/purchases).
4. Score: accuracy, Brier score of the library's probability forecasts, vs (a) coin flip,
   (b) naive heuristic baseline.

## Randomization unit

Subscriber within send (variant assignment); the analysis unit is the variant pair.

## Metrics

- **Primary:** prediction accuracy over pairs with a decisive outcome (pre-registered
  decisiveness: |difference| > 0.5pp clicks).
- **Secondary:** Brier score; accuracy on demand-level outcome.
- **Guardrails:** unsubscribes per send > 1%.

## MDE and power (model output)

One-sided test vs 50%: **67 pairs** to detect 65% accuracy, **37 pairs** for 70%. With 40
sends this is powered only for ≥ 70% accuracy; extend to 70 pairs if authorized.

## Duration and looks

12 weeks (≈ 3-6 sends/week). Analysis at 40 and 70 pairs (two looks, OBF-type spending
2-look version).

## Stopping rules

Guardrail only. No early efficacy stop before 40 pairs.

## Decision thresholds

- **SCALE** central pattern library across portfolio: accuracy ≥ 65% (lower 90% bound
  > 55%) and beats naive baseline.
- **REVISE:** beats chance but not baseline → library adds nothing beyond heuristics.
- **TERMINATE** transfer claim: accuracy ≤ 55%.

## Ethics and compliance

Normal email compliance; no manipulative subject lines (no false urgency, no "RE:" fakes).

## Cost

$0 cash; ~1 h per send.

## Confounders and threats

Library patterns derived from small tests are exaggerated (EV-CM-010) → expect weaker
transfer; send-to-send audience fatigue; ties/indecisive pairs (pre-registered rule);
predictor peeking at B data (sealed predictions).

## What falsifies the hypothesis

Accuracy not above 55% or not above naive baseline.

## Evidence basis

EV-CM-010 (Type M), small-sample-methods.md §4 (pooling as transfer test).
