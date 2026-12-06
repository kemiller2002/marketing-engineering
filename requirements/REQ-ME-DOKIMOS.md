---
system: dokimos
repository: kemiller2002/dokimos
read_at_commit: 3cbb1df
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Dokimos

Context: Dokimos owns code-quality measurement and longitudinal quality evidence. The
Registry also records independent verification of completion claims as implemented but
unregistered (EV-EI-024, EV-EI-014). The brief described it as "evidence verification".
For research or commercial evidence, that description is not supported.

### REQ-ME-DOKIMOS-01: State the evidence-verification boundary explicitly

Status: proposed · Priority (research view): low · Gap: G-09

**Statement.** Dokimos' documented non-responsibilities SHOULD state that it does not
verify research or commercial evidence: whether a cited source supports a claim. They
SHOULD name where that responsibility is proposed to live: Praxis review state
(REQ-ME-PRAXIS-04) and Knowledge Store advisories (REQ-ME-EKS-03).

**Rationale.** It prevents a capability being assumed where none exists. The Registry
matrix already shows how unowned capabilities are misattributed (for example its GAP-05).

**Boundary.** It does not propose extending Dokimos into research verification. Its
longitudinal snapshot model may still inform a future evidence-quality trend view, but that
is out of scope here.
