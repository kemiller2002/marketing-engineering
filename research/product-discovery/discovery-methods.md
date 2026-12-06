# Discovery methods: marketing-led product discovery

Status: first pass, 2026-12-06. Covers RQ-10 and RQ-PD-01. Each method is placed on the [demand-evidence ladder](demand-evidence-ladder.md) and has an evidence grade.

## 1. Frameworks

| Framework | Core prescription | Evidence status |
|---|---|---|
| Customer development (Blank) | Customer discovery → validation (repeatable sales model) → creation → company building. Loop back to discovery if validation fails | Practitioner framework (EV-PD-011) |
| The Mom Test (Fitzpatrick) | Talk about their life, not your idea. Ask about specific past behaviour. Listen more than you talk | Practitioner framework (EV-PD-011); consistent with hypothetical-bias evidence (EV-PD-005, EV-PD-006) |
| Jobs-to-be-done (Christensen et al.) | Understand the progress the customer seeks, including social and emotional dimensions. Study non-consumption | Conceptual (EV-PD-011) |
| "Scientific approach" to entrepreneurship | State hypotheses, test them, decide on thresholds | **RCT evidence**: better decision precision, and more pivots and exits (EV-PD-009) |
| Experimentation / A/B testing in startups | Run many small tests | Quasi-experimental: 30–100% performance gain after a year among adopters; faster failure, more scaling (EV-PD-010) |

The strongest causal evidence (EV-PD-009, EV-PD-010) concerns **disciplined hypothesis testing in general**. It does not test *marketing-led* discovery specifically. HY-ME-2026-010 is therefore supported indirectly.

## 2. Methods by question

| Question | Method | Ladder | Notes and risks |
|---|---|---|---|
| What problems exist? | Problem interviews (Mom Test style); mining comments and replies on content; search-query and community thread analysis | L1/L3 | Content comments are a biased sample of fans |
| What words do customers use? | Comment, reply and interview corpus → vocabulary list; headline tests of problem phrasings | L0–L1 | Headline winners are noisy (EV-CE-003), so replicate |
| What objections exist? | FAQ capture from replies; sales-call notes; landing-page exit surveys | L1/L3 | — |
| Which segment/feature first? | Segmented landing pages; feature fake doors with honest reveal | L0–L3 | Clicks ≠ purchase (EV-PD-013) |
| Willingness to pay? | Van Westendorp / Gabor-Granger (direct); conjoint (indirect); incentive-aligned BDM; price-tested pre-orders | L3 → L5 | Indirect methods overstate more than direct (EV-PD-006); incentive alignment validated (EV-PD-007). No retrieved study validates Van Westendorp against purchases (gap) |
| Is there demand at a price? | Pre-orders, deposits, crowdfunding, paid pilots | L5 | Backer count matters more than dollars (EV-PD-008); network confound (EV-PD-002); delivery obligations (EV-PD-003, EV-PD-004) |
| Does it stick? | Cohort retention, renewal | L6 | Only after delivery |
| Is demand fan-driven? | Same offer to own audience vs cold paid traffic vs unbranded page | L5 comparison | Key control for creator-led businesses (HY-ME-2026-011) |

## 3. Fake-door and smoke tests: ethics protocol

No empirical or regulatory standard was found. Practitioner consensus (EV-PD-013) supports the following protocol:

1. The reveal happens immediately after the click, states plainly that the feature does not exist yet, and offers an opt-in.
2. Never collect payment details under a fake door. A pre-order is a real offer with a delivery plan and full refundability.
3. Do not run fake doors on safety-, health-, accessibility- or compliance-critical features.
4. Limit frequency per user, since repeated fake doors erode trust.
5. Log tests in the experiment register, with owner authorization (AGENTS.md §3).

## 4. Audience-first businesses

- Audiences are acquirable assets. Examples: Morning Brew (~2.5M subscribers, reported ~$75M valuation) and The Hustle (>1.5M subscribers, reported ~$27M, bought by HubSpot as a lead-generation asset) (EV-PD-012).
- These cases show **audience value**, not that the audience validated a product. They are survivors, so the base rate of newsletters that never monetize is unknown (gap).
- Crowdfunding theory treats pre-sales as a market survey with option value (EV-PD-015). Empirically, though, success depends heavily on the founder's network (EV-PD-002). A pre-built audience therefore raises funding odds, but it also contaminates the demand signal. The ladder's provenance check addresses this.

## 5. Assessment

| Hypothesis | Assessment | Key EV |
|---|---|---|
| HY-ME-2026-010 (marketing as discovery) | **Plausible, indirectly supported; low–medium.** Structured hypothesis testing improves startup decisions (RCT). Audience channels cheaply yield vocabulary and objections. But audience-derived WTP needs calibration, and audiences differ from buyers. | EV-PD-008, -009, -010, -011, -005, -006, -016 |
| HY-ME-2026-003 (pre-product audiences) | **Partially supported; low–medium.** Pre-existing networks strongly raise crowdfunding success, and backer count is associated with later market success. No evidence was found on cost of audience building vs acquisition cost saved, or on pre-launch vs cold conversion rates. | EV-PD-002, -008, -012, -015; qualified by -001, -003, -004 |
| HY-ME-2026-013 (engagement ≠ demand) | **Supported (literature).** | EV-PD-005, -006, -014, -016, EV-CE-016 |

## 6. Gaps

- No retrieved data on **waitlist → paid conversion rates**. Only anecdote exists, and none was recorded.
- No study compares conversion of content-built audiences with cold audiences for the same offer.
- No validation of Van Westendorp against revealed purchases.
- Morwitz et al. (2007) on intent→sales and Sheeran (2002) on intention–behaviour were not retrieved (EV-PD-014, low).
- The base rate of audience-first ventures that fail to monetize is unknown, which leaves survivorship risk.
