---
system: echelon-diagnostic-framework
repository: kemiller2002/echelon-diagnostic-framework
read_at_commit: 2ec513e
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Echelon Diagnostic Framework

Context: EDF is a diagnostic grammar. Its own preregistered benchmarks found no
improvement over simpler methods for language-model analyzers, and its value for people is
untested (EV-EI-015, EV-EI-016). Its synthetic benchmark cases already include commercial
declines in which marketing effect is judged unmeasurable (EV-EI-017).

### REQ-ME-EDF-01: Commercial-constraint diagnosis as a human-use validation target

Status: proposed · Priority (research view): low · Gap: G-12

**Statement.** If EDF pursues its open human-use hypothesis, it MAY include
commercial-constraint diagnoses among the test cases, for example "growth stalled: is it
demand, distribution, offer, capacity or measurement?". The comparison would be against
an unstructured baseline and an established method, scored on whether reviewers can find
the weakest link in the diagnosis.

**Rationale.** Commercial failures are multi-causal and prone to post-hoc narrative
(HY-ME-2026-007). They are a natural test of EDF's claimed remaining value, which is
helping people *challenge* a diagnosis.

**Boundary.** It does not ask EDF to become a marketing method. Mercatus would reference
EDF diagnoses by id. They are not required for any Mercatus transition.

### REQ-ME-EDF-02: Explicit "unmeasured contributor" handling

Status: proposed · Priority (research view): low · Gap: G-12

**Statement.** The EDF evidence step SHOULD let a contributor be recorded as *unmeasured*,
for example marketing effect with no attribution data. Such a contributor is excluded from
control-point ranking unless it is explicitly marked as an investigation target.

**Rationale.** In the benchmark corpus, unmeasured marketing effect recurs as a stated
unknown (EV-EI-017). Making it a first-class state keeps absence of measurement from
reading as absence of effect, consistent with Mercatus PRD-26.4.
