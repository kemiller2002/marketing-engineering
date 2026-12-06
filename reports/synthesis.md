# Marketing Engineering: comprehensive research synthesis

Status: first research pass, 2026-12-06. Synthesis of workstreams A–L (416 sources,
367 evidence records, 16 hypotheses, 12 experiment protocols). **No real-world experiment
has been run; Marketing Engineering is not a validated discipline.** Labels used below:
*observation*, *source-reported*, *literature*, *model output*, *inference*. Model outputs
are never validation.

## Executive summary

1. The strongest, most decision-relevant finding is negative and well established:
   **attention, engagement and observational attribution are unreliable guides to
   incremental demand** — in paid-media studies observational lift has often overstated
   experimental lift several-fold, though it can also understate it (literature;
   EV-BS-012, EV-BS-014, EV-BS-018, EV-CM-001, EV-CM-003). Evidence is concentrated on
   paid media; organic engagement is untested. Engineered practice must rest on
   incrementality measurement where affordable.
2. **Per-campaign outcomes are only weakly predictable** (headline-winner prediction
   ~57%; winners flip on rerun 26–44% of the time; cascade size mostly unexplained;
   EV-CE-002, EV-CE-003, EV-AR-006; see also EV-AR-005). What can be engineered is the *process and portfolio*
   of attempts, decision quality and cost of learning — not individual hits. The
   strongest argument *for* the program is the same fact: when idea quality is
   fat-tailed, many cheap tests beat a few expensive bets (EV-AR-011).
3. **BrainCandy is a distribution-access business, not a from-zero method.** On its own
   figures ~92% of its claimed follower reach is on partner pages and every listed sample
   page is on Instagram; it states Steppa was marketed on BrainCandy pages with its own
   money (source-reported company statements and inference; EV-BC-013, EV-BC-018, EV-BC-019). Its
   transferable tactics are cheap; its advantage is not.
4. **Organic distribution does not replace spend in the famous cases**: Dropbox,
   Cloudflare and HubSpot filings show sales and marketing at ~28–62% of revenue alongside
   referral, free-tier and content channels (observation of filings, EV-CC-002; cross-case
   inference, EV-CC-005).
5. **AI delivers measured task-level gains** (faster, often better drafts; EV-AI-001,
   EV-AI-002, EV-AI-003) but organization-level advantage is unmeasured; it hinges on
   human review time and on any trust or quality penalty (scenario and model output;
   EV-AI-022, EV-EC-024).
6. **At small budgets, experiments can detect attention differences but not conversion
   differences within useful time** (model output, EV-CM-025, EV-EC-023; consistent with the
   literature on measurement noise, EV-BS-012).
   This pushes small teams toward proxy metrics — a Goodhart trap the method must guard
   against.
7. The defensible novel contribution is narrow and untested: provenance-linked marketing
   knowledge, agent-executed work under human governance, transfer-tested portfolio
   learning, and full-cost accounting including measurement overhead
   (`methodology/theoretical-foundations.md` §6).

## Answers to the synthesis questions

### 1. What is Marketing Engineering?

The design and operation of the organizational system — stocks of owned audiences,
relationships, content, trust and validated knowledge, plus a hypothesis → test →
measure → decide → record loop — that turns research and content into durable audience
access and incremental commercial outcomes, under causal measurement, full-cost
accounting and governance (`methodology/theoretical-foundations.md`,
`methodology/operating-method.md`).

### 2. Is it meaningfully different from existing marketing disciplines?

**Mostly not, yet.** The term itself has been used since 1998 for marketing decision
models (EV-AR-020), and the loop overlaps growth engineering, marketing science,
marketing operations and lean startup (EV-AR-021). Candidate differences — provenance as
compiled infrastructure, governed agent execution, transfer-tested portfolio knowledge,
pricing of measurement overhead — are plausible but unvalidated. Verdict: an integration
and operating discipline, not a new science; its value must be shown experimentally
(HY-ME-2026-001, operational form).

### 3. What can organizations learn from BrainCandy?

