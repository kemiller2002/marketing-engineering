---
system: clarity (clarity-service / clarity-framework)
repository: kemiller2002/clarity (not accessible); Registry lists kemiller2002/clarity-service and kemiller2002/clarity-framework
read_at_commit: none
status: proposed-conditional
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Clarity (conditional)

**These proposals are conditional.** The Clarity repository named in the brief could not
be accessed (SRC-EI-047). Everything known comes from public siblings: the Echelon Foundry
site, Mercatus scenarios and the Registry (EV-EI-030, confidence low). Each proposal
applies *only if* Clarity's actual scope includes recording decisions with evidence,
assumptions, alternatives and reversibility. Otherwise it should be withdrawn. Mercatus
must not depend on Clarity (PRD-17: "SHOULD NOT be mechanically forced into every
decision").

### REQ-ME-CLARITY-01: Marketing decision templates

Status: proposed-conditional · Priority (research view): low · Gap: G-13

**Statement.** If in scope, Clarity MAY offer decision templates for recurring marketing
decisions:

- scale, continue or stop an experiment
- build or rent a distribution asset
- engage a creator or partner
- centralize or federate a marketing function (HY-ME-2026-009)

Each template captures the evidence ids, economic assumption ids, value of information
and reversibility.

**Acceptance.**

- (a) The output is referenceable by a stable id from a Mercatus Decision
  (REQ-ME-MERCATUS-10).
- (b) The Mercatus decision is complete without it.

### REQ-ME-CLARITY-02: Reconsideration triggers as data

Status: proposed-conditional · Priority (research view): low · Gap: G-13

**Statement.** If in scope, Clarity SHOULD express reconsideration triggers as a
machine-readable condition: a metric and threshold, a date, or an evidence id class. A
receiving system can then turn them into obligations without interpreting prose.
