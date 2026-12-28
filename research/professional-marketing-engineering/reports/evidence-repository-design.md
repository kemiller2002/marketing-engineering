# Professional evidence repository: conceptual design

Status: research report, 2026-12-28. Agent: pme-ai.

## Executive summary

A professional evidence record is one careful account of one accomplishment. It says what happened, what the person did, how anyone knows, and who may see it. Resumes, websites and interview notes are then **views** of that record. They are not separate stories that drift apart.

This design recommends:

- **Plain files.** Store each record as Markdown with a structured header. Echelon Knowledge Store tested alternatives and found no reason to replace that format [M-14].
- **Two separate gates.** A claim needs enough *support* and enough *permission*. Strong evidence never overrides confidentiality.
- **Claims as small units.** Each claim carries its own evidence, state and limits. One weak number should not taint or hide the rest of the story.
- **Person-controlled release.** AI may propose. Only the person confirms contribution, support and publication.

Existing standards cover parts of this well. None that we reviewed combines contribution split, claim support, confidentiality and audience-specific release in one simple personal record. Whether employers will value such a record is **untested**. The design's first benefit is therefore to the person: better recall, fewer errors and less rewriting. That benefit is also a hypothesis.

## Important findings

| # | Finding | Confidence | Reason |
|---|---|---|---|
| F1 | The core idea already exists in formal hiring. The US government describes an "accomplishment record" with problem, action, outcome and a named verifier | High that the practice exists; moderate on value | Official assessment guidance [M-01]. It states a validity rationale, but we did not retrieve validation studies |
| F2 | Asking people to back up answers lowers inflated self-scores, especially for checkable items | Moderate | High-stakes selection study, N = 16,304 [M-02]; not a test of software careers |
| F3 | Credit for group work needs explicit wording | Moderate | Tenure data and experiments found unequal credit by gender [M-03]; the setting was mainly academic |
| F4 | Current resume formats store finished statements, not their support | High for JSON Resume | Its published schema has highlights and projects, but no field for confidence, contribution split or disclosure [M-04] |
| F5 | A digital signature proves who issued a statement and that it was not altered. It does not prove the statement is true | High | The W3C standard separates evidence from security mechanisms [M-07] |
| F6 | Structural checks cannot detect a misrepresented source | High within Echelon's tests | A fabricated report title with no locator passed validation [M-15] |
| F7 | Echelon already has most of the building blocks. It lacks career-record fields, field-level disclosure and a release workflow | High for the reviewed snapshots | Direct repository inspection, listed below |

## Practical implications

### Record fields

"Required" means the field must be present. The value may be `unknown`. Never fill an unknown with a guess.

| Group | Field | What it holds | Required |
|---|---|---|---|
| Identity | `id`, `title`, `period`, `owner` | Stable ID that never changes, plain title, dates, whose record it is | Yes |
| Situation | `problem` | The original problem and who had it | Yes |
| | `context` | Organization type, scale, starting point | Yes |
| | `constraints` | Time, budget, law, legacy systems, skills | Yes |
| Contribution | `responsibilities` | What the person was accountable for | Yes |
| | `individual_contribution` | What the person personally did | Yes |
| | `team_contribution` | What others did, by role rather than name | Yes |
| | `contribution_basis` | How the split was agreed: self-reported, colleague-confirmed or documented | Yes |
| Judgment | `decisions` | Choices made, and by whom | Yes |
| | `alternatives` | Options rejected and why | Yes |
| | `methods`, `technologies` | Ways of working and tools, with the depth of use | Yes |
| Outcome | `results` | What changed, with baseline, unit, period and method | Yes |
| | `business_impact` | Effect on cost, revenue, risk, customers or time | Yes |
| | `other_explanations` | What else could have caused the result | Yes |
| Claims | `claims[]` | Short publishable statements. Each has an ID, state, confidence, disclosure level and evidence links | Yes |
| Evidence | `evidence[]` | Type, location, date, holder and access limits | Yes, may be empty |
| | `sources` | Who or what the information came from | Yes |
| | `confidence` | High, moderate or low, plus the reason. Not a percentage | Yes |
| Permission | `confidentiality` | Contract, policy, client or personal limits, and who decided | Yes |
| | `disclosure` | Highest audience level allowed, permitted form, expiry date | Yes |
| | `consent[]` | Who agreed, to what use, when, and how to withdraw | When others are identifiable |
| History | `review[]` | Who checked facts, permission and wording, and when | Yes |
| | `history[]` | What changed, when, by whom and why | Yes |
| | `projections[]` | Where each claim was used, with version and date | After first use |

