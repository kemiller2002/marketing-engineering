# Outcome distinctions: attention ≠ retention ≠ memory ≠ trust ≠ purchase

Workstream D (BS), 2026-12-06. Supports HY-ME-2026-013. Evidence IDs refer to `data/evidence/bs.yaml`.

## Claim

Marketing outcomes form a chain:

> attract attention → retain attention → be remembered → be trusted → influence purchase
> (incrementally)

Each link has **different drivers, different measures, and weak measured correlation with the next
link.** Optimising an earlier link does not reliably optimise a later one. The overall claim is an
*inference* across studies (EV-BS-048). No single retrieved study measures all five links.

## The five outcomes

| Outcome | Definition | Typical drivers (evidence) | Valid measures | Common invalid proxy |
|---|---|---|---|---|
| **Attention capture** | Whether the stimulus is fixated or noticed at all | Pictorial salience, text size, surprise (EV-BS-026, EV-BS-027) | Eye tracking, viewability with dwell, forced-choice noticing | Impressions served |
| **Attention retention** | How long people keep watching or reading | Joy dynamics, not surprise level (EV-BS-027); curiosity gaps (EV-BS-028) | Watch-time curves, scroll depth, zapping | "Average view duration" without a baseline |
| **Memory** | Later recognition or recall *linked to the brand*; familiarity | Repetition (inverted U), spacing, brand cue at the right moment (EV-BS-007, EV-BS-009, EV-BS-029, EV-BS-026) | Delayed, brand-linked recall/recognition with a control group | Same-session recall; ad recall without brand attribution |
| **Trust** | Willingness to be vulnerable based on ability, benevolence, integrity | Repeated demonstrated competence and integrity; low detection of manipulation (EV-BS-039, EV-BS-036) | Validated trust scales over time, repeat behavior, complaint/refund rates | Sentiment of comments; follower counts |
| **Incremental purchase** | Purchases that would not have happened without the marketing | Reach to non-buyers who are persuadable (EV-BS-013); creative/strategy over weight (EV-BS-018) | Randomised holdouts, geo experiments, ghost ads (EV-BS-012, EV-BS-015) | Attributed conversions, ROAS from platform dashboards, last-click |

## Evidence that the links are not equivalent

1. **Capture ≠ retention.** Different emotions drive them. Surprise *level* concentrates attention,
   while joy *velocity* reduces zapping (EV-BS-027). Even within print ads, the elements that
   capture attention differ from the ones that transfer it to the brand (EV-BS-026).
2. **Exposure → liking vs exposure → recall diverge.** Attitude peaks at about 10 exposures while
   recall keeps rising, and liking eventually declines (EV-BS-009, EV-BS-007). "More exposure" can
   increase memory while reducing liking.
3. **Memory/persuasion scores ≠ sales.** In 389 split-cable TV experiments, standard recall and
   persuasion copy-test scores were not strongly related to sales effectiveness, and extra weight
   did not generally raise sales (EV-BS-018).
4. **Believed ≠ true; familiar ≠ trusted in the normative sense.** Repetition raises *perceived
   truth* through fluency (EV-BS-008). That is a belief effect, not evidence of earned trust, and
   relying on it for unsupported claims is an ethical problem (ethical-boundaries.md).
5. **Persuasive ≠ trusted.** Detected persuasion attempts can lower trust in the source
   (EV-BS-036). Dark patterns raise conversions in the short run (EV-BS-033), and aggressive ones
   cause backlash. Conversion lift and trust can move in opposite directions.
6. **Correlated with purchase ≠ causing purchase.** Search clicks correlate with intent. Brand-keyword
   ads at eBay showed no measurable short-term benefit, and non-brand returns were negative on average
   (EV-BS-013). Observational exposed-vs-unexposed comparisons overstated Facebook lift (EV-BS-014).
   Most of the spend reached people who would have bought anyway.
7. **Popular ≠ good ≠ predictable.** Social influence makes success unequal and unpredictable,
   independent of quality beyond the extremes (EV-BS-020). Observed engagement partly reflects
   cumulative advantage rather than message quality.
8. **Intention ≠ behaviour.** Much persuasion and scarcity evidence measures intentions (EV-BS-023,
   EV-BS-010, where the behaviour effect rests on k = 5). Intention effects should not be quoted as
   purchase effects.

## Measurement implications

- **Name the outcome.** Every content or campaign hypothesis should state which of the five
  outcomes it targets, and which later outcome it assumes follows. That assumption is a separate
  hypothesis.
- **Only experiments measure incremental purchase.** Use holdouts, geo tests or ghost-ad designs
  (EV-BS-015). Treat platform-attributed conversions as an upper bound, not an estimate (EV-BS-014).
- **Expect to be under-powered.** For a small organisation, the noise in sales means most single
  campaign tests cannot detect realistic effects (EV-BS-012). Pool tests, use longer windows, prefer
  high-frequency proximal outcomes that have been *validated* against sales in a prior experiment,
  and report confidence intervals rather than point ROAS.
- **Validate proxies before optimising them.** An engagement metric earns proxy status only after an
  experiment shows it moves with incremental demand in this context. No retrieved study shows that
  for likes, shares or watch time (a gap).
- **Track trust separately and over time.** Short-run conversion tactics can harm trust (EV-BS-033,
  EV-BS-036). Include refund, complaint, churn and repeat-purchase rates as guardrail metrics on any
  conversion test.
- **Use delayed, brand-linked memory measures** with a control group. Same-session recall overstates
  memory, and recall without brand linkage is irrelevant.
- **Watch for wear-out.** The inverted U (EV-BS-007) means frequency caps and creative rotation are
  testable variables, not fixed rules.

## Relevance to hypotheses

- HY-ME-2026-013: supported in mechanism (EV-BS-048, EV-BS-018, EV-BS-014, EV-BS-013, EV-BS-027).
- HY-ME-2026-001: an engineered marketing system needs an explicit outcome taxonomy and experimental
  measurement layer; this document provides the taxonomy (EV-BS-012, EV-BS-015).
