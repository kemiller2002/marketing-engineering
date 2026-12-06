---
id: EX-ME-2026-008
title: Self-reported attribution vs experimental lift calibration
status: proposed
tests_hypotheses: [HY-ME-2026-013, HY-ME-2026-001]
requires_authorization: [publication, form-change]
max_cash_budget_usd: 0
duration_weeks: 16
evidence_ladder_rung: 1
created: 2026-12-06
---

# EX-ME-2026-008: Self-reported attribution (HDYHAU) calibration

**Proposed only.** Runs piggy-back on other authorized experiments.

## Hypothesis

H1: HDYHAU shares are miscalibrated relative to experimentally measured incremental
contributions: for channels with an experiment (EX-ME-2026-005, -011, -012), the ratio
SRA-implied incremental signups ÷ experimental lift lies outside 0.5-2.0 for at least
half of channels.
H2: HDYHAU answers are format-sensitive: the share naming a given channel differs by
≥ 10pp between open-text and multiple-choice formats.

Falsifiers: ratios within 0.67-1.5 for all channels (SRA well calibrated — it could then
substitute for some experiments); format difference < 3pp with interval excluding 10pp.

## Population

All new sign-ups/purchasers across programme experiments during 16 weeks.

## Design

- HDYHAU question added to every signup/checkout form (optional answer).
- **Format randomization:** each respondent randomized to open-text vs multiple-choice
  (fixed option order randomized) — individual RCT for H2.
- **Calibration:** for each experiment with a randomized lift estimate, compare SRA
  counts for that channel (in the window) with the experimental incremental count.
  Unknown / no-answer kept as its own category.
- Open text coded by a reviewer blind to format and to experiment results.

## Randomization unit

Respondent (format); experiment (calibration pairs).

## Metrics

- **Primary (H2):** share naming each channel by format.
- **Primary (H1):** calibration ratio per channel with interval (delta method / bootstrap).
- **Guardrails:** form-completion drop > 10% relative after adding question (pause).

## MDE and power (model output)

Format effect 30% vs 40% naming a channel: **354 respondents per format**. H1 has few
calibration pairs (likely 3-5 channels) — reported descriptively with intervals; pooled
across future experiments.

## Duration and looks

16 weeks concurrent with other experiments; single analysis.

## Stopping rules

Guardrail only.

## Decision thresholds

- **SCALE** SRA as a routine calibrated signal: ratios within 0.67-1.5 → SRA usable as a
  cheap prior for channels without experiments.
- **REVISE:** consistent bias direction (e.g. always over-credits social) → apply
  calibration multipliers, re-test.
- **TERMINATE** SRA as quantitative input: ratios erratic (outside 0.5-2 with no stable
  direction) → qualitative use only.

## Ethics and compliance

Optional question; privacy notice; no linking of free text to identity in shared reports.

## Cost

$0; ~6 h coding/analysis.

## Confounders and threats

Recall decay with time since first exposure (record days since first visit);
multi-channel exposure (allow multi-select in one arm); experiments' own intervals are
wide, so calibration ratios will be noisy.

## What falsifies the hypothesis

Well-calibrated SRA across channels and no format sensitivity.

## Evidence basis

EV-CM-020 (practitioner concerns), EV-CM-021 (no validation study found).