Do not store trade secrets or protected client data here. Record that evidence exists and who holds it. Copying an employer's private material into a personal store may itself breach a duty.

### Claim states

| State | Test | What may be published, if permission also allows |
|---|---|---|
| `draft` | Text exists, not confirmed by the person | Nothing |
| `self-attested` | The person confirms it is accurate, but support is only their account | Plain first-person statement. No precise business metric. Say it is self-reported if asked |
| `evidenced` | A located source directly supports the wording, and the person checked it | Statement and metric, with period and scope |
| `corroborated` | A second person or independent record supports it | As above. Name the verifier only with consent |
| `contested` | A source or person disagrees | Nothing until resolved or reworded |
| `stale` | True when written, but the review date has passed | No new use until checked |
| `retracted` | Found wrong, or permission withdrawn | Nothing. List past uses and correct them where possible |

Six rules apply:

1. **Both gates must pass.** Publish only when the state permits the wording and the disclosure level permits the audience.
2. **The weakest part sets the limit.** A sentence with two claims takes the lower state and the narrower audience.
3. **Every citation needs a location.** If a source cannot be found, mark it `unlocatable`. It cannot support `evidenced`.
4. **Views cannot strengthen claims.** "Contributed to" may not become "led". "In testing" may not disappear.
5. **AI cannot promote a state.** It may only propose a change.
6. **Edits reopen review.** Changing a claim sends it back to `draft`. Its earlier version stays in history.

A public repository or an online badge can hold evidence. Neither automatically makes a claim `corroborated`.

### Disclosure levels

| Level | Audience | Example |
|---|---|---|
| D0 Private | Only the person | Private notes, uncertain claims |
| D1 Trusted | Named mentor or coach, with a purpose | Contribution discussion |
| D2 Internal | Current employer, within its rules | Promotion request |
| D3 Limited external | Named client or interviewer | Approved proposal or interview detail |
| D4 Public | Anyone | Website, public resume, talk |

Levels are not a simple ladder in every case. A detail allowed inside one employer may be banned with a client, and the reverse. The record should therefore name audiences and forbidden uses, not just a number. Default to D0. Expiry returns an item to D0, although it cannot recall copies already shared.

**Allowed forms** are `full`, `rounded`, `role-only`, `sector-only` and `none`. Removing a name may not hide a client. A rare project, date and city can still identify it, so a person must check the combination.

### Projections: one record, nine uses

| Output | Selects | Leaves out | Usual limit | Extra check |
|---|---|---|---|---|
| Resume | One or two claims, role, result, method | Long rationale, evidence links | D3 or D4 | Can the person explain each word? |
| Website | Problem, approach, result, chosen artifact | Restricted detail | D4 | Can the client be identified? |
| Case study | Problem, constraints, alternatives, decisions, contribution split, result, limits | Private sources | D4 or D3 | Are other explanations stated? |
| LinkedIn | One plain claim, relevant skills | Sensitive numbers | D4 | Does it match the resume? |
| Biography | Pattern across several records | Single-project detail | D4 | Is the pattern supported by more than one record? |
| Interview preparation | Full story, tradeoffs, failures, likely questions | Anything not permitted aloud | D1 for notes, D3 for speech | Mark what cannot be said |
| Consulting proposal | Similar problem, method, result, relevance limits | Promises of the same result | D3 | Does the new client's situation differ? |
| Presentation | Problem, lesson, evidence, uncertainty | Names, unless approved | D4 | Slides, notes and recording all checked |
| Promotion request | Responsibilities, scope, impact, peer support | Other people's private performance data | D2 | Does wording credit the team? |

