# Structured knowledge specification for marketing knowledge

Status: proposed, 2026-12-06 (workstream EI, RQ-EI-02). It extends
[`record-conventions.md`](record-conventions.md) (DEC-ME-2026-001) and does not replace
it. Changes to adopted conventions need a decision record.

Evidence base:

- Echelon Knowledge Store research (EV-EI-025 to EV-EI-029)
- Praxis record schemas (EV-EI-019, EV-EI-020)
- Mercatus domain model (EV-EI-021, EV-EI-022)

## 1. Position

This repository should **not** invent a marketing knowledge format. The Knowledge Store
found that Markdown with typed YAML front matter is answered at ceiling accuracy by
capable agents, that changing syntax yields at most marginal gains, and that the value
lies in compiling and validating records: derived links, authority, staleness,
diagnostics and task packages (EV-EI-025). This repository already follows that pattern.
The specification therefore does three things:

1. It names the marketing record kinds and their fields, relations and uncertainty
   representation (§2 to §5).
2. It maps them deterministically onto Praxis and Mercatus, so records can be exported or
   imported without a second canonical format (§6).
3. It recommends validator and compiler improvements instead of a new type system (§7,
   §8).

## 2. Principles

| # | Principle | Source |
|---|---|---|
| P1 | Markdown and YAML in this repository are canonical. Registers, inverse links and standing are **generated**, never hand-maintained. | EKS accepted ideas 1–2; DEC-ME-2026-001 |
| P2 | Claims and the evidence for them are different records. Links are authored on the evidence side (`supports`, `contradicts`, `qualifies`), and inverse lists are derived. | EV-EI-028 |
| P3 | Five epistemic kinds are always explicit: observation, source-reported claim, inference, model output, literature finding. | AGENTS.md §1.4 |
| P4 | Source quality, verification state and claim confidence are separate fields and are never combined automatically. | EV-EI-028 |
| P5 | Confidence is qualitative (`very-low`…`high`). Numeric scores are rejected until something calibrates them. | EKS rejected ideas |
| P6 | Standing (Unassessed, Supported, Contested, Refuted) is derived from links. Declared `status` is an owner's judgment, and disagreement between the two is a finding. | EV-EI-028 |
| P7 | No model output, simulation or dry run is real-world validation. Such records may *qualify* a hypothesis, never *support* it. | AGENTS.md §1.5 |
| P8 | Absence must be recorded as such (`unknown`, `unresolved`, negative observation), never as a guess. | AGENTS.md §1.3; Mercatus PRD-26.4 |
| P9 | Every fact has one authoritative owner. Other repositories reference it as `repo:ID` and never copy it. | EV-EI-029; Mercatus DSM-22 |
| P10 | Structural validity is not truth. Agent-authored evidence needs a source-verification review. | EV-EI-027 |
| P11 | This repository is public. Real audience, creator or customer records belong in a private commercial store (Mercatus PRD-27.2), never here. | AGENTS.md §2 |

## 3. Record kinds

"Adopted" means already in `record-conventions.md`. "Proposed" means introduced here and
not yet validated by `tools/validate.py`.

