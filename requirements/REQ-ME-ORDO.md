---
system: ordo
repository: kemiller2002/ordo
read_at_commit: ced30e3
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Ordo

Context: Ordo is the semantic authority for legal state and provides executable
primitives, including bounded decisions. It is not a workflow scheduler (EV-EI-023).
Marketing workflows belong to Mercatus, built with Ordo primitives.

### REQ-ME-ORDO-01: Pre-declared stopping rules as bounded decisions

Status: proposed · Priority (research view): low · Gap: G-03

**Statement.** Ordo's method or templates MAY include a pattern for experiments whose
transitions are guarded by a *pre-declared* stopping rule:

- the rule is fixed before Running
- evaluating it is a pure function of recorded outcomes and time
- "stop for harm", "stop for futility" and "stop for success" are distinct transitions,
  each with its own evidence requirement

**Rationale.** Mercatus requires stop rules (DSM-11, CEX) but leaves their semantics open.
Optional stopping is a known source of false positives in marketing tests. Encoding the
rule as an Ordo bounded decision makes peeking-driven stops illegal states rather than
policy violations.

**Boundary.** It is a pattern for adopters, not a new Ordo capability or dependency. No
statistical method is mandated.
