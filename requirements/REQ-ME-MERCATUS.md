---
system: mercatus
repository: kemiller2002/mercatus
read_at_commit: 5266545
status: proposed
proposed: 2026-12-06
workstream: EI
---

# Requirement proposals: Mercatus

Context: Mercatus is the authority for commercial state (EV-EI-001, EV-EI-010). Its
requirements already cover most of the marketing loop, but its model is account-centric
and its experiment requirements are procedural (EV-EI-004, EV-EI-005). The proposals
below extend existing families (PRD, DSM, PCR, CEX). They should be adopted only where
the extension improves invariant enforcement or independent lifecycle management, per
Mercatus' own PRD-32 guard against entity proliferation.

### REQ-ME-MERCATUS-01: Distribution asset

Status: proposed · Priority (research view): high · Gap: G-01

**Statement.** Mercatus SHOULD model a DistributionAsset: a durable means of reaching an
audience, separate from Channel (a medium) and ChannelPolicy (rules). Fields:

- asset type
- control: owned, rented, borrowed or shared
- permission basis
- portability
- size, with basis (measured, platform-displayed, self-reported, estimated) and
  uniqueness (deduplicated people versus aggregate accounts)
- trust
- platform risk
- acquisition cost and maintenance cost (references to cost records)
- decay assumptions
- overlap with other assets
- offerings served

Suggested states: Hypothetical, Building, Active, Dormant, Lost, Retired.

**Rationale.** HY-ME-2026-002 and HY-ME-2026-012 treat distribution as an asset whose
value depends on control and portability. Mercatus records channels and relationships but
not assets (EV-EI-004). Aggregate follower counts are routinely mistaken for audience
size, so uniqueness and basis must be explicit.

**Acceptance.**

- (a) A size without a basis and a uniqueness flag is rejected.
- (b) A `rented` asset cannot be reported as owned audience in any projection.
- (c) Campaigns can reference the assets they used, so cost and outcome per asset are
  derivable.
- (d) Lost or Retired assets remain queryable along with their history.

**Boundary.** No asset valuation formula is imposed, because valuation is an open
research question (RQ-DE-01). No platform API integration is required.

### REQ-ME-MERCATUS-02: Creator and partner engagement

Status: proposed · Priority (research view): high · Gap: G-02

**Statement.** Mercatus SHOULD model a CreatorEngagement (and, more generally, a
PartnerEngagement) linking a public professional account or organization to:

- the distribution asset(s) it controls
- the engagement terms: compensation type (flat fee, revenue share, equity, product,
  unpaid) and usage and whitelisting rights
- a **sponsorship-disclosure obligation**
- the content produced
- the outcome evidence

Partner/channel hypotheses (PCR-21) become testable through engagements.

**Rationale.** Creator- and partner-led distribution is a primary mechanism in the
program's case studies. Mercatus has partner hypotheses but no engagement lifecycle
(EV-EI-004).

**Acceptance.**

- (a) No engagement can reach a published-content state without a recorded disclosure
  decision.
- (b) Terms are versioned, and approvals are tied to a specific version, consistent with
  DSM-22.
- (c) Creator outcomes are recorded per engagement, not only as aggregate campaign
  results.
- (d) Personal data follows PRD-27.1 (opaque subject ids, crypto-shredding).

**Boundary.** Mercatus does not contact creators, sign contracts or pay anyone. Those
remain human-authorized external effects behind existing approval gates.

### REQ-ME-MERCATUS-03: Incrementality-capable experiment design

Status: proposed · Priority (research view): high · Gap: G-03

**Statement.** The Experiment aggregate (DSM-14) and the required experiment record
(COMMERCIAL-EXPERIMENTS) SHOULD carry:

- design type: randomized, holdout, geo-split, switchback, matched comparison, pre-post
  or observational
- unit of assignment
- control or holdout definition
- minimum detectable effect, or an explicit statement that the test is exploratory
- planned sample or duration
- primary metric fixed before Running
- result as an effect estimate with an interval and its method
- known confounders

**Rationale.** EV-EI-005: experiments are well governed procedurally, but nothing
distinguishes "we ran X and saw Y" from "X caused Y". HY-ME-2026-013 and RQ-CM-01 depend
on the difference.

**Acceptance.**

- (a) An experiment with design `observational` or `pre-post` cannot produce a
  LearningRecord that requests a causal hypothesis change without an explicit
  human-accepted caveat.
