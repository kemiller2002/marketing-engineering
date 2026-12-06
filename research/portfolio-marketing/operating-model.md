# Portfolio marketing operating model

Status: framework (inference grounded in cited evidence), 2026-12-06. Hypothetical portfolio
used throughout: **(A) a B2B advisory firm, (B) a consumer mobile game, (C) an open-source
developer tool** - three businesses with almost no buyer overlap, different regulatory regimes
and different trust mechanics.

## 1. Three models compared

| Dimension | Centralized (branded house / one marketing team) | Decentralized (house of brands, each unit alone) | Federated (shared platform, local ownership) |
|---|---|---|---|
| Who owns audiences | Centre | Each unit | Each unit; centre holds infrastructure, not relationships |
| Brand identity | Shared master brand | Separate | Separate by default; endorsement only where tested |
| Methods, research, measurement | Centre | Duplicated or absent | Centre (as a service) |
| Martech, data platform | One stack | Many stacks | One stack, logically separated per unit/entity |
| Economies of scale | Highest | Lowest | High for fixed costs; none forced on audiences |
| Reputation contagion | Highest (EV-PM-003, EV-PM-004) | Lowest | Low; residual via shared methods (EV-PM-008) |
| Consent / legal friction | High if audiences pooled (EV-PM-005, EV-PM-006) | Low | Low; sharing gated by consent scope |
| Product-specific fit | Weakest | Strongest | Strong |
| Best evidence for | Large coherent portfolios (EV-PM-001) | Incompatible audiences, high-risk units | Heterogeneous small portfolios (inference, EV-PM-010) |

The literature does not crown one model: corporate branding associates with higher firm value
in large US firms (EV-PM-001), but portfolio characteristics act in multiple directions
(EV-PM-002) and linked brands share shocks (EV-PM-003). For a portfolio like A/B/C, the
audience-compatibility and contagion arguments dominate, which favours federation.

## 2. Recommended federated design

**Centre ("marketing platform") provides, as internal services:**

1. *Research*: market and audience research methods, competitive monitoring, evidence registers.
2. *Measurement and experimentation*: holdout design, incrementality analysis, experiment
   registry, shared priors (e.g. fatigue sensitivity, decay curves).
3. *Content infrastructure*: production pipeline, templates, QA and fact-check workflows,
   disclosure standards (EV-DE-012), AI-assist tooling with per-unit review gates (lesson from
   EV-PM-008: a shared pipeline needs unit-level editorial sign-off).
4. *Martech and data*: one stack with per-entity tenancy, consent records tagged with scope,
   suppression lists honoured across units.
5. *Knowledge*: playbooks, post-mortems, negative results.
6. *Relationship registry*: creators, partners, press contacts - who holds each relationship
   and under what terms (relationships themselves stay with units unless the counterpart agrees).

**Each unit owns:** audiences and consent, brand and editorial voice, channel mix, commercial
intensity cap per asset, final publication decisions, and P&L accountability for outcomes.

**Governance:**

- A *sharing review* applies [sharing-decision-rules.md](sharing-decision-rules.md) before any
  audience, identity or relationship is shared.
- *Contagion firewalls*: units with asymmetric reputational risk (e.g. B's consumer audience
  vs A's advisory trust) are not visibly linked; shared methods get unit-level QA.
- *Independence of measurement*: the centre measures incrementality for units; units do not
  grade their own channels.

### How A/B/C would use it (illustrative)

| Shared service | A: B2B advisory | B: consumer game | C: open-source tool |
|---|---|---|---|
| Research methods | Buyer interviews, account research | Player research, creative testing | Developer surveys, issue mining |
| Experimentation | Small-n designs, matched accounts | Large-n A/B, holdouts | Adoption cohorts |
| Content infrastructure | Reports, briefings | Short video, store assets | Docs, tutorials |
| Audience | Email + professional network; not shared | Platform followers, creators; not shared | GitHub/community; possibly shared with A only if C's users consented to research updates |
| Identity | Own brand | Own brand | Own brand; "built by A" endorsement only if tested |

## 3. Cost allocation

- **Activity-based allocation** for centre costs: assign each service a driver (experiments
  run, content units produced, contacts stored, analyst hours) and charge units by
  consumption. Prefer drivers units can influence, so they can choose not to consume.
- **Fixed platform fee** for unavoidable costs (stack licences, compliance), split by a stable
  key (e.g. revenue or headcount) and reviewed annually.
- **Cross-entity charging**: if units are separate legal entities, intra-group services need an
  arm's-length price. The OECD simplified approach (pooled cost, allocation keys, 5% mark-up)
  exists for *low value-adding* services, excluding services core to the business or
  involving significant risk (EV-PM-007). Routine martech administration may qualify; strategic
  research or creative probably does not. Take tax advice; this is not it.
- **Cross-promotion pricing**: when unit X promotes unit Y to X's audience, charge Y a price and
  credit X for the fatigue cost (modelled as added commercial intensity in
  `models/distribution`). Without a price, shared audiences are over-used.

## 4. When centralization of identity or audiences is justified

Only when all hold: buyers overlap materially; reputational risk is symmetric and low;
consent scope covers the use; the master brand adds trust the unit lacks; and measurement can
attribute outcomes. Otherwise federate.

## 5. Evidence gaps

Comparative organizational evidence for small heterogeneous portfolios is absent from this
pass; venture-studio and media-holding-company shared-service structures (Red Ventures,
Dotdash Meredith, creator holding companies) were not retrieved; marketing centre-of-
excellence outcome studies not retrieved.
