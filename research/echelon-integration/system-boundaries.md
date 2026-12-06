# Verified system boundaries

Status: verified against each repository's own files at the commits listed in
[`README.md`](README.md), 2026-12-06. "Verified" means the boundary is *stated* in the
cited file and, where code exists, the code's module structure is consistent with it. It
does not mean the behaviour was exercised.

## Registry frame

The Echelon Registry is the discovery layer. Its rules:

- Every system must install and perform its core functions when optional providers are
  absent.
- Capability discovery resolves to `available`, `unavailable` or `misconfigured`.
  `unavailable` is a normal outcome.
- Callers submit semantic requests. The receiving system owns the executable and the
  transformation into its own storage (EV-EI-012; SRC-EI-014, SRC-EI-017).

Registered capabilities at `f26c9b7`: `agent.identity` and `engineering.metrics` (Praxis),
`followup.*` (Vigila), `time.*` (Chrona), `installation.*` (Project Administration),
`quality.*` (Dokimos), `percepta.evidence`, and `echelon.repository-lifecycle`. Mercatus
and Signal are registered with empty `provides` (EV-EI-011). Ledger, invoicing and payments
are *planned* for Summa and must not appear in `provides` until they are implemented
(EV-EI-013).

Consequence for this program: every integration proposed below is optional. A
marketing-engineering consumer (an agent, a research repository, Mercatus) must work when
the provider is `unavailable`.

## Systems named in the brief

| System | Verified responsibility | Verified non-responsibility | Registry status | Evidence |
|---|---|---|---|---|
| **Mercatus** | Evidence-driven commercial intelligence and execution for Echelon's own commercial work: market and problem hypotheses, ICP, evidence, organizations and contacts, leads, opportunities, campaigns, experiments, assets and claims, signals, commercial memory, cost, decisions, learning. Implemented: F# domain core for the PRD-25 slice only. | Not a CRM, mass-email engine, AI content mill, social scheduler without strategy, opaque lead scorer or vanity dashboard (PRD-24). No real outbound sending and no production personal data before its gates pass. | Registered, `provides: []` | EV-EI-001, -002, -003, -010; SRC-EI-001 to SRC-EI-013 |
| **Clarity** | *Unknown, because the repository is not accessible.* Siblings describe it as a decision-reasoning model that separates facts, assumptions, evidence, alternatives, uncertainty and decisions, and Mercatus PRD-17 says it MAY be used for market, campaign and experiment decisions "when useful", never mechanically. | Unknown | `clarity-service` registered with no documented responsibilities; `clarity-framework` unregistered | EV-EI-030, EV-EI-013 |
| **EDF** | Diagnostic grammar for stating "What is happening?": system context, outcome, manifestations, origin network, propagation, evidence, control points, diagnostic sufficiency. Clarity is said to use EDF's output. | No runtime or application. Its own benchmarks found no performance claim over simpler methods for model analyzers. No marketing-specific specialization, although its synthetic benchmark cases include commercial declines. | Not registered | EV-EI-015, -016, -017 |
| **Signal** | Deterministic, URL-first survey and assessment engine: immutable templates, branching, scoring, derived facts, recommendations, anonymous finalization, aggregate reporting. Working engine with partial requirement coverage. | No personal data of any kind. No free-form answers during the trial. Human identity mapping happens outside Signal. | Registered, `provides: []` | EV-EI-018 |
| **Knowledge Store** | Research into representing, compiling and retrieving organizational knowledge. Prototype compiler (rules EKS0001 to EKS0027, derived links, task packages). Proposed owner of knowledge representation and retrieval (KSI). | Not a second authority. Does not hold central copies. Rejects a DSL, F# source, JSON source, a graph DB and a service as storage. No stable schema or released package. | Not registered (research) | EV-EI-025 to EV-EI-029 |
| **Praxis** | Repository operating system: work protocol, canonical research records (HY, EV, EX, TH, DF, RP, JR) with generated registries, agent identity and provenance, execution telemetry, runtime authority for agent work execution. | Not the semantic authority for domain legality (that is Ordo). Not the portfolio authority (that is the Registry). | Registered: `agent.identity`, `engineering.metrics` | EV-EI-019, -020, -023 |
| **Ordo** | State-Directed Engineering method plus executable Ordo: typed primitives for states, legal transitions, evidence, capabilities, obligations, bounded decisions and observation. Semantic authority for legal state. | Not a business-workflow, campaign or content scheduler. Its verification scheduler orders engineering plans only. | Registered, `provides: []` | EV-EI-023 |
| **Dokimos** | Code-quality measurement and longitudinal quality evidence: immutable snapshots, comparisons, trends, findings. Independent verification of completion claims, implemented but not registered. | Security belongs to Aegis/Tutela, process telemetry to Praxis, application legality to Ordo. No verification of research or commercial evidence. | Registered: `quality.*` | EV-EI-024, -014 |

