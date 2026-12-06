---
id: EX-ME-2026-003
title: AI-assisted vs human content matched comparison (blinded quality review + outcome)
status: proposed
tests_hypotheses: [HY-ME-2026-004, HY-ME-2026-015, HY-ME-2026-006]
requires_authorization: [spend, publication, participant-recruitment]
max_cash_budget_usd: 400
duration_weeks: 8
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-003: AI-assisted vs human content matched comparison

**Proposed only.** Reviewer recruitment, payment and publication require owner
authorization.

## Hypothesis

H1 (HY-ME-2026-004): AI-assisted pieces (AI draft + human edit, edit time logged) are
non-inferior to human-only pieces on blinded expert quality (margin 0.5 points on a
7-point rubric) and on reader click-through, at ≤ 50% of total human minutes.

H2 (HY-ME-2026-015): when *disclosed*, AI-assisted pieces receive lower trust ratings than
when undisclosed (tested in the disclosure sub-arm).

Falsifiers: quality difference worse than −0.5 with the 90% interval excluding −0.5
(inferior); or human minutes saved < 25%; for H2, no trust difference with the interval
excluding −0.3 (H2 contradicted).

## Population

(a) Blinded reviewers: 4 paid domain reviewers (recruited openly, consented).
(b) Readers: subscribers of an owned list (≥ 3,000 assumed).

## Design

- 50 matched briefs. For each brief, one human-only piece and one AI-assisted piece
  (matched length, same brief, same editor guidelines). Writers blind to the rubric.
- **Blinded review:** each pair shown in random order with authorship hidden; reviewers
  score rubric (accuracy, specificity, originality, usefulness, voice) and pick a
  preferred piece. Authorship-guess question recorded (detectability).
- **Outcome:** for 10 newsletter issues, readers randomized individually to receive the
  AI-assisted or human version of the lead piece.
- **Disclosure sub-arm (H2):** in the reader arm, AI-assisted recipients further
  randomized to disclosed vs undisclosed; one-question trust pulse.

## Randomization unit

Brief-pair (review); subscriber (outcome), re-randomized per issue with a seeded stream.

## Metrics

- **Primary:** within-pair rubric difference (AI-assisted − human), TOST non-inferiority.
- **Co-primary (cost):** total human minutes per piece.
- **Guardrails:** factual-error count (any uncaught factual error in a published piece
  → pause); unsubscribes > 2× control; trust pulse drop ≥ 0.5.
- **Secondary:** reviewer preference share; click-through; detectability (guess accuracy).

## MDE and power (model output)

- TOST with SD of within-pair difference 1.2 and margin 0.5 (α=0.05 per side, power 0.8,
  true difference 0): **50 pairs**.
- Preference vs 50%: detecting 60% preference needs **194 pairs**; 65% needs **85**. With
  50 pairs × 4 reviewers (non-independent) only large preferences (≳ 70%) are detectable;
  preference is secondary.
- Reader click-through: 1,500 per arm per issue, baseline 4% → MDE **±2.0pp** per issue;
  pooled across 10 issues via partial pooling.

## Duration and looks

8 weeks (production 3, review 2, newsletter issues spanning 5). Single analysis; error
guardrail continuous.

## Stopping rules

Pause on any published factual error attributable to either arm; investigate; resume
only after process fix.

## Decision thresholds

- **SCALE** AI-assisted workflow: non-inferior on quality and click-through, ≥ 40% minutes
  saved, no guardrail breach.
- **REVISE:** non-inferior quality but minutes saved < 40%, or one guardrail warning.
- **TERMINATE:** inferior quality, or factual-error rate higher in AI arm (P ≥ 0.9).

## Ethics and compliance

Reviewer informed consent and fair payment; readers informed via programme policy that
content may be AI-assisted; disclosure sub-arm must not deceive — undisclosed arm is
covered by the general policy statement; no fabricated quotes or sources in either arm.

## Cost

$400 reviewer stipends (4 × $100). Labor: production and editing (logged — the main
outcome).

## Confounders and threats

Editor skill (same editor for both arms; editor blind to arm where possible); brief
difficulty (paired design removes); reviewers detecting AI style (measured); learning
effects across briefs (randomize order).

## What falsifies the hypothesis

Quality inferiority beyond the 0.5 margin, or no material time saving.

## Evidence basis

Paired designs and Type M: EV-CM-010; decision rules: decision-criteria.md.
