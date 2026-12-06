# Experiment protocols

All records are **proposed**. None may run until the owner authorizes every item listed
in `requires_authorization`, and no cash beyond `max_cash_budget_usd` may be spent
(AGENTS.md §3). Budgets are proposals. Planning numbers come from
[`models/measurement/scenarios.py`](../models/measurement/scenarios.py) and are model
outputs based on hypothetical baselines — re-compute with observed baselines before
launch. Decision rules: [decision-criteria.md](../research/causal-measurement/decision-criteria.md).

| ID | Title | Hypotheses | Budget (USD) | Duration | Rung |
|---|---|---|---|---|---|
| EX-ME-2026-001 | Zero-audience newsletter build | HY-ME-2026-002, -012, -011, -001 | 120 | 16 wk | 4 |
| EX-ME-2026-002 | Research-artifact atomization | HY-ME-2026-016, -014, -004 | 0 | 12 wk | 4 |
| EX-ME-2026-003 | AI-assisted vs human matched comparison | HY-ME-2026-004, -015, -006 | 400 | 8 wk | 1 |
| EX-ME-2026-004 | Pre-product demand ladder (waitlist vs deposit) | HY-ME-2026-003, -010, -013 | 600 | 6 wk | 1 |
| EX-ME-2026-005 | Email holdout incrementality | HY-ME-2026-012, -013, -002 | 0 | 8 wk | 1 |
| EX-ME-2026-006 | Creative hooks with sequential stopping | HY-ME-2026-013, -006, -005 | 600 | 4 wk | 2 |
| EX-ME-2026-007 | Cross-product knowledge transfer | HY-ME-2026-005, -009 | 0 | 12 wk | 1 |
| EX-ME-2026-008 | Self-reported attribution calibration | HY-ME-2026-013, -001 | 0 | 16 wk | 1 |
| EX-ME-2026-009 | Audience-decay / commercialization load | HY-ME-2026-002, -012, -014 | 0 | 12 wk | 1 |
| EX-ME-2026-010 | B2B credibility content → pipeline | HY-ME-2026-001, -013, -008 | 250 | 16 wk | 1 |
| EX-ME-2026-011 | Portfolio cross-promotion with guardrails | HY-ME-2026-009, -002, -012 | 0 | 8 wk | 1 |
| EX-ME-2026-012 | Partner swap incrementality | HY-ME-2026-002, -011, -007, -013 | 300 | 12 wk | 4 |

Total proposed cash: $2,270 if all were run (they should not all run at once).

## Suggested sequencing (proposal)

1. Owned-audience foundation: 001 (+008 piggy-backed, +002 inside 001's slots).
2. Once a list exists: 005, 009, 011 (zero cash, randomization free).
3. Demand evidence: 004; then 006 only if 004 shows demand worth amplifying.
4. Capability claims: 003, 007; distribution: 012; B2B context: 010.

## Common protocol requirements

Every record contains: hypothesis and falsifier, population, design, randomization
unit, primary/guardrail metrics, MDE and power with numbers, duration and look schedule,
stopping rules, SCALE/REVISE/TERMINATE thresholds, ethics/compliance, cost, confounders.
Results — including null and negative results — are recorded as `EV-` evidence with the
pre-registered MDE.