| Kind | Id / reference | Location and format | Schema | Status | Echelon counterpart |
|---|---|---|---|---|---|
| Research question | `RQ-NN`, `RQ-<WS>-NN` | `registers/research-questions.md` table | — | adopted | none (Praxis has missions and work items, not RQs) |
| Source | `SRC-<WS>-NNN` | `data/sources/<ws>.yaml` | `schemas/source.schema.json` | adopted | Praxis evidence `source_*` fields; Mercatus `Source` entity (PRD-03) |
| Evidence / claim | `EV-<WS>-NNN` | `data/evidence/<ws>.yaml` | `schemas/evidence.schema.json` | adopted | Praxis `EV-`; Mercatus Observation and Evidence |
| Counterclaim | an evidence record linked by `counterclaims` | as evidence | evidence schema (`counterclaims`) | proposed field | Mercatus Evidence `Contested` with contradictions |
| Hypothesis | `HY-ME-2026-NNN` | `registers/hypotheses/*.md` front matter | Praxis hypothesis schema (shape) | adopted | Praxis `HY-`; Mercatus MarketHypothesis, ProblemHypothesis |
| Experiment protocol | `EX-ME-2026-NNN` | `experiments/*.md` front matter | Praxis experiment schema (shape) | adopted | Praxis `EX-`; Mercatus Experiment (DSM-14) |
| Experiment result | `RES-ME-2026-NNN` | `data/results/<ws>.yaml` or `experiments/<EX>/RESULT.md` | `schemas/experiment-result.schema.json` | proposed | Praxis evidence with `evidence_type: test-result`; Mercatus Outcome and LearningRecord |
| Decision | `DEC-ME-2026-NNN` | `decisions/*.md` front matter | — | adopted | Praxis `DF-`; Mercatus Decision (DSM-21) |
| Content artifact | `ART-<WS>-NNN` | `data/artifacts/<ws>.yaml` | `schemas/artifact.schema.json` (accepts the BC field set; adds optional normalized fields) | adopted id, proposed schema | Mercatus Asset (DSM-16), canonical and variant (PRD-12) |
| Distribution asset | `DA-<WS>-NNN` | `data/distribution-assets/<ws>.yaml` | `schemas/distribution-asset.schema.json` | proposed | none yet (REQ-ME-MERCATUS-01) |
| Economic assumption | `EA-<WS>-NNN` | `data/economic-assumptions/<ws>.yaml` | `schemas/economic-assumption.schema.json` | proposed | none yet (REQ-ME-MERCATUS-06) |
| Company | `company:<slug>` | `data/entities/companies.yaml` (slug, name, public URL, type, sources) | — | proposed | Mercatus Organization (PRD-08) |
| Audience | `audience:<slug>` | `data/entities/audiences.yaml` (definition, inclusion criteria, evidence) | — | proposed | Mercatus ICP (account-level); AudienceHypothesis proposed (REQ-ME-MERCATUS-04) |
| Channel | `channel:<slug>` | `data/vocabularies/channels.yaml` (controlled vocabulary: email, website, tiktok, …) | — | proposed | Mercatus channels (PRD-13) and ChannelPolicy |
| Relationship | a typed field on the record (§4) | inside records | — | adopted pattern | EKS relation kinds |
| Uncertainty | fields on every record (§5) | inside records | — | adopted pattern | EKS epistemic model; Mercatus Validity |

Notes:

- **Claim versus evidence.** In this repository an evidence record *is* a claim, with its
  kind, sources and confidence. "Claim" at the hypothesis level means a hypothesis record,
  whose standing is derived from evidence links. A counterclaim is an evidence record
  asserting something incompatible with another evidence record. Both are kept, the pair
  is linked with `counterclaims` (symmetry derived), and the conflict is not resolved by
  deleting either one.
- **Companies and named people.** Companies are entities. Individuals appear only as the
  public professional author or creator string on a source or artifact, never as entity
  records (AGENTS.md §2).
- **Audiences in this repository** are research constructs ("UK independent gym owners"),
  not member lists.

## 4. Relations

Each relation is stored on one side only. The inverse is derived. "Review" means a change
to the target should flag the dependent for review (EKS change-propagation direction).

| Field | From → To | Meaning | Change to … triggers review of … |
|---|---|---|---|
| `sources` | EV, ART, DA, EA → SRC | provenance | SRC → EV/ART/DA/EA |
| `supports` / `contradicts` / `qualifies` | EV, RES → HY | epistemic bearing | EV → HY (standing recomputed) |
| `counterclaims` | EV ↔ EV | incompatible claims | either → the other |
| `derived_from` | EV → EV; ART → ART | inference lineage; content derivatives | source → derived |
| `research_questions` | HY → RQ | question served | HY → RQ status |
| `tests_hypotheses` | EX → HY | protocol scope | HY wording → EX |
| `experiment` | RES → EX | result of protocol | EX protocol change → RES (deviation) |
| `claims` | ART → EV | factual claims an artifact makes or that are made about it | EV → ART (claim governance, Mercatus PRD-30) |
| `economics.*` | DA → EA | cost and decay assumptions | EA → DA |
| `overlaps_with` | DA ↔ DA | audience overlap | either → the other |
| `used_by` | EA → model file | parameter consumption | EA → model outputs (re-run) |
| `subjects` | EV → company:/audience:/channel:/ART/DA/EA | what the claim is about | none (index only) |
| `supersedes` / `superseded_by` | any → same kind | history | none (history), but supports from a superseded record are flagged |
| `repo:ID` | any → external record | cross-repository reference (EKS) | external change → review if pinned `@version` changes |

