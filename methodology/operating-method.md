# Marketing Engineering operating method (v0.1, proposed)

Status: proposed methodology, 2026-12-06. Assembled from the workstream reports; not yet
validated by any experiment. Applies to consumer, B2B, professional services, research
publications and open-source initiatives; segment differences are noted inline.

## 0. Preconditions

- A named business unit with its own economics (no cross-entity cost blending).
- An owner able to approve publication, spend and outside contact.
- Records kept per `methodology/record-conventions.md`.

## 1. Stage gates

| Stage | Purpose | Key outputs | Exit criterion |
|---|---|---|---|
| S0 Diagnose | Identify the binding commercial constraint (awareness, trust, activation, retention, pricing, product fit) | Constraint statement, current baseline metrics with denominators | Owner agrees the constraint; marketing is the right lever |
| S1 Audience & demand discovery | Find who has the problem, their vocabulary, objections and willingness to pay | Audience hypotheses; demand-ladder readings L0–L3 (`research/product-discovery/`) | At least one segment reaches L2 (opt-in) with a stated denominator |
| S2 Owned-channel foundation | Build a permission-based, portable relationship before scaling rented reach | List/community with consent scope per entity; holdout capability | Holdout measurement technically possible |
| S3 Research artifact → content | Produce one substantive artifact; derive typed primitives and channel-native variants | Artifact, primitive inventory, variants (`research/content-engineering/methodology.md`) | Accuracy, ethics, taste and legal gates passed |
| S4 Distribute & test | Distribute through owned, partner and rented channels with pre-registered tests | Experiment records with MDE, guardrails, cost ceiling | Pre-registered stop condition reached |
| S5 Decide | Scale / revise / terminate per `research/causal-measurement/decision-criteria.md` | Decision record citing evidence | Decision recorded with rationale |
| S6 Learn | Update hypothesis records; promote patterns only after replication | Updated registers, pattern library entries with review dates | Records validate |

## 2. Channel selection rules

1. **Own before rent.** Every rented-reach activity must include a path to a
   permission-based relationship (platform-dependency risk: EV-DE-008, EV-CC-040).
2. **Product-embedded distribution first where the product allows it** (referral, sharing,
   free tier, templates): the strongest compounding cases (EV-CC-001, EV-DE-013).
3. **Partners and creators require disclosure, written terms and owner approval.**
4. **Paid media only with a holdout or lift design**, never on attribution dashboards alone
   (EV-BS-014).
5. **Segment defaults:** B2B and professional services — credibility artifacts, qualified
   pipeline metrics, long windows; consumer — creative testing, creators, product-led loops;
   research/open source — adoption, repeat use and contribution, not revenue.

## 3. Measurement rules

- Report every metric with its denominator and interval; state the MDE before starting.
- Attention and engagement are leading indicators only; decisions about scaling require
  rung ≤4 evidence (holdout, geo, matched or pooled Bayesian).
- Use value-of-information gates: do not run a test whose cost exceeds the expected value
  of the decision it informs.
- Mandatory guardrails: unsubscribes, complaints, refunds, trust indicators.
- Shrink small-test winners toward zero before forecasting (EV-CM-010).

## 4. Allocation between humans and agents

Summary of `research/ai-native-marketing/human-vs-agent-allocation.md`:

| Class | Examples |
|---|---|
| Human-led | positioning, audience choice, taste and final creative selection, cultural timing, direct relationships with customers/creators/partners, accountability |
| Delegable with verification | research synthesis, drafting, variant generation, analysis, monitoring (a different agent or person verifies) |
| Requires explicit approval | publication, paid spend, outside contact, contracts, claims about performance or health, use of personal data |
| Prohibited | fabricated reviews/testimonials, undisclosed sponsorship, fake scarcity, AI personas presented as people |

## 5. Knowledge rules

- Every claim used in public content traces to a source record.
- A pattern becomes a reusable prior only after replication in ≥2 contexts and carries a
  review date.
- Negative results are recorded with the same structure as positive ones.

## 6. Portfolio rules (federated model)

Central: research methods, measurement and experiment infrastructure, content tooling,
knowledge base, martech with per-entity separation. Local: audiences and consent, brand
voice, commercialization intensity, product decisions. Audiences are shared only when the
six-part test in `research/portfolio-marketing/sharing-decision-rules.md` passes;
otherwise, invite opt-in to the sister product's own list.
