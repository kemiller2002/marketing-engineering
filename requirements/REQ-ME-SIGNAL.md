---
system: signal
repository: kemiller2002/signal
read_at_commit: 20afb0f
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Echelon Signal

Context: Signal is a URL-first, anonymous survey and assessment engine. It handles no
personal data and accepts no free-form answers during its trial (EV-EI-018). It is not a
customer-feedback or interview system, and these proposals do not ask it to become one.

### REQ-ME-SIGNAL-01: Aggregate result export envelope

Status: proposed · Priority (research view): low · Gap: G-11

**Statement.** Signal MAY provide an optional capability (proposed id
`survey.result.export`) that emits a SurveyGroupResult as a self-describing document
containing:

- template id, version and content hash
- collection window
- number of submissions
- aggregate results
- derived facts
- the anonymity guarantee in force

Receiving systems (Mercatus, research repositories) own the import (REQ-ME-MERCATUS-09).

**Rationale.** It gives cheap stated-preference evidence (message comprehension, problem
recognition, concept preference) to PD and CE research, with provenance, and without
personal data.

**Acceptance.**

- (a) The export contains no submission-level data that could re-identify a respondent.
- (b) The same group result always produces a byte-identical export (Signal is
  deterministic).
- (c) Signal's core behaviour is unchanged when no consumer exists.

### REQ-ME-SIGNAL-02: Instrument provenance for research use

Status: proposed · Priority (research view): low · Gap: G-11

**Statement.** Templates used for research SHOULD record:

- the research question or hypothesis id they serve
- the sampling frame description (how respondents were reached), as free text in the
  template metadata, not in answers
- known response-bias caveats

**Rationale.** Survey evidence without sampling context is weak and easily over-read
(LEG-03 places opinions in the weak tier).

**Boundary.** No respondent recruitment, panel management or incentive handling.