Prose mentions of IDs are not dependency edges. EKS measured their precision at 0.26.

## 5. Uncertainty representation

| Dimension | Where | Values |
|---|---|---|
| Epistemic kind | evidence `kind` | observation, source-reported-claim, inference, model-output, literature-finding |
| Source grade | source `quality` | A–E (fit of the source type for its use) |
| Source independence | source `independence` | independent, affiliated, self-reported |
| Retrieval | source `verification` | verified-primary … unverified-recall, unavailable, contradicted |
| Claim confidence | evidence and hypothesis `confidence` | very-low, low, medium, high |
| Validation level | hypothesis `validation` | none, observational, experimental |
| Quantity uncertainty | EA `low`/`high`/`distribution`; RES `interval_*` | numeric ranges, not point estimates alone |
| Measurement basis | DA `size.basis`, ART `metrics_observed.basis`, RES `outcomes.basis` | measured-internal, platform-displayed, self-reported, third-party, modelled, assumption |
| Freshness | evidence `valid_until`; source `accessed` | date; stale after the horizon |
| Unknown | any field | the literal `unknown`, or `null` for numbers; never a guessed value |
| Negative knowledge | evidence `kind: observation` whose claim states what was searched, where, how, and that nothing was found; method in `limitations` | e.g. EV-EI-004 |

Derived standing is computed per hypothesis from its links:

- **Unassessed**: no links.
- **Supported**: at least one `supports` from a non-model record and no `contradicts`.
- **Contested**: both `supports` and `contradicts`.
- **Refuted**: `contradicts` only, at confidence medium or higher.

`qualifies` never changes standing.

## 6. Compatibility with Echelon standards

### 6.1 Evaluation of current conventions

| Aspect | This repository | Praxis (`1ddcb55`) | Assessment |
|---|---|---|---|
| Canonical format | Markdown and front matter for HY, EX, DEC; YAML lists for SRC, EV, ART | Markdown and front matter, one file per record | Compatible in kind. The YAML-list layer is a recorded deviation (DEC-ME-2026-001). EKS can be asked to compile lists (REQ-ME-EKS-01). |
| Generated registers | yes (`tools/validate.py`) | yes (`praxis registry build`) | Compatible |
| Hypothesis/experiment status enums | identical to Praxis | `proposed…withdrawn`; `proposed…cancelled` | Compatible |
| Confidence enum | very-low…high | very-low…very-high | Compatible (subset). Avoid `medium-high` (Praxis drift, EV-EI-020). |
| ID pattern | `HY-ME-2026-` + 3 digits; `SRC-/EV-<WS>-NNN` with no year; `DEC-` | `PREFIX-AREA[-AREA]-YYYY-NNNN` (4-character suffix), prefixes RP, JR, EV, HY, TH, EX, DF, … | **Not compatible.** No current id validates against Praxis `artifact-metadata`. |
| Evidence typing | `kind` (epistemic) | `evidence_type` primary, secondary, derived, test-result (provenance distance) | Different axes. Mappable (§6.2). |
| Evidence links | `supports`, `contradicts`, `qualifies` on evidence; hypothesis-side lists also exist | `supports`, `contradicts` on evidence; `supporting_evidence` on claims (both sides; 28 asymmetric pairs per EKS) | Compatible for supports and contradicts. `qualifies` has no Praxis equivalent. Hypothesis-side lists should be generated. |
| Sources | separate records | embedded `source_title`, `source_uri`, `source_date`, `retrieved` per evidence | Mappable on export (one evidence file per evidence × primary source) |
| Decisions | `DEC-ME-2026-NNN` | `DF-<AREA>-YYYY-NNNN`, no dedicated schema | Mappable |
| Integrity policy | in AGENTS.md | recommended by EKS for knowledge-write contracts | Ahead of the standard |

