---
system: echelon-registry
repository: kemiller2002/echelon-registry
read_at_commit: f26c9b7
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Echelon Registry

Context: the Registry is the discovery layer and must not contain business logic
(EV-EI-012). No commercial capability exists today (EV-EI-011).

### REQ-ME-REGISTRY-01: Reserve a commercial capability namespace

Status: proposed · Priority (research view): low · Gap: G-07

**Statement.** The Registry MAY record planned commercial capabilities (for example
`commercial.observation.submit`, `commercial.experiment.query`, `survey.result.export`,
`execution.cost.query`) under `plannedCapabilities` with a planned owner. This follows the
existing pattern for Chrona and Summa (QDI-079): planned ids never appear in `provides`
until implemented.

**Rationale.** It makes the intended owners discoverable and prevents two systems from
claiming the same capability (compare the Registry's own DUP findings).

### REQ-ME-REGISTRY-02: Record the status of knowledge and diagnosis systems

Status: proposed · Priority (research view): low · Gap: G-12, G-13

**Statement.** The portfolio responsibility matrix SHOULD:

- record the Knowledge Store's and EDF's relationship to the system registry (research
  repositories, unregistered)
- record documented responsibilities for `clarity-service` once they are public, or mark
  it as such
- state whether a repository named `clarity` exists separately from `clarity-service` and
  `clarity-framework`

**Rationale.** This research could not reconcile the brief's "Clarity" with Registry
entries (EV-EI-013, EV-EI-030).
