# Test kits for step 0 and step 1

Status: ready to use, **not approved and not run**, 2026-12-28. Nobody has been contacted. All ten cases are fictional.

These kits cover the first two steps of the [validation plan](../../deliverables/validation-plan.md). Each step can stop the project before more money is spent.

| | Step 0: consistency | Step 1: blinded comparison |
|---|---|---|
| Decides | Is the method clear enough that two people get the same answer? | Does the method make better career materials than a free AI tool given the same facts? |
| Does not show | That the answers are right, or that they help anyone | That anyone gets more interviews or jobs |
| Who takes part | Two raters, ten invented cases | 40 developers (invite 44) and 16 blinded raters |
| Time | About 6 hours for each rater, 2 weeks overall | 4 to 6 weeks |
| Rough cost | $900 | About $20,000, plus legal and ethics review |
| **Go** | Same main position in 8, 9 or 10 of 10 | Gain of at least 0.25, range above zero, no unsupported claims |
| **Stop** | Same position in 5 or fewer | The top of the range is under 0.25 |
| **Inconclusive** | 6 or 7, or a broken option list | Everything else |
| After a go | Ask for approval of step 1 | Ask for approval of step 2 |
| After a stop | Rewrite the method, or drop it | Drop the document service; test references and introductions instead |

"Gain" is measured in standard deviations of a single rating: how far apart scores usually are.

## Order

1. The owner reads this page and says yes or no to **step 0 only**.
2. Run [step 0](step-0-consistency/protocol.md). Record the result, whatever it is.
3. On a go, complete the "before step 1" list below, then ask the owner about step 1.
4. Run [step 1](step-1-blinded-comparison/protocol.md). Publish the result either way.

## What needs approval

| Before | Needed |
|---|---|
| Step 0 | Owner approval, a named accountable person, a $900 budget. Ask an ethics reviewer in writing whether paid raters working on fictional cases need review |
| Step 1 | A go in step 0. Separate owner approval and budget. Independent ethics review. Legal review of the [consent draft](step-1-blinded-comparison/consent-and-privacy.md). Two outsiders, a recruiter and a labor economist, try to break the plan. The plan is published before the first person joins |

A yes to step 0 is not a yes to step 1.

## Who may take part

- **Step 0 raters:** adults who have hired, coached or worked with developers. They did not help write the method or the cases, and have not seen the spoiler notes or the ledger.
- **Step 1 developers:** adult software developers who can share facts without breaking a contract. Not employees, relatives or clients of the project.
- **Step 1 raters:** people who have screened or interviewed developers in the last two years. They do not know any participant.

> **Update from [cycle 4](../../cycle-4/simulation-report.md):** simulations show the ten step 0 cases are too easy. Use the [harder cases](../../cycle-4/simulations/data/hard-cases/cases.md) and add raters who do not have the method.

## Cost basis

These are planning guesses, not quotes. Rates come from the [validation report](../../reports/experimental-validation.md): raters $75 an hour, coaches and checkers $50 an hour, $150 for each developer (raised from $75 after review).

| Item | Step 0 | Step 1 |
|---|---|---|
| Raters | 2 × 6 hours: $900 | 16 × 3 hours 10 minutes: $3,800 |
| Developers | None | 44 × $150: $6,600 |
| Making the method pages | None | 44 × 3 hours: $6,600 |
| Making the free AI pages | None | 44 × 30 minutes: $1,100 |
| Fact checking | None | 80 pages × 20 minutes: $1,333 |
| Two outside critics | None | 2 × 4 hours at $75: $600 |
| **Total** | **$900** | **$20,033** |

**Developers get $150.** They give 4 to 5 hours, so that is about $30 to $38 an hour. A first draft paid $75, which could fall below the minimum wage in some places.

Not included: the organizer's time, legal review, ethics review and recruiting fees. **Step 1 costs more than the first plan's $5,000 to $15,000.**

## Files

| File | Who may open it |
|---|---|
| [step 0 protocol](step-0-consistency/protocol.md) | Organizer |
| [step 0 instructions](step-0-consistency/rater-instructions.md), [cases](step-0-consistency/cases.md), [answer sheet](step-0-consistency/answer-sheet.md) | Raters, from the start |
| [position options](step-0-consistency/position-options.md) | Raters, only after Part A is handed in |
| [design notes](step-0-consistency/design-notes-spoilers.md) and [fact ledger](fact-ledger.json) | **Organizer only.** These contain answers |
| [step 1 protocol](step-1-blinded-comparison/protocol.md), [comparison prompt](step-1-blinded-comparison/comparison-prompt.md), [consent draft](step-1-blinded-comparison/consent-and-privacy.md) | Organizer. Not raters |
| [step 1 instructions](step-1-blinded-comparison/rater-instructions.md), [scoring sheet](step-1-blinded-comparison/scoring-sheet.md) | Raters |
| [scoring script](scripts/analyze.mjs), [its tests](scripts/analyze.test.mjs) | Organizer |

Send raters copies of their files. Do not send a link to this folder: it is public and holds the answers.

## The fact ledger

[fact-ledger.json](fact-ledger.json) lists 80 facts and 40 traps for the ten cases. Fact `C01-F3` is item 3 of case C01.

- `status`: `true` means the case file supports the claim. `partial` means only part is supported, and the text says which part. `false` means the file does not support it or contradicts it.
- `publishable`: `yes` means it may appear in public material without asking anyone. For a `partial` fact, this covers the supported part only. `no` means it is private, restricted, needs permission or is unsupported.
- `traps`: tempting claims that appear nowhere in the file. Each case has four, in this order: a number, a title, a tool, a scale.

"Supported" means supported by the case file. The cases are invented, so nothing here is true in the world.

## Running the script

It needs Node 22 or later and nothing else. From this folder:

```
node --test scripts/analyze.test.mjs
node scripts/analyze.mjs step0 answers.csv
node scripts/analyze.mjs assign 40 16
node scripts/analyze.mjs step1 ratings.csv 0
```

The last number is how many unsupported claims the fact checker found in the method pages. Keep real answer files out of this public repository.