### 6.2 Recommended compatibility approach: map and export, do not rename now

Renaming every id now would break references across all workstreams mid-research for no
reader benefit. EKS found that syntax changes do not move accuracy. Instead:

1. **Deterministic id mapping**, used only by an export step. Generated outputs go to a
   build directory and are never hand-edited.

   | Local | Praxis-form export |
   |---|---|
   | `HY-ME-2026-` + NNN | `HY-ME-2026-` + NNN zero-padded to 4 digits |
   | `EX-ME-2026-` + NNN | `EX-ME-2026-` + 4 digits |
   | `DEC-ME-2026-` + NNN | `DF-ME-2026-` + 4 digits |
   | `EV-<WS>-NNN` | `EV-ME-<WS>-2026-` + 4 digits (area segments `ME-<WS>` satisfy the Praxis pattern) |
   | `SRC-<WS>-NNN` | no Praxis record; becomes `source_*` fields on each exported evidence record, with the local id kept in `tags` |
   | `RES-ME-2026-` + NNN | `EV-ME-RES-2026-` + 4 digits with `evidence_type: test-result` |

2. **`evidence_type` derived from `kind` and source verification.** It is a pure function,
   not a stored field (P1):

   | `kind` | Best source `verification` | Praxis `evidence_type` |
   |---|---|---|
   | observation, source-reported-claim, literature-finding | verified-primary | `primary` |
   | observation, source-reported-claim, literature-finding | verified-secondary, partially-verified | `secondary` |
   | inference, model-output | any | `derived` (and keep `kind` as a tag; model output never `supports`) |
   | real-world experiment result (RES) | — | `test-result` |
   | any | unverified-recall, unavailable only | **not exported** as evidence. It may be exported only as a `JR-` journal note. |

3. **`qualifies`** is exported as a tag `qualifies:<HY>`. A Praxis relation kind could be
   proposed later if other repositories need it.
4. **Mercatus import mapping** (if REQ-ME-MERCATUS-07 is implemented): exported evidence
   enters Mercatus as Captured Observations. Observation and source-reported-claim kinds
   become `SourceEvidence` and inference and model-output kinds become `AgentInference` on
   promotion. `valid_until` maps to the Mercatus validity window. Acceptance stays human
   (DSM-05).
5. **When to migrate for real.** If this repository installs Praxis (`praxis init`), run a
   one-time migration that keeps old ids as `supersedes` aliases. Until then the export is
   enough.

## 7. F# typed representations and compiler-generated outputs

**Question.** Would typed F# representations, or compiler-generated outputs, improve this
repository's knowledge?

**Evidence.**

- EKS measured F# source as a knowledge format at +75% metadata tokens over YAML.
- F# source cannot be read safely without the F# compiler, and evaluating it executes
  code.
- Using the F# compiler as a validator of knowledge-as-code catches typos and dangling ids
  but not semantic errors.
- Every typing benefit was obtained by deriving a typed view from Markdown (EV-EI-026).
- The errors that matter most here, fabricated or misstated sources and overclaimed
  confidence, passed every structural check in EKS trials (EV-EI-027).

**Assessment by option.**

| Option | Verdict | Reason |
|---|---|---|
| F# records as the canonical store | **Reject** | Token cost, execution risk, ids become schema. It would also be a competing format, exactly what the brief forbids. |
| F# compiler as the validator of this repository's data | **Reject for now** | It would duplicate what `tools/validate.py` and the JSON Schemas already check (ids, enums, references, overclaim rules) and adds a .NET toolchain to a research repository. It catches nothing semantic. |
| An F# typed domain model at the *receiving system's* boundary | **Recommend, but owned by Mercatus** | Mercatus already decodes into F# types with smart constructors and transition guards (EV-EI-022). If research records are imported, Mercatus' decoders are where typing enforces invariants (Registry: the receiving system owns transformation). |
| Compiler-generated outputs (registers, inverse links, derived standing, staleness reports, per-workstream task packages) | **Adopt, regardless of language** | The EKS gains (half the agent time, edit mistakes caught, no stale hand-maintained views) come from *compilation*, not from F#. This repository already generates registers. Extend that (§8) and adopt the EKS compiler through Praxis when it is released. |
| JSON Schemas (`schemas/`) | **Adopt as the language-neutral contract** | Any consumer can validate records without sharing a type system. Mercatus could generate F# DTOs from them if it chooses. |

