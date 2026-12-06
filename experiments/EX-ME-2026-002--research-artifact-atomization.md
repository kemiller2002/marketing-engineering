---
id: EX-ME-2026-002
title: Research-artifact atomization test
status: proposed
tests_hypotheses: [HY-ME-2026-016, HY-ME-2026-014, HY-ME-2026-004]
requires_authorization: [publication]
max_cash_budget_usd: 0
duration_weeks: 12
evidence_ladder_rung: 4
created: 2026-12-06
---

# EX-ME-2026-002: Research-artifact atomization test

**Proposed only.** Publication requires owner authorization.

## Hypothesis

H1 (HY-ME-2026-016): pieces *derived* from one substantive research artifact perform at
least as well per publication slot as standalone pieces on qualified actions, at ≤ 50%
of the production time.

Falsifier: derived pieces show ≥ 35% fewer qualified actions per 1,000 impressions
(ratio ≤ 0.65) with P ≥ 0.9, or time savings < 25%, or the repetition guardrail is
breached.

## Population

Followers/visitors reached by the programme's existing channels (social + newsletter
from EX-ME-2026-001 or any owned channel the owner authorizes).

## Design

Randomized publication-slot design: 48 pre-defined slots (4/week × 12 weeks). Each slot
randomly assigned (seeded, blocked by weekday and channel) to **Derived** (atomized from
the current research artifact) or **Standalone** (written fresh on a matched topic list).
Same templates, same posting times. Production time logged per piece.

## Randomization unit

Publication slot (24 per arm).

## Metrics

- **Primary:** qualified actions per 1,000 impressions (newsletter signup, artifact
  download, or reply), analysed on log scale.
- **Guardrails:** "this feels repetitive" share in a 1-question reader pulse (> 20% of
  respondents in Derived); unsubscribes > 2× Standalone.
- **Secondary:** production minutes per piece; CTR (attention, leading only).

## MDE and power (model output)

Assuming slot-level SD of log outcome 0.8: with 24 slots per arm the MDE is a **1.91×
ratio** (log 0.647); with 48 per arm (24 weeks) **1.58×**. Consequently this test can
detect only large differences; the non-inferiority claim is evaluated in Bayesian terms
(P(ratio > 0.65)), not as a powered equivalence test.

## Duration and looks

12 weeks; single analysis at end; repetition guardrail checked at weeks 4 and 8.

## Stopping rules

Stop on repetition guardrail breach. No efficacy stopping.

## Decision thresholds

- **SCALE** atomization workflow: P(ratio > 0.65) ≥ 0.9 and time saving ≥ 40%.
- **REVISE:** time saving achieved but P(ratio > 0.65) between 0.6 and 0.9.
- **TERMINATE:** P(ratio < 0.65) ≥ 0.9 or guardrail breach.

## Ethics and compliance

No misleading claims; derived pieces link to the source artifact; AI assistance
disclosed per programme policy.

## Cost

$0 cash; labor logged (expected ≤ 4 h/week).

## Confounders and threats

Topic attractiveness differs between derived and standalone lists (mitigate by drawing
standalone topics from the same theme list); platform algorithm variation (blocking by
week); audience overlap across channels; novelty of the artifact early on (analyse by
week).

## What falsifies the hypothesis

Ratio ≤ 0.65 with P ≥ 0.9, or no material time saving.

## Evidence basis

Small-sample limits: small-sample-methods.md §1; novelty: EV-CM-017.
