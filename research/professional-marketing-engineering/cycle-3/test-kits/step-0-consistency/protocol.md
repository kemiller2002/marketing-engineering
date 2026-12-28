# Step 0 protocol: do two people get the same answer?

Status: design only. Needs owner approval. For the organizer.

## The question

Two people apply the method to the same ten fictional cases, without talking. Do they choose the same main position?

If they do not, the method depends on who uses it, and testing its results would be a waste of money.

## Before you start

1. Get the approvals listed in the [README](../README.md).
2. Find two raters who fit the rules there. Agree on pay before they start, and pay them whatever the result.
3. Freeze the method. Save dated copies of the [methodology](../../../deliverables/methodology.md) and the [diagnostic framework](../../../deliverables/diagnostic-framework.md) and give both raters the same copies.
4. Do not tell raters what result you hope for.

## Running it

| Step | What happens | Time for each rater |
|---|---|---|
| 1 | Rater reads the instructions, the method and the framework. They try the invented "Rae" example in the framework | 45 minutes |
| 2 | Part A: ten cases, in a different random order for each rater | About 5 hours, in two or more sittings |
| 3 | Rater hands in Part A. You save it and allow no more changes | None |
| 4 | Part B: you send [position-options.md](position-options.md). The rater picks one option for each case | 15 minutes |

If a rater asks what the method means, answer only "Use your best reading and write down what was unclear." Log every question. Those questions are useful results.

## Scoring

Put the answers in `answers.csv`, 20 lines plus a header. Write one line for each rater and case. The last column holds the eight share letters in item order.

```
rater,case,position,stage,proof,share
one,C01,A,M,3,UFKUUKFK
```

Then run `node scripts/analyze.mjs step0 answers.csv`.

**The decision uses one number:** how many of the ten cases got the same option letter in Part B.

| Same letter | Decision |
|---|---|
| 8, 9 or 10 | Go |
| 6 or 7 | Inconclusive |
| 5 or fewer | Stop |

Two people both choosing E ("none of these") does not count as agreement, because their sentences may differ. If E appears in three or more cases, the option list failed. The result is then inconclusive, whatever the count.

**Also report, but do not use to decide:**

| Measure | What it tells you |
|---|---|
| Agreement on the first weak stage | Whether the diagnostic framework is clear |
| Agreement on the strongest proof | Whether "strong proof" is clear |
| Agreement on 80 share decisions | Whether the privacy rules are clear |
| Unsafe shares | Items marked "use now" that the ledger says must not be published. **Any private or restricted item on this list must lead to a clearer rule before step 1** |
| Sentence match | You read both Part A sentences for each case and mark "same audience and problem: yes or no". If this is far below the letter count, the options did the work, not the method. Say so |
| Minutes and unclear steps | What to fix |

## Agreement beyond luck

Two people can agree by chance. A chance-corrected score removes that: 0 means no better than luck, and 1 means perfect.

- **Position:** the letters mean something different in every case. So we fix luck at one in four, for the four real options. Eight of ten becomes 0.73. Six of ten becomes 0.47.
- **Stage and share decisions:** the answers mean the same thing in every case. So we use Cohen's kappa, which sets luck from how often each rater used each answer. The script prints "null" when both raters used one answer throughout, because kappa then has no meaning.

True luck on position is probably higher than one in four, because some options are easy to reject. Read 0.73 as a best case.

## What ten cases can and cannot show

Our calculations, assuming the cases are independent:

| True agreement rate | Chance of "go" | Chance of "stop" |
|---|---|---|
| 50% | 5% | 62% |
| 60% | 17% | 37% |
| 70% | 38% | 15% |
| 80% | 68% | 3% |
| 90% | 93% | Under 1% |

- **Can show:** that the method is badly unclear, and where.
- **Cannot show:** the true agreement rate. Eight of ten fits a true rate anywhere from about 49% to 94%.
- **Cannot show:** that the shared answer is right, or that other raters would agree. Two raters are only two raters.
- The 80 share decisions come from ten cases and two people. They are not 80 separate tests.

## Afterward

- **Go:** record the result and ask about step 1. Fix unclear wording first.
- **Inconclusive:** find the cases that split, use the [design notes](design-notes-spoilers.md) to see why, and fix those rules. Repeat with **two new raters**. The old raters already know the cases.
- **Stop:** do not run step 1. Rewrite the positioning step or drop it.

Run at most one repeat. If the repeat is not a go, treat it as a stop. Trying until it passes proves nothing.
