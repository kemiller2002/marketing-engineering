---
id: HY-PME-2026-0013
title: "Long tailoring lowers results per hour"
research_area: professional-marketing-engineering
status: proposed
confidence: low
created: 2026-12-28
author_agent: pme-synthesis
charter_id: none
next_review: 2027-06-30
supporting_evidence: [EV-PME-I-2026-0007]
contradicting_evidence: [EV-PME-I-2026-0006]
related_theories: []
supersedes: []
superseded_by: []
tags: [pme]
provenance:
  contributions:
    EXE-20261228T191427608Z-c98c4de4:
      operations: [created]
      at: 2026-12-28T19:25:17.578Z
      actor:
        kind: agent
        id: anthropic/claude-code
        provider: anthropic
        model: unknown
        runtime: claude-code
    EXE-20261228T193500069Z-575aa8eb:
      operations: [modified]
      at: 2026-12-28T19:53:53.883Z
      actor:
        kind: agent
        id: anthropic/claude-code
        provider: anthropic
        model: unknown
        runtime: claude-code
---

# HY-PME-2026-0013: Long tailoring lowers results per hour

## Statement

Tailoring that more than doubles the time per application yields fewer interviews per hour than short, accurate applications.

## Mechanism

The lift in interview rate is smaller than the lift in time.

## Predictions

If this is right, the reconsideration test below will not be met.

## Evidence that would support it

Results in the target group, from a comparison that could have failed.

## Evidence that would contradict it

A within-person randomized test shows equal or more interviews per hour for long tailoring.

## Supporting evidence so far

- [EV-PME-I-2026-0007](../evidence/EV-PME-I-2026-0007--job-search-trends-q1-2026-with-2025-annual.md) (J-29): Job Search Trends Q1 2026 (with 2025 annual report)

## Contradicting or limiting evidence so far

- [EV-PME-I-2026-0006](../evidence/EV-PME-I-2026-0006--job-search-trends-q3-2026.md) (I-06): Job Search Trends Q3 2026

## Active assumptions

- Vendor interview rates reflect the effect of tailoring, not of who tailors.
- Good openings do not run out.

## Tests performed

None by Echelon. This assessment rests on published research read on 2026-12-28.

## Results

Not applicable yet.

## Falsification attempts

Each stream searched for negative results, and separate agents reviewed the conclusions. See the [adversarial review](../professional-marketing-engineering/reviews/adversarial-review.md).

## Current assessment

- **Confidence:** low (before this cycle: New).
- **Why:** It rests on vendor rates and guessed times. The adversarial review showed that the ranking reverses once finding a job takes about 26 minutes per application (R-O04).
- **What changed:** New in this cycle, and weakened by the adversarial review.
- **Applies to:** Online applications.
- **Owner:** Not yet named. The repository owner must appoint one (WI-0072). `pme-synthesis` keeps the record until then.
- **Next review:** 2027-06-30, or sooner after a major hiring-market change, a pilot result or a source correction.

### Unknowns

- Real times and rates within one person (WI-0053)

## Next experiment

Rebuild the model with discovery time (WI-0069), then a within-person test (WI-0053).

## Update, cycle 2

- **Statement:** Tailoring lowers interviews per hour when finding the role plus filling in the form takes less time than the tailoring minutes divided by (interview uplift minus 1).
- **Confidence:** low
- **Reason:** The model was rebuilt in cycle 2. At base the switch point is 35 minutes of finding and form time, and published time data fall on both sides of it. The uplift is a vendor figure, not a causal effect.
- **Supporting keys:** J-29, J-30, J-31
- **Contradicting keys:** I-06
- **Next step:** A within-person test that logs real times (WI-0053), once authorized.
