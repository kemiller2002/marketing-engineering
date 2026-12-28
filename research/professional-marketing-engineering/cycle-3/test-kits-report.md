# Test kits for the first two validation steps

Status: research report, 2026-12-28. Agent: pme-validation. Design only. Nothing was run and nobody was contacted.

## Short answer

- The kits for step 0 and step 1 are ready for owner review. Start with the [README](test-kits/README.md).
- **Step 0 fits its budget:** two raters, ten fictional cases, about $900.
- **Step 1, as planned, does not fully support its own rule.** With 40 developers and 6 raters for each version, a useless method would be stopped only about 70% of the time. We recommend 8 raters for each version, which raises that to about 78%.
- **Step 1 needs 16 raters, not six or eight,** because no one may see the same developer twice. Our estimate is about $20,000 plus legal and ethics review. The plan says $5,000 to $15,000.
- A go in either step does not show that anyone's career improves.

## What we asked, and what we found

### Can step 0 show that the method is clear?

It can catch a badly unclear method. It cannot measure how clear a good one is. If two people truly agree 60% of the time, ten cases still give a "go" 17% of the time. At 80% true agreement, a go comes 68% of the time. Eight of ten fits a true rate from about 49% to 94%. Confidence: high, since this is arithmetic. It assumes the cases are independent.

Raters write their own position first, then pick from a list. That makes scoring simple. It probably also makes agreement look better than it would be in real use.

### Can 40 developers and 6 raters settle step 1?

| Design | True gain 0: "stop" | True gain 0.25: "go" | True gain 0.35: "go" |
|---|---|---|---|
| 40 and 6 (plan) | 70% | 50% | 85% |
| 40 and 8 (recommended) | 78% | 50% | 87% |
| 60 and 6 | 86% | 50% | 89% |

These are our calculations. They use the formula and assumptions in the [validation report](../reports/experimental-validation.md), with a normal approximation. We checked the first two rows with 2,000 simulated studies for each design and true gain. The results agreed within about 2 points. Confidence: moderate, because rater agreement (0.2) and page similarity (0.7) are guesses.

The 50% is built into the rule. It asks for a measured gain of at least 0.25, so a true gain of exactly 0.25 passes half the time at any size.

### What could not be answered

- Whether the ten cases are realistic. No developer or recruiter has read them.
- Real rater agreement on developer profiles. Step 1 will measure it.
- What legal and ethics review will cost.

## What this changes

No hypothesis changes, because there is no new evidence. Proposed edits to [the validation plan](../deliverables/validation-plan.md):

| Now | Proposed |
|---|---|
| "40 developers, 6 blinded raters per version" | "40 developers, 8 blinded raters per version (16 raters in all)" |
| "$5,000 to $15,000" | "About $20,000, plus legal and ethics review" |

The diagnostic framework has no cutoffs for someone seeking promotion. Case C05 will show whether that causes disagreement.

## Limitations

- One author wrote the cases, the options and the expected answers.
- Costs use assumed hourly rates and task times. Developers get $150 for 4 to 5 hours, raised from $75 after review.
- The step 1 range covers luck in which developers join, not which raters do.
- The method gets up to three hours of coaching and the free AI page gets 30 minutes. Step 1 tests the whole package, not the method alone.

## Sources

| Key | Used for | Design | Verification |
|---|---|---|---|
| L-05 | Made-up claims remain in half of outputs under a strict prompt | Controlled benchmark | As registered in cycle 1; not reopened |

All other numbers are our own calculations or come from the validation report.

## Praxis work items

- WI-0077, "Run step 0 and step 1 once the owner approves": captured, not started. Waiting for the owner.
- WI-0036 (evidence formats, step 2): not started, as instructed.
