# Comparative companies (Workstream CC)

Research questions: RQ-CC-01 (who built distinctive distribution on small budgets, who failed
despite attention) and RQ-CC-02 (taxonomy). Feeds RQ-02, RQ-05, RQ-07 and RQ-08.
Status: first pass, 2026-12-06. 36 cases (23 success or mixed, 13 failure or partial failure).

| File | Contents |
|---|---|
| [cases.md](cases.md) | Case table and short notes for every case, with evidence IDs |
| [failures.md](failures.md) | Failure cases and the shared failure mechanisms |
| [taxonomy.md](taxonomy.md) | Taxonomy of marketing and distribution models; which capabilities transfer |
| `data/sources/cc.yaml` | SRC-CC-001 to SRC-CC-056 |
| `data/evidence/cc.yaml` | EV-CC-001 to EV-CC-047 |

## Method

1. **Case selection.** We started from the candidate list in the workstream brief, then added
   small and medium organisations where public numbers exist (Plausible, Sly Flourish, Sine
   Nomine, ConvertKit/Kit, The Information). We also added failures picked for their *mechanism*,
   not their fame: platform-dependent publishers (LittleThings, Mic, BuzzFeed News), creator
   products (Prime, MrBeast Burger) and platform programmes (Meta Bulletin). We kept a case only
   when we could retrieve at least one outcome figure from a source we can cite.
2. **Evidence hierarchy.** We used audited filings where they exist (Dropbox S-1, Cloudflare S-1,
   HubSpot 10-K; all read in full, `verified-primary`). Next came regulators (SEC, FTC, DOJ), then
   independent journalism and third-party trackers (Kicktraq, Guinness). Founder posts were used
   only for what the founder said. Most journalism was retrieved through search-engine summaries,
   so it is marked `partially-verified`; re-check those figures before relying on them at
   medium-or-higher confidence.
3. **What we coded for each case:** the mechanism; the starting conditions (an audience before
   launch, capital, founder fame, timing); evidence quality; outcomes with denominators where
   any exist; and a judgement on whether the approach transfers.
4. **Kinds of claim are kept separate.** Filing figures are `observation`. Company and journalism
   figures are `source-reported-claim`. Cross-case patterns are `inference`, with low confidence
   unless audited data support them.

## Survivorship-bias controls

- **Failures are deliberately oversampled.** 13 of 36 cases are failures or partial failures,
  and several of the "successes" also contain a reversal (Duolingo's 2025 slowdown, Glossier,
  PostHog moving into paid awareness ads).
- **Starting conditions are recorded for every case.** For each case we ask whether the outcome
  could be explained by audience, capital or timing instead of method (EV-CC-044).
- **Matched mechanisms.** For each success mechanism we try to include a failure that used the
  same mechanism:
  - creator audience: Feastables vs MrBeast Burger and Prime
  - community brand: Gymshark vs Glossier
  - platform audience: Duolingo social vs LittleThings and Mic
  - capital-funded attention: Liquid Death and Red Bull vs Quibi
- **Absence of data is recorded as a finding** (EV-CC-011, EV-CC-013, EV-CC-047) and is not filled
  with practitioner folklore.

**Residual bias.** The sample is still drawn from *visible* organisations. Failed bootstrapped
SaaS products, folded email newsletters and unfunded Kickstarters are under-documented. The
newsletter case we hoped to include, a paid newsletter that folded with known numbers, could not
be sourced beyond individual writers' posts, and we did not record it. Base rates (how many
organisations used method X and failed) are unavailable, so no case supports causal claims.

## Scope notes

- BrainCandy is studied by Workstream BC (`research/braincandy-steppa/`). It appears here only as
  one row in the taxonomy.
- Not covered for lack of retrievable outcome evidence in this pass: Stripe documentation as a
  growth channel (only intent is sourced), the effect of Notion's ambassador programme, specialist
  professional-services firms, and HashiCorp's commercial impact after it changed its licence.

## Gaps and next steps

- Duolingo's investor letter returned HTTP 403. Retrieve the 10-K text to verify the
  "word of mouth" wording and the sales-and-marketing ratio.
- Upgrade the key journalism figures (Morning Brew, Feastables, Clubhouse, Prime) from
  search-summary to full-text retrieval.
- Find a systematic sample of failures for the base rate: for example, Kickstarter tabletop
  projects that failed to fund, or newsletters on a platform that stopped publishing.
- Add a professional-services firm and a niche B2B research publisher that have public numbers.
