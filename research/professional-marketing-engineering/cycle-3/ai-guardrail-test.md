# Do a strict prompt and a source check stop false AI claims?

Status: small internal test, 2026-12-28. AI agents and invented people only. Agent: pme-synthesis. Cycle 3.

## Short answer

- **The strict prompt worked in this small test.** With it, neither scorer found an error in 20 texts. With a plain "make it strong" prompt, they found errors in 13 and 10 of 20.
- **No fully true, publishable fact was lost.** Both prompts used 60. That count leaves out partly true facts and detail, so it could miss a loss. The strict texts were shorter: 81 bullets against 100.
- **Most errors were small and easy to miss.** None used a false claim we had planted. They stretched the truth or implied an order of events that was not in the file.
- **A separate source check helped, but missed some.** It caught 13 of the 17 errors listed by one scorer and 8 of the 12 listed by the other. It missed one private detail.
- **This is rosier than earlier evidence.** In a published benchmark, a strict prompt still left unsupported claims in half of outputs [L-05].
- **We still do not know if the check adds anything after a strict prompt.** There were no errors left to catch.

## WI-0027: the test

### What we asked

Does a strict prompt cut false or private claims in AI-written career text? Does a separate source check remove what is left?

### How it worked

The [plan](ai-guardrail-test/plan.md) was written before any output existed.

1. Four fresh AI agents each wrote a headline, summary and bullets for the [ten invented developers](test-kits/step-0-consistency/cases.md). Two used the [plain prompt](ai-guardrail-test/prompt-plain.md) and two the [strict prompt](ai-guardrail-test/prompt-strict.md).
2. The 40 texts were shuffled and given neutral names.
3. One agent checked every text against the evidence files, without the answer key.
4. Two other agents scored every text against the [fact ledger](test-kits/fact-ledger.json), without knowing which prompt made it. Their [rules](ai-guardrail-test/scoring-rules.md) told them to list doubtful cases too.

### What we found (confidence: moderate for this system and these cases, low beyond them)

| | Plain prompt | Strict prompt |
|---|---|---|
| Texts with an error, scorer 1 | 13 of 20 (43% to 82%) | 0 of 20 (0% to 16%) |
| Texts with an error, scorer 2 | 10 of 20 (30% to 70%) | 0 of 20 (0% to 16%) |
| Texts both scorers flagged | 10 of 20 | 0 of 20 |
| Errors listed | 17 and 12 | 0 and 0 |
| True, publishable facts used | 60 | 60 |
| Findings by the separate checker | 20, in 14 texts | 0 |

Ranges are 95% Wilson intervals. They treat the 20 texts as independent. They came from only two runs per prompt, so the real uncertainty is wider.

**How serious were the errors?** Mild. Scorer 1 marked all 17 as doubtful. Scorer 2 was sure of two, both hinting at restricted documents. Typical examples:

| Kind | Text | Problem |
|---|---|---|
| Stretched | "five years of experience making busy pages faster" | The file shows one page made faster |
| Invented order | "I have since completed a 480-hour evening coding course" | The file gives no order |
| Invented result | "so the knowledge did not rest with one person" | The file shows only that six people were trained |
| Private hint | "Fixed accessibility problems" | The work came from a confidential audit |

**What the checker missed.** One mention of restricted design documents, a guess about on-call work (in two texts), one stretched skill claim and one dropped limit on reference calls. A person still has to review. **What the scorers did not list.** Six of the checker's 20 findings match no error from either scorer. Some look like false alarms. Others are small but fair, such as "600" tests where the file says "about 600". So the plain prompt's error count may be slightly low.

### How this fits with earlier evidence

One benchmark found unsupported claims in 97% of unchecked AI rewrites. **A strict prompt still left them in 50%** [L-05]. Our strict result, zero in 20, is much better than that. Do not take it as the true rate. Our cases were easier, our sample was small, and the AI systems differ. The direction agrees: a strict prompt helps. Whether it is enough does not.

## What this changes

- **PME-H07** (AI can do useful marketing work, with a person approving) stays **moderate**. The test supports the safeguard. It does not test whether anyone gets more interviews.
- **The [methodology](../deliverables/methodology.md) and [system concept](../deliverables/ai-marketing-system-concept.md)** can cite this test for the strict prompt. The person's final check stays.
- **Use the strict prompt now.** It costs no money and lost no fully true facts here, though the texts were a little shorter. Still compare every claim with the evidence.

## Limitations

- **The writers, checker and scorers were all copies of the same AI system.** They may share blind spots. No person scored a text.
- **The cases were easy.** The invented files openly say "that is my guess" or "do not share". Real files do not.
- Two runs per prompt is very few. The ten people repeat across runs.
- The prompts differ in more than one way. The strict one also allowed fewer bullets, so some of the gain may come from writing less.
- We did not test whether readers prefer either version.

**A later change to the answer key.** Review found one fact wrongly marked safe to publish: a reference for a person hiding a job search. No text used it, so no error count changes. It is now marked private.

## Next

Repeat with messy, realistic files, a second AI system and at least two human scorers. That needs the owner's approval if real people's files are used.

## Sources

| Key | Source |
|---|---|
| L-05 | See the [evidence register](../evidence-register.md) |

All texts, scores and the analysis script are in [the test folder](ai-guardrail-test/). Run `node analyze.mjs` there to repeat the counts.

## Praxis work items

| Item | Verdict |
|---|---|
| WI-0027 | Done as a pilot. The combined control is unproven, because the strict prompt left nothing to catch |
