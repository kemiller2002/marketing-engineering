# Requirement proposals

Status: **proposed**, 2026-12-06, workstream EI. These are recommendations to the
maintainers of public Echelon systems. They are not accepted requirements and do not
authorize implementation. Supporting repositories are read-only for this program
(AGENTS.md §3). Each owner decides, and records any decision in its own repository.

## Rules followed by every proposal

1. **Registry invariant.** A proposal never makes one system depend on another. Where
   systems interact, the proposal names an *optional capability*. The receiving system
   owns its executable and its storage transformation. Every consumer must behave
   correctly when that capability resolves to `unavailable` (Echelon Integration Standard
   §1 and §4; EV-EI-012).
2. **Proposed capability ids are not claims.** Ids such as `commercial.evidence.record`
   are suggested names only. Under Registry rules they must not appear in any `provides`
   list until they are implemented.
3. **Extend, do not compete.** Proposals extend existing requirement families (Mercatus
   PRD/DSM/PCR, Praxis schemas, KSI) rather than create a parallel marketing system.
4. **Public boundary.** Proposals are generic and contain no Echelon-specific priority,
   budget or strategy (DEC-ME-2026-002).
5. **Evidence.** Each proposal cites the EV-EI records that motivate it. The proposals
   themselves are untested.

## Index

| File | System | Proposals |
|---|---|---|
| [`REQ-ME-MERCATUS.md`](REQ-ME-MERCATUS.md) | Mercatus | 11: distribution assets, creators, incrementality design, audiences, cost attribution, economic assumptions, capability exposure, transfer records, survey evidence import, marketing decision records, content lineage |
| [`REQ-ME-PRAXIS.md`](REQ-ME-PRAXIS.md) | Praxis | 4: schema/corpus alignment, experiment design fields, cost telemetry linkage, source-verification review |
| [`REQ-ME-EKS.md`](REQ-ME-EKS.md) | Knowledge Store | 3: compile marketing research records, transfer relations, source-claim verification rule |
| [`REQ-ME-SIGNAL.md`](REQ-ME-SIGNAL.md) | Signal | 2: result export envelope, instrument provenance |
| [`REQ-ME-EDF.md`](REQ-ME-EDF.md) | EDF | 2: commercial-constraint case validation, attribution-gap handling |
| [`REQ-ME-CLARITY.md`](REQ-ME-CLARITY.md) | Clarity (conditional) | 2: marketing decision record, reconsideration triggers. All conditional because the repository was not accessible. |
| [`REQ-ME-ORDO.md`](REQ-ME-ORDO.md) | Ordo | 1: statistical stopping as a bounded decision |
| [`REQ-ME-DOKIMOS.md`](REQ-ME-DOKIMOS.md) | Dokimos | 1: boundary statement (no research-evidence verification) |
| [`REQ-ME-REGISTRY.md`](REQ-ME-REGISTRY.md) | Echelon Registry | 2: commercial capability namespace, Knowledge Store and EDF registration status |

## Format

```
### REQ-ME-<SYS>-NN: title
Status: proposed · Priority (research view): high | medium | low · Gap: G-xx
Statement (SHOULD/MAY), Rationale (EV-…), Acceptance (observable checks),
Boundary (what the proposal does not ask for).
```

"Priority (research view)" means how much the research program needs the capability to
answer its questions. It is not a recommendation about Echelon's engineering order.