**Recommendation.**

- No F# in this repository.
- Keep YAML and Markdown canonical, use JSON Schemas as the contract and the Python
  validator as the compiler.
- Spend the effort on a source-verification review (REQ-ME-PRAXIS-04) and on generated
  views.

**Revisit when** either of these happens:

- (a) EKS ships a Praxis-integrated compiler that can ingest these records
  (REQ-ME-EKS-01). Then switch to it rather than grow the local validator.
- (b) Records begin to flow into Mercatus. Then typing happens at Mercatus' boundary.

Confidence: medium. It rests on one research program (EKS) with one model family and
short tasks.

## 8. Recommended changes to `tools/validate.py`

`tools/validate.py` belongs to the synthesis function and was not edited by EI. These are
proposals, in priority order:

1. **Validate records against `schemas/*.json`** with `jsonschema` (Draft 2020-12).
   Normalize YAML `date` objects to ISO strings first. Bare-year integers are accepted by
   the schemas.
2. **Enforce P7.** Reject `model-output` evidence with non-empty `supports`. The schemas
   already encode this rule. At the time of writing it flags two records in other
   workstreams (EV-AI-022, EV-CM-025).
3. **Load the proposed record kinds**: `data/artifacts`, `data/distribution-assets`,
   `data/economic-assumptions`, `data/results`. Add their ids to `known` and check their
   references.
4. **Extend `ID_REF`** to `ART-`, `DA-`, `EA-`, `RES-`, `DEC-` and `RQ-`. `RQ` ids should
   be checked against `registers/research-questions.md`. Also allow 4-digit `EX-` and
   `HY-` suffixes, so a later Praxis migration does not break link checking.
5. **Derive hypothesis evidence lists and standing.** Compute supporting, contradicting
   and qualifying evidence from evidence records, and add a derived-standing column to
   `hypothesis-register.md`. Warn when front-matter `supporting_evidence` or
   `contradicting_evidence` disagrees with the derived lists (EKS
   `evidence-link-asymmetry`) and when declared `status` disagrees with derived standing.
6. **Repository sources must be commit-pinned.** A `source_type: repository` URL must
   contain a commit SHA (`/blob/<sha>/` or `/tree/<sha>/`).
7. **Freshness.** Warn when `valid_until` has passed, or when a medium- or high-confidence
   evidence record rests on sources accessed more than 180 days earlier (EKS default
   horizon).
8. **Severity levels.** Distinguish error, warning and requires-review, and make only
   calibrated rules blocking (EKS accepted idea 13).
9. **Optional `--export-praxis DIR`.** Emit the §6.2 mapping to a build directory, never
   committed, so Praxis or EKS tooling can consume the records.
10. **Workstream code check.** `workstreams` values must be in the conventions list.

## 9. Worked pattern (placeholders only)

```yaml
# data/distribution-assets/<ws>.yaml   (hypothetical illustration; not evidence)
- id: DA-<WS>-NNN
  name: "Hypothetical practitioner newsletter"
  asset_type: owned-email-list
  control: owned
  status: hypothetical
  permission_basis: explicit-opt-in
  portability: high
  size: {value: null, unit: subscribers, basis: assumption, unique: true}
  economics: {acquisition_cost: [EA-<WS>-NNN], decay: [EA-<WS>-NNN]}
  sources: []
  limitations: "Illustration for the schema; no real asset."
```

An agent answering "what do we believe about owned newsletters, and why?" should follow
these links in order:

1. DA → EA: assumptions and their basis.
2. EV records with `subjects` containing the DA, or linked to HY-ME-2026-012.
3. Derived standing of HY-ME-2026-012.
4. Counterclaims.

Each step must state what is unknown.
