# Workstream E: Content engineering

Research question: **RQ-CE-01**, which asks whether content creation can be organized as a systematic process with measurable primitives. The workstream also bears on RQ-05 (transfer) and RQ-06 (what cannot be standardized).

Status: first pass, 2026-12-06. Sources are in `data/sources/ce.yaml` and evidence in `data/evidence/ce.yaml`. Every number below is traceable to an `EV-CE-…` record. Nothing here is validation in an Echelon setting.

## Files

| File | Contents |
|---|---|
| [content-taxonomy.md](content-taxonomy.md) | Content primitives, structures, purposes, formats and measurable outcomes |
| [methodology.md](methodology.md) | Content engineering pipeline (artifact → primitives → variants → test → learn → library), with quality gates and human review points |
| [transfer-and-saturation.md](transfer-and-saturation.md) | Whether patterns transfer across platforms, cultures and formats, and the evidence on wear-out, saturation and volume |

## Answer to RQ-CE-01 (provisional)

**The process can be engineered. The outcomes cannot be engineered in the same sense.**

1. **Content-level prediction is weak and has a ceiling.**
   - On 140,918 news headline tests, a text-feature model picked the winner 56.6% of the time, against a random baseline of about 41–50% ([EV-CE-002]).
   - Re-running *identical* variant sets changed the winner 26–43.6% of the time ([EV-CE-003]).
   - A pre-registered Upworthy analysis reached 54.4% pairwise accuracy ([EV-CE-006]).
   - Industry headline advice affects results, but not always in the predicted direction ([EV-CE-007]).
   - Social influence makes success both more unequal and less predictable ([EV-CE-008]).
2. **Local testing still pays.** The median winning headline beat the test average by 23% CTR ([EV-CE-004]). The engineering value lies in *selection inside a context*, not in transferable formulas ([EV-CE-019]).
3. **Some regularities are robust but small:**
   - negativity raises clicks by about 2.3% per word ([EV-CE-005]);
   - high-arousal emotion raises sharing ([EV-CE-009]);
   - humor raises liking but lowers credibility ([EV-CE-010]);
   - concise, scannable and objective text improves usability ([EV-CE-015]);
   - users scan in an F pattern unless the page gives them structure ([EV-CE-014]).

   These are priors for generating variants. They are not guarantees.
4. **Readability did not predict headline clicks** in the confirmatory Upworthy analysis ([EV-CE-006]). Fluency and readability guidance is a quality floor, not an optimization lever for attention.
5. **Repurposing ("atomization") has no rigorous outcome evidence.** The only quantified claim found is a self-interested, correlational agency analysis ([EV-CE-017]). The closest experiment is a tweet-promotion RCT: attention rose (2.6–3.9× downloads) and the downstream outcome (citations) did not ([EV-CE-016]). HY-ME-2026-016 therefore remains untested. [methodology.md](methodology.md) proposes how to test it.

## Hypothesis assessments (for synthesis; hypothesis files not edited)

| Hypothesis | Assessment | Evidence |
|---|---|---|
| HY-ME-2026-006 (non-standardizable core) | **Supported (literature), medium.** Content-only prediction is modest and bounded by context variance; the process gains from testing are real. | EV-CE-002, -003, -006, -007, -008, -019 |
| HY-ME-2026-005 (knowledge transfer) | **Qualified, low–medium.** Small cross-context regularities exist, but direction can flip and effects are tiny. Cultural adaptation adds only r≈.05. | EV-CE-005, -007, -010, -013 |
| HY-ME-2026-014 (diminishing returns) | **Partially supported for repetition, untested for volume.** Wear-out is real for some campaigns and absent for others; naive data overstates it. No study of content *volume* was found. | EV-CE-011, -012, -018, -020 |
| HY-ME-2026-016 (research-artifact leverage) | **Unresolved.** No causal evidence was found. One RCT shows derived promotion lifts attention but not the deep outcome. | EV-CE-016, -017, -018 |
| HY-ME-2026-013 (engagement ≠ demand) | Consistent | EV-CE-016 |

## Gaps

- No retrieved evidence on short-form vs long-form, product demonstrations, interactive content, community-generated content, or visual-design effects on conversion.
- Schmidt & Eisend (2015) frequency meta-analysis and Alter & Oppenheimer (2009) fluency review were not retrieved (`unverified-recall`).
- The Edelman-LinkedIn PDF returned 403; its figures come from summaries.

[EV-CE-002]: ../../data/evidence/ce.yaml
[EV-CE-003]: ../../data/evidence/ce.yaml
[EV-CE-004]: ../../data/evidence/ce.yaml
[EV-CE-005]: ../../data/evidence/ce.yaml
[EV-CE-006]: ../../data/evidence/ce.yaml
[EV-CE-007]: ../../data/evidence/ce.yaml
[EV-CE-008]: ../../data/evidence/ce.yaml
[EV-CE-009]: ../../data/evidence/ce.yaml
[EV-CE-010]: ../../data/evidence/ce.yaml
[EV-CE-014]: ../../data/evidence/ce.yaml
[EV-CE-015]: ../../data/evidence/ce.yaml
[EV-CE-016]: ../../data/evidence/ce.yaml
[EV-CE-017]: ../../data/evidence/ce.yaml
[EV-CE-019]: ../../data/evidence/ce.yaml
