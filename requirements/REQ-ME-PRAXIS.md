---
system: praxis
repository: kemiller2002/praxis
read_at_commit: 1ddcb55
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Praxis

Context: Praxis owns canonical research records and agent execution governance
(EV-EI-019). Marketing research repositories should be able to adopt Praxis records
without inventing a competing format.

### REQ-ME-PRAXIS-01: Align research-record schemas with corpus practice

Status: proposed · Priority (research view): medium · Gap: G-10

**Statement.** Praxis SHOULD resolve the drift between its schemas and its own records.

- Evidence records use `evidence_type` values outside the enum (`repository-observation`,
  `comparative-synthesis`, `comparative-institutional-observation`), and decision records
  use `confidence: medium-high` (EV-EI-020).
- Praxis SHOULD either extend the enum with documented meanings or migrate the records.
- It SHOULD consider an optional, separate field for epistemic kind (observation,
  source-reported claim, inference, model output, literature finding), distinct from
  `evidence_type`, which describes provenance distance (primary, secondary, derived,
  test-result).
- It SHOULD add a decision schema for `DF-` records, which today are validated only by
  artifact metadata.

**Rationale.** Downstream research repositories, this one included, need a stable target
to map to (`methodology/knowledge-specification.md` §6). EKS's epistemic model already
separates source reliability from claim confidence (EV-EI-028).

**Acceptance.**

- (a) `praxis validate` reports no enum violations on the Praxis corpus.
- (b) The meaning of each enum value is documented.

### REQ-ME-PRAXIS-02: Experiment design fields

Status: proposed · Priority (research view): medium · Gap: G-03

**Statement.** The experiment schema, which today requires only id, title, status and
tested hypotheses, SHOULD define *optional* fields for:

- design type
- unit of assignment
- comparison or control
- primary metric
- planned sample or duration
- stopping rule
- preregistration reference
- `result_kind`: real-world, simulation or dry-run

**Rationale.** Applies to all Praxis research, not only marketing. The EDF benchmarks show
the value of preregistration. A schema field makes simulation-versus-reality distinctions
machine-checkable.

**Acceptance.**

- (a) Existing records remain valid (all new fields optional).
- (b) A validator rule flags hypotheses moved to `supported` solely by simulation or
  dry-run results.

### REQ-ME-PRAXIS-03: Link execution cost to work outcomes

Status: proposed · Priority (research view): medium · Gap: G-05

**Statement.** Praxis execution telemetry SHOULD let a consumer obtain, by work item or
execution id, the model, the token measurements and, where an adapter supplies it, the
cost, with `unavailable` distinct from zero (already a Praxis principle). It MAY expose
this as a queryable capability (proposed id `execution.cost.query`) so that receiving
systems (e.g. Mercatus, REQ-ME-MERCATUS-05) can reference agent cost without reading
Praxis storage.

**Acceptance.**

- (a) A query for an execution without cost data returns `unavailable`, not 0.
- (b) Results carry the telemetry record id and digest.

### REQ-ME-PRAXIS-04: Source-verification review state for agent-authored evidence

Status: proposed · Priority (research view): high · Gap: G-09

**Statement.** Praxis SHOULD support an optional review state, or obligation, on evidence
records authored by agents. It records that a second actor, a human or an independently
instructed agent, checked that the cited source exists *and* supports the claim as
worded. The checker, the date and the outcome are recorded.

**Rationale.** In EKS write-path trials, fabricated or misstated sources passed every
structural check (EV-EI-027). Only an integrity policy prevented them. A review state makes
the check visible and auditable.

**Acceptance.**

- (a) Evidence can be listed by verification-review status.
- (b) The reviewer's identity is distinct from the author's.
- (c) Validation stays non-blocking until rules are calibrated (EKS accepted idea 13).

**Boundary.** It does not claim to detect misstatement automatically.
