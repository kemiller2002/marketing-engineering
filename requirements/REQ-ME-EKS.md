---
system: echelon-knowledge-store
repository: kemiller2002/echelon-knowledge-store
read_at_commit: 8305b8b
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Echelon Knowledge Store

Context: the Knowledge Store recommends compiling Markdown and front matter, keeping it
canonical, and never becoming a second authority (EV-EI-025, EV-EI-029). It is a research
repository with no released packages.

### REQ-ME-EKS-01: Compile YAML-list research records

Status: proposed · Priority (research view): medium · Gap: G-10

**Statement.** The compiler SHOULD be able to ingest research records stored as YAML lists
(one file per workstream, many records per file), as used in this repository for sources
and evidence. Each list item is treated as a record with a path and item index, so that
derived links, inverse `supporting_evidence`, staleness and EKS0027 (source existence)
apply to them.

**Rationale.** High-volume, fine-grained records make one file per record costly. That is
the reason for the local deviation recorded in DEC-ME-2026-001. The alternative is a
conversion script that emits one Markdown file per record. Either way, the EKS rules
should run on the same knowledge.

**Acceptance.**

- (a) A diagnostic on a list item reports file, item index and id.
- (b) Content digests are per item, so a change to one record does not mark the whole file
  stale.

### REQ-ME-EKS-02: Transfer and applicability relation kinds

Status: proposed · Priority (research view): low · Gap: G-08

**Statement.** The relationship model SHOULD define typed relations for applying knowledge
across contexts:

- `applied_to` (pattern → context)
- `predicted` (transfer → expected result)
- `observed` (transfer → result)

Each has a specified change-propagation direction, as EKS requires for all relation
kinds.

**Rationale.** HY-ME-2026-005 cannot be tested from records whose transfer links are
untyped associations. EKS found typed relations reach precision 1.0, against 0.12 for
untyped ones (SRC-EI-036).

### REQ-ME-EKS-03: Source-claim correspondence advisory

Status: proposed · Priority (research view): medium · Gap: G-09

**Statement.** In addition to EKS0027 (the source exists), the compiler SHOULD emit
`RequiresReview` diagnostics for patterns associated with misstated sources:

- evidence whose only sources are `unverified-recall` or `unavailable` while its
  confidence is medium or higher
- evidence citing a repository source without a commit-pinned URL
- `model-output` evidence linked with `supports`
- quantitative claims whose source record has no `limitations`

**Rationale.** These are cheap structural proxies. They do not detect misstatement, but
they route the right records to human review (EV-EI-027). The overclaim rule already runs
in this repository's `tools/validate.py`. The `model-output` rule found one live case in
this repository during this research.

**Acceptance.** Each rule ships with a wiring test and a calibration run before it can be
made blocking (EKS accepted ideas 10 and 13).