Every output should carry a private build note: record IDs, versions, claims used and approval. This lets the person find old copies when a claim changes.

### Mapping to existing Echelon components

Maturity describes only the local snapshots inspected on 2026-12-28.

| Need | Existing component and path | Observed maturity | Gap |
|---|---|---|---|
| Canonical storage, links, checks | Echelon Knowledge Store: `src/Echelon.KnowledgeStore.Compiler/Pipeline.fs`; `research/2026-knowledge-representation/strategy/executive-report.md` [M-14] | Working research compiler and tests. README says there is no stable schema or released package | Career record type; real-user trial |
| Private-to-public protection | Same `Pipeline.fs`, rule `EKS0020`; `architecture/security-model.md` in the same research folder [M-16] | Repository-level Public or Private check implemented. Finer label rules are a draft design | Field, claim, audience, consent and expiry rules. A private repository is blocked as a whole, so approved extracts need a release step |
| History, authorship, work tracking | Praxis: `schemas/artifact-provenance.schema.json`, `docs/agent-provenance.md` [M-17] | Implemented schemas and command-line tooling | Provenance is self-reported. It has no career contribution split or subject consent |
| Beliefs and reassessment | Clarity Framework (private repository) [M-19] | Conceptual material. Details withheld here | Career-specific review prompts; outcome test |
| Diagnosis of poor results | EDF v0.3: `docs/edf/specification.md`; `research/2026-comparative-program/REPORT.md` [M-18] | Specified and tested. No measurable AI diagnostic benefit | Test value for people. Do not make it a required step |
| Claim-state discipline | EDF: `docs/framework-engineering/claim-and-confidence-policy.md` [M-18] | Current governance document for research claims | Career states above are new and need testing |
| Print resume or biography | Folio: `docs/recipes/PROFESSIONAL-PROFILE.md`, `tests/fixtures/profiles/` [M-20] | Implemented recipes with fixtures for resumes and profiles | Selection and approval logic, which Folio leaves to the application |
| Website and case study display | Forma: `docs/MARKETING-SITES.md`, `patterns/provenance-trail.html`, `docs/CAPABILITY-STATUS.md` [M-21] | Reusable patterns exist. Status page says nothing is certified, and lists the provenance trail as experimental | Case-study content model; usability tests with buyers |
| Visual quality | Visual Engineering: `framework/standards/PRODUCT-VISUAL-DECISION.md`, `framework/contracts/visual-review.schema.json` [M-22] | Written standards, contracts and installer | No portfolio-specific outcome evidence found |
| Audience-specific wording | Communication Engineering: `agent-context/PURPOSE-OUTCOME-MATRIX.md`, `agent-context/RESEARCH-STATUS.md` [M-23] | Installable guidance. Its own status page says the method is not universally validated | Tests of resume, proposal and profile wording |
| Reusable application patterns | Application patterns repository (private) [M-24] | One README containing only a title | Nothing reusable yet |

No repository named "Writing Engineering" was available. **Communication Engineering is the nearest match.** It covers purpose, audience and proof, but it is not a resume-writing system.

## Supporting evidence

**Format.** In Echelon's internal study, removing structured metadata lowered agent answer accuracy from 0.98 to 1.00 down to 0.72 to 0.76. Changing the syntax did not produce the same loss [M-14]. This supports simple files with structured fields. It was tested on engineering questions by one model family, not on careers.

**Checking.** In 20 internal writing trials, two runs recorded a non-existent report as accepted evidence. The compiler could miss this because the record gave a title but no location [M-15]. The sample was too small to show which control reduced fabrication. Rule 3 responds directly to this observed gap.

**AI risk.** An outside benchmark found that both prompt rules and human review left some unsupported resume claims [M-25]. That is why the design separates source, claim and view.

### Prior art

