# Hypothesis falsification review

Status: adversarial review, 2026-12-06. For each foundational hypothesis: what would
falsify it, whether such evidence already exists, an adversarial verdict and a sharper
rewording. Verdicts: **survives** (no credible falsifier found), **weakened** (credible
evidence against part of it), **contradicted** (direct evidence against the core claim),
**untestable-as-stated** (wording cannot be falsified with feasible data). Confidence is
in the *verdict*. None of this is validation in an Echelon setting. Hypothesis records
are not edited here (AGENTS.md §4).

## Summary

| HY | Short name | Verdict | Conf. | Key evidence |
|---|---|---|---|---|
| HY-ME-2026-001 | Marketing engineerable | weakened; "predictable outcomes" untestable-as-stated | medium | EV-AR-001, -005, -006, -007, -010, -026 |
| HY-ME-2026-002 | Distribution compounds | weakened | low | EV-AR-001, -008, -016 |
| HY-ME-2026-003 | Pre-product audience | untestable-as-stated (survives weakly) | low | EV-AR-018 |
| HY-ME-2026-004 | AI-native cost | survives (narrow: creative production) / untested (capability) | low | EV-AR-012, -013 |
| HY-ME-2026-005 | Knowledge transfer | weakened | medium | EV-AR-002, -003, -022, -024, -025 |
| HY-ME-2026-006 | Non-standardisable core | untestable-as-stated | medium | EV-AR-005, -013 |
| HY-ME-2026-007 | Luck and timing | survives | medium | EV-AR-005, -006, -011 |
| HY-ME-2026-008 | Small-org advantage | weakened / unresolved | low | EV-AR-007, -010, -016 |
| HY-ME-2026-009 | Federated centralisation | untestable-as-stated | low | EV-AR-017 |
| HY-ME-2026-010 | Marketing as discovery | untested; selection threat | low | EV-AR-008 |
| HY-ME-2026-011 | BrainCandy confound | survives (direction); "primarily" unverifiable externally | medium / low | EV-AR-023, -018 |
| HY-ME-2026-012 | Owned vs rented | survives weakly (risk half only) | low | EV-AR-016 |
| HY-ME-2026-013 | Engagement ≠ demand | survives (well supported, largely already known) | medium-high | EV-AR-001, -008, -009 |
| HY-ME-2026-014 | Content diminishing returns | weakened ("eventually negative" unsupported) | low | EV-AR-019, -011 |
| HY-ME-2026-015 | AI content trust | weakened for undetected AI; survives for disclosed/detected | medium | EV-AR-013, -014 |
| HY-ME-2026-016 | Research-artifact leverage | untestable-as-stated | medium | none |

---

## HY-ME-2026-001 — Marketing can be engineered with more predictable outcomes

- **Falsifiers:** matched orgs with vs without explicit loops show no difference in
  incremental outcome per unit cost; or outcome variance dominated by uncontrollable
  factors.
- **Existing evidence:** Variance dominated by uncontrollable factors at the item level:
  EV-AR-005, EV-AR-006, EV-AR-011. Sophisticated advertisers still over-invest
  (EV-AR-001). Measurement too noisy to discipline decisions at modest scale (EV-AR-007).
  For: A/B testing adoption associated with better start-up performance (EV-AR-010),
  observational. No study tests a *marketing process* causally (EV-AR-026). The term and
  much of the method pre-exist (EV-AR-020, EV-AR-021).
- **Verdict:** weakened; the "more predictable outcomes" clause is untestable-as-stated
  and, read literally, already partly contradicted at the per-campaign level.
- **Rewording:** "Over ≥4 quarters, a team using pre-registered test→measure→decide loops
  with holdout-based measurement achieves a higher ratio of incremental qualified outcomes
  to total cost (cash + labour, including measurement overhead) than its own prior
  ad-hoc baseline or a matched comparison, by ≥X% with a pre-specified CI." Drop
  "predictable"; replace with decision quality and cost of learning.

## HY-ME-2026-002 — Distribution compounds; marginal cost falls with size

- **Falsifiers:** cost per incremental qualified outcome flat/rising with audience size;
  decay/saturation offsets growth.
- **Existing evidence:** Concave response and negative marginal ROI (EV-AR-001); the most
  loyal/reachable users are the least incremental (EV-AR-008) — cheap *reach* into an owned
  audience is not cheap *incremental demand*. Platform shocks erode rented assets
  (EV-AR-016). CAC-inflation numbers are poor quality (EV-AR-015). No direct test of
  owned-audience cost curves found.
- **Verdict:** weakened (low). Marginal *reach* cost plausibly falls; marginal
  *incremental* cost may rise.
- **Rewording:** "For an owned audience, cost per incremental (holdout-measured) qualified
  conversion on launch N+1 is lower than on launch N, for at least 3 successive launches,
  net of audience maintenance cost and churn."

## HY-ME-2026-003 — Pre-product audiences reduce launch risk or CAC

- **Falsifiers:** pre-launch audiences convert no better than cold; build cost exceeds
  savings.