- (b) Primary metric and design are immutable after Running (consistent with DSM-14's "result data cannot be rewritten").
- (c) Exploratory experiments are labelled as such in every projection.

**Boundary.** No particular statistical method is mandated. Small-sample methods are an
open research question.

### REQ-ME-MERCATUS-04: Audience and segment as hypotheses

Status: proposed · Priority (research view): medium · Gap: G-04

**Statement.** Mercatus SHOULD allow an AudienceHypothesis: a population defined by shared
problem, interest or context, *without* requiring organizations or contacts. It should be
linked to the distribution assets that reach it and to the evidence of its needs
(language, objections, willingness to pay). ICP (PRD-06) remains the account-level special
case.

**Rationale.** The program's scope includes consumer, research and open-source contexts,
where buyers are not organizations (EV-EI-004).

**Acceptance.**

- (a) An audience hypothesis can be supported, weakened or rejected through the same
  transition envelope as other hypotheses.
- (b) Audience interest evidence is typed separately from demand evidence (LEG-03 tiers),
  so engagement cannot satisfy a demand guard.

**Boundary.** It does not require storing individual audience members.

### REQ-ME-MERCATUS-05: Cost attribution to activities

Status: proposed · Priority (research view): high · Gap: G-05

**Statement.** Mercatus SHOULD attach to campaigns, experiments, assets and engagements a
CostRecord that references, rather than copies:

- human time, from an optional `time.query` provider (Chrona)
- model and agent cost, from Praxis execution telemetry ids
- cash, from a future ledger provider

Each record names its basis: measured, estimated or allocated. Where providers are
`unavailable`, Mercatus accepts manual cost entries with basis `estimated`.

**Rationale.** PRD-16 lists the cost categories (EV-EI-008). RQ-04 and HY-ME-2026-004
require full cash, labour and model cost per outcome. Today the time and model-cost data
live in other systems (EV-EI-031).

**Acceptance.**

- (a) Cost per meaningful outcome is computable with its basis mix shown.
- (b) An allocated or estimated cost is never displayed as measured.
- (c) With all providers `unavailable`, cost entry still works.

**Boundary.** Mercatus does not become a time or ledger system, and it does not read
Chrona's or Summa's storage directly.

### REQ-ME-MERCATUS-06: Economic assumptions as first-class records

Status: proposed · Priority (research view): medium · Gap: G-06

**Statement.** Plans, budgets and scenario projections in Mercatus SHOULD read their
parameters from versioned EconomicAssumption records. Each record carries value or range,
unit, basis (observed, source-reported, literature, expert judgement or placeholder),
sources and sensitivity, as in `schemas/economic-assumption.schema.json` in this
repository. Projections derived from assumptions are labelled as model outputs.

**Rationale.** It keeps scenario numbers from becoming facts. It is consistent with
PRD-07's distinction between inference and evidence, and with this program's integrity
policy.

**Acceptance.**

- (a) No placeholder assumption can feed a decision record without being flagged.
- (b) A change to an assumption lists the dependent projections.

### REQ-ME-MERCATUS-07: Expose commercial capabilities through the Registry

Status: proposed · Priority (research view): medium · Gap: G-07

**Statement.** Once the corresponding aggregates are implemented, Mercatus MAY provide
semantic integration executables and register capabilities such as:

- `commercial.observation.submit`: a candidate observation with source; never accepted
  evidence directly
- `commercial.experiment.query`: prior attempts, for commercial memory per PRD-26.2
- `commercial.learning.query`

These would follow the Integration Standard §4–§5: an execution envelope, idempotency, and
validation before write.

**Rationale.** The Registry requires receiving systems to own integration executables
(EV-EI-012). Today research repositories and agents have no supported way to hand
evidence to Mercatus (EV-EI-011).

**Acceptance.**

- (a) Submitted items enter as Captured observations, so acceptance remains human-only
  (DSM-05).
- (b) Unknown actor identity is recorded as unknown, never fabricated.
- (c) Mercatus' own tests pass with every consumer absent.

**Boundary.** No write path bypasses Mercatus' transition envelope. No other system reads
Mercatus storage.

### REQ-ME-MERCATUS-08: Cross-product transfer records

Status: proposed · Priority (research view): medium · Gap: G-08

**Statement.** Commercial memory (PRD-26.2, IMP-05) SHOULD include a TransferAttempt:

- a pattern or learning from one offering, audience or market, applied to another
- the conditions that differed
- the predicted result, recorded before execution
- the observed result

**Rationale.** It makes HY-ME-2026-005 (knowledge transfer with predictive value) testable
from operating data (EV-EI-009).

**Acceptance.**

- (a) The prediction is recorded before the result and is immutable afterwards.
- (b) Failed transfers are retained and retrievable before a new similar attempt.

### REQ-ME-MERCATUS-09: Survey evidence import

Status: proposed · Priority (research view): low · Gap: G-11

**Statement.** Mercatus MAY accept aggregate survey results as Observations through an
optional `survey.result.export` capability (see REQ-ME-SIGNAL-01). Each observation keeps
the instrument version, sample size, sampling frame description, anonymity guarantee and
the fact that the results are stated preference.

**Acceptance.**

- (a) Stated-preference evidence cannot satisfy a guard that requires behavioural demand
  evidence (LEG-03 strong tier).
- (b) Import works without Signal installed, by manual entry of the same fields.

### REQ-ME-MERCATUS-10: Marketing decision records with reconsideration triggers

Status: proposed · Priority (research view): medium · Gap: G-13

**Statement.** The Decision aggregate (DSM-21) SHOULD be implemented for scale, stop,
continue and pivot decisions on campaigns, experiments, assets and engagements. Each
decision records:

- options
- evidence (ids)
- assumptions (EA ids)
- reversibility
- explicit reconsideration triggers: a metric threshold, a date or an evidence event

A decision MAY reference an optional external decision analysis (e.g. Clarity) by id.

**Acceptance.**

- (a) A firing trigger creates an obligation, not an automatic change.
- (b) A decision record is complete without any external analysis.

### REQ-ME-MERCATUS-11: Content lineage across research and publication

Status: proposed · Priority (research view): low · Gap: G-14

**Statement.** Canonical assets and derivatives (PRD-12, PCR-17) SHOULD carry a stable
lineage id that can reference a research artifact in another repository (`repo:ID`, per
the Knowledge Store cross-repository model). This lets the cost and outcome of derivatives
be traced to the source research.

**Acceptance.**

- (a) Every derivative resolves to its canonical idea or proof.
- (b) Claim scope carried by the canonical asset cannot be widened in a derivative
  without re-approval (PRD-30).