| Prior art | What to reuse | What is missing for this purpose |
|---|---|---|
| Accomplishment record [M-01] | Problem, action, outcome, verifier, job-related scoring | Portable versions, audience permissions, multiple outputs |
| Brag document [M-12] | Regular capture of large, small and hard-to-measure work | Formal evidence, permission and claim states |
| STAR [M-13] | Easy story order: situation, task, action, result | Alternatives, team split, evidence and confidentiality |
| JSON Resume [M-04] | Simple resume export and shared field names | Support, confidence, consent and disclosure |
| HR Open and LER-RS [M-09] [M-10] | Exchange with hiring systems; combines resume and credential standards | We did not inspect the schema. Fit remains unknown |
| Open Badges 3.0 [M-05] | Self-issued badges, evidence links and third-party endorsements | Private working notes, contribution split, layered release rules |
| CLR 2.0 [M-06] | Bundling multiple achievements, including self-published sets | Lightweight authoring for one informal accomplishment |
| W3C Verifiable Credentials 2.0 [M-07] | Issuer, evidence, status, terms and selective sharing | Truth judgment and career-specific meaning |
| Europass [M-11] | Multilingual CV tools and links to digital credentials | Claim-level support was not visible on the page reviewed |
| PROV-O [M-08] | Shared terms for source, activity, person and derivation | Permission, wording strength and user experience |

**Reuse decision:** adopt PROV-O ideas for history, export simple resumes to JSON Resume, and add Open Badges or verifiable credentials only when a real outside issuer exists. Do not invent an exchange standard.

## Contradictory evidence

- **Proof may not matter to buyers.** We found no field experiment showing that a richer evidence record improves software hiring. The closest supporting work concerns selection forms, not portfolios [M-02].
- **More detail can reward writers.** Accomplishment records assume applicants can communicate in writing [M-01]. Verbal ability also affected scores when elaboration was required, although the effect was small [M-02]. Offer interviews, templates and other evidence types.
- **Credentials may appeal more in surveys than in decisions.** More than half of surveyed HR directors in a regional 2020 pilot expected badges to matter in future hiring [M-26]. That is an opinion, not observed use.
- **A simple document may be enough.** A brag document costs little and already improves recall, according to its author [M-12]. The full record must beat that simpler choice.
- **Structure can create false confidence.** A complete record may still be wrong. A digital signature does not solve that problem.

## Examples

### Worked example: entirely fictional

Everything below is invented. "Northwind Lantern Freight" is a fictional company. No figure is a research result.