- **Existing evidence:** Founder network size correlates with crowdfunding success
  (EV-AR-018) — consistent, but confounded (networks are not deliberately built, and
  network size correlates with founder capability). No cost-benefit evidence.
- **Verdict:** untestable-as-stated ("launch risk" undefined; "can develop" is trivially
  true). Survives weakly in the conversion-rate sense.
- **Rewording:** "Members acquired pre-launch convert to paying users within 90 days of
  launch at ≥2× the rate of matched cold traffic, and the fully loaded cost per
  pre-launch-sourced paying user is below the post-launch paid CAC."

## HY-ME-2026-004 — AI-native lower cost at equivalent quality

- **Falsifiers:** review/correction effort equals savings; quality-adjusted outcomes fall.
- **Existing evidence:** AI display ad images at CTR parity on average (EV-AR-013),
  supporting cost-at-quality for one creative task. Homogenisation (EV-AR-012) threatens
  differentiation over time. Nothing on "distribution capability" as a whole.
- **Verdict:** survives narrowly (creative asset production); untested for capability.
- **Rewording:** "For defined content tasks, AI-assisted workflows cut cash+labour cost per
  published asset by ≥50% (including review/correction time) with no statistically
  detectable drop in holdout-measured conversion over ≥3 months, and no increase in
  similarity to competitor content above a pre-set threshold."

## HY-ME-2026-005 — Marketing knowledge transfers with predictive value

- **Falsifiers:** patterns from context A fail to predict context B better than baseline.
- **Existing evidence:** Large, partly structured heterogeneity (EV-AR-002, EV-AR-001);
  platform tests produce platform-and-audience-bound answers (EV-AR-003); low replication
  publication (EV-AR-024). For: conceptual replications mostly succeed (EV-AR-025);
  Ehrenberg-Bass structural regularities claimed to generalise (EV-AR-022, contested).
- **Verdict:** weakened (medium). Structural regularities may transfer; tactical/creative
  learnings probably transfer poorly.
- **Rewording:** "Before testing, a recorded prediction derived from prior validated
  patterns picks the winning variant in a new product/segment more often than chance and
  more often than an uninformed practitioner, across ≥20 pre-registered tests." Separate
  structural regularities from tactical patterns.

## HY-ME-2026-006 — Bounded non-standardisable core

- **Falsifiers:** (a) creative outcomes predictable from process, or (b) standardisation
  gives no reliability gain.
- **Existing evidence:** Creative success is weakly predictable (EV-AR-005, EV-AR-006),
  consistent with (a) not occurring. But AI creative at parity (EV-AR-013) shows some
  "creative" production is standardisable. The set is unbounded in practice: anything that
  fails to standardise can be reassigned to the "core", making the claim unfalsifiable.
- **Verdict:** untestable-as-stated.
- **Rewording:** enumerate the activities in advance (e.g. concept selection, partner
  relationship, cultural timing) and predict: "For listed activities, variance in outcome
  across executions of a documented procedure is not lower than across ad-hoc executions;
  for listed operational activities, it is ≥X% lower."

## HY-ME-2026-007 — Luck, timing, network effects and survivorship explain outliers

- **Falsifiers:** outliers reproduced at high rates by adopters of the same practices.
- **Existing evidence:** none showing high reproduction; strong evidence of
  unpredictability (EV-AR-005, EV-AR-006, EV-AR-011).
- **Verdict:** survives (medium). Note "large share" is unquantified.
- **Rewording:** "Among firms adopting a documented outlier's practice, fewer than 10%
  reach within an order of magnitude of the outlier's outcome, controlling for starting
  audience and timing."

## HY-ME-2026-008 — Small orgs compete via faster experimentation and lower cost

- **Falsifiers:** incumbents' scale dominates; velocity does not translate to share.
- **Existing evidence:** Measurement needs scale small firms lack (EV-AR-007); small firms
  were hit hardest by a platform shock (EV-AR-016). For: experimentation adoption helps
  start-ups (EV-AR-010) and fat tails favour many cheap tests (EV-AR-011).
- **Verdict:** weakened / unresolved (low). Note velocity without power produces noise.
- **Rewording:** "In a named niche, a small organisation running ≥N tests/quarter gains
  measurable share (or qualified-lead share) against a larger incumbent within 4 quarters,
  with gains attributable to tested changes via holdouts."

## HY-ME-2026-009 — Centralise methods, not audiences/identity

- **Falsifiers:** fully centralised beats federated without dilution; federated gives no
  efficiency over decentralised.
- **Existing evidence:** Brand dilution under inconsistent extensions (EV-AR-017) supports
  the "identity" half by analogy. BrainCandy (shared audience across many brands,
  EV-AR-023) is an apparent counter-model with no outcome data. "Destroys" is too strong.
- **Verdict:** untestable-as-stated (outcomes and "efficiency" unmeasured; natural
  experiments rare).
- **Rewording:** "Sharing a single audience channel across ≥2 unrelated products lowers
  per-product conversion or brand-attribute ratings by ≥X% versus separate channels, while
  shared tooling/knowledge reduces per-product marketing labour by ≥Y%."

