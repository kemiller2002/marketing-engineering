# Content taxonomy: primitives, structures, purposes, outcomes

Status: proposed working taxonomy, 2026-12-06. This is an **analytical construct**, not a literature finding. Where a component draws on evidence, the EV ID is cited. Otherwise it is design inference.

A content piece is modelled as `purpose × structure(primitives) × format × channel`. It is evaluated against a declared outcome metric at a declared ladder level.

## 1. Primitives (atomic, reusable, individually reviewable units)

| Primitive | Definition | Required metadata | Integrity rule | Evidence or priors |
|---|---|---|---|---|
| **Claim** | A proposition the audience should come to believe | claim text, confidence, scope | Must link to ≥1 Evidence primitive or be labelled opinion | Objective language beat marketese in usability tests (EV-CE-015) |
| **Evidence** | Data, citation, observation or quote supporting a claim | source ID (`SRC-…`), kind (observation/claim/inference) | No fabricated numbers; must carry source | — |
| **Example / case** | A concrete instance of the claim | real vs hypothetical flag | Hypothetical examples must be labelled | — |
| **Story** | A sequence with character, tension and resolution | real/fictional flag, subject consent | No composite presented as real | — |
| **Demonstration** | Showing the product or method working | reproducibility notes, edits disclosed | No staged results presented as typical | Gap: no retrieved evidence |
| **Comparison** | X vs Y on stated dimensions | criteria, sources, date | Fair-comparison review (legal/ethics gate) | — |
| **Question / open loop** | A curiosity gap the piece resolves | payoff location | Must be paid off (anti-clickbait) | Curiosity/question cues have direction-unstable effects (EV-CE-007) |
| **Hook** | Opening unit that earns attention (first line, thumbnail, headline) | variant set, emotion and valence tags | No deceptive promise; negativity use needs ethics review | Negativity +2.3% CTR per word (EV-CE-005); pronoun and length effects (EV-CE-006); arousal and sharing (EV-CE-009) |
| **Framing / emotion** | Affective tone (humor, awe, concern, sadness) | intended emotion, intensity | Humor credibility check for expert content | Humor raises liking but lowers credibility (EV-CE-010) |
| **Visual** | Image, chart, diagram, video frame | alt text, data source for charts | Charts must be reproducible from data | Gap |
| **Structure cue** | Headings, bullets, bolding, summaries | — | — | F-pattern scanning without cues (EV-CE-014); scannable +47% (EV-CE-015) |
| **CTA** | The requested next action | ladder level (see product-discovery) | Must match the piece's honesty level (no fake scarcity) | — |
| **Disclosure** | AI-assistance, sponsorship, affiliation | type | Mandatory where applicable | — |

## 2. Structures (compositions of primitives)

| Structure | Primitive sequence | Typical purpose |
|---|---|---|
| Explainer | Hook → Question → Claim → Evidence → Example → Summary → CTA | Educate, establish credibility |
| Case study | Hook → Story (problem) → Demonstration → Evidence (result) → CTA | Consideration |
| Research brief | Claim(s) → Evidence → Limitations → Implications | Thought leadership, discovery |
| Comparison / teardown | Question → Comparison → Evidence → Verdict | Evaluation-stage buyers |
| Narrative / entertainment | Hook → Story → Emotion → (soft) CTA | Reach, affinity |
| Demo | Hook → Demonstration → Example → CTA | Activation, demand test |
| Prompt-for-response | Question → Example → CTA (reply/vote) | Discovery: vocabulary, objections |

## 3. Purposes (job of the piece)

1. **Attention / reach**: new people see it.
2. **Comprehension / education**: people understand a problem or method.
3. **Credibility / trust**: people believe the source.
4. **Affinity / entertainment**: people like the source.
5. **Consideration / conversion**: people take a step toward a purchase.
6. **Discovery**: the *organization* learns, for example vocabulary, objections, demand (see `research/product-discovery/`).
7. **Retention / community**: existing audience stays and contributes.

Each piece declares **one primary purpose**. The evidence shows that effects decline from lower-order to higher-order outcomes. For humor, the effect on ad attitude is about twice the effect on brand attitude (EV-CE-010). For tweeting, attention rose and citations did not (EV-CE-016). Optimizing a lower-order metric therefore does not imply higher-order gains (HY-ME-2026-013).

## 4. Formats and channels (carriers, not content)

Short-form video, long-form article, newsletter, thread/post, carousel, podcast, webinar, interactive tool or calculator, dataset/report, community post, UGC. Format is treated as a *carrier* of a primitive structure, so the same structure can be rendered into several formats (the basis for repurposing; see methodology.md). The evidence that format-specific "best practices" transfer is weak (see transfer-and-saturation.md).

## 5. Measurable outcomes by purpose

| Purpose | Leading metric (cheap, noisy) | Lagging or causal metric (expensive) | Notes |
|---|---|---|---|
| Attention | impressions, CTR, 3-s views | incremental reach (holdout) | CTR winners flip on re-test in 26–44% of cases (EV-CE-003) |
| Comprehension | completion, scroll depth, quiz | recall/comprehension test | — |
| Credibility | qualitative trust ratings | brand-lift survey with control | Humor can lower credibility (EV-CE-010) |
| Affinity | likes, shares, follows | return visits, unsubscribes | Shares respond to arousal (EV-CE-009) |
| Conversion | clicks on CTA, sign-ups | incremental conversions (geo/user holdout) | — |
| Discovery | replies, survey responses | demand-ladder progression | See demand-evidence-ladder.md |
| Retention | open/return rate | cohort retention | — |

## 6. Taxonomy fields for the content library

Each library record should carry the following fields: `id`, `source_artifact`, `primitives[]` (each with type, text, source IDs), `structure`, `purpose`, `format`, `channel`, `audience_segment`, `variant_of`, `hypothesis` (what is being tested), `outcome_metric`, `result` (with CI and sample size), `context` (date, platform, distribution boost), `review_log`, `disclosures`. The `context` field is mandatory because context explains much of the variance in outcomes (EV-CE-003).