```yaml
id: PER-0007
title: Safer nightly billing at a freight company
owner: Fictional developer, Sam Example
period: {start: 2025-03, end: 2025-09}
problem: >
  Nightly billing sometimes stopped. Finance staff restarted it by hand,
  and invoices went out late.
context: >
  Northwind Lantern Freight (fictional), about 400 staff.
  A 12-year-old billing system with few automated tests.
constraints: [no billing outage at month end, no new database, six-month limit]
responsibilities: Design and deliver retry and recovery behavior.
individual_contribution: >
  Designed the restart checkpoints, wrote that module, and wrote its tests.
team_contribution: >
  Two engineers built monitoring. An operations analyst defined recovery steps.
  A manager set priorities.
contribution_basis: Design document and one colleague's confirmation.
decisions:
  - {choice: Add restart checkpoints, by: Sam proposed; team approved}
alternatives:
  - {option: Replace the billing system, rejected: Too slow and risky for the limit}
  - {option: Retry the whole job, rejected: Could create duplicate invoices}
methods: [incremental change, failure testing, staged release]
technologies:
  - {name: C#, use: Wrote production code}
  - {name: SQL Server, use: Changed queries; did not administer servers}
results:
  - measure: Nights needing a manual restart
    baseline: 14 of 90
    after: 3 of 90
    method: Count from operations log, two 90-day periods
business_impact: >
  Fewer late invoices were reported by finance. No dollar value was measured.
other_explanations: >
  Monitoring improved in the same release. Freight volume was not compared.
claims:
  - id: C1
    text: Designed and built restart checkpoints for a nightly billing system.
    state: corroborated
    confidence: {level: high, reason: Design document and colleague agree}
    disclosure: D4
    form: sector-only
    evidence: [E1, E2]
  - id: C2
    text: Manual restarts fell from 14 to 3 across two 90-day periods after a team release.
    state: evidenced
    confidence: {level: moderate, reason: Counts are clear; cause is shared}
    disclosure: D3
    form: rounded
    evidence: [E3]
  - id: C3
    text: Saved the company money.
    state: draft
    confidence: {level: low, reason: No cost was measured}
    disclosure: D0
    form: none
    evidence: []
evidence:
  - {id: E1, type: design document, holder: employer, location: internal ref DOC-EX-1, access: employer only}
  - {id: E2, type: colleague statement, holder: Sam, location: private note N-4, access: private}
  - {id: E3, type: operations log summary, holder: employer, location: internal ref LOG-EX-2, access: employer only}
sources: [Sam's notes, design document, operations log, colleague]
confidence: {level: moderate, reason: Contribution is clear; result has several causes}
confidentiality: {limits: [no company name, no client data, no screenshots], decided_by: Employer communications contact}
disclosure: {highest_level: D4, applies_to: Claim-level limits still control, expires: 2026-12-31}
consent:
  - {person: colleague, use: private corroboration only, date: 2025-10-02, withdraw: email Sam}
review:
  - {date: 2025-10-05, by: Sam, checked: [facts, permission, wording]}
  - {date: 2025-10-06, by: employer contact, checked: [permission for C1 and C2]}
history:
  - {date: 2025-10-01, by: Sam, change: Created}
  - {date: 2025-10-05, by: Sam, change: Changed "fixed billing" to the narrower C1}
projections:
  - {output: public resume, claims: [C1], record_version: 2, date: 2025-10-07}
```

**Public resume:** "Designed and built restart checkpoints for a freight company's nightly billing system."

**Approved proposal:** "After a team release, manual restarts fell from about 14 to about 3 between two 90-day periods. Monitoring changed at the same time."

**Interview notes:** Explain why a full rewrite and whole-job retry were rejected. Be ready to discuss duplicate invoices and shared credit.

**Rejected draft:** "Led a billing transformation that cut failures 79% and saved money." It overstates leadership, hides other causes and invents a financial result.

The record expires on 2026-12-31. After that date, new uses stop until Sam checks permission again.

## Limitations

- This is a design. No person has used it, and no software was built.
- The repository review covered selected files at local snapshots, not full audits.
- The standards review focused on relevant sections. It was not a conformance test.
- Contribution rules cannot settle every disagreement or remove bias.
- Confidentiality rules vary by contract and country. This report is not legal advice.
- Selection studies come from other settings and may not transfer to developer hiring.

## Recommendations

1. **Try it on paper first.** Ask a few consenting developers to complete three records each. Count time, missing fields and corrections.
2. **Offer two sizes.** A quick capture needs only problem, personal action, result, evidence location and privacy. Complete the rest before publication.
3. **Compare it with a brag document.** Stop if the longer record does not reduce errors or reuse time.
4. **Test buyer response.** Show the same case study with and without scope and source notes (WI-0030).
5. **Extend existing tools only after that test.** Start with a record type, a release check and a Folio resume view.
6. **Keep the public output separate.** Generate a clean approved extract. Never publish the private record and rely on hidden fields.
7. **Let people leave.** Provide plain-file export, correction and deletion. History should record a deletion without keeping the deleted private content.

**Suggested hypothesis changes.** PME-H02: no increase from this stream. Evidence supports accountability in selection forms, but not the value of this record to software buyers. PME-H10: remain unvalidated for this design.

## Outstanding questions

