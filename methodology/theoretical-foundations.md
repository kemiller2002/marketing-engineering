# Theoretical foundations of Marketing Engineering

Status: synthesis draft, 2026-12-06. This is a **theoretical model** assembled from
literature, case evidence and model outputs. It has not been empirically validated in any
organization adopting it. Evidence IDs resolve in `registers/evidence-register.md`.

## 1. Working definition

**Marketing Engineering** is the design and operation of the organizational system that
turns research, content and relationships into durable audience access and *incremental*
commercial outcomes, under explicit hypotheses, causal measurement, full-cost accounting
and governance, and that records what it learns as provenance-linked knowledge reusable
across products.

The definition deliberately places the *system* (assets, loops, records, controls) at the
centre rather than campaigns or channels.

### Name collision and prior art

"Marketing engineering" is an established term: Lilien and Rangaswamy have used it since
1998 for decision models and decision-support systems in marketing (EV-AR-020). The program
also overlaps heavily with marketing science (Ehrenberg-Bass), growth hacking/growth
engineering, marketing operations, RevOps, performance marketing and lean startup
(EV-AR-021). Section 6 states what, if anything, is plausibly new. If the owner wants a
distinct identity, a different name may be warranted (ODR-07).

## 2. Stocks and flows

Marketing is modelled as a set of **stocks** that change through **flows**:

| Stock | Inflows | Outflows | Evidence on dynamics |
|---|---|---|---|
| Owned audience (permission-based) | opt-ins, referrals, migrations from rented reach | unsubscribes, inactivity, deliverability loss | ~0.22% unsubscribe per send ≈ ~10%/yr at weekly cadence; vendor total decay estimates 23–28%/yr (EV-DE-004, EV-DE-005, EV-DE-018); gatekeeper risk (EV-DE-006) |
| Rented audience (platform followers) | follows, network effects | algorithm change, policy shock, bans | publisher engagement fell ~64–85% after a platform news block (EV-DE-008); legal ban risk (EV-DE-009); zero-click search (EV-DE-001, EV-DE-002) |
| Partner/creator relationships | outreach, reciprocity, payment | churn, conflict, reputational events | BrainCandy reach ~92% partner pages (EV-BC-019); paid per view/video (EV-BC-213, EV-BC-214) |
| Trust / reputation | demonstrated competence, disclosure, consistency | over-commercialization, deception, AI-label penalties, scandal spillover | ad load reduced listening with long-run effect ~3× short-run (EV-DE-010); spillover (EV-PM-003); AI labels (EV-BS-036, EV-AI-010) |
| Content library | production, repurposing | obsolescence, saturation, wear-out | wear-out heterogeneous (EV-CE-011, EV-CE-012) |
| Validated pattern library | replicated experiments | non-replication, context drift | small-test winners overstate effects ~2.4× (EV-CM-010); headline winners flip on rerun 26–44% (EV-CE-003) |

**Implication.** Whether distribution "compounds" (HY-ME-2026-002) is an empirical question
about net flows, not a property of the asset class. Decay and commercialization load are
first-class variables; a valuation that omits them over-values audiences
(`research/distribution-engineering/valuation-framework.md`; EV-DE-020 is a model output).

## 3. The control loop

```
 question ─► hypothesis ─► design (power, MDE, guardrails, cost ceiling)
     ▲                         │
     │                         ▼
 knowledge ◄─ decision ◄─ measure (incrementality) ◄─ distribute ◄─ produce
 (records)   (scale/revise/terminate)
```

Each stage has an evidence standard and a governance gate (section 5). The loop is the
"engineering" claim: decisions are made against pre-registered criteria with explicit
uncertainty, and every result, including negative ones, enters the knowledge stocks.

## 4. Evidence hierarchy for marketing decisions

From strongest to weakest for *causal* claims (detail in
`research/causal-measurement/measurement-framework.md`):

1. Randomized holdouts on owned channels; platform conversion-lift/ghost-ad tests
2. Geo experiments, switchbacks
3. Matched comparisons, synthetic control, difference-in-differences
4. Sequential Bayesian updating pooled across related experiments
5. Marketing-mix models (requires data volume small organizations rarely have; EV-CM-014)
6. Multi-touch / last-click attribution (observational lift can exceed experimental lift
   several-fold; EV-BS-014)
7. Self-reported attribution (useful prior; uncalibrated)
8. Engagement and attention metrics (weak predictors of sales; EV-BS-018)
9. Case studies and founder narratives (survivorship; EV-AR-006, EV-CC-044)

Attention, memory, trust and purchase are distinct outcomes with distinct measures
(`research/behavioral-science/outcome-distinctions.md`). The demand-evidence ladder
(L0 attention → L6 retention) in `research/product-discovery/demand-evidence-ladder.md`
applies the same principle to new products.

## 5. Governance as part of the system

Behavioral-science findings are powerful enough to be misused: dark patterns roughly double
to quadruple sign-ups (EV-BS-033), so an optimizer rewarded only on conversion will select
for them. Governance is therefore a structural component, not an afterthought: prohibited
techniques are excluded from the experiment space; guardrail metrics are mandatory; agents
hold no publishing, spending or contracting credentials. See
`methodology/risk-and-ethics-governance.md`.

## 6. What is plausibly new (hypotheses, not findings)

Against the overlap in section 1, four elements are candidate contributions. None is
validated.

1. **Evidence provenance as operational infrastructure** — every marketing claim, pattern
   and decision carries typed links to sources, experiments and confidence, validated by
   tooling. Existing disciplines record results; few treat provenance as a compiled,
   checkable artifact.
2. **Agent-executed, human-governed operations** — research, drafting, verification and
   analysis performed by agents with separated roles (producer never verifies its own
   output) under approval gates (`research/ai-native-marketing/agent-role-design.md`).
   Task-level gains are measured (EV-AI-001, EV-AI-002, EV-AI-003); organization-level
   gains are not.
3. **Portfolio knowledge with transfer testing** — patterns are promoted to reusable priors
   only after replication in ≥2 contexts and are scored on out-of-sample prediction
   (HY-ME-2026-005; EX-ME-2026-007).
4. **Full-cost accounting including measurement overhead and founder/agent time** — the
   adversarial review's strongest argument is that measurement may cost more than it is
   worth at small scale (EV-AR-007); the method must price its own overhead through
   value-of-information gates (`research/causal-measurement/small-sample-methods.md`).

## 7. Boundary conditions

The model is expected to work least well where: outcomes are dominated by cumulative
advantage and timing (EV-BS-020, EV-AR-005); sample sizes are too small to detect
conversion effects (EV-CM-025); platforms control delivery and confound A/B comparisons
(EV-AR-012); or the decisive asset is pre-existing fame or capital (comparative cases,
`research/comparative-companies/taxonomy.md`).
