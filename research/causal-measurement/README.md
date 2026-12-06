# Workstream J — Causal measurement (CM)

Status: research output, 2026-12-06. Not authorization to run any experiment, spend
money or publish. Answers RQ-CM-01 provisionally and contributes to RQ-01 and RQ-08.

## Documents

| File | Content |
|---|---|
| [measurement-framework.md](measurement-framework.md) | Evidence ladder, method-selection guide, outcome hierarchy, attribution limits, MMM, CLV/cohorts |
| [small-sample-methods.md](small-sample-methods.md) | Power/MDE reality, sequential testing, Bayesian updating, pooling, value of information, qualitative integration |
| [decision-criteria.md](decision-criteria.md) | SCALE / REVISE / TERMINATE rules, guardrails, cost ceilings, time boxes, pre-registration template |
| [metric-distinctions-and-goodhart.md](metric-distinctions-and-goodhart.md) | Attention vs demand and five other distinctions; Goodhart mechanisms; anti-gaming controls |
| [`../../experiments/`](../../experiments/README.md) | Protocols EX-ME-2026-001 … 012 |
| [`../../models/measurement/`](../../models/measurement/README.md) | Pure-function power/MDE/sequential/decision helpers and the scenario numbers used in protocols |

Records: sources `SRC-CM-001…032` in `data/sources/cm.yaml`; evidence `EV-CM-001…027`
in `data/evidence/cm.yaml`.

## Headline findings (with evidence status)

1. **Observational attribution is unreliable even at scale** (literature: EV-CM-001,
   EV-CM-003, EV-CM-005, EV-CM-006). Large field experiments repeatedly show
   observational/attributed estimates diverging from randomized lift, usually upward.
2. **Measuring advertising returns is statistically expensive** (literature: EV-CM-002).
   For small organizations this is worse, not better (model output: EV-CM-024, EV-CM-025).
3. **Small budgets can resolve attention proxies but not demand** (model output:
   EV-CM-025). This creates structural pressure toward Goodhart-style proxy optimization
   (EV-CM-022) — a mechanism consistent with HY-ME-2026-013.
4. **Decision-oriented designs beat significance-oriented designs for small
   populations** (literature: EV-CM-007, EV-CM-011): Test & Roll sizing, value-of-
   information budgeting and lean experimentation.
5. **Peeking is a real, quantifiable hazard** (EV-CM-008, EV-CM-009); use
   always-valid inference or alpha spending (EV-CM-027).
6. **MMM is not a starting tool for zero-audience organizations** (inference EV-CM-014,
   from EV-CM-012, EV-CM-013).
7. **Self-reported attribution is uncalibrated** — no controlled validation found
   (EV-CM-020, EV-CM-021); EX-ME-2026-008 proposes one.

## Hypothesis assessments (for the synthesis function; registers not edited)

| Hypothesis | Assessment | Evidence |
|---|---|---|
| HY-ME-2026-013 engagement ≠ demand | Literature consistent for paid media (clicks/attributed conversions overstate incrementality); untested for organic engagement metrics. Suggest status `supported` at confidence `medium` for paid-media attribution, `low` overall; validation `none`. | EV-CM-001, -003, -005, -006, -017, -022, -025 (supporting); EV-CM-020, -021 (qualifying) |
| HY-ME-2026-001 marketing engineerable | Unresolved. Methods exist to make decisions repeatable and honest, but small-sample statistics cap predictability; no evidence compares organizations with vs without such loops. | EV-CM-002, -007, -008, -010, -012, -014, -026 (qualifying) |
| HY-ME-2026-008 small-org advantage | Qualified: decision-theoretic and lean-experimentation results favour fast cheap tests, but small orgs cannot measure paid-media ROI at conventional power. | EV-CM-007, -011, -019 (supporting/qualifying); EV-CM-002, -024, -025 (qualifying) |
| HY-ME-2026-012 owned vs rented | Email offers can be strongly incremental with effects invisible to redemption attribution (one platform); small lists cannot measure this at conventional power. | EV-CM-006, -024 |
| HY-ME-2026-005 knowledge transfer | Type M exaggeration means patterns "validated" by small tests will transfer worse than they appear. | EV-CM-010 |
| HY-ME-2026-009 federated centralization | Shared audiences create interference; experiments on shared lists need cluster designs. | EV-CM-018 |
| HY-ME-2026-014 content diminishing returns | Novelty decay means short tests overstate durable effects. | EV-CM-017 |

## Gaps

- Full texts of most papers were not read (abstract-level verification). Magnitudes
  of observational bias in Gordon et al. are not recorded.
- No small-organization (sub-10k audience) experimental literature found on newsletter
  incrementality, creator swaps or B2B content pipeline effects.
- GeoLift data requirements only partially verified (SRC-CM-028).
- No validation study of self-reported attribution found.
