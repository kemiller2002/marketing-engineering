# Workstream EI: Mercatus and Echelon integration

Status: research findings, 2026-12-06. Requirement proposals only. Nothing here authorizes
implementation, and no supporting repository was modified.

Research questions: RQ-EI-01 (what Mercatus and nearby Echelon systems can support, and
where the gaps are) and RQ-EI-02 (how marketing knowledge should be represented for agents
within Echelon standards).

## Documents

| Document | Purpose |
|---|---|
| [`system-boundaries.md`](system-boundaries.md) | What each system is responsible for, and what it is not, as checked against its own files at a recorded commit |
| [`capability-gap-analysis.md`](capability-gap-analysis.md) | 13 marketing capabilities × systems, each marked exists / partial / planned / absent / unknown, with evidence |
| [`../../requirements/`](../../requirements/README.md) | Proposed requirements `REQ-ME-<SYS>-NN` for each system (status: proposed) |
| [`../../methodology/knowledge-specification.md`](../../methodology/knowledge-specification.md) | Structured knowledge specification for marketing knowledge (RQ-EI-02) |
| [`../../schemas/`](../../schemas/) | JSON Schemas (Draft 2020-12) for source, evidence, artifact, distribution-asset, economic-assumption and experiment-result records |
| `data/sources/ei.yaml`, `data/evidence/ei.yaml` | SRC-EI-001 to SRC-EI-048 and EV-EI-001 to EV-EI-032 |

## Method

1. Read each system's README, charter, requirements, current-state and architecture files.
   Where it was useful, also read its domain code or schemas. All reading was done in
   read-only local clones of the public repositories.
2. Used the Echelon Registry (`registry/systems.json`, `registry/systems-v2.json`,
   `portfolio/`) to find systems, registered capabilities and other relevant repositories.
3. Decided absence findings with keyword searches plus reading of the named files. Each
   such finding states that limit (for example EV-EI-004 and EV-EI-005).
4. Pinned every source to a commit:

| Repository | Commit | HEAD date |
|---|---|---|
| mercatus | `5266545` | 2026-11-30 |
| echelon-registry | `f26c9b7` | 2026-12-03 |
| echelon-knowledge-store | `8305b8b` | 2026-11-26 |
| echelon-diagnostic-framework | `2ec513e` | 2026-11-30 |
| echelon-foundry | `6391ae4` | 2026-11-26 |
| praxis | `1ddcb55` | 2026-12-04 |
| ordo | `ced30e3` | 2026-12-03 |
| dokimos | `3cbb1df` | 2026-11-30 |
| signal | `20afb0f` | 2026-12-04 |
| clarity | **not accessible** (SRC-EI-047) | — |

The repository `kemiller2002/clarity` could not be accessed in this session. Every
statement about Clarity here comes from public sibling repositories (EV-EI-030) and has low
confidence. The Registry does not name a `clarity` system. It names `clarity-service`, a
registered system with no documented responsibilities, and `clarity-framework`, an
unregistered content repository (EV-EI-013).

## Principal findings

1. **Mercatus is the right home for most marketing-engineering capabilities, but it is
   mostly requirements.** Its requirements already cover hypotheses, evidence, campaigns,
   experiments, assets, claim governance, signals, commercial memory, cost and decisions
   (EV-EI-007, EV-EI-008, EV-EI-009). The only code is an F# domain core for the first
   slice (EV-EI-002). Campaigns, experiments, assets and decisions are not implemented
   (EV-EI-003). Mercatus serves Echelon's own commercial work (EV-EI-010).
2. **Mercatus models accounts, not audiences.** Mercatus has no creator, no owned audience
   and no distribution asset as a first-class entity. Partner channels appear only as
   hypotheses (EV-EI-004). These are the largest conceptual gaps for a program built around
   distribution as an asset (HY-ME-2026-002, HY-ME-2026-012).
3. **Experiment rigor is specified procedurally, not statistically.** Mercatus requires
   pre-declared signals, stopping rules, costs and retained negative results. Its
   requirements do not mention holdouts, control groups, power planning or incrementality
   estimation (EV-EI-005), which HY-ME-2026-013 makes central. Its principles do match the
   program's: attention is not demand, and attribution is a model (EV-EI-006).