### Corrections to the brief's labels

| Brief label | Verified scope | Implication |
|---|---|---|
| Signal: "research and customer feedback" | Structured, anonymous surveys and assessments only | Suits stated-preference, concept and message-comprehension surveys. Cannot hold interviews, verbatim feedback or anything identifiable. |
| Ordo: "workflow orchestration" | Semantic legality primitives and method; Praxis runs agent work | Campaign and content workflows belong to Mercatus, *built with* Ordo primitives. Agent execution is governed by Praxis. |
| Dokimos: "evidence verification" | Code-quality evidence and completion-claim verification | Nothing verifies research or commercial evidence (gap G-09 in the gap analysis). |
| Clarity: "decision quality" | Unverifiable here | Every Clarity requirement is conditional on its scope being confirmed (REQ-ME-CLARITY). |

### Naming collision

Mercatus has a domain aggregate called **Signal**: a candidate indication that commercial
conditions changed (PRD-26.1, DSM-15). It is unrelated to the **Echelon Signal** survey
system. Requirements and knowledge records should write `mercatus:Signal` versus
`signal` (the system) wherever both could be meant.

## Other relevant systems found through the Registry

| System | Relevance to marketing engineering | Status (Registry) | Evidence |
|---|---|---|---|
| Vigila | Follow-ups and open loops (`followup.create/update/resolve/query`). Could hold relationship follow-up obligations, such as thanking a referrer or a partner check-in, without Mercatus owning a task list. | Registered with capabilities | SRC-EI-016 |
| Chrona | Authority for recorded business time (`time.record/query/approve`). Human-time cost of marketing work. | Registered with capabilities | SRC-EI-016 |
| Summa | Ledger, invoicing, payments. Cash cost of marketing would eventually be recorded here. | Capabilities **planned**, not provided | EV-EI-013 |
| Tekmerion | Publishes repository research faithfully to its evidence. Relevant to turning research artifacts into content (HY-ME-2026-016). | Registered, `provides: []` | SRC-EI-019 |
| Causa | Causal investigation workspace (what happened, evidence, hypotheses). A possible home for post-hoc investigation of campaign failures. Not incrementality measurement. | **Not registered** (Registry GAP-03) | EV-EI-014 |
| Echelon Foundry site | Static public website presenting case studies and research. An *owned distribution asset* for the portfolio, not a system with capabilities. | Repository only | SRC-EI-019, SRC-EI-043 |
| HelixNote | Product with its own marketing site. A potential second, non-account-led test case for Mercatus' scope. | Registered with no documented responsibilities | SRC-EI-018 |

## Boundary map for marketing engineering (recommendation)

```
                     ┌─────────────── Registry: discovery only (no business logic) ───────────────┐
 research repos ──►  Knowledge Store (compile/validate/package; never authority)                     │
 (this repo, EDF,    ▲ reads                                                                         │
  Praxis records)    │                                                                               │
                     │            Mercatus: AUTHORITY for commercial state                            │
  Signal (surveys) ──┼─optional─► (hypotheses, evidence, campaigns, experiments, assets, claims,      │
  anonymous results  │            distribution assets*, creators*, audiences*, results, decisions)    │
                     │              ▲ built with Ordo primitives; agent work governed by Praxis       │
  EDF / Clarity ─────┼─optional─► diagnosis/decision records attached by reference (repo:ID)          │
  Chrona / Summa ────┴─optional─► human time / cash cost by reference                                 │
  Vigila ◄────────────optional── follow-up obligations                                                │
                     └──────────────────────────────────────────────────────────────────────────────┘
 * proposed additions (REQ-ME-MERCATUS)
```

Principles that come from the verified boundaries:

1. **One authority per fact** (Mercatus DSM-22). Commercial state lives in Mercatus.
   Research knowledge lives in the repository that produced it. The Knowledge Store
   derives and never stores canonically.
2. **Reference, do not copy.** Diagnoses (EDF), decisions (Clarity), survey results
   (Signal) and cost (Chrona/Summa) are attached by stable id (`repo:ID`) and content
   digest.
3. **Optional providers.** Mercatus' core marketing loop must work with every other system
   `unavailable`.
4. **Public/private split.** Mercatus requires commercial state to live in a separate
   private store (PRD-27.2). Public research repositories such as this one must never be
   the store for real audience, creator or customer records.