## HY-ME-2026-010 — Audience development as product discovery

- **Falsifiers:** audience insights predict purchase no better than conventional research;
  content audiences differ from buyers.
- **Existing evidence:** Indirect: the people most reachable and engaged are not the most
  incremental buyers (EV-AR-008). No direct test.
- **Verdict:** untested; serious selection threat.
- **Rewording:** "Needs/objections/WTP elicited from an audience built through content
  predict observed purchase behaviour of eventual buyers at least as well as a
  same-cost conventional study (interviews/survey), measured on the same buyers."

## HY-ME-2026-011 — BrainCandy depends primarily on pre-existing audience

- **Falsifiers:** BrainCandy-style results from zero with same process; Steppa growth
  traced mainly to non-network channels.
- **Existing evidence:** The company's own description confirms a large pre-existing owned
  network used for Steppa (EV-AR-023). Analogue: networks predict launch success
  (EV-AR-018). No channel attribution available.
- **Verdict:** survives on direction (medium); "primarily" is unverifiable with public data
  (low). Practically untestable externally — program should not expect to resolve it.
- **Rewording:** "More than half of Steppa's attributable installs in its first 90 days
  came from BrainCandy owned/partner placements" — testable only with app-store/MMP data
  the company would need to disclose.

## HY-ME-2026-012 — Owned (email) beats rented (followers) per acquisition dollar

- **Falsifiers:** platform audiences match/exceed lists on retention, reach stability and
  conversion per dollar over years.
- **Existing evidence:** Platform policy shock harmed dependent advertisers (EV-AR-016) —
  supports the risk/portability half. No comparative value-per-dollar evidence found;
  email reach is itself mediated by mailbox providers (inference).
- **Verdict:** survives weakly (low); value half untested.
- **Rewording:** split into (a) variance: "year-on-year variance in reach per member is
  lower for email lists than platform followers" and (b) value: "36-month revenue per
  acquisition dollar is higher for email subscribers than for followers acquired in the
  same campaign."

## HY-ME-2026-013 — Engagement weakly predicts incremental demand

- **Falsifiers:** engagement predicts experimentally measured lift reliably across contexts.
- **Existing evidence:** Strong adjacent support: non-experimental metrics overstate returns
  (EV-AR-008, EV-AR-009); small/negative ROI despite apparent performance (EV-AR-001). The
  literature measures attribution/observational methods, not engagement metrics per se.
- **Verdict:** survives (medium-high). Adversarial note: this is largely established
  marketing science, so testing it adds little novelty (A11).
- **Rewording:** "Across ≥10 holdout tests, rank correlation between per-variant engagement
  rate and per-variant incremental conversion is below 0.3."

## HY-ME-2026-014 — Content volume has diminishing, eventually negative returns

- **Falsifiers:** incremental reach/conversion per piece constant or rising with volume.
- **Existing evidence:** Vendor data show per-post engagement rising with frequency on
  LinkedIn (EV-AR-019) — weak evidence against "eventually negative". Fat-tailed outcomes
  (EV-AR-011) mean more attempts can raise expected value. Concavity in ad response
  (EV-AR-001) supports "diminishing" by analogy.
- **Verdict:** weakened ("diminishing" plausible; "eventually negative" unsupported) (low).
- **Rewording:** "Holding team cost constant, doubling weekly output for 8 weeks raises
  incremental qualified conversions by less than 50%; tripling produces no further gain."

## HY-ME-2026-015 — AI content reduces trust/differentiation

- **Falsifiers:** controlled studies find no penalty, disclosed or not.
- **Existing evidence:** No average CTR penalty in live deployment; penalty only when
  AI-looking (EV-AR-013) — contradicts the undetected case. Disclosure lowers attitudes in
  small experiments (EV-AR-014). Homogenisation supports the differentiation half
  (EV-AR-012).
- **Verdict:** weakened for undisclosed/undetected; survives for disclosed/detected
  (medium). Mixing "trust" and "differentiation" makes it two hypotheses.
- **Rewording:** (a) "Disclosed AI provenance lowers conversion by ≥X% versus identical
  undisclosed content"; (b) "AI-assisted content from competitors in a category becomes
  measurably more similar over 12 months."

## HY-ME-2026-016 — One research artifact → many valuable pieces cheaply

- **Falsifiers:** derived pieces underperform enough to erase cost advantage; repurposing
  perceived as repetitive.
- **Existing evidence:** none found.
- **Verdict:** untestable-as-stated ("independently valuable", "low marginal cost" undefined).
- **Rewording:** "Derived pieces from one research artifact achieve ≥70% of the
  incremental conversion per piece of standalone pieces at ≤30% of their production cost,
  with no rise in unsubscribe/unfollow rate."

## Program-level adversarial observation

Hypotheses -007, -011, -013, -014 and -015 are already framed sceptically, which is good.
But the core pro-program hypotheses (-001, -002, -004, -005, -008) are worded so that
almost any outcome can be accommodated. Before any experiment, each should carry a
numeric threshold, a time horizon and a measurement method that a sceptic would accept
(holdout-based incrementality, cost including measurement overhead).