4. **No marketing or commercial capability is registered anywhere** (EV-EI-011). By the
   Registry invariant, integrations must be optional capabilities whose executables belong
   to the receiving system (EV-EI-012). So every cross-system proposal here is written as
   "system X may provide capability Y", and nothing becomes a hard dependency.
5. **Several systems in the brief do something narrower than their labels suggest:**
   - Signal is a survey and assessment engine with no personal data and no free text, not
     a customer-feedback platform (EV-EI-018).
   - Ordo provides semantic state-transition primitives and a method, not workflow
     orchestration. Praxis orchestrates agent work (EV-EI-023).
   - Dokimos verifies code quality and completion claims, not research or commercial
     evidence (EV-EI-024, EV-EI-014).
   - EDF is a diagnostic grammar. Its own benchmarks found it adds nothing for model
     analyzers, and its value for people is untested (EV-EI-015, EV-EI-016).
6. **No Echelon system verifies research evidence.** The only countermeasure the Knowledge
   Store found to work against agents fabricating sources was an explicit integrity policy
   (EV-EI-027). Checking whether a source exists catches missing sources, not misstated
   ones.
7. **For representation, the Knowledge Store's answer applies directly:** keep Markdown
   and YAML canonical, compile and validate it, and use F# for the compiler, not for
   storage (EV-EI-025, EV-EI-026). This repository already follows that. Its ID formats
   and enumerations are not yet Praxis-compatible, though (EV-EI-019, EV-EI-020).
   `methodology/knowledge-specification.md` proposes a mapping rather than a migration.

## Hypothesis assessments (for the synthesis function; hypotheses not edited)

| Hypothesis | Assessment from this workstream |
|---|---|
| HY-ME-2026-001 | No evidence either way. Mercatus' requirements describe marketing as explicit state, transitions and evidence, which is a design bet on this hypothesis, not a test of it. |
| HY-ME-2026-005 | Mechanism only: Mercatus commercial memory (EV-EI-009) and Knowledge Store `repo:ID` federation (EV-EI-029) would make cross-product transfer *recordable*. Neither tests whether knowledge transfers with predictive value. |
| HY-ME-2026-009 | Weakly relevant. Mercatus forbids mechanical cross-selling and treats brand architecture as a hypothesis (EV-EI-032). It covers one organization's offerings, not shared versus product-specific audiences. No evidence. |
| HY-ME-2026-013 | Design alignment only (EV-EI-006). Not evidence. |
| HY-ME-2026-016 | Mercatus specifies atomization with lineage and claim-scope preservation (EV-EI-007). Designed, not tested. No evidence. |

None of the EI evidence records support or contradict a hypothesis. They describe systems,
not the marketing world.

## Integrity notes

- The new schemas were run against every existing record: 389 sources, 345 evidence
  records and 31 artifacts at the last check. That turned up four things in files owned by
  other workstreams. EI did not edit those files.
  - The rule "model output may not support a hypothesis" flagged two `model-output`
    records: EV-AI-022 (`supports: [HY-ME-2026-004]`) and EV-CM-025
    (`supports: [HY-ME-2026-013]`). Under the integrity policy a model output is not
    validation, so both should use `qualifies` instead.
  - Four artifacts in `data/artifacts/bc.yaml` (ART-BC-009, -014, -024, -025) have
    free-text `published` values. The artifact schema adds `published_note` so the date
    can stay machine-readable.
  - The artifact schema was written to accept the field set the BC workstream already uses
    rather than replace it.
  - Many source records store `published` as a bare YAML integer year. The schemas now
    accept this explicitly.
- No private repository was read. No private Echelon strategy, prioritization or budget
  appears here. Requirement proposals are generic capability recommendations against
  public requirements.

## Open questions

- What does Clarity (`clarity-service`, `clarity-framework`) actually implement? This is
  blocked on access.
- Will Mercatus extend beyond business-to-business account selling to consumer and
  audience-led products? This is an owner decision. Mercatus' charter scopes it to
  Echelon's own commercial work.
- Should the Knowledge Store compiler, once integrated with Praxis, be pointed at this
  repository's records? See REQ-ME-EKS-01.
