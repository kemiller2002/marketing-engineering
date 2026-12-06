# Transfer of content patterns, and the costs of saturation

Status: first pass, 2026-12-06. Bears on HY-ME-2026-005 (transfer) and HY-ME-2026-014 (diminishing returns).

## A. Do content patterns transfer?

### Evidence

| Dimension | Finding | EV | Reading |
|---|---|---|---|
| Across tests within one publisher | Pre-registered text features had small effects (β 0.07–0.24); pairwise accuracy was 54–58% | EV-CE-006 | Weak transfer |
| Across 293 news sites | Model precision@1 = 0.566. A site-identity feature helped, which implies site-specific patterns | EV-CE-002 | Context matters |
| Re-running identical tests | Winner changed 26–43.6% of the time | EV-CE-003 | Large context noise even with no transfer at all |
| Industry advice → outcomes | Cues matter but the direction is not reliable | EV-CE-007 | Direction can flip |
| Emotion across outcomes | Sadness raised clicks (Upworthy) but lowered sharing (NYT) | EV-CE-005, EV-CE-009 | Same lever, opposite effect by outcome |
| Across cultures | Culturally adapted value appeals: r≈.049 (persuasion), .055 (liking); "not dependable" | EV-CE-013 | Adaptation helps a little, unreliably. By implication, standardized creative is not heavily penalized on average, but variance is high |
| Humor across outcomes | Liking ↑, credibility ↓, effect decays toward brand and purchase | EV-CE-010 | Transfers as a trade-off, not a win |
| Reading behaviour across devices | F-pattern on desktop and mobile; mirrored for right-to-left languages | EV-CE-014 | Low-level perceptual patterns transfer better than persuasive ones |

### Synthesis (inference)
- **Low-level perceptual and processing regularities** (scanning, structure cues, conciseness) appear to transfer across devices and contexts. They are cheap to apply as defaults.
- **Persuasive and creative regularities** (emotion, humor, curiosity, cultural framing) transfer as weak, outcome-specific priors whose direction can reverse.
- **Specific winning executions do not transfer.** Even in the identical context they replicate only 56–74% of the time (EV-CE-003).

**Implication for HY-ME-2026-005:** transfer is **qualified**. A library gives value as a source of *hypotheses and variants*, which reduces search cost. It gives little value as a source of *predictions*. A falsification test would compare the hit rate of library-prior-chosen variants against random variants in new contexts. That comparison has not been run.

Not examined (gap): transfer across industries and B2B vs B2C, and across short-form and long-form formats. No retrieved evidence covers these.

## B. Saturation, wear-out, repetition and volume

### Evidence
- **Classic wear-in/wear-out.** Repetition strengthens memory. Affective responses can plateau or decline. Apparent contradictions largely reflect differences in measures and methods (EV-CE-011, Pechmann & Stewart 1988).
- **Digital frequency (causal).** Some Yahoo! display campaigns showed decreasing returns after 1–2 impressions, others none even after 50. Selection bias makes naive data overstate wear-out (EV-CE-012).
- **Meta-analytic frequency.** Schmidt & Eisend (2015) is reported to separate memory from attitude responses, but it was not retrieved here (EV-CE-020, low).
- **Quality dilution, attitudinal only.** In the sponsored Edelman-LinkedIn survey, only ~13% of buyers rate typical thought leadership very good or excellent, and only 29% of producers can attribute outcomes to it (EV-CE-018, low). This is consistent with oversupply of low-quality content, but it is self-report from sellers of the practice.

### What is *not* established
No study was found that measures **incremental outcome per piece as a function of publishing volume** for a publisher or brand. That is the exact quantity HY-ME-2026-014 is about. The repetition literature concerns repeated exposure to the *same* ad, which differs from producing *more distinct* pieces.

### Assessment of HY-ME-2026-014
**Partially supported for repetition of a message; unresolved for production volume.** Heterogeneity is the central finding, so any volume policy must be measured locally (methodology.md, "Volume governor").

### Cost model (inference; for the economics workstream)
The marginal cost of a piece is:

> production + review + audience attention cost + trust/brand cost

The last two are externalities on the owned audience: unsubscribes, mutes, and lower open rates on later sends. They are invisible to per-piece CTR, so a volume policy optimized on per-piece engagement will over-produce. Proposed signals:
- unsubscribe or mute rate per send;
- decay in open or return rate per cohort;
- similarity score of new pieces against recent output (repetitiveness);
- reviewer rejection rate, as a quality-decline signal.
