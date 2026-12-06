# Capability gap analysis: marketing engineering × Echelon systems

Status: 2026-12-06. Legend:

- **E**: exists. Code or a registered capability implements it.
- **P**: partial. It is implemented for a narrower purpose, or only part of it exists.
- **Pl**: planned. It is specified in requirements and not implemented.
- **A**: absent. Neither specified nor implemented, found by search plus reading of the
  named files.
- **U**: unknown. The source could not be accessed.
- **n/a**: outside the system's documented scope, which is the correct boundary.

Requirement IDs refer to the system's own files (Mercatus: PRD, DSM, PCR, INT, CEX, CLS,
LEG, IMP, EFF in `requirements/`). Commits are listed in [`README.md`](README.md).

## Matrix

| # | Capability | Mercatus | Signal | EDF | Clarity | Knowledge Store | Praxis | Ordo | Dokimos | Others (Registry) |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Audience research | **Pl**: ICP as versioned hypothesis (PRD-06), buying group and roles (RDC-01, PCR-08), listening for customer language (INT-05, PCR-28). Account-centric; no audience entity. | **P**: anonymous structured surveys; no personal data, no free text | n/a | U | n/a | n/a | n/a | n/a | — |
| 2 | Market intelligence | **Pl**: commercial Signal aggregate (PRD-26.1, DSM-15), listening pipeline (INT-05), competitive alternatives (CPR-02, PCR-13), opportunity discovery (OPD) | A | P: a diagnostic grammar could structure "why is demand changing"; untested for this | U | n/a | n/a | n/a | n/a | — |
| 3 | Content planning | **Pl**: assets and variants (PRD-12), content-to-commercial traceability (PCR-16), atomization with lineage (PCR-17), publishing pipeline (INT-16), claim governance (PRD-30, DSM-16) | n/a | n/a | U | n/a | n/a | n/a | n/a | Tekmerion **P**: research publication only; Foundry site: an owned publication surface |
| 4 | Hypothesis management | **E** for MarketHypothesis and ProblemHypothesis (F# code); **Pl** for ICP, message, offering, differentiation and partner hypotheses | n/a | **E**, own research registries only | U | **P**: derived standing (prototype) | **E**: HY research records | P: primitives only | n/a | — |
| 5 | Campaign management | **Pl**: Campaign, CampaignTarget, OutreachMessage state machines (DSM-11 to DSM-13), channel policy, anti-spam, outbound compliance (INT) | n/a | n/a | n/a | n/a | n/a | P: primitives | n/a | Vigila **P**: follow-ups |
| 6 | Distribution relationship management | **Pl**: Relationship as event history (DSM-10), referrals (PCR-20), partner/channel *hypotheses* (PCR-21), CommunicationEligibility (DSM-07a). No relationship-as-asset valuation. | n/a | n/a | n/a | n/a | n/a | n/a | n/a | Vigila **E**: `followup.*` for obligations |
| 7 | Creator management | **A**: no creator, sponsorship, disclosure, compensation, rights or usage-term model (EV-EI-004) | n/a | n/a | n/a | n/a | n/a | n/a | n/a | **A** |
| 8 | Marketing experimentation | **Pl**: Experiment separate from Campaign (PRD-11, DSM-14), falsification plan (CEX-01 to CEX-10), CTA experiments (PCR-18), stop rules. **A**: holdout, control, power, incrementality design (EV-EI-005) | P: survey instrument for message and concept tests | n/a | U | n/a | **P**: EX records require only id, title, status, hypotheses | P: Ordo.Decisions gates | n/a | — |
| 9 | Evidence collection | **E**: Observation and Evidence aggregates with provenance, contest/supersede, freshness projection (EV-EI-022); **Pl**: integration observation pipeline (INT-04) | P: aggregate survey results | E (own corpus) | U | **P**: EKS0027 checks source existence only | **E**: EV records, provenance | P: evidence primitives | **E** for code-quality evidence only | Percepta: UI-semantic evidence, n/a |
| 10 | Cost tracking | **Pl**: PRD-16 cost categories, CEX-10 per-motion economics, EFF-01 CostAndBudget projection (EV-EI-008) | n/a | n/a | n/a | n/a | **P**: per-execution model and token telemetry (EV-EI-031) | n/a | n/a | Chrona **E** `time.*`; Summa **Pl** ledger and payments |
| 11 | Commercial measurement | **Pl**: leading and lagging measures, activity is not outcome (PRD-16), OutcomeValidation states (CLS-04), attribution labelled as a model (PRD-21). **A**: incrementality estimation, measurement uncertainty, audience overlap | n/a | n/a | n/a | n/a | n/a | n/a | n/a | Causa: post-hoc causal investigation, **not registered** |
| 12 | Marketing decisioning | **Pl**: decision support (PRD-17), Decision aggregate (DSM-21); **E**: LearningRecord turns outcomes into requested hypothesis commands (DSM-23, code) | n/a | P: diagnosis feeds decisions | U: claimed decision-reasoning model | n/a | **E**: DF decision records (research/engineering) | **P**: bounded decision primitives | n/a | — |
| 13 | Portfolio coordination | **Pl**: Offering model (PCR-01), problem-first routing (PCR-02), evidence-driven cross-sell (PCR-25), cannibalization (PCR-26), portfolio experiment view (PCR-32). One organization's offerings. **A**: shared distribution-asset allocation, audience overlap, cross-product knowledge transfer records | n/a | n/a | U | **Pl**: KSI portfolio graph (systems, repositories, initiatives; not commercial) | n/a | n/a | n/a | Registry **E**: identity of systems and repositories, not commercial portfolio |

## Gaps, ranked by consequence for the research program

Ranking criterion: how much the program's foundational questions depend on the capability,
times how far the nearest system is from providing it. This is not an implementation
priority. Echelon-specific prioritization is an owner decision outside this public
repository (DEC-ME-2026-002).

| Gap | Description | Nearest owner | Why it matters | Proposal |
|---|---|---|---|---|
| G-01 | **Distribution asset** absent: no owned/rented/borrowed classification, portability, permission basis, unique size, decay or maintenance cost | Mercatus | RQ-02, RQ-DE-01, HY-ME-2026-002, HY-ME-2026-012 cannot be represented in the authority system | REQ-ME-MERCATUS-01 |
| G-02 | **Creator and partner management** absent: no sponsorship, disclosure, compensation, usage rights or creator-level outcome model | Mercatus | Creator-led distribution is a primary case-study mechanism (BC workstream). Disclosure is a legal and trust requirement. | REQ-ME-MERCATUS-02 |
| G-03 | **Incrementality design** absent: no holdout, control, power or effect-interval fields | Mercatus (record), Praxis (EX schema) | HY-ME-2026-013 and RQ-CM-01. Without it, experiments degrade into activity reports. | REQ-ME-MERCATUS-03, REQ-ME-PRAXIS-02 |
| G-04 | **Audience as entity**: the model is account- and contact-centric. Permission-based audiences, segments and overlaps between them are not modeled. | Mercatus | Consumer, research and open-source contexts in the program's scope | REQ-ME-MERCATUS-04 |
| G-05 | **Cost attribution across systems**: cost categories specified, no path from Chrona time and Praxis model cost to a marketing activity | Mercatus (consumer), Chrona, Praxis (providers) | RQ-04, RQ-EC-01, HY-ME-2026-004 need full cash, labour and model cost per outcome | REQ-ME-MERCATUS-05, REQ-ME-PRAXIS-03 |
| G-06 | **Economic assumptions as records**: no place for model parameters with basis and provenance | Mercatus (planning), this repo (research) | Scenario models must not leak into decisions as facts | REQ-ME-MERCATUS-06; `schemas/economic-assumption.schema.json` |
| G-07 | **Capability exposure**: Mercatus provides no Registry capability, so research repos and agents cannot submit evidence or experiment records through a supported boundary | Mercatus | Registry invariant: receiving systems own executables | REQ-ME-MERCATUS-07, REQ-ME-REGISTRY-01 |
| G-08 | **Cross-product knowledge transfer**: commercial memory is per organization; no record states "pattern P from product A applied to product B, with result R" | Mercatus, Knowledge Store | RQ-05, HY-ME-2026-005 | REQ-ME-MERCATUS-08, REQ-ME-EKS-02 |
| G-09 | **Research evidence verification**: nothing checks that a cited source says what the record claims; Dokimos is code-quality only; EKS0027 checks existence only | Knowledge Store (rule), Praxis (review workflow) | Agent fabrication risk (EV-EI-027) | REQ-ME-EKS-03, REQ-ME-PRAXIS-04, REQ-ME-DOKIMOS-01 |
| G-10 | **Praxis-compatible marketing research records**: IDs and evidence enums differ; Praxis' own corpus drifts from its schemas | Praxis, this repo | Interoperability without a competing format | REQ-ME-PRAXIS-01; knowledge specification §6 |
| G-11 | **Survey evidence import**: Signal results have no path into Mercatus evidence with instrument, sample and anonymity metadata | Mercatus (receiver), Signal (optional provider) | Cheap stated-preference evidence for PD and CE | REQ-ME-SIGNAL-01, REQ-ME-MERCATUS-09 |
| G-12 | **Commercial diagnosis**: EDF is not specialized or validated for commercial constraints, and its value for people is untested | EDF | Commercial failures are multi-causal; diagnosis is easy to over-claim | REQ-ME-EDF-01, REQ-ME-EDF-02 |
| G-13 | **Decision quality for marketing decisions**: Clarity's scope is unverifiable; Mercatus DSM-21 is planned | Mercatus; Clarity (conditional) | Kill/scale/stop decisions need reconsideration triggers | REQ-ME-MERCATUS-10, REQ-ME-CLARITY-01 |
| G-14 | **Content and research publication lineage**: Tekmerion publishes research; Mercatus PCR-17 specifies derivatives. No shared lineage id connects them. | Mercatus, Tekmerion | HY-ME-2026-016 | REQ-ME-MERCATUS-11 |

## Answer to RQ-EI-01

Could Mercatus eventually support the 13 capabilities?

- **Yes, within its current requirements, for 9 of 13:** hypothesis management, evidence
  collection, campaign management, content planning, market intelligence, experimentation
  (procedurally), cost tracking, commercial measurement (excluding incrementality), and
  decisioning. All but hypothesis management and evidence collection are
  requirements-only today. "Eventually" depends on implementation beyond the first slice,
  which this research cannot date.
- **Only with requirement extensions, for 4:** audience research beyond B2B accounts,
  distribution relationship management as asset management, creator management, and
  portfolio coordination across products' audiences. Experimentation also needs the
  statistical-design extension (G-03) to serve this program.
- **Not by itself, and it should not try:** survey execution (Signal), time and cash
  authority (Chrona, Summa), follow-up tracking (Vigila), knowledge compilation (Knowledge
  Store), agent governance (Praxis), legality primitives (Ordo). Mercatus should consume
  these as optional capabilities and stay a working system without them.

Confidence: medium on the requirements mapping (direct reading). Low on "eventually",
since there is no implementation evidence beyond the first-slice domain core.
