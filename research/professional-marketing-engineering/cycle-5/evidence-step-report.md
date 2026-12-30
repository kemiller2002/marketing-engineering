# Evidence step simulation

Status: 2026-12-30. Every developer was invented, and every coach, writer, rater and checker was an AI agent. The rules were committed before any data existed.

## What we learned

1. **Asking questions is the big win.** Ten questions raised scores by 1.04 over the résumé alone, and cut serious problems from 55 to 9.
2. **Our evidence step is not needed for that win.** A free AI told to "ask me up to ten questions first" scored higher than our version.
3. **Our version was the most truthful.** It had 3 serious problems against 9, and 7 small ones against 32.
4. **Our evidence file throws away useful basics.** It keeps projects and drops years of experience, current role and tools.
5. **People with a good résumé got nothing from it.** All the gain went to average and messy résumés.

## How it worked

Each invented developer had a hidden truth file and a résumé with ordinary faults. Fourteen résumés were good, 14 average and 12 messy.

| Version | What the page writer received |
|---|---|
| Résumé | The résumé only |
| Free questions | The résumé, plus answers to ten questions from a general AI |
| Evidence step | An evidence file from a coach who followed the method and also asked ten questions |

One prompt wrote all 120 pages. Writers got mixed, unlabeled versions. Nine raters scored each developer once, and two checkers compared every page with the truth without knowing the version.

## Results

| | Résumé | Free questions | Evidence step |
|---|---|---|---|
| **Would talk with them, 1 to 7** | 3.99 | **5.09** | 4.71 |
| Fits the role | 5.35 | 6.11 | 5.76 |
| Easy to tell what they do | 5.56 | 6.11 | 5.86 |
| Believable | 4.68 | 5.78 | 5.64 |
| Serious problems, 40 pages | 55 | 9 | **3** |
| Small problems | 49 | 32 | **7** |
| Confirmed results on each page | 2.2 | 4.7 | 4.9 |
| Skills listed | 14.2 | 12.5 | 7.1 |

Gains are in units of how much single scores vary. Every range is 95%.

| Comparison | Gain | Range |
|---|---|---|
| Evidence step against résumé | 0.68 | 0.34 to 1.02 |
| **Evidence step against free questions** | **-0.36** | **-0.53 to -0.18** |
| Free questions against résumé | 1.04 | 0.75 to 1.32 |

**By quality of résumé:**

| Evidence step against | Good | Average | Messy |
|---|---|---|---|
| Résumé alone | -0.37 | 0.91 | 1.64 |
| Free questions | -0.63 | -0.28 | -0.13 |

These groups are small, with 12 to 14 people each.

## Why did ours score lower?

We looked at this after seeing the result, so treat it as a lead.

- **False claims do not explain it.** We dropped the eight developers whose free pages had a serious problem. The gap stayed at -0.41.
- **Missing basics probably do.** One free page opened with "over six years of Android development, currently the only Android developer". Our page for the same person left both out. Our pages listed 7 skills, against 12 or 13.
- **Doubt does not explain it.** Both versions used about the same number of words like "estimated" or "not measured".

## Is the truth advantage worth money?

**Not shown.** Our version had a third as many serious problems. But the plan said nine is too few to count, and we keep to that. The free pages' errors were ordinary: a guessed user count, a doubled number of websites, "led" for "took part". One extra question for each claim, "how do you know?", might catch most of them. That is also free.

## How much to trust this

- **The gain over the résumé depends on faults an AI chose to put there.** The comparison with free questions is fairer.
- **The invented developers were too honest.** Asked a general question, many volunteered that a number was wrong. Real people often will not. That may flatter the free version.
- **Two pairs of developers were near twins.** Without one of each pair, the results are 0.70 and -0.33. Nothing changes.
- **One of three AI models was less sure.** Its range includes zero in both comparisons, though it points the same way.
- **The two checkers were not equally strict about small problems.** Each saw all three versions of every person, so this is fair between versions.
- **One round of ten questions.** A real coach would follow up.
- **AI raters are not people.** Only a test with people can settle this.

## What we changed and what we suggest

| Item | Status |
|---|---|
| Method, step 2: keep years, current role and confirmed tools in the evidence file | Added to the [methodology](../deliverables/methodology.md). Not tested |
| Handbook: a free prompt that asks questions first | Added to the [handbook](../deliverables/developer-marketing-handbook.md) |
| Do not sell a one-time interview or page | Added to the [commercial assessment](../deliverables/commercial-opportunity-assessment.md) |
| Test a merged version: ten questions, the basics, and "how do you know?" for each claim | Done in [cycle 6](../cycle-6/README.md). It only matched the free version |

[Back to cycle 5](README.md)
