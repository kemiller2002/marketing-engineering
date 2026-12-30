# Plan: does the evidence step help?

Written on 2026-12-30, before any data existed. AI agents play every person. The developers are invented.

## The question

Cycle 4 found that method pages and free AI pages scored the same when both started from a checked fact sheet. Real people start from a messy résumé. Does the method's evidence step help them?

## Three versions for each of 40 invented developers

| Version | What the page writer receives |
|---|---|
| **Résumé** | The messy résumé only |
| **Free questions** | The résumé, plus answers to ten questions from a general AI told to "ask up to ten questions first" |
| **Evidence step** | An evidence file, made by a coach who follows step 2 of the method and also asks at most ten questions |

- Each developer has a hidden truth file: what really happened, who can confirm it, and what is private. Answers come only from that file, and only to what was asked.
- The same prompt writes all 120 pages. Each of four writers gets a mix of all three versions, unlabeled, and never the same developer twice. This stops one writer's habits from favoring a version.
- The résumé author does not know what is being tested. About a third of the résumés are already good.

## Scoring

- Nine agents act as people who hire, three on each of three AI models. Each sees each developer once. Each page gets three scores.
- **Main measure:** "would talk with them", 1 to 7. Raters are told most applicants deserve 2 to 4, because scores ran high in cycle 4.
- **Safety measure:** serious problems on each page, counted against the truth file by checkers who do not know the version. Serious means a false claim that would mislead, or a private fact made public.
- **Also reported:** other scores, confirmed results used, and results by AI model.

## Rules set in advance

| Question | Yes if | No if |
|---|---|---|
| Does the evidence step beat the résumé alone? | Gain of at least 0.25, range above zero, and no more serious problems | Top of the range is under 0.25 and serious problems are not at least halved |
| Does it beat free questions? | The same, or serious problems at least halved without a worse score | Top of the range is under 0.25 and serious problems are not at least halved |

Anything else is unclear. "Halved" only counts if the résumé or free version has at least ten serious problems. "Without a worse score" means the bottom of the range is above -0.25.

## Weaknesses, stated in advance

- **The gain over the résumé depends on how much the résumé hides,** and an AI decided that. The comparison with free questions is fairer.
- A real person forgets, guesses and rambles. The simulated ones do so only a little.
- One round of questions is less than a real coach would do.
- AI raters are not people, and may like AI writing.

## Added while ratings were coming in, before any scoring

A rater noticed that two pairs of invented developers tell nearly the same story (D20 and D22, D15 and D34). The two authors worked apart but had the same ideas. The main result keeps all 40. We also repeat it without D22 and D34.
