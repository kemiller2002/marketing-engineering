# Research Validation Plan

Status: **design only.** No recruitment, contact, survey or experiment is authorized. Version 0.1, 2026-12-28. The reasoning, formulas and full tables are in the [experimental validation report](../reports/experimental-validation.md).

## The main change from the charter

The charter proposed judging the method with 20 to 30 developers over 90 days. **A group that small cannot tell a good method from a useless one.** With 30 people and a 28% starting rate, only a jump of about 49 percentage points would be reliably seen. Comparable programs gained about 1 to 8 points. Finding a 5-point gain takes about 2,660 people.

So we ask cheaper questions first, and only pay for the expensive one if the cheap ones pass.

## The ladder

| Step | Question | People | Rough cost | Go if | Stop if |
|---|---|---|---|---|---|
| 0 | Is the method clear enough to repeat? | 2 users, 10 sample cases | Under $1,000 | They choose the same main position in 8 of 10 | Fewer than 6 of 10 |
| 1 | Are the materials better than a free AI version of the same facts? | 40 developers, 8 blinded raters per version (16 raters in all) | About $20,000, plus legal and ethics review | At least 0.25 standard deviations better, range above zero, no invented claims | The best plausible gain is under 0.25 |
| 2 | Which kinds of proof do people who hire respond to? | 100 to 200 recruiters and managers, all consenting | $15,000 to $40,000 | Best format adds 10 points or more | 10 points is ruled out |
| 3 | Can it be delivered safely, and at what cost? | 24 to 30 developers, 90 days | $10,000 to $25,000 | All feasibility limits met | Any stop limit hit |
| 4 | Does it bring more qualified conversations and verified interviews? | About 2,500 active job seekers, randomized | Very roughly $660,000 to $1,250,000 | Rate at least 1.25 times higher, range above 1 | 1.25 times is ruled out, or harm |
| 5 | Does it bring more interviews and offers? | About 3,325, randomized | Over $1,000,000 | At least 5 points more offers | 5 points is ruled out |

Costs are planning guesses. Steps 0 and 1 have [ready test kits](../cycle-3/test-kits/README.md), not run. Results between "go" and "stop" are inconclusive, and we would say so. Steps 4 and 5 were enlarged after the adversarial review: at their first sizes (300 and 865), a program that works would have passed only about 30% of the time. Step 4 grew again in cycle 2, from 1,140, once we had [measured rates](../cycle-2/developer-base-rates.md): a few people get most of the interviews, which makes gains harder to see. Its plausible range is 1,400 to 4,200, and it rises to about 3,000 if two extreme answers are counted in full. Steps 4 and 5 are now close in size, so one trial could answer both. Enroll only people who are searching now.

**Simulated first.** AI agents have tried steps 0 and 1 ([report](../cycle-4/simulation-report.md)). Step 0's cases were too easy: raters agreed 90% of the time without the method. **Before paying anyone, switch to the harder cases and add two raters who do not have the method.** That roughly doubles the cost to $1,800. In step 1, method pages did not beat free ones. We suggest not paying for step 1 until the offer changes. A [second simulation](../cycle-5/evidence-step-report.md) found that a free AI asking ten questions first beats our evidence step. **Any future test must include that free version,** because it is the real competitor. A [third simulation](../cycle-6/deciding-report.md) repaired the method, and it only tied with free. **We advise against paying for step 1.**

**If steps 4 and 5 are unaffordable, career benefit may never be proven.** Then the honest claim stays at "better materials" or "people finish it", and nothing more.

## The 90-day pilot (step 3)

**Purpose:** find out whether people finish, how long it takes, what goes wrong and what it costs. **Not** whether it works.

| Item | Design |
|---|---|
| People | 24 to 30 developers, half employed, assigned at random 2 to 1 |
| Method group | Full method, up to 3 hours a week, a coach session every two weeks |
| Comparison group | A free checklist plus a general AI assistant now; the method at day 90 |
| Days 1 to 14 | Baseline and evidence list |
| Days 15 to 35 | Position and materials, then blinded rating |
| Days 36 to 80 | Contacts and applications |
| Days 81 to 90 | Exit interviews |
| Month 6 | One short survey |

| Measure | Continue | Revise | Stop |
|---|---|---|---|
| Finish the core steps | 75% or more | 50% to 74% | Under 50% |
| Weekly diaries returned | 80% or more | 60% to 79% | Under 60% |
| Day-90 data collected | 85% or more | 70% to 84% | Under 70% |
| Middle participant's hours a week | 3 or less | Up to 5 | Over 5 |
| Staff hours per person | 8 or less | Up to 15 | Over 15 |
| Unsupported claims after review | None | Any, fixed before use | Any published |
| Privacy breach or retaliation | None | Near miss | Any |

## Outcomes

- **Two main outcomes for step 4:** qualified conversations and verified interviews per person assigned, over 90 days. Conversations alone are self-reported and easy to inflate, so the study team fixes the definition and both groups keep the same diary.
- **Also measure self-blame and distress.**
- **Also record:** referrals, interviews per application, offers, consulting opportunities, pay, advancement, job quality at six months, hours, dollars and harm.
- **Diagnostic only:** followers, views, visits, clicks.
- **Crowding log:** users per opening, shared targets, text similarity, local openings per job seeker. Any gain is a private benefit to users. Net benefit needs a trial that varies coverage across markets. See [crowding and displacement](../cycle-3/crowding-and-displacement.md).
- Count everyone who was assigned, finished or not.

## Protection for participants

- Independent ethics review before anyone is invited.
- Plain consent: no job or income is promised; anyone may leave and keep getting help.
- Controls get something useful from day one.
- Least data possible, study IDs, contacts recorded by role and never by name, a deletion date.
- No fake applications to real employers.
- Voluntary questions on disability, health and family, with a reason given.
- If the seller runs the study, say so and use an outside analyst.

## Before step 1

1. The owner approves and names an accountable person and a budget.
2. A person who recruits and a labor economist, both outside Echelon, try to break the plan.
3. Publish the plan in advance: one main outcome, the smallest gain that matters, sample size, exclusions, analysis and the words that will be used if nothing is found.
4. Publish the result either way.

## What we will do with a bad result

| Result | Action |
|---|---|
| Step 1 shows no gain over free AI | Drop the document service. Test references and introductions instead |
| Step 2 shows that hirers ignore evidence format | Cut the evidence repository back to a personal memory aid |
| Step 3 takes over 5 hours a week | Shrink the method to the minimum plan |
| Step 4 shows no gain | Publish it. Do not build software |

The canonical experiment record is [EX-PME-2026-0001](../../experiments/).
