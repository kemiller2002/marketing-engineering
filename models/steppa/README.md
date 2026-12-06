# Steppa scenario model

Status: **scenario model, not evidence.** Created 2026-12-06 for RQ-BC-04. No output of this
model is a real-world estimate or validation (AGENTS.md 1.4-1.5).

## Purpose

Show (1) which Steppa economic quantities the public record constrains, (2) which are
unconstrained, and (3) how the answer to "what share of outcomes depends on pre-existing
BrainCandy audience access?" (HY-ME-2026-011) moves with assumptions no public data
identifies.

## Files

- `scenario.py`: pure-functional Monte Carlo (stdlib only, frozen dataclasses,
  `MappingProxyType` inputs, seed `20261206`, 20,000 uniform draws).
- `output.md`: generated output (`python3 models/steppa/scenario.py --write`).

## Anchors vs assumptions

Anchors (self-reported unless noted): players 215k-250k (SRC-BC-203, SRC-BC-210);
paid out $5.4M+ (SRC-BC-203); "85k+ challenges finished" (SRC-BC-203, *interpreted* as
completed player-entries, an ambiguous reading); service fee $0.50-$0.99 + 4-5% of stake
(SRC-BC-205, SRC-BC-204); legacy 5-15% pool fee (SRC-BC-208); one observed challenge
completion rate of 89% (EV-BC-211); third-party store-revenue estimate of ~US$90K/month for
September 2026 (SRC-BC-206, low confidence).

Assumptions (no public basis beyond plausibility): entries per payer, Pro gross to date,
processing cost rates, promo-credit redemption, creator and paid-ad spend, number and reach
of BrainCandy placements, CPM-equivalent price of those placements, newcomer markup.

## How to read the "network dependence" output

`network_share_of_acquisition` is the share of *acquisition inputs* (valued at an assumed
market CPM) that came from BrainCandy owned/partner placements. It is **not** the share of
installs or revenue caused by those placements: no public data attributes installs to
channels. The sensitivity section shows the share is driven almost entirely by two
unobserved parameters (number of placements and their CPM-equivalent price) and by unknown
paid-ad spend; it ranges from under 10% to over 80% across plausible inputs.

## Main structural findings (model output)

- The published anchors are mutually consistent: the derived average stake (~$37-$59) lies
  inside the $10-$500 allowed range and near the $10-$75 stakes shown in store screenshots,
  and implied payers never exceed signed-up players.
- Under the up-front-fee model, entry-fee revenue is a small percentage of stake volume
  (roughly 5-9% after fees), so "$5.4M paid out" and "millions in challenge volume" imply
  company revenue an order of magnitude smaller.
- Whether Steppa is contribution-positive is not determined by public data: the sign flips
  with paid-ad spend, Pro revenue and whether BrainCandy's distribution is costed.

## Excluded

Fixed costs, fraud/chargebacks, taxes, sponsor and Solo Goal revenue, retention curves,
time dynamics and channel incrementality.
