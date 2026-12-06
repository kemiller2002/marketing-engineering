# Record conventions

Status: adopted 2026-12-06 (DEC-ME-2026-001). Aligned with the Praxis research-record
conventions (Markdown + YAML front matter for hypotheses, experiments and decisions) and
with the Echelon Knowledge Store finding that Markdown with typed front matter should
remain canonical and registers should be generated, not hand-maintained in parallel.

## Identifier scheme

| Record | Pattern | Location | Format |
|---|---|---|---|
| Research question | `RQ-NN` (foundational), `RQ-<WS>-NN` | `registers/research-questions.md` | Markdown table |
| Hypothesis | `HY-ME-2026-NNN` | `registers/hypotheses/HY-ME-2026-NNN--slug.md` | Markdown + front matter |
| Source | `SRC-<WS>-NNN` | `data/sources/<ws>.yaml` | YAML list |
| Evidence / claim | `EV-<WS>-NNN` | `data/evidence/<ws>.yaml` | YAML list |
| Content artifact | `ART-<WS>-NNN` | `data/artifacts/<ws>.yaml` | YAML list |
| Experiment protocol | `EX-ME-2026-NNN` | `experiments/EX-ME-2026-NNN--slug.md` | Markdown + front matter |
| Decision | `DEC-ME-2026-NNN` | `decisions/DEC-ME-2026-NNN--slug.md` | Markdown + front matter |
| Owner decision requirement | `ODR-NN` | `decisions/owner-decision-register.md` | Markdown table |
| Requirement proposal | `REQ-ME-<SYS>-NN` | `requirements/` | Markdown |

Workstream codes `<WS>`: `BC` BrainCandy/Steppa, `CC` comparative companies, `DE`
distribution engineering, `BS` behavioral science, `CE` content engineering, `AI`
AI-native operations, `EC` economics, `PM` portfolio marketing, `PD` product discovery,
`CM` causal measurement, `AR` adversarial review, `EI` Echelon integration, `SY`
synthesis.

## Source record (`data/sources/<ws>.yaml`)

```yaml
- id: SRC-BC-001
  title: "BrainCandy homepage"
  url: https://braincandy.xyz/
  author: BrainCandy            # person or organization; "unknown" allowed
  publisher: BrainCandy
  published: unknown            # YYYY-MM-DD, YYYY-MM, YYYY or unknown
  accessed: 2026-12-06
  source_type: company-statement
  independence: self-reported   # independent | affiliated | self-reported
  quality: C                    # A..E, see grading below
  relevance: high               # high | medium | low
  verification: verified-primary
  confidence: medium            # very-low | low | medium | high
  conflicts_of_interest: "Promotional; company describes its own results."
  limitations: "Unaudited aggregate follower counts; no methodology."
  workstreams: [BC]
```

`source_type`: `peer-reviewed`, `meta-analysis`, `systematic-review`, `replication`,
`preprint`, `book`, `company-filing`, `company-statement`, `founder-interview`,
`original-artifact`, `dataset`, `independent-journalism`, `trade-press`,
`agency-case-study`, `social-post`, `third-party-tracker`, `government`,
`repository`, `other`.

`verification`: `verified-primary` (retrieved and read the original),
`verified-secondary` (retrieved a reliable secondary account), `partially-verified`,
`unverified-recall` (not retrieved this session; may not support conclusions above
low confidence), `unavailable` (retrieval failed), `contradicted`.

Quality grades: **A** systematic review/meta-analysis/pre-registered replication or
audited filing; **B** peer-reviewed primary study or primary dataset; **C** direct
company statement or original artifact (authoritative for *what was said/shown*, weak
for *outcomes*); **D** independent journalism, trade press, credible third-party
tracker; **E** agency case study, promotional material, anonymous or social discussion.

## Evidence record (`data/evidence/<ws>.yaml`)

```yaml
- id: EV-BC-001
  claim: "BrainCandy reports ~780M aggregate followers across owned and partner accounts."
  kind: source-reported-claim   # observation | source-reported-claim | inference | model-output | literature-finding
  sources: [SRC-BC-001]
  supports: [HY-ME-2026-011]
  contradicts: []
  qualifies: []                  # bounds or conditions a hypothesis without deciding it
  confidence: medium             # confidence that the claim (as worded) is true
  limitations: "Aggregate, not unique; self-reported."
  date_observed: 2026-12-06
```

## Hypothesis record front matter

```yaml
---
id: HY-ME-2026-001
title: ...
research_area: marketing-engineering
research_questions: [RQ-01]
status: proposed        # proposed | active | supported | rejected | superseded | withdrawn
confidence: very-low    # very-low | low | medium | high
created: 2026-12-06
updated: 2026-12-06
supporting_evidence: []
contradicting_evidence: []
falsification_criteria: "..."
tags: []
---
```

Status semantics: `supported` means literature/observational evidence is consistent and
no strong contradiction exists — **not** empirical validation in an Echelon setting.
A separate `validation:` field records `none | observational | experimental`.

## Experiment record front matter

```yaml
---
id: EX-ME-2026-001
title: ...
status: proposed        # proposed | active | blocked | completed | cancelled
tests_hypotheses: [HY-ME-2026-003]
requires_authorization: [spend, publication]  # what must be approved before running
max_cash_budget_usd: 0
---
```

## Decision record front matter

```yaml
---
id: DEC-ME-2026-001
title: ...
status: adopted         # proposed | adopted | superseded
decided: 2026-12-06
decided_by: research-agent   # research-agent decisions are methodological only
scope: methodology
---
```

## Validation

`python3 tools/validate.py` checks ID uniqueness, required fields, enumerations, that
every referenced `SRC-`, `EV-`, `HY-` and `EX-` ID resolves, and generates
`registers/source-register.md` and `registers/evidence-register.md`.
