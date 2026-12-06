---
id: HY-ME-2026-013
title: Attention and engagement metrics are weak predictors of incremental demand; optimizing them without causal measurement misallocates spend
research_area: marketing-engineering
research_questions: [RQ-01]
status: supported
confidence: medium
validation: none
created: 2026-12-06
updated: 2026-12-06
supporting_evidence: [EV-AR-001, EV-AR-008, EV-AR-009, EV-BC-209, EV-BS-012, EV-BS-013, EV-BS-014, EV-BS-016, EV-BS-018, EV-BS-027, EV-BS-048, EV-CC-023, EV-CC-024, EV-CC-035, EV-CC-036, EV-CC-037, EV-CC-039, EV-CE-016, EV-CM-001, EV-CM-003, EV-CM-005, EV-CM-006, EV-CM-017, EV-CM-022, EV-PD-005, EV-PD-006, EV-PD-014, EV-PD-016]
contradicting_evidence: []
falsification_criteria: "Engagement metrics predict incremental revenue lift (measured experimentally) with high reliability across contexts."
tags: [foundational]
qualifying_evidence: [EV-BC-212, EV-BC-216, EV-BC-221, EV-BC-231, EV-BS-017, EV-CE-003, EV-CM-020, EV-CM-021, EV-CM-025]
---

# HY-ME-2026-013: Attention and engagement metrics are weak predictors of incremental demand; optimizing them without causal measurement misallocates spend

## Statement

Attention and engagement metrics are weak predictors of incremental demand; optimizing them without causal measurement misallocates spend.

## Falsification criteria

Engagement metrics predict incremental revenue lift (measured experimentally) with high reliability across contexts.

## Assessment (synthesis, 2026-12-06)

Status `supported`, confidence `medium`, validation `none` (no Echelon experiment has run).

Strongly supported for paid media and established in the literature: observational lift vastly overstates experimental lift, recall/persuasion scores do not predict sales, brand-keyword search ads showed no measurable effect (EV-BS-012, EV-BS-013, EV-BS-014, EV-BS-018, EV-CM-003). Not novel. Untested for organic engagement.

Adversarial verdict and falsifiers: [`research/adversarial-review/hypothesis-falsification.md`](../../research/adversarial-review/hypothesis-falsification.md).

## Operational form (adopted for testing)

Across ≥10 holdout tests, the rank correlation between per-variant engagement and per-variant incremental conversion is below 0.3.
