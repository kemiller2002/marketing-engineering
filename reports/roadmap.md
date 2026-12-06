# Prioritized research and implementation roadmap

Status: proposed, 2026-12-06. Nothing here is authorized. Each phase names its gate.

## Phase 1 — Desk research completion (no authorization needed; 2–4 weeks of agent time)

1. Re-verify partially-verified sources; retrieve unverified-recall items (see
   `agents/CONTINUATION.md`).
2. Fill evidence gaps that decide hypotheses: review time per AI draft (HY-ME-2026-004);
   returns to content volume (HY-ME-2026-014); failure base rates (HY-ME-2026-007).
3. Independent review of this synthesis by a human or a different model family.
4. Pre-register analysis plans for the first experiment cohort.

## Phase 2 — Zero-cash instrumented pilot (gate: ODR-02, ODR-03, ODR-04)

Run in one B2B/professional-services unit and one consumer or open-source unit.

| Order | Experiment | Cash | Why first |
|---|---|---|---|
| 1 | EX-ME-2026-005 email holdout | $0 | Builds the measurement capability every other test needs |
| 2 | EX-ME-2026-002 research-artifact atomization | $0 | Tests the core content-leverage claim cheaply |
| 3 | EX-ME-2026-001 newsletter from zero | $120 | The "start from zero" question the BrainCandy case cannot answer |
| 4 | EX-ME-2026-008 self-reported attribution calibration | $0 | Cheap measurement method for small organizations |
| 5 | EX-ME-2026-007 knowledge transfer to a second context | $0 | Tests portfolio compounding of knowledge |

Exit: at least two experiments reach a pre-registered decision; measurement overhead is
recorded in hours and compared with decision value.

## Phase 3 — Bounded paid and partner tests (gate: Phase 2 results + budget authorization)

EX-ME-2026-003 (AI vs human, $400), -004 (waitlist vs deposit, $600), -006 (hooks with
sequential stopping, $600), -010 (B2B content to pipeline, $250), -012 (partner swap,
$300), -009 (commercialization load), -011 (portfolio cross-promotion).

Exit: hypotheses HY-ME-2026-001, -002, -004, -005 have experimental evidence in at least
one context; method v0.2 revised accordingly.

## Phase 4 — Systems requirements (gate: ODR-08 and Phase 3 evidence)

Adopt the Mercatus requirement proposals that experiments showed were needed (distribution
assets, experiment records with incrementality fields, creator engagements with
disclosure, cost records including human and model time), plus Praxis schema alignment and
a source-verification review state. No implementation before this gate.

## Phase 5 — Portfolio operating model (gate: two-unit evidence)

Stand up the federated model: central research/measurement/knowledge functions, local
audiences and brands. Review after four quarters against the HY-ME-2026-001 operational
test.

## Stop conditions for the program

- Phase 2 shows measurement overhead exceeds decision value in both units → narrow the
  program to methods and knowledge management; drop experimentation infrastructure.
- Knowledge-transfer test fails (no better than chance) → abandon central pattern library
  as a value claim; keep shared tooling only.
- Owned-audience experiment shows no incremental effect over holdout → deprioritize
  audience building in favour of product-led and partner channels.
