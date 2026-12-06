# Adversarial claims A1–A11

Status: adversarial review, 2026-12-06. Evidence is cited by ID (`data/evidence/ar.yaml`,
`data/sources/ar.yaml`). Most literature was verified at abstract/summary level only
(see each source's `verification`). Strength ratings describe how well the
*adversarial* claim is supported, not how much we like it:
**strong** (multiple independent B+ sources, direct), **moderate** (credible but indirect
or single-context), **weak** (inference, vendor data or conflicting results),
**unsupported** (nothing found).

---

## A1. Marketing is too context-dependent to engineer systematically

**Strength: moderate (strong for "effects are small and heterogeneous"; weak for "therefore cannot be engineered").**

- Shapiro, Hitsch & Tuchman: across 288 brands TV elasticities are much smaller than the
  literature claimed, many insignificant or negative; marginal ROI negative for >80% of
  brands (EV-AR-001). Established firms with data and marketing-science staff still
  systematically over-invest. This is evidence that *existing* "systematic" practice did
  not produce predictable returns.
- Sethuraman, Tellis & Briesch meta-analysis: mean short-term elasticity ~0.12, only about
  half significantly positive, with moderators (durables, life-cycle stage, medium, data
  interval) (EV-AR-002).
- Replication: direct replications are rarely published in marketing (EV-AR-024).
- Observational measurement routinely fails to recover experimental effects (EV-AR-009),
  so context-specific "learnings" recorded without experiments are often wrong.

**Where the adversarial case is weak.** Heterogeneity is partly *structured*
(moderators in EV-AR-002), and conceptual replications in IJRM mostly succeeded
(EV-AR-025). "Context-dependent" is not the same as "unengineerable": engineering
disciplines handle context dependence by measuring locally. The real threat is A9/A10:
local measurement may be too expensive or underpowered (EV-AR-007).

## A2. BrainCandy's success primarily reflects existing distribution advantages

**Strength: moderate for "pre-existing advantage existed"; unresolved for "primarily".**

- BrainCandy's own homepage states ~60M in-house followers, a co-founder who scaled
  networks "0 to 60M+" and created @Wasted (20M+), placement of brands on owned and
  partner pages, and that Steppa is a founder's app marketed with BrainCandy's playbook
  and own money (EV-AR-023). The audience was not built for Steppa; Steppa was launched
  into it.
- General analogue: pre-existing founder networks predict crowdfunding success
  (EV-AR-018).
- No channel attribution of Steppa's 250K+ downloads exists publicly, so "primarily"
  cannot be confirmed or refuted from outside. The company also has an incentive to
  present its network as causal (it sells CPM placements and equity-for-eyeballs).

**Adversarial point the program has under-weighted:** BrainCandy's case is *evidence for
distribution as an asset* (HY-ME-2026-002) only if the asset is counted as input. As
evidence for a *process reproducible from zero* it is close to worthless (survivorship:
we observe a firm that already won the audience-building lottery; we do not observe the
meme-network operators who never reached 20M).

## A3. AI-generated content reduces trust or differentiation

**Strength: weak-to-moderate, and conditional.**

- Disclosure experiments mostly find lower ad attitudes/credibility after AI labels, but
  are small and inconsistent (EV-AR-014).
- Large live deployment: no average CTR penalty for AI-generated ad images; penalty only
  when they *look* AI-made (EV-AR-013). This directly undercuts the unconditional form.
- Differentiation: AI-assisted creative outputs converge (EV-AR-012). This is the stronger
  long-run adversarial argument: if every competitor uses similar models, AI lowers cost
  *and* lowers distinctiveness, so cost savings may be competed away.

## A4. Increased content production creates little incremental value

**Strength: weak (evidence base poor in both directions).**

- No independent causal study of content volume → incremental demand was found.
- Vendor data conflict (EV-AR-019): some show plateaus, a large LinkedIn analysis shows
  per-post engagement *rising* with frequency. Engagement ≠ demand (A-adjacent: EV-AR-008,
  EV-AR-009).
- Adjacent: advertising response is concave and marginal ROI is often negative at
  observed spend (EV-AR-001), which by analogy suggests volume beyond some point adds
  little. Fat-tailed idea quality (EV-AR-011) cuts the other way: more attempts raise the
  chance of a rare large win.

Net: A4 is plausible but **not established**; the program's own HY-ME-2026-014 is
similarly under-evidenced.

## A5. Platform algorithms make systematic experimentation unreliable

**Strength: moderate for platform A/B creative tests; weak for experimentation in general.**

- Divergent delivery confounds magnitude and even sign of platform A/B results
  (EV-AR-003); at scale, Meta A/B tests show clear audience imbalance (EV-AR-004).
- Rebuttal in the same evidence: holdout/Lift designs show no meaningful imbalance
  (EV-AR-004). So valid experiments exist, but (a) they measure "this ad on this platform
  this month", which limits transferable knowledge (A1/HY-ME-2026-005), and (b) they need
  sample sizes small advertisers may lack (EV-AR-007).
- Non-stationarity: ATT showed a single platform policy change can cut measured
  performance and revenue of dependent advertisers, disproportionately small ones
  (EV-AR-016). Learnings have a shelf life set by platforms.

## A6. Marketing success depends excessively on timing and luck

**Strength: strong for unpredictability of individual hits; moderate for "excessively".**

- Social influence increases inequality and unpredictability (EV-AR-005).
- Even with rich data, under half of cascade-size variance is predictable, and the ceiling
  is not much higher (EV-AR-006).
- Idea quality is fat-tailed (EV-AR-011).
- Survivorship: case studies (BrainCandy included) sample on success (EV-AR-023).

**Weakness:** quality bounds the extremes (EV-AR-005); a *portfolio* of many attempts is
far more predictable than any one attempt. The adversarial point therefore attacks
per-campaign predictability and case-study learning, not necessarily portfolio-level
process value. "Excessively" is a value judgment, not a measurable claim.

## A7. Shared marketing creates audience confusion

**Strength: weak (by analogy only).**

- Brand-extension dilution is documented when an extension is inconsistent with the
  parent (EV-AR-017). Shared channels/audiences across unrelated products are a related but
  different structure; no direct evidence on "portfolio audience confusion" was found.
- BrainCandy's model is itself a counter-example *of sorts*: a single meme network places
  many unrelated brands (EV-AR-023) without obvious confusion, but no outcome data exist.

## A8. CAC rises as audiences saturate

**Strength: moderate for diminishing marginal returns; weak for the popular "CAC up 60%" numbers.**

- Concave response and negative marginal ROI at observed spend are well documented
  (EV-AR-001); loyal users are the least responsive yet absorb most spend (EV-AR-008).
- The widely repeated "CAC rose ~60% in five years" traces, in this review, to an
  unattributed "industry estimate" in a vendor press release (EV-AR-015). It should not be
  cited as fact. ATT is a documented, dated cost shock (EV-AR-016).

## A9. The proposed infrastructure costs more than traditional alternatives

**Strength: moderate (inference from measurement economics; no direct cost study).**

- Measuring returns precisely needs very large samples; median ROI CI >100 pp even for
  large advertisers (EV-AR-007). A small organisation building measurement, agent,
  governance and evidence infrastructure may pay real costs for estimates too noisy to
  change decisions.
- Counter: start-ups adopting A/B testing improved several outcomes (EV-AR-010), and
  fat-tailed returns favour many cheap tests (EV-AR-011), implying *lightweight*
  experimentation can pay. The adversarial claim targets heavy infrastructure, not testing
  per se.
- No evidence of the cost of this program's specific stack exists; this is the most
  directly testable adversarial claim and should be costed (see unresolved D-04).

## A10. The methodology overstates predictability of human behavior

**Strength: moderate-to-strong.**

- Predictability ceilings (EV-AR-006), social-influence unpredictability (EV-AR-005),
  inaccurate observational measurement (EV-AR-009) and small, noisy effects
  (EV-AR-001, EV-AR-007) jointly imply that per-campaign forecasts will be poor.
- The program's own statement of HY-ME-2026-001 ("more predictable commercial outcomes")
  is the claim most exposed to this. The defensible version is about *decision quality and
  cost of learning*, not outcome predictability.

## A11. Marketing Engineering duplicates established disciplines

**Strength: strong on overlap; the "no meaningful advance" part is unresolved.**

| Program element | Already established in | Notes |
|---|---|---|
| The name "marketing engineering"; model-supported decisions | Lilien & Rangaswamy marketing engineering, 1998– (EV-AR-020) | Name collision. Must be acknowledged or renamed. |
| Hypothesis–test–measure–decide loops | Growth hacking (EV-AR-021); lean startup (unverified recall); CRO/experimentation programs | Essentially identical loop. |
| Incrementality, holdouts, MMM | Marketing science / econometrics (EV-AR-001, EV-AR-007, EV-AR-009) | Program adds no new estimators. |
| Empirical generalisations transferable across categories | Ehrenberg-Bass (EV-AR-022) | Contested but existing. |
| Process standardisation, tooling, data plumbing | Marketing operations, RevOps (recall; not retrieved) | Organisational practice, not research. |
| Paid channel optimisation | Performance marketing | Same. |
| Audience-before-product, distribution-for-equity | Creator/media-led ventures; "audience-first" startup practice | BrainCandy is an instance, not an invention. |

**Candidate genuine novelties (each modest, none yet demonstrated):**
1. An explicit evidence-provenance and integrity regime for *AI agents* doing marketing
   research/operations (observation vs claim vs inference; anti-fabrication rules). This
   is closer to research-methods hygiene than marketing.
2. Treating marketing knowledge as a cross-portfolio, machine-readable asset with
   falsification criteria (HY-ME-2026-005 / -016) — new in packaging, untested in value.
3. Cost structure of AI-native operation (HY-ME-2026-004) — the only element where the
   economics could genuinely differ from prior disciplines, and the least evidenced.

Adversarial verdict: as currently framed, "Marketing Engineering" is a re-synthesis of
existing disciplines under a name already in use. That is not worthless (synthesis can
add value) but the program should state its claimed delta and test *that*, rather than
re-testing well-established propositions such as HY-ME-2026-013.