- Do hiring managers notice, understand or reward visible provenance and claim limits? (WI-0030)
- What is the smallest safe extension for claim-level disclosure in Echelon Knowledge Store? (WI-0031)
- Which jurisdictions or contracts limit keeping personal copies of performance evidence?
- Can colleague confirmation work without pressure, favoritism or privacy harm?
- We searched for validation evidence on accomplishment records but retrieved no primary validity study. This remains an open lead.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| M-01 | US OPM, [Accomplishment records](https://www.opm.gov/policy-data-oversight/assessment-and-selection/other-assessment-methods/accomplishment-records/) | Official guidance | Full text, key sections |
| M-02 | Levashina, Morgeson, Campion (2012), [Tell me some more](https://doi.org/10.1111/j.1744-6570.2012.01245.x) | High-stakes selection study | Abstract |
| M-03 | Sarsons et al. (2020), [Recognition for group work](https://doi.org/10.1086/711401) | Observational data and two experiments | Abstract |
| M-04 | [JSON Resume schema](https://raw.githubusercontent.com/jsonresume/resume-schema/master/schema.json) | Technical schema | Full text |
| M-05 | 1EdTech, [Open Badges 3.0](https://www.imsglobal.org/spec/ob/v3p0/) | Technical standard | Full text, key sections |
| M-06 | 1EdTech, [CLR 2.0](https://www.imsglobal.org/spec/clr/v2p0/) | Technical standard | Full text, key sections |
| M-07 | W3C (2025), [Verifiable Credentials 2.0](https://www.w3.org/TR/vc-data-model-2.0/) | Technical standard | Full text, key sections |
| M-08 | W3C (2013), [PROV-O](https://www.w3.org/TR/prov-o/) | Technical standard | Full text, key sections |
| M-09 | 1EdTech (2024), [LER-RS announcement](https://1edtech.org/1edtech-article/1edtech-and-hr-open-improve-learning-to-employment-with-updated-standard/410921) | Standards body announcement | Full text |
| M-10 | [HR Open Standards](https://www.hropenstandards.org/) | Organization page | Home page only |
| M-11 | European Union, [Europass CV](https://europass.europa.eu/en/create-europass-cv) | Product page | Page navigation only |
| M-12 | Evans (2019), [Brag documents](https://jvns.ca/blog/brag-documents/) | Practitioner experience | Full text, key sections |
| M-13 | Wikipedia, [STAR](https://en.wikipedia.org/wiki/Situation,_task,_action,_result) | Reference summary | Secondary |
| M-14 | Echelon Knowledge Store, [repository](https://github.com/kemiller2002/echelon-knowledge-store), knowledge representation report | Internal experiments | Full text |
| M-15 | Same repository, evidence-integrity experiment | Internal experiment, 20 writer runs | Full text |
| M-16 | Same repository, security model and `Pipeline.fs` | Design and source code | Full text, key sections |
| M-17 | Praxis, [repository](https://github.com/kemiller2002/praxis), provenance schema and guide | Schema and documentation | Full text, key sections |
| M-18 | Echelon Diagnostic Framework, [repository](https://github.com/kemiller2002/echelon-diagnostic-framework), OD2 report and claim policy | Internal benchmark and policy | Full text, key sections |
| M-19 | Clarity Framework, private repository | Conceptual framework | Selected files; details withheld |
| M-20 | Folio, [repository](https://github.com/kemiller2002/folio), professional profile recipe | Implementation document | Full text, key sections |
| M-21 | Forma, [repository](https://github.com/kemiller2002/forma), marketing guide and status page | Implementation documents | Full text, key sections |
| M-22 | Visual Engineering, [repository](https://github.com/kemiller2002/visual-engineering), standards and contracts | Implementation documents | README and file inventory |
| M-23 | Communication Engineering, [repository](https://github.com/kemiller2002/communication-engineering), matrix and status | Guidance and internal tests | Full text, key sections |
| M-24 | Application patterns repository (private) | Repository snapshot | Full text, one title line |
| M-25 | Takano (2026), [Mitigating fabrication](https://arxiv.org/abs/2608.26171) | Controlled benchmark | Full text |
| M-26 | Kahle-Piasecki, Bereza, Cumberland (2024), [Digital badges pilot](https://doi.org/10.53703/001c.125642) | Regional employer survey | Abstract |

## Praxis work items

- WI-0014: this stream.
- WI-0030: test whether buyers use provenance.
- WI-0031: design record-level disclosure labels.
