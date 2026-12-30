# Simulation plan

Written on 2026-12-28, before any simulated rating existed.

**Why simulate.** No people are available. AI agents stand in for raters, writers and hiring people. This can find unclear rules and show whether a human test is worth buying. It cannot show what people would do. No simulated result counts as passing step 0 or step 1.

## Simulation 0: do raters reach the same answer?

- Ten invented cases from the [test kit](../../cycle-3/test-kits/README.md).
- Four agents use the method. Four use only their own judgment. Each group has the same mix of three different AI models and the same four assigned backgrounds.
- **Main measure:** average agreement on the position letter over the six pairs in each group. E with E is not agreement.
- **Reading:** the kit's limits apply to the average pair: 8 of 10 or more is a pass, below 6 is a fail, between is unclear.
- **The method earns credit only if** its group agrees more than the control group. If the two are close, the cases or the options cause the agreement, not the method.
- Also reported: stage, proof and share decisions, and unsafe shares against the fact ledger.

## Simulation 1: are method pages better than free AI pages?

- Forty invented developers: the ten cases and thirty new ones. Each gets a locked fact sheet and a job.
- Two pages each from the same sheet: one from the method, one from the kit's comparison prompt with its follow-up.
- Eight agents act as people who hire, with a mix of three AI models. Each sees every developer once, 20 pages of each kind. Each page gets four scores.
- **Main measure:** "would talk with them", 1 to 7, scored as the kit says: remove each rater's own average, average each page, take the difference for each developer, divide by the spread of single ratings.
- **Reading:** go, stop and unclear as in the kit, with the 0.25 line. Unsupported claims are counted by a separate agent that does not know which page is which.
- Also reported: results by AI model, page length, and whether page length explains the difference.

## Known weaknesses, stated in advance

- AI raters share training. They will probably agree more than people would.
- An AI writer makes both kinds of page, so this tests the written method, not a human coach.
- AI raters may prefer AI-style writing.
- The invented developers were written by an AI.

## Simulation 0b, added after seeing simulation 0

In simulation 0 the control group agreed on 90% of positions, so the ten cases were too easy to show what the method adds. This follow-up was decided after that result.

- Ten new invented cases, each with at least two positions that a sensible adviser could defend. The case writer has not seen the method.
- Same eight rater roles, same measures, same reading. The control group must fall below 80% for the cases to count as hard enough.

## Simulation 1, added after the pages were written and before scoring

One writer of free AI pages for people 1 to 20 opened most bullets with the problem. The other three writers rarely did. So results are also shown for each half. This is extra detail and does not change the decision rule.
