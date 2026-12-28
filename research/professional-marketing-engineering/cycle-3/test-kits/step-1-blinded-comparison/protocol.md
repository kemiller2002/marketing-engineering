# Step 1 protocol: is it better than free AI?

Status: design only. Needs a go in step 0, owner approval, ethics review and legal review. For the organizer.

## The question

Forty developers each get two one-page profiles made from the same checked facts. One uses the method. One uses a [free AI tool with a good prompt](comparison-prompt.md). People who hire score them without knowing which is which. Does the method score higher?

**Main outcome (one only):** "How likely would you be to talk with this person about the role?", from 1 to 7.

**Also reported:** relevance, clarity and believability, minutes to make each page, and unsupported claims in each page. These do not decide the result, except that unsupported claims block a go.

## Sample size, checked against the plan

The plan says 40 developers and 6 raters for each version. **That does not fully support its own rule.** We recommend 8 raters for each version.

| Design | Smallest gain it usually finds | True gain 0: says "stop" | True gain 0.25: says "go" | True gain 0.35: says "go" |
|---|---|---|---|---|
| 40 developers, 6 raters a version (the plan) | 0.28 | 70% | 50% | 85% |
| **40 developers, 8 raters a version (recommended)** | 0.25 | 78% | 50% | 87% |
| 60 developers, 6 raters a version | 0.22 | 86% | 50% | 89% |

How to read this:

- **If the method is useless,** the recommended design says so about 78% of the time. It gives a false "go" under 1% of the time.
- **If the true gain is exactly 0.25,** a go is a coin flip, and no sample size changes that. The rule asks for a measured gain of at least 0.25, and half of all measurements fall below the true value. Treat 0.25 as the smallest gain worth having, not the gain you expect.
- **A true gain of 0.10** most often gives "inconclusive".
- **"6 raters" does not mean six people.** Each rater may see each developer only once, so two versions with 6 raters each need 12 people, and with 8 each need 16. If six people did all the rating, each page would get about three scores, and the test would be much weaker.

We use the formula from the [validation report](../../../reports/experimental-validation.md). It assumes that single ratings agree weakly (0.2) and that a person's two pages are alike (0.7). Both are guesses. If ratings agree at 0.4, or the pages are less alike (0.5), a useless method is called out only about 68% to 69% of the time. We also ran 2,000 made-up studies for each design and true gain with the scoring script. The rates matched the table within about 2 points.

**One change from the validation report:** it planned three versions, including the person's original page. The decision needs only two, so we drop the original. That saves a third of the rating work.

## Before you start

1. Finish the approval list in the [README](../README.md).
2. Fill in and publish the plan at the end of this page.
3. Name four roles: organizer, coaches, fact checker, and an analyst from outside the project. The fact checker and coaches must be different people.
4. Do a dry run with one of the fictional cases, end to end.

## Making the pages

| Step | What to do |
|---|---|
| 1. Consent | Invite 44 developers to finish with 40. Use the approved consent form. Give each a study ID |
| 2. Fact sheet | The developer lists 5 to 15 facts, and marks each as supported or not, and shareable or not. They add a five-line description of a job they want. The fact checker confirms every fact has a source the developer can name. **Do not collect confidential files** |
| 3. Lock it | Take out every fact that may not be shared. Then freeze the fact sheet. Both pages use only this sheet |
| 4. Method page | A coach follows methodology steps 4 and 5 with the developer, for up to 3 hours |
| 5. Free AI page | A staff member who has not seen the method page follows the [comparison prompt](comparison-prompt.md), for up to 30 minutes |
| 6. Owner check | The developer spends up to 10 minutes on each page and corrects errors only. Toss a coin for which comes first |
| 7. Same look | Put both in the same template: headline, summary, five proof points, skills. At most 350 words. Remove names, photos, schools, employer names and dates |
| 8. Fact check | The checker compares every claim in both pages with the fact sheet, without being told which page is which |

If step 8 finds an unsupported claim, **count it and leave the page as it is** for rating. Do not quietly repair it. The developer is told, and gets a corrected copy to keep. **Exception:** if the claim is private or restricted by an employer, or the developer objects, pull the page at once and leave that developer out of the rating. Still count the claim.

Record the minutes for each page. The method gets more human time. That is a real part of what is being sold, so report it next to the score.

## Rating

1. Number the developers 1 to 40 and the raters 1 to 16 in random order.
2. Run `node scripts/analyze.mjs assign 40 16`, using the number of developers who finished. It lists which page each rater gets. Every rater sees 40 developers once each, 20 of each version.
3. Give each rater one packet, shuffled, with the job description on top of each page. Label pages with the study ID only. Never write the version on it.
4. Raters follow the [instructions](rater-instructions.md) and fill in the [scoring sheet](scoring-sheet.md), alone, over two or more sittings.
5. The person who talks to raters must not know which page is which.

## Deciding

Make `ratings.csv` with one line for each score of the main question:

```
person,rater,version,score
1,1,method,5
```

Run `node scripts/analyze.mjs step1 ratings.csv 0`, with the number of unsupported claims in the method pages in place of 0.

| Result | Rule |
|---|---|
| **Go** | Gain is at least 0.25, the bottom of the range is above 0, and there are no unsupported claims in the method pages |
| **Stop** | The top of the range is below 0.25 |
| **Inconclusive** | Anything else, including a good score with even one unsupported claim |

How the script works: it removes each rater's own average, so strict raters do not skew the result. It averages each page's scores and takes the difference for each developer. Then it divides by the spread of single ratings. **Do not divide by the spread of averaged scores.** Averages vary less, so the same gain would look about 1.8 times bigger.

No early peeking. Do not add people after seeing results. Leave out a developer only if a page was never finished or had to be pulled, and say how many of each. If fewer than 36 finish, the script reports the result as inconclusive.

**No unsupported claims in 40 pages is not proof of safety.** The true rate could still be about 7%.

## What this cannot show

- That anyone gets more interviews, offers or pay. A score on paper is a stand-in.
- That the result holds for other raters, jobs or AI tools. The range covers luck in which developers joined, not which raters did.
- Which part of the method helped. The coach's time may be the whole effect.

## Plan to publish before the first person joins

> **Question:** Do one-page profiles made with the method score higher than profiles made from the same facts with a free AI tool?
> **Main outcome:** likelihood of talking with the person, 1 to 7.
> **Smallest gain that matters:** 0.25 standard deviations of a single rating.
> **Size:** 40 developers with both pages, 8 raters for each page. Enrollment ends at 44.
> **Left out:** developers without two finished pages, or with a page pulled for privacy or at their request.
> **Analysis:** the script in this folder, version dated ____.
> **Decision rule:** as in the table above.
> **Who pays and who analyzes:** ____.
> **If we find nothing, we will say:** "Profiles made with our method were not usefully better than profiles made with a free AI tool from the same facts. We are dropping the document service."
> **If it is unclear, we will say:** "This study could not tell whether our method is better than a free AI tool."
