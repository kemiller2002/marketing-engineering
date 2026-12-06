# Ethical boundaries for applying behavioral research in marketing

Workstream D (BS), 2026-12-06. This is research guidance, not legal advice. Legal references to EU
law are **unverified recall** this session (EV-BS-035) and must be checked against the official texts
before operational use. The FTC position was retrieved (EV-BS-034).

## Principle: persuasion vs manipulation

**Inference (EV-BS-050):** influence is *persuasion* when it works through the audience's capacity
for informed choice: true information, real reasons, honest emotional appeals, choices that remain
easy to decline. It is *manipulation* when it bypasses or exploits that capacity. Manipulation is
typically hidden, exploits a known vulnerability, is careless of the person's interests, or relies on
false beliefs. Philosophers disagree on whether hiddenness is necessary (SRC-BS-073, SRC-BS-074), so
the tests below use several criteria rather than one.

**Why this matters beyond compliance.** Dark patterns *work* in the short run. Mild ones doubled
sign-ups without backlash, and they disproportionately affected less-educated users (EV-BS-033). They
are widespread and sold as turnkey tools (EV-BS-032). Because they are effective, performance data
alone will select for them. An engineered, experiment-driven marketing system (HY-ME-2026-001)
**needs explicit ethical constraints built into its objective functions**, or optimisation will drift
toward manipulation (inference).

## Five tests (apply all)

1. **Truth test.** Is every factual, implied or numeric claim true and substantiated, including
   scarcity, popularity, reviews, timers and prices?
2. **Disclosure test.** Would the technique still work if the audience understood exactly what was
   being done? If disclosure would destroy it, it is likely manipulative (persuasion knowledge,
   EV-BS-036).
3. **Symmetry test.** Is declining, cancelling or opting out as easy as accepting?
4. **Interest test.** Is the outcome one the person would endorse on reflection? Is the person
   protected from harm they are poorly placed to see (children, financial distress, addiction)?
5. **Guardrail test.** Does the experiment track trust and harm metrics (refunds, complaints, churn,
   cancellations) alongside conversions (outcome-distinctions.md)?

## Classification

### Permitted (with honest execution)

| Technique | Evidence basis | Condition |
|---|---|---|
| Spaced, consistent repetition of true brand cues | EV-BS-007, EV-BS-009, EV-BS-029 | Frequency caps to avoid wear-out and annoyance |
| Attention design (imagery, layout, brand placement) | EV-BS-026 | Ads clearly identifiable as ads |
| Genuine emotional and narrative content | EV-BS-010, EV-BS-019, EV-BS-027 | Emotion not used to override material facts |
| Curiosity gaps that the content honestly resolves | EV-BS-028 | The promise in the hook is delivered |
| Real social proof (actual counts, verified reviews) | EV-BS-020, EV-BS-022 | Accurate, current, unselected or with disclosed selection |
| Real scarcity (true stock or deadline) | EV-BS-023 | Verifiable and not reset |
| Risk reducers (guarantees, trials, transparent pricing) | EV-BS-040 | Terms honoured and easy to claim |
| Simplifying choice where overload moderators apply | EV-BS-002 | Not used to hide better options |
| Habit-supportive product design (stable cues, reminders the user controls) | EV-BS-005, EV-BS-006 | User-beneficial behaviour; easy to stop |
| Randomised holdout experiments | EV-BS-012, EV-BS-015 | Within platform terms and privacy law; no harmful treatments |
| AI-assisted content | EV-BS-038 | Factually checked; disclosed where law, platform or context expects it |

### Restricted (needs explicit review and documented justification)

| Technique | Risk | Requirement |
|---|---|---|
| Urgency messaging (deadlines, "limited") | Becomes fake scarcity, a named FTC concern (EV-BS-034) | Deadline real, enforced and auditable |
| Default options and pre-selection | Can exploit inertia (EV-BS-006) | Default must be in the user's likely interest, and changing it must be easy |
| Personalisation using inferred psychological traits or vulnerabilities | Exploits vulnerability (EV-BS-050) | No targeting of inferred distress, addiction or minors; privacy review |
| Repetition of claims | Illusory truth raises belief regardless of accuracy (EV-BS-008) | Only substantiated claims may be repeated |
| Community and identity appeals | Normative pressure and reactance (EV-BS-043) | No coercive belonging cues ("real members buy X") |
| Influencer/creator content | Disguised advertising (EV-BS-034) | Clear sponsorship disclosure |
| Undisclosed AI-generated personas or testimonials | Deception about source; trust risk (EV-BS-037) | Prohibited if presented as a real person or real customer (see below); otherwise disclose |
| Comparative or "most popular" claims | Truth test | Substantiation on file |

### Prohibited

| Technique | Rationale | Evidence |
|---|---|---|
| Fake countdown timers, false "only N left", false limited-time claims | Deception; named by FTC; on EU UCPD blacklist (recall) | EV-BS-034, EV-BS-035 |
| Fake, purchased, or selectively fabricated reviews / testimonials / popularity counters | Deception; distorts social proof | EV-BS-032, EV-BS-034 |
| Ads disguised as editorial or neutral comparison content | Named by FTC | EV-BS-034 |
| Hard-to-cancel subscriptions, obstruction, confirmshaming, forced continuity | Asymmetric choice; named by FTC; DSA Art. 25 (recall) | EV-BS-033, EV-BS-034, EV-BS-035 |
| Hidden costs / drip pricing / buried terms | Named by FTC | EV-BS-034 |
| Pre-checked consent or interface tricks to extract personal data | Named by FTC; GDPR consent rules (recall) | EV-BS-034, EV-BS-035 |
| Sneaking items into carts | Documented deceptive pattern | EV-BS-032 |
| Targeting known vulnerabilities (minors, financial distress, addiction) for harmful products | Fails the interest test | EV-BS-050 |
| Claiming scientific backing from folklore or failed-replication findings | Deceptive substantiation | folklore-register.md |
| AI personas presented as real humans, or AI-generated fake customers | Deception about source | EV-BS-037, EV-BS-050 |

## Operational rules for an engineered marketing system

1. **Constraint before optimisation.** Prohibited techniques are excluded from the experiment space,
   not tested and then rejected.
2. **Guardrail metrics are mandatory** in every conversion experiment (refunds, complaints,
   cancellation rate, unsubscribe rate, a trust measure where feasible).
3. **Truth registry.** Every numeric claim used in creative (scarcity, counts, ratings) must link to
   a verifiable data source.
4. **Disclosure defaults.** Ads are labelled as ads, sponsorships are disclosed, and AI-generated
   personas are never presented as human.
5. **Jurisdiction check.** Before launch in the EU, have counsel verify DSA Art. 25, the UCPD (with
   its amendments) and GDPR consent rules. The texts were not retrieved here.
6. **Authority boundary.** Per AGENTS.md §3, this document authorises no campaign; it constrains
   future proposals.