(Case study: `research/braincandy-steppa/README.md`.)
- Distribution access is a separable, sellable asset; BrainCandy sells it per thousand
  views and selectively for equity (source-reported; EV-BC-009, EV-BC-020).
- Channel-native, same-idea-many-pages execution, money-forward hooks, per-view creator
  programs and programmatic search pages are inexpensive and imitable (observation and
  source-reported; EV-BC-021, EV-BC-201, EV-BC-213, EV-BC-214, EV-BC-217).
- Headline figures (aggregate followers, downloads, "paid out") are not economics; in one
  Steppa challenge company fees are estimated at ~4% of the headline pool (inference from
  the stated fee rule, assuming the pool is stakes only; EV-BC-212).
- Coordinated multi-page promotion creates disclosure and trust risk (attributed: Slate,
  EV-BC-016; EV-BC-022) and gambling-adjacent framing creates regulatory risk
  (EV-BC-200, EV-BC-203).
- What cannot be learned from it: whether the approach works from zero. The confound
  (HY-ME-2026-011) is supported in direction; magnitude unknowable externally.

### 4. Which capabilities can be economically reproduced?

| Reproducible from zero (inference from cited cases; untested) | Not reproducible without unusual circumstances |
|---|---|
| Product-embedded referral and sharing loops (EV-CC-001, EV-DE-013) | Pre-existing large audiences / founder or creator fame (EV-BC-019, EV-CC-022, EV-CC-024) |
| Owned email lists built on expert content; repeated launches to the same base (EV-CC-033) | Timing shocks and cultural moments (EV-CC-044, EV-BC-017) |
| Partner webinars, affiliates, newsletter swaps (comparative cases) | Very large capital for brand media (Red Bull, Liquid Death, Quibi — `research/comparative-companies/cases.md`) |
| Channel-native creative and structured creative testing | Reach that depends on platform policy (EV-DE-008, EV-CC-040) |
| Holdout-based measurement on owned channels (EV-CM-001, EV-CM-014) | Statistically powered conversion experiments at tiny budgets (EV-CM-025) |
| Agent-assisted research, drafting and analysis (EV-AI-001) | |

### 5. What should an organization starting from zero do first?

1. Diagnose the binding constraint before choosing channels (operating method S0).
2. Establish one permission-based owned channel with holdout capability (EX-ME-2026-005,
   EX-ME-2026-001), not rented reach.
3. Produce one substantive research artifact in the audience's language and test
   derived pieces against standalone ones (EX-ME-2026-002).
4. Read demand with the evidence ladder — opt-ins and costly commitments, not likes
   (`research/product-discovery/demand-evidence-ladder.md`).
5. Price founder time explicitly: in the economics model, founder labor exceeds
   contribution in 86–99.6% of draws for consumer app, DTC, consumer subscription and
   research-publication models at $0–1k/month (model output; EV-EC-020). Prefer high-value (B2B/professional) offers where possible.
6. Delay paid media until a holdout or lift design is affordable.

### 6. Where does AI provide a measurable advantage?

Measured, at task level: writing and analysis speed and quality (Noy & Zhang; Dell'Acqua
et al.), novice uplift in support work, ad-creative click-through parity or better
(EV-AI-001, EV-AI-002, EV-AI-003, EV-AI-006, EV-AI-009). Not measured: sales, retention or
brand outcomes of AI-native marketing organizations. Measured disadvantages: errors outside
the capability frontier (EV-AI-004), hallucination in document summarization 1.8–24.2%
(EV-AI-015), homogenization (EV-AI-005), label/trust penalties for news headlines (EV-AI-010, EV-BS-037). Counter-evidence: a large live ad deployment found no average click-through penalty for AI images that do not look AI-made (EV-AR-013), and one small preprint found disclosure raised ad trust (EV-AI-013); the trust question is contested.
Compute cost is negligible (≤2.6% of cash in the model, EV-EC-024); **human review time
is the deciding cost and is unmeasured.**

### 7. What should remain human-led?

