# Content engineering methodology (proposed)

Status: proposed design, 2026-12-06. This is a **design inference**, informed by evidence but not validated in any setting. Running any step that publishes, spends or contacts people requires owner authorization (AGENTS.md §3).

## Design principles (evidence-derived)

1. **Test locally, generalize cautiously.** Content features predict winners only modestly, and identical tests flip winners 26–44% of the time (EV-CE-002, EV-CE-003, EV-CE-006). Treat every "pattern" as a prior for generating variants, not a rule.
2. **Select inside a context.** Within-test selection yields material gains: the median winner is +23% CTR over the test average (EV-CE-004). Correct for winner's-curse inflation before recording a lift.
3. **Measure the declared outcome, not a proxy.** Attention gains often fail to propagate to deeper outcomes (EV-CE-016, EV-CE-010). HY-ME-2026-013 applies.
4. **Engineer integrity in.** Every claim carries a source and every derived piece links back to its research artifact. This addresses trust (HY-ME-2026-015) and makes atomization auditable.
5. **Budget for wear-out and saturation.** Wear-out is campaign-specific, so monitor it rather than assume it (EV-CE-011, EV-CE-012).
6. **Keep humans where unpredictability lives:** taste, cultural timing, ethics of emotional levers, and final claim sign-off (HY-ME-2026-006).

## Pipeline

```
[0] Research artifact ──► [1] Primitive extraction ──► [2] Structure & variant generation
        ▲                                                         │
        │                                                         ▼
[6] Library & priors ◄── [5] Learn / record ◄── [4] Test ◄── [3] Quality gates & review
```

### Stage 0: Research artifact (input)
A substantive, sourced artifact such as a study, dataset analysis, teardown or experiment write-up.
**Gate G0 (human):** Is the artifact correct and publishable? Check provenance, the public-repo boundary and the claims register. Nothing downstream can be more reliable than this.

### Stage 1: Primitive extraction
Decompose the artifact into typed primitives (claims, evidence, examples, stories, comparisons, questions, visuals), following [content-taxonomy.md](content-taxonomy.md). Each claim is linked to `SRC-`/`EV-` IDs and tagged with confidence. AI-assisted extraction is acceptable.
**Gate G1 (automated + human spot-check):**
- every claim has evidence;
- no number is absent from the source;
- confidence language matches the evidence (no "proves" for an inference);
- limitations are carried forward.

### Stage 2: Structure and variant generation
Choose a purpose (one primary purpose), a structure, a format and a channel. Generate *k* variants that differ on **one declared dimension at a time**: hook, framing/emotion, structure, visual, or CTA. Use the small robust regularities as generation priors, not as filters:
- negative vs neutral framing (EV-CE-005);
- pronoun and length choices (EV-CE-006);
- arousal (EV-CE-009);
- humor only where credibility is not the purpose (EV-CE-010);
- scannable structure (EV-CE-014, EV-CE-015).

### Stage 3: Quality gates and human review
| Gate | Check | Who |
|---|---|---|
| G3a Accuracy | Claims trace to primitives; no new claims introduced in derivation | automated diff + human |
| G3b Integrity/ethics | No deceptive hooks, unpaid-off open loops, fake scarcity, manipulative negativity; disclosures present | human (required) |
| G3c Brand/taste | Tone, cultural fit, timing | human (required; non-standardizable, HY-ME-2026-006) |
| G3d Distinctiveness | Similarity check against the last *n* pieces to the same audience; reject near-duplicates | automated |
| G3e Legal | Comparative claims, testimonials, IP | human where triggered |

### Stage 4: Test
- Prefer randomized comparisons on the platform (headline/thumbnail tests, email splits). Use holdouts for deeper outcomes.
- Pre-declare the hypothesis, the metric, the minimum sample and the stopping rule.
- Small organizations: use sequential or Bayesian methods, and accept that many tests will be inconclusive.
- Record the context: platform, date, boost, audience.

### Stage 5: Learn and record
- Store each test with its effect estimate and CI, not just "winner".
- Shrink observed lifts toward zero (winner's curse).
- Update a **prior table** per (context, dimension). Promote a pattern to "library prior" only after it **replicates in ≥2 independent contexts in the same direction**, because direction instability is documented (EV-CE-007).

### Stage 6: Library and priors
The library holds three kinds of records:
- primitives, reusable with their sources;
- structures, as templates;
- priors, as context-scoped effect estimates with replication counts.

Priors carry an expiry or review date, since platforms and audiences drift. The Upworthy data is from 2013–15 (EV-CE-001).

## Atomization test (proposed protocol for HY-ME-2026-016)
No causal evidence on repurposing was found (EV-CE-017 is correlational and agency-reported).

**Proposed design:**
1. Take *N* research artifacts.
2. For each, produce (a) derived pieces from the artifact via the pipeline and (b) matched standalone pieces built from scratch on the same topic at normal cost.
3. Randomize which variant is distributed to which audience slice or week.
4. Outcomes:
   - cost per piece (hours);
   - attention and deeper outcomes (sign-ups, replies);
   - an audience trust/repetitiveness survey;
   - unsubscribe/mute rate.
5. Falsification follows the hypothesis text: derived pieces underperform enough to erase the cost advantage, or audiences report repetitiveness.

**Status:** requires publication authorization; not run.

## Volume governor (for HY-ME-2026-014)
- Track marginal outcome per additional piece per audience per week. Track unsubscribe, mute and negative-feedback rates as saturation signals.
- Run occasional **volume holdouts**: randomly reduce cadence for one audience slice.
- Cap repetition of the same claim to the same audience until wear-out is measured locally. Published wear-out points do not transfer (EV-CE-012).

## Where human review is mandatory
G0 (artifact truth), G3b (ethics), G3c (taste/timing), G3e (legal), and promotion of a prior into the library. These map to the non-standardizable set in HY-ME-2026-006.
