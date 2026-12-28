# Simulation report

Status: 2026-12-28. Every rater, writer and checker was an AI agent. Every developer was invented. **Nothing here counts as passing step 0 or step 1.** Those steps still need people.

## What we learned

1. **Do not sell page writing.** From the same checked facts, method pages and free AI pages scored almost the same.
2. **The $900 test, as first designed, would have told us little.** Its cases are so clear that raters agree 90% of the time with no method at all. Use the harder cases, and always include raters who do not have the method.
3. **The method does not yet make people agree on hard cases.** It has no rule for choosing between two good positions.
4. **Headlines are where false claims creep in.** One project becomes many: "builds booking apps" when the facts show one app.

## Simulation 0: do raters reach the same answer?

Four agents used the method. Four used only their own judgment. Each group had the same mix of three AI models and the same four backgrounds. The numbers are averages over the six pairs in each group.

| Measure | Easy, method | Easy, no method | Hard, method | Hard, no method |
|---|---|---|---|---|
| Same position | 100% | 90% | 77% | 72% |
| Same first weak stage | 95% | 90% | 55% | 65% |
| Same strongest proof | 83% | 78% | 63% | 70% |
| Share decisions, beyond luck (1 is perfect) | 0.79 | 0.83 | 0.82 | 0.76 |

- On hard cases the method's lead on position is 5 points, with a range from -13 to 25. That is no clear difference.
- By the kit's own limits, 77% falls between a pass (80%) and a fail (under 60%).
- On hard cases the method group agreed **less** on the first weak stage and on proof. With ten cases, this could be luck.
- Both groups marked one or two private or unsupported items per rater as safe to use, on the easy cases. The method did not clearly help.
- We added the hard cases after seeing the easy result. The case writer had not seen the method.

**Where hard cases split.** The method group split two against two on a web developer choosing between old and new work, and on a games engineer choosing between cutting costs and handling scale. Two more cases split three to one. In each, both answers had proof.

**What raters said was unclear:**

| Problem | Example |
|---|---|
| "Fix first" and "keep out" overlap | A false claim could be cut down to a true one, or dropped |
| The order of weak stages is unclear | Is it "too soon to tell", "market too small", or the visible fault? |
| "May share" does not say with whom | A promotion panel inside the company is not the public |
| The 20-employer limit does not fit everyone | Promotions and freelancers count differently |

## Simulation 1: method pages against free AI pages

Forty invented developers got two pages each from one locked fact sheet: one by the method, one by the kit's free prompt. Eight agents acted as people who hire. Each saw every developer once and did not know which kind of page it was.

| Question, 1 to 7 | Method average | Free average | Gain | Range |
|---|---|---|---|---|
| **Would talk with them (decides)** | 5.74 | 5.65 | **0.09** | -0.03 to 0.21 |
| Fits the role | 5.82 | 5.76 | 0.07 | -0.04 to 0.17 |
| Easy to tell what they do | 5.94 | 5.97 | -0.05 | -0.26 to 0.15 |
| Believable | 5.81 | 5.90 | -0.18 | -0.37 to 0.01 |

The gain is in units of how much single scores vary. The rule, set before the ratings, says stop if the top of the range is under 0.25. It is 0.21.

- **One of three AI models preferred the method,** by 0.28 points. The other two showed no difference.
- **Page length does not explain it.** Method pages were slightly shorter: 154 words against 168.
- **Writers do not explain it.** Both halves of the sample gave small gains, 0.11 and 0.07. One free writer had a habit of opening with the problem, and several raters noticed it.
- **False claims were equal.** A checker who did not know which page was which found 25 small ones and no serious ones. The kit's strict rule would block a "go" for even one.

## Why the pages came out the same

**Our best guess: the fact sheet did the work.** Both pages started from facts that were already sorted, checked and cleared for sharing. That is steps 1 and 2 of the method. The free page got them for nothing. So this test compared only the choice of position and the writing.

The question this leaves open is the more useful one: does the evidence step itself help someone who starts with a messy résumé? **We have not tested that.** It should be the next simulation.

## How much to trust this

- **AI raters are not people.** They share training, so they probably agree more than people would. Two raters of the same page agreed quite well (0.69). The kit expected 0.2 for people.
- **AI may like AI writing.** One AI model wrote both kinds of page. A human coach working with a real person could do better than this.
- **The scores ran high.** Most were 5 or 6, which leaves little room to show a gain.
- **Twenty pages at a time.** Each writer made twenty pages in one sitting, not one in a fresh chat as the kit says.
- **Invented people are tidy.** Real facts are messier, and that is where a method may help most.

A "stop" from AI raters is a reason to rethink the offer before spending $20,000. It is not proof that people would score the pages the same.

## What we changed and what we suggest

| Item | Status |
|---|---|
| Headline rule: claim only as many projects as the facts show | Added to the [methodology](../deliverables/methodology.md), step 4. Not tested |
| Step 0 should use hard cases and a group without the method | Added to the [validation plan](../deliverables/validation-plan.md) |
| Hypothesis 15, that method pages beat free ones | Stays low. The simulation points against it |
| A rule for choosing between two good positions | Suggested. Needs a decision on what matters most: proof, demand or the person's wishes |
| Clear order for the weak stages, and "share with whom" | Suggested |
| Simulate the evidence step from a messy start | Suggested next |

[Back to cycle 4](README.md)