Positioning and audience choice; taste and final creative selection; cultural timing;
direct relationships with customers, creators and partners; deciding which tasks agents
may perform; and accountability for every public action, spend and commitment
(`research/ai-native-marketing/human-vs-agent-allocation.md`; legal liability EV-AI-023;
EU AI Act editorial-responsibility exemption EV-AI-018).

### 8. What creates durable distribution advantages?

Evidence points to: distribution embedded in the product (referral, sharing, templates);
permission-based, portable relationships maintained below a commercialization load that
erodes them (ad load's long-run harm ≈3× short-run, EV-DE-010); trust built through
demonstrated competence and disclosure; and diversification away from single-platform
dependency (EV-DE-008, EV-DE-009). Durability is a net-flow property — decay of ~10–28%/yr
for lists (EV-DE-005, EV-DE-018) must be outpaced. Followers alone are rented access.

### 9. Can marketing knowledge compound across businesses?

**Unknown.** Mechanisms recur across industries (EV-CC-046), but no study tests whether a
pattern validated in one context predicts outcomes in another, small-test winners
overstate effects ~2.4× (EV-CM-010), and cultural adaptation adds little dependable value
(EV-CE-013). Methods, tooling and measurement infrastructure plausibly compound; audience-
and creative-level patterns must earn transfer through replication (≥2 contexts) and
out-of-sample prediction (EX-ME-2026-007).

### 10. What would invalidate the proposed methodology?

- Measurement overhead exceeding decision value in small organizations (EV-AR-007) —
  tested by recording hours against value-of-information in Phase 2.
- Pattern transfer no better than chance (HY-ME-2026-005).
- No incremental lift from owned audiences versus holdout (EX-ME-2026-005).
- Process-following teams failing to beat their own baseline in incremental outcome per
  total cost over ≥4 quarters (HY-ME-2026-001 operational form).
- AI review time or quality penalties erasing cost advantages (HY-ME-2026-004).
Full falsifiers: `research/adversarial-review/hypothesis-falsification.md`.

### 11. What experiments should be conducted first?

Zero-cash, measurement-building tests first: EX-ME-2026-005 (email holdout),
EX-ME-2026-002 (research-artifact atomization), EX-ME-2026-001 (newsletter from zero,
$120), EX-ME-2026-008 (self-reported attribution calibration), EX-ME-2026-007 (knowledge
transfer). Rationale and later phases: `reports/roadmap.md`.

### 12. What should Mercatus eventually support?

Verified boundary: Mercatus is the authority for commercial state but currently has only
an F# domain core for its first slice; campaigns, experiments, assets and decisions exist
only as requirements, and no marketing or commercial capability is registered in the
Echelon Registry (`research/echelon-integration/system-boundaries.md`). Proposed (subject
to ODR-08 and Phase 3 evidence): distribution-asset records with decay and portability;
experiment records with incrementality fields (holdout, MDE, interval, guardrails);
creator/partner engagements with mandatory disclosure; cost records including human and
model time; capabilities to submit observations and query experiments via its own
integration boundary (`requirements/REQ-ME-MERCATUS.md`). Adjacent systems: Praxis for
governed agent execution and research records; Signal only for anonymous surveys (it is
not a customer-feedback system); Dokimos does not currently verify research evidence
(gap); Clarity requirements are conditional on access (ODR-09).

### 13. What should be deliberately avoided?

- Scaling on views, followers, downloads, "paid out" or last-click attribution.
- Building on rented reach without a path to owned relationships.
- Coordinated multi-account promotion that obscures common ownership; low-prominence
  disclosure; gambling-adjacent incentive framing without regulatory review.
- Autonomous publishing, spending, outreach or contracting by agents.
- Folklore levers (8-second attention, rule of 7, choice overload, ego depletion, priming;
  `research/behavioral-science/folklore-register.md`) and all prohibited techniques.
- Sharing audiences or personal data across entities without fresh consent.
- Paying for measurement that cannot change a decision.
- Treating simulations or case narratives as validation.

### 14. What requires an owner decision?

See `decisions/owner-decision-register.md`: private memo location (ODR-01); first
experiment cohort, budget ceiling and approver (ODR-02); pilot units (ODR-03); publication
policy (ODR-04); paid data sources (ODR-05); attributed-allegation framing (ODR-06); name
(ODR-07); Mercatus ownership of marketing records (ODR-08); Clarity access (ODR-09);
any equity or creator contracts (ODR-10, deferred).

## Hypothesis status after this pass

| HY | Short name | Status | Confidence | Adversarial verdict | Basis |
|---|---|---|---|---|---|
| 001 | Marketing engineerable | active | low | weakened | Methods exist; no causal test of process |
| 002 | Distribution compounds | active | low | weakened | Case support; decay offsets; model depends on assumed mechanisms |
| 003 | Pre-product audience | active | low | untestable as stated | Crowdfunding support; founder-network confound |
| 004 | AI-native cost | active | low | survives (narrow) | Task-level gains; org-level untested |
| 005 | Knowledge transfer | active | low | weakened | Untested predictively |
| 006 | Non-standardizable core | supported | medium | untestable as stated | Prediction ceilings; enumerated list adopted |
| 007 | Luck and timing | supported | medium | survives | Cumulative advantage; survivorship |
| 008 | Small-org advantage | active | low | weakened/unresolved | Niche support; power constraints |
| 009 | Federated centralization | active | low | untestable as stated | Mixed evidence |
| 010 | Marketing as discovery | active | low | untested | Indirect; selection threat |
| 011 | BrainCandy audience confound | supported | medium | survives (direction) | Direction only |
| 012 | Owned vs rented | active | low | survives weakly | Risk half supported; value half untested |
| 013 | Engagement ≠ demand | supported | medium | survives | Established literature; not novel |
| 014 | Content diminishing returns | active | low | weakened | Wear-out supported; volume untested |
| 015 | AI content trust | active | low | weakened/contested | Contested |
| 016 | Research-artifact leverage | active | very-low | untestable as stated | Untested |

"Supported" means consistent literature/observational evidence, not validation; every
hypothesis has `validation: none`. Where the synthesis status is milder than the adversarial
verdict (e.g. `active` vs "weakened"), `active` means the operational form remains open to
test, not that the adversarial evidence was rejected. HY-006 is `supported` only in its
enumerated operational form.

## Unresolved disagreements (preserved)

The adversarial review (`research/adversarial-review/unresolved-disagreements.md`) argues
that (a) the program's measurement ambitions may be unaffordable at small scale,
(b) "Marketing Engineering" largely renames existing practice, and (c) several
hypotheses are untestable as originally worded. This synthesis accepts (c): every
hypothesis record now carries an adopted operational form, drawing on the adversarial
rewordings. Only three of the ten recorded disagreements (D-01…D-10) are summarized
here; all ten remain open in the adversarial file. The synthesis it treats (a) and (b) as open and testable rather than resolved.

## Workstream index

| Workstream | Report |
|---|---|
| A BrainCandy/Steppa | `research/braincandy-steppa/README.md` |
| B Comparative companies & taxonomy | `research/comparative-companies/` |
| C Distribution engineering & valuation | `research/distribution-engineering/`, `models/distribution/` |
| D Behavioral science & ethics | `research/behavioral-science/` |
| E Content engineering | `research/content-engineering/` |
| F AI-native operations | `research/ai-native-marketing/` |
| G Economics | `research/marketing-economics/`, `models/economics/` |
| H Portfolio marketing | `research/portfolio-marketing/` |
| I Product discovery | `research/product-discovery/` |
| J Measurement & protocols | `research/causal-measurement/`, `experiments/` |
| K Adversarial review | `research/adversarial-review/` |
| L Echelon integration & knowledge spec | `research/echelon-integration/`, `requirements/`, `methodology/knowledge-specification.md` |
| Cross-cutting | `methodology/`, `reports/roadmap.md`, `reports/limitations-and-open-questions.md`, `decisions/`, `agents/CONTINUATION.md` |
