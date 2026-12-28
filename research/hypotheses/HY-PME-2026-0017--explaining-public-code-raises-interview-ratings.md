---
id: HY-PME-2026-0017
title: "Explaining public code raises interview ratings"
research_area: professional-marketing-engineering
status: proposed
confidence: low
created: 2026-12-28
author_agent: pme-synthesis
charter_id: none
next_review: 2027-06-30
supporting_evidence: [EV-PME-A-2026-0036]
contradicting_evidence: [EV-PME-A-2026-0037]
related_theories: []
supersedes: []
superseded_by: []
tags: [pme]
provenance:
  contributions:
    EXE-20261228T193503626Z-f09cd9ab:
      operations: [created]
      at: 2026-12-28T19:54:47.019Z
      actor:
        kind: agent
        id: anthropic/claude-code
        provider: anthropic
        model: unknown
        runtime: claude-code
---

# HY-PME-2026-0017: Explaining public code raises interview ratings

## Statement

At equal length, a truthful explanation of public code raises interview ratings by at least 0.25 standard deviations, whether or not AI use is stated.

## Mechanism

An explanation shows understanding, which code alone no longer proves now that AI can write it.

## Predictions

If this is right, the reconsideration test below will not be met.

## Evidence that would support it

Results in the target group, from a comparison that could have failed.

## Evidence that would contradict it

The whole 95% interval sits below 0.25 in the blinded rating protocol.

## Supporting evidence so far

- [EV-PME-A-2026-0036](../evidence/EV-PME-A-2026-0036--not-worth-the-effort-generative-ai-and-effort.md) (A-36): Not Worth the Effort: Generative AI and Effort Opacity in Collaborative Work

## Contradicting or limiting evidence so far

- [EV-PME-A-2026-0037](../evidence/EV-PME-A-2026-0037--where-ai-use-is-normalized-author-seniority-but.md) (A-37): Where AI Use Is Normalized, Author Seniority but Not AI Disclosure Biases Code Review

## Active assumptions

- What moves code reviewers also moves people who hire.
- The gain comes from the reasoning, not from longer text.

## Tests performed

None by Echelon. This assessment rests on published research read on 2026-12-28.

## Results

Not applicable yet.

## Falsification attempts

Each stream searched for negative results, and separate agents reviewed the conclusions. See the [adversarial review](../professional-marketing-engineering/reviews/adversarial-review.md).

## Current assessment

- **Confidence:** low (before this cycle: New).
- **Why:** One experiment with 83 programmers found an effect on review order, but the better description was also longer. Another found that AI labels changed no hiring recommendation. Neither studied hiring.
- **What changed:** New in cycle 2.
- **Applies to:** Developers with public code they can defend live.
- **Owner:** Not yet named. The repository owner must appoint one (WI-0072). `pme-synthesis` keeps the record until then.
- **Next review:** 2027-06-30, or sooner after a major hiring-market change, a pilot result or a source correction.

### Unknowns

- Any effect in hiring (WI-0021 protocol, not run)

## Next experiment

Blinded rating protocol in cycle-2/public-code-and-platform-rules.md, once authorized.
