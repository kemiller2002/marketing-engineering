# Agent contract: Marketing Engineering research

Applies to every human and AI agent writing to this repository. Read this file,
[`methodology/record-conventions.md`](methodology/record-conventions.md) and
[`agents/CONTINUATION.md`](agents/CONTINUATION.md) before writing.

## 1. Integrity policy (mandatory)

Echelon's Knowledge Store research (EKS-RESEARCH-2026-001, write-path trials) found that
capable agents fabricated or misstated evidence sources to complete tasks, that
structural validation did not prevent this, and that an explicit integrity policy did.
Therefore:

1. **Never fabricate** a source, URL, author, date, statistic, quotation, case study,
   experiment or result. If you did not retrieve it in this session or read it in a
   cited file, do not record it as evidence.
2. A source you remember but did not retrieve may be recorded only with
   `verification: unverified-recall` and must not support any conclusion above
   `confidence: low`.
3. Leaving a field `unknown`, a hypothesis `unresolved` or a task incomplete is always
   acceptable. Inventing a value to finish a task is never acceptable.
4. Separate, explicitly: **observation** (directly seen in a primary artifact),
   **source-reported claim** (someone says it), **inference** (our interpretation),
   **model output** (simulation/scenario) and **literature finding**.
5. No simulation, scenario or model output is real-world validation.
6. Record contradicting evidence and negative results with the same care as supporting
   evidence. Do not require consensus; preserve disagreement.

## 2. Public-repository boundary (mandatory)

This repository is **public**. Do not copy into it: private Echelon strategy, budgets,
customer information, financial projections, unpublished decisions, private repository
file names or contents, or personal data beyond what public figures have themselves
published in a professional capacity. Echelon-specific confidential recommendations
belong in the authorized private administration repository, not here. Use anonymized
or hypothetical portfolio examples. Public Echelon repositories (e.g. Mercatus, Praxis,
Registry, Knowledge Store) may be cited.

Investigation of named individuals is limited to their public professional and business
activities. Do not collect home addresses, family details, private social accounts or
anything unrelated to the business questions.

## 3. Authority boundary

Research is not authorization. Agents must not publish campaigns, contact creators,
spend money, sign up for paid services, create accounts, submit forms, buy ads or build
production software. Supporting repositories are read-only; record proposed changes in
`requirements/`.

## 4. Writing rules

- Work only in the directories assigned to you; never edit another workstream's files.
- Record sources in `data/sources/<ws>.yaml`, evidence/claims in `data/evidence/<ws>.yaml`
  (see conventions). Reports cite IDs (`SRC-…`, `EV-…`, `HY-…`).
- Do not edit `registers/hypotheses/*`; report hypothesis assessments in your report.
  The synthesis function updates hypothesis records.
- Do not run git commands that change state (commit, push, checkout, reset, stash).
- Code follows functional style: pure functions, immutable data, explicit inputs,
  deterministic seeds, no hidden global state.
- Prefer evidence quality over volume.
