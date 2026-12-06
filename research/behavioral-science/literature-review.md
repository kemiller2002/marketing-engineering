# Behavioral science foundations of marketing: literature review

Workstream D (BS). Answers RQ-BS-01 ("Which behavioral findings relevant to marketing are robust,
contested or folklore?") and contributes to RQ-01, RQ-06 and RQ-07. Prepared 2026-12-06.

## How to read this review

- **Verification.** Every source was located through OpenAlex/Crossref this session unless marked
  otherwise in `data/sources/bs.yaml`. "verified-secondary" there means the bibliographic record
  and abstract were retrieved and read; full texts were generally **not** read. Effect sizes are
  quoted only where they appeared in a retrieved abstract. Where an effect size is commonly quoted but
  was not retrieved, this review says "not retrieved".
- **Unverified recall** sources (SRC-BS-032, SRC-BS-033, SRC-BS-076, SRC-BS-077, SRC-BS-078) never
  support a conclusion above low confidence.
- **Robustness ratings:** *robust* (meta-analytic or preregistered multi-site support, no strong
  contrary evidence), *moderately supported* (consistent primary studies or meta-analyses with
  important caveats), *contested* (credible evidence on both sides, or heavy conditionality),
  *failed replication* (preregistered/high-powered replications found no or trivial effects),
  *folklore* (no traceable empirical basis, or a real finding distorted beyond recognition).
- **Kinds.** Findings are literature findings unless labelled *inference*.
- A lab effect on attitudes or intentions is **not** evidence of a sales effect. That gap is the
  subject of [outcome-distinctions.md](outcome-distinctions.md).

## Summary table

| Topic | Rating | Key evidence |
|---|---|---|
| Advertising effects are small, heterogeneous and hard to measure | robust | EV-BS-012, EV-BS-013, EV-BS-014, EV-BS-016, EV-BS-017, EV-BS-018 |
| Observational attribution overstates ad lift | robust | EV-BS-012, EV-BS-013, EV-BS-014 |
| Mere exposure / repetition → liking (inverted U) | robust | EV-BS-007, EV-BS-009 |
| Repetition → perceived truth (illusory truth) | robust | EV-BS-008 |
| Spacing improves retention | robust (transfer to ads: inference) | EV-BS-029, EV-BS-009 |
| Double jeopardy (brand size regularity) | robust (descriptive) | EV-BS-024 |
| Mental availability / distinctive assets as causal growth levers | moderately supported / contested; not retrieved | EV-BS-025 |
| Attention capture by ad elements | robust (for capture only) | EV-BS-026 |
| Emotion drives attention and retention | moderately supported | EV-BS-027 |
| Curiosity / information gap | moderately supported | EV-BS-028 |
| Narrative persuasion / transportation | moderately supported (small effects) | EV-BS-010, EV-BS-011 |
| Advertising creativity | robust for ad/brand reactions; sales unproven | EV-BS-019 |
| Social proof (general) | robust as social influence in markets | EV-BS-020, EV-BS-022 |
| Social proof (specific "provincial norm" messaging) | contested | EV-BS-021 |
| Scarcity / urgency | moderately supported (intentions) | EV-BS-023 |
| Choice overload | contested (average ≈ 0, conditional) | EV-BS-001, EV-BS-002 |
| Ego depletion / "decision fatigue" | failed replication | EV-BS-003, EV-BS-004 |
| Behavioral / social priming | failed replication (contested by a meta-analysis) | EV-BS-030, EV-BS-031 |
| Habit formation | robust (mechanism); timescales highly variable | EV-BS-005, EV-BS-006 |
| Trust formation | moderately supported (conceptual + correlational) | EV-BS-039 |
| Perceived risk | moderately supported | EV-BS-040 |
| Persuasion knowledge | moderately supported (conceptual) | EV-BS-036 |
| Constructive preferences / decision-making | robust (review) | EV-BS-041 |
| B2B buying centres | moderately supported (dated); vendor statistics unverified | EV-BS-042 |
| Brand community / identification | moderately supported (qualitative + correlational) | EV-BS-043 |
| Identity-based consumption | moderately supported (not read this session) | EV-BS-052 |
| Diffusion (Bass model) | robust as a description after the fact; weak for forecasting | EV-BS-044 |
| Network effects | robust theory | EV-BS-045 |
| Cumulative advantage / unpredictability of hits | robust (experimental) | EV-BS-020 |
| Reactions to AI-generated content | contested / context-dependent | EV-BS-037, EV-BS-038 |
| Dark patterns: prevalence and effectiveness | robust | EV-BS-032, EV-BS-033 |
| 8-second attention span, 93% nonverbal, 95% subconscious, rule of 7 | folklore | EV-BS-046, EV-BS-047, EV-BS-051, EV-BS-009 |

## 1. Attention

**Claim.** Ad elements differ in how they capture attention, and attention can be engineered at
the level of layout and emotional dynamics.

**Best evidence.** Eye tracking of 1,363 print ads with more than 3,600 consumers: pictorials capture
attention regardless of size; text captures attention in proportion to its size; the brand element
best *transfers* attention to other elements (SRC-BS-063, EV-BS-026). For online video, surprise
concentrates attention while joy reduces zapping. These are different emotions driving different
outcomes (SRC-BS-062, EV-BS-027).

**Rating.** Robust for attention *capture*; moderately supported for emotion → retention.

**Folklore.** The "8-second attention span, shorter than a goldfish" claim has no traceable source
(EV-BS-046). Even the "10–15-minute lecture attention" claim lacks primary support (SRC-BS-070).
Attention is task-dependent; there is no single "attention span" number to design to.

**Marketing implications.** Attention is a *precondition*, not an outcome. Measure capture and
retention separately. Do not shorten everything on the basis of a shrinking-attention myth;
test length against the outcome you actually care about.

## 2. Memory, repetition and mental availability

**Claims and evidence.**
- *Mere exposure.* Repeated exposure increases liking along an inverted U (268 curve estimates, 81
  articles; SRC-BS-012), consistent with Zajonc (SRC-BS-013). Bornstein's 1989 meta-analysis
  (SRC-BS-011) is the classic reference, but its effect sizes were not retrieved this session.
  EV-BS-007. **Robust.**
- *Effective frequency.* In forced-exposure experiments, attitude peaks at roughly 10 exposures while
  recall keeps rising through at least 8. Spacing strengthens attitude effects, and effects decay
  over time (SRC-BS-025, EV-BS-009). **Robust in the lab.** It does not establish a sales-optimal
  frequency. Field evidence finds that adding ad weight often did not raise sales (EV-BS-018).
- *Spacing.* Distributed practice robustly improves retention (839 assessments; SRC-BS-066,
  EV-BS-029). Transfer to brand memory is an inference, but it is consistent with EV-BS-009.
- *Illusory truth.* Repetition raises perceived truth (51-study meta-analysis; SRC-BS-049,
  EV-BS-008), explained by processing fluency (SRC-BS-047, SRC-BS-048). **Robust.** This has a direct
  ethical implication: repetition makes claims more believable whether or not they are true.
- *Double jeopardy.* Small brands have fewer buyers who are also slightly less loyal. This is a widely
  replicated descriptive regularity (SRC-BS-064, EV-BS-024). **Robust (descriptive).**
- *Mental availability / distinctive brand assets (Ehrenberg-Bass).* The prescriptions (broad reach,
  consistent distinctive assets, the "95-5" B2B in-market claim) were **not retrieved** this session
  (SRC-BS-077, EV-BS-025). The underlying regularities are robust. The causal claim that building
  mental availability is *the* growth lever rests mostly on descriptive data, and other schools dispute
  it. **Moderately supported / contested; low confidence here.**

**Marketing implications.** Consistent, spaced, repeated exposure to recognisable brand cues is
among the best-supported levers for memory and familiarity. Wear-out is real (inverted U). Memory is
not purchase (see outcome-distinctions).

## 3. Learning

Spacing (EV-BS-029) and curiosity-enhanced memory (EV-BS-028) are the most marketing-relevant
learning findings. Consumers also learn persuasion tactics over time (EV-BS-036), so tactics that
work at first can lose effect once audiences recognise them (inference).

## 4. Motivation and curiosity (information gap)

**Evidence.** Information-gap theory (SRC-BS-035, metadata only). Curiosity predicts willingness to
spend tokens or time on answers and better memory for surprising information (SRC-BS-036). A
curiosity-generating web ad improved focused attention and learning compared with detailed product
information (SRC-BS-037). EV-BS-028.

**Rating.** Moderately supported. The studies are small and use trivia or simulated environments,
and none measures sales.

**Implications.** Gaps that the content honestly closes are a legitimate engagement tool. Gaps that
are not closed ("clickbait") fall under persuasion-knowledge backlash risk (EV-BS-036). That backlash
is inferred, not tested here.

## 5. Identity and community

- Identity-based consumption is an established research area (SRC-BS-065, metadata only;
  EV-BS-052).
- Brand communities show shared consciousness, rituals and moral responsibility (SRC-BS-054).
  Identification increases engagement but also produces normative pressure and reactance
  (SRC-BS-055). EV-BS-043. **Moderately supported.** The evidence is ethnographic and correlational
  and comes from communities that survived (survivorship).

**Implications.** Communities are an outcome of genuine shared identity and are hard to manufacture.
This is consistent with HY-ME-2026-006 (inference).

## 6. Narrative transportation

Narratives have small persuasive effects: r ≈ .17–.23 across beliefs, attitudes, intentions and
behaviours, with the behaviour estimate based on only 5 studies (SRC-BS-016, EV-BS-010).
Transportation has a meta-analysed antecedent/consequence model (SRC-BS-014; pooled effect sizes not
retrieved), building on Green & Brock (SRC-BS-015). EV-BS-011. **Moderately supported, small
effects.** "Stories are 22× more memorable" and similar statistics are folklore (see
[folklore-register.md](folklore-register.md)).

## 7. Social proof

- **Social influence in markets is robust.** In the MusicLab experiment (N=14,341), popularity
  information increased both inequality and unpredictability of success (SRC-BS-027, EV-BS-020,
  EV-BS-022).
- **Specific normative-message effects are contested.** The hotel-towel "provincial norm" advantage
  (SRC-BS-050) did not replicate in two German hotels. Any message beat no message, but descriptive
  norms were not better than a standard appeal (SRC-BS-051, EV-BS-021).

**Implications.** Real popularity signals shift choice and amplify cumulative advantage. Fabricated
popularity signals (fake reviews, fake "X people are viewing") are deception and are covered in
[ethical-boundaries.md](ethical-boundaries.md).

## 8. Scarcity and urgency

A meta-analysis of 416 effect sizes from 131 studies finds that scarcity cues raise purchase
*intentions*, with the most effective type depending on product type (SRC-BS-053). Lynn 1991 gives
earlier quantitative support (SRC-BS-052; effect sizes not retrieved). EV-BS-023. **Moderately
supported.** The outcome is intentions, mostly in hypothetical scenarios. Fake countdown timers and
false limited-availability claims are named regulatory targets (EV-BS-034, EV-BS-035).

## 9. Mere exposure and familiarity

See §2. **Robust**, with an inverted U and wear-out.

## 10. Cognitive fluency

Fluency (ease of processing) feeds judgments of liking and truth (SRC-BS-047, SRC-BS-048;
metadata only). Its best-quantified downstream effect is the truth effect (EV-BS-008). **Moderately
supported to robust.** Note that several famous single-study fluency effects (e.g. hard-to-read
fonts improving reasoning) have had replication problems. That is recalled and was not retrieved
here, so treat specific font or name-pronounceability tricks as unproven.

## 11. Decision fatigue / ego depletion

Two preregistered multi-lab tests found effects near zero: d = 0.04 (23 labs, N = 2,141; SRC-BS-004)
and d = 0.06, not significant (36 labs, N = 3,531, proponent-led; SRC-BS-005). Bias-corrected
meta-analysis finds little evidence (SRC-BS-007), contrary to the earlier 83-study meta-analysis
(SRC-BS-006). EV-BS-003, EV-BS-004. **Failed replication.** Do not design funnels around a
"willpower battery" depleting over time. Fatigue and time pressure can still matter in specific
contexts, but that is an empirical question to test, not a law.

## 12. Choice overload

Average effect ≈ 0 with large heterogeneity (SRC-BS-001). The effect appears under complex choice
sets, difficult tasks, uncertain preferences and particular decision goals (SRC-BS-002). The
original jam study is SRC-BS-003. EV-BS-001, EV-BS-002. **Contested / conditional.** Simplify
choices where these moderators apply. "Fewer options always sells more" is folklore.

## 13. Habit formation

Real-world automaticity took 18–254 days to plateau, and consistency in a stable context mattered
more than perfection (SRC-BS-008, EV-BS-005). Habits are context-cued defaults that partly decouple
from intentions (SRC-BS-009, SRC-BS-010, EV-BS-006). **Robust mechanism; timescales highly
variable.** "21 days to form a habit" is folklore.

## 14. Trust formation

Trust is willingness to be vulnerable, based on perceived ability, benevolence and integrity
(SRC-BS-056). In relationship marketing, commitment and trust mediate outcomes (SRC-BS-057).
EV-BS-039. **Moderately supported** (conceptual and cross-sectional). Trust is built through
repeated evidence of those qualities, which supports HY-ME-2026-006's "relationship trust" component
(inference). Detected persuasion tactics can lower trust in the marketer (SRC-BS-034, EV-BS-036).

## 15. Perceived risk

Higher perceived risk increases risk-handling (information search, guarantees, reliance on known
brands), especially above a person's acceptable level (SRC-BS-058, EV-BS-040). **Moderately
supported.** Implication: for new or unknown brands, risk reducers (guarantees, trials, credible
proof) address a documented barrier.

## 16. Consumer decision-making

Preferences are often constructed at the point of choice (SRC-BS-059, EV-BS-041). **Robust.**
Presentation and context matter, but specific "nudge" effect sizes should be tested locally (see
§11, §12, §17).

## 17. Priming and the replication crisis

OSC 2015 found 36% significant replications, with effect sizes halved (SRC-BS-042). Many Labs found
flag and currency priming did not replicate (SRC-BS-043). Many Labs 2 found 54% of 28 effects
replicated, with median d falling from 0.60 to 0.15 (SRC-BS-044). Elderly-walking priming appeared
only when experimenters expected it (SRC-BS-045). EV-BS-030. A meta-analysis of word-to-behaviour
priming reports d ≈ 0.35 (SRC-BS-046), and the disagreement is preserved (EV-BS-031). **Behavioral
priming: failed replication / contested.** Lesson (inference, EV-BS-049): effect sizes from
classic lab studies shrink substantially, so marketing should treat behavioral-science claims as
hypotheses to test, not engineering constants.

## 18. Persuasion knowledge

People learn to recognise and cope with persuasion attempts (SRC-BS-034, EV-BS-036). **Moderately
supported (conceptual model, widely used).** This explains why exposed tactics can backfire, and why
disclosure (of ads or of AI) changes evaluations (EV-BS-037).

## 19. Emotional engagement

Emotion shapes attention and retention (EV-BS-027). Creative quality (originality plus
appropriateness) has robust effects on ad and brand reactions (SRC-BS-026, EV-BS-019). Widely
quoted claims that "emotional campaigns are twice as profitable" come from practitioner databases
(IPA) that were not retrieved here. Treat them as unverified.

## 20. Diffusion of innovations and network effects

The Bass model describes adoption timing with innovation and imitation coefficients and fits
historical durables well (SRC-BS-038). Meta-analytic coefficient averages exist (SRC-BS-039; values
not retrieved). Rogers' adopter categories (SRC-BS-040) are definitional (standard-deviation cuts),
not empirical percentages. EV-BS-044. Network externalities produce tipping and path dependence
(SRC-BS-041, EV-BS-045). Cumulative advantage makes hits unpredictable (EV-BS-020). **Robust as
descriptions; weak as ex-ante forecasts.** Bears directly on HY-ME-2026-007.

## 21. Organisational (B2B) purchasing

Purchases go through multi-person buying centres whose composition varies with purchase type
(SRC-BS-060, SRC-BS-061, EV-BS-042). **Moderately supported but dated.** Popular vendor statistics
(e.g. Gartner/CEB on buying-group size or the share of buying time spent with suppliers; SRC-BS-078)
were **not retrieved**. They come from proprietary samples from firms selling services premised on
them, so treat them as very-low-confidence claims.

## 22. Advertising effectiveness and its measurement

This is the most decision-relevant body of evidence in the review.

- Measuring ad returns is statistically hard even for large firms. Across 25 RCTs, the median ROI
  confidence interval was over 100 percentage points wide, and informative tests may need more than
  10 million person-weeks (SRC-BS-017, EV-BS-012).
- eBay brand-keyword search ads had no measurable short-term benefit. Non-brand returns were negative
  on average because most spend reached users who would have bought anyway (SRC-BS-018, EV-BS-013).
- Observational methods failed to recover Facebook RCT lift and tended to overstate it. One cited
  example was 416% observational vs ~77% experimental lift (SRC-BS-019, SRC-BS-020, EV-BS-014).
- Experimental designs can be made cheaper and more precise. Ghost ads measured a retargeting lift of
  +10.5% purchases (SRC-BS-021, EV-BS-015).
- Across 288 brands, TV elasticities were smaller than in prior literature, and marginal ROI was
  negative for over 80% of brands (SRC-BS-022, EV-BS-016).
- Average elasticity is about .12 short-term and .24 long-term, and has declined over time
  (SRC-BS-024, EV-BS-017).
- In 389 split-cable TV tests, extra weight did not generally raise sales, and recall/persuasion
  copy-test scores were not strongly related to sales (SRC-BS-023, EV-BS-018).

**Rating: robust.** Advertising works sometimes, the effects are small relative to noise, and
non-experimental attribution is biased upward. This is the strongest literature support in this
workstream for HY-ME-2026-013.

## 23. AI-generated content and trust (HY-ME-2026-015)

- An "AI-generated" label reduced the perceived accuracy and sharing of headlines even when they were
  true or human-made, though by about a third of the effect of a "false" label (SRC-BS-068).
  AI-written headlines were believed less (SRC-BS-067). EV-BS-037.
- For ad and persuasive content, GPT-4 output was rated *higher* quality than expert output.
  Disclosure narrowed the gap through human favoritism, not AI aversion (SRC-BS-069, EV-BS-038).

**Rating: contested / context-dependent.** There is a disclosure penalty for news credibility, but
for ads the evidence points to a relative human-favoritism bonus rather than an absolute AI penalty.
Brand trust and sales outcomes are untested in this evidence set.

## 24. Ethics evidence (summary; full treatment in ethical-boundaries.md)

Dark patterns are common (1,818 instances on about 11K sites, 183 deceptive; SRC-BS-028, EV-BS-032)
and effective. Mild patterns doubled and aggressive ones nearly quadrupled sign-ups, and the mild
ones produced no backlash (SRC-BS-030, EV-BS-033). Regulators target them (EV-BS-034; EU text
unverified, EV-BS-035).

## Hypothesis assessments (for the synthesis function; registers not edited)

| Hypothesis | Assessment | Evidence |
|---|---|---|
| HY-ME-2026-013 (engagement ≠ incremental demand) | **Supported by literature, medium-high confidence.** Observational attribution overstates lift; recall/persuasion metrics weakly related to sales; attention capture and retention have separate drivers. Not tested for "engagement" metrics specifically (likes, shares). | EV-BS-012, EV-BS-013, EV-BS-014, EV-BS-016, EV-BS-018, EV-BS-027, EV-BS-048 |
| HY-ME-2026-007 (luck, timing, network effects) | **Supported in mechanism, medium confidence.** Social influence makes success unequal and unpredictable; network effects create path dependence; diffusion models fit only after the fact. "Large share" is not quantified. | EV-BS-020, EV-BS-022, EV-BS-045; qualified by EV-BS-024, EV-BS-044 |
| HY-ME-2026-006 (non-standardizable core) | **Partially supported, low-medium.** Creative quality matters (EV-BS-019), copy/strategy mattered more than weight (EV-BS-018), outcomes are unpredictable (EV-BS-020), and trust is relational (EV-BS-039). No evidence here tests whether *operations* standardise well. | EV-BS-018, EV-BS-019, EV-BS-020, EV-BS-039 |
| HY-ME-2026-015 (AI content trust penalty) | **Contested.** Supported for news-like credibility under labels; qualified for ad content (human favoritism, no AI aversion). | supports EV-BS-036, EV-BS-037; qualifies EV-BS-038 |
| HY-ME-2026-001 (marketing engineerable) | **Qualified.** Measurement is feasible but costly and statistically fragile at small scale (EV-BS-012, EV-BS-015). Borrowed behavioral "laws" often fail to replicate (EV-BS-030, EV-BS-049). An engineering approach must be experiment-centred rather than recipe-centred. | EV-BS-012, EV-BS-015, EV-BS-030, EV-BS-049 |

## Gaps

- Full texts were not read. Effect sizes for Bornstein 1989, van Laer 2014, Lynn 1991, Sultan et al.
  1990, the Dechêne truth effect, and Lally's median were not retrieved.
- Ehrenberg-Bass primary books, IPA effectiveness databases and Gartner B2B data were not retrieved
  (web search budget was exhausted).
- EU DSA/UCPD text was not retrieved (EUR-Lex returned empty content). It must be verified before
  any reliance.
- No retrieved study links social-media engagement metrics (likes, shares, watch time) to
  experimentally measured incremental sales. This is the key gap for HY-ME-2026-013.
- No retrieved study on brand trust or sales effects of *disclosed* AI marketing content.
