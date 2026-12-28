# Experimental Validation of the Professional Marketing Methodology

Status: research report, 2026-12-28. Agent: pme-inclusion.

## Executive summary

This is a design only. No recruitment, contact or experiment is authorized.

A pilot of 20 to 30 developers over 90 days cannot show whether the methodology gets people more interviews or jobs. With 15 people per group and a 28% base rate, only a jump of about 49 percentage points would be detected reliably. The best comparable trials found gains of 1 to 8 points [P-04, P-05, P-17]. Detecting a 5-point gain needs about 2,660 people with complete data.

We recommend splitting the question into three:

1. **Do the materials get better?** Test with blinded raters. This is cheap and can be answered with 40 to 60 people.
2. **Do hiring people respond to the change?** Test with a consented rating study of 100 or more recruiters and hiring managers.
3. **Do careers improve?** Test only in a randomized trial of several hundred people or more, and only if steps 1 and 2 succeed.

The 90-day pilot should be a feasibility study. It should measure recruitment, completion, hours, data quality, privacy and harm. It should not report a success rate as evidence of effect.

The charter's plan needs fixes first. Mainly, its stage gates use outcomes the pilot cannot measure.

## Important findings

| # | Finding | Confidence | Reason |
|---|---|---|---|
| 1 | Small, structured job-search help can raise employment, but typical gains are small. | High | Trials found +4.9 points [P-04], +7 points [P-05] and +1.0 point [P-17]. Wider averages for job-search help are 1.2 and 2.0 points in years one and two, as quoted in [P-05]. |
| 2 | Some interventions do nothing or cause harm. | High | A workshop had no direct effect [P-10]. Telling graduates they were enrolled on a job portal cut employment by 9.2 points [P-06]. |
| 3 | Better application materials do not guarantee more jobs. | Moderate | A randomized program improved document quality and timeliness but not return to work [P-13]. |
| 4 | Gains can come at the expense of other job seekers. | High | Two trials varied the share treated and found displacement or congestion [P-03, P-15]. |
| 5 | The published headline of 2.67 times higher odds [P-11] is too optimistic for planning. | Moderate | It would move a 28% base rate to about 51% (our calculation). It mixes randomized and weaker designs. |
| 6 | A pilot of 20 to 30 people cannot estimate the effect. | High | Shown by our calculations and by methods papers [P-21, P-22, P-23]. |
| 7 | Resume judgments by recruiters are noisy, so several raters are needed per item. | Moderate | Two recruiters agreed 64% of the time [P-20]. With 62% recommended, that is a kappa of about 0.24 (our calculation, assuming both raters recommend at that rate). |
| 8 | Dropout is large and must be planned for. | High | Attrition ran from 15% at 12 weeks [P-04] to 40% at 12 months [P-05]. A two-week online program lost 36% [P-25]. |

## Practical implications

### Effect sizes, base rates and attrition to plan with

| Study | Who | Base rate | Effect | Loss or take-up |
|---|---|---|---|---|
| Plan-making [P-04] | about 1,100 unemployed youth, South Africa | 11.5% employed | +4.9 points (SE 2.1); +15% applications. Workshop alone: +1.9 (SE 2.5), not significant | 5% lost at 5 weeks, 15% at 12 |
| LinkedIn training [P-05] | 1,638 youth in 30 cohorts | 70% employed | +7 points (SE 2.1); +6.9 at 12 months | Under 1%, then 32%, then 40% |
| Tailored advice [P-01] | about 300 job seekers, Edinburgh | about 28% found work in weeks 4 to 12 | +30% interviews; no detectable effect on jobs | 45% of sign-ups came; about 50% stayed to the end |
| Advice, varied share treated [P-03] | Unemployed people, Denmark | not in abstract | Positive when few are treated; fades as more are | not in abstract |
| Job portal [P-06] | Graduates, India | about 30% employed (our inference) | -9.2 points; -4.8 with many messages | No difference in loss between groups |
| JOBS II [P-08, P-09] | 1,801 job losers, US | not in abstract | Gains mainly for high-risk people; still present at two years | 671 took part |
| Workshop [P-10] | 659 unemployed people | not in abstract | No direct effect | not in abstract |
| Credential sharing [P-17] | 40,000 tracked learners | 17.3% new job in a year | +1.0 point | Outcomes taken from LinkedIn |

None of these samples is experienced developers. That is the largest gap in our planning numbers.

### Minimum detectable effects

A minimum detectable effect (MDE) is the smallest true effect that a study would detect 80% of the time, using a two-sided 5% test.

**Formulas** (n is people per group with complete data; z values 1.96 and 0.84, so K = 2.80):

- Difference in means, in standard deviations: `d = K * sqrt(2 / n)`. With a baseline measure correlated r with the outcome, multiply by `sqrt(1 - r^2)`.
- Difference in proportions: find p2 so that `(|p2 - p1| - 1.96 * sqrt(2 * p * (1 - p) / n)) / sqrt((p1 * (1 - p1) + p2 * (1 - p2)) / n) = 0.84`, where p is the average of p1 and p2.
- Ratio of counts (negative binomial, mean m, dispersion k): solve `ln(R) = K * sqrt((1/m + 1/(m * R) + 2/k) / n)`.
- With equal clusters of size c and intraclass correlation q, divide n by `1 + (c - 1) * q`.

**Results with equal groups and no dropout.** Increases are in percentage points.

| Total people | Per group | MDE in SD | MDE in SD, baseline r = 0.6 | From 10% | From 28% | From 50% | From 70% | Rate ratio, mean 2, k = 1 |
|---|---|---|---|---|---|---|---|---|
| 30 | 15 | 1.02 | 0.82 | +46 | +49 | +44 | cannot detect | 3.25 |
| 60 | 30 | 0.72 | 0.58 | +31 | +35 | +33 | +26 | 2.32 |
| 150 | 75 | 0.46 | 0.37 | +18 | +22 | +22 | +18 | 1.72 |
| 300 | 150 | 0.32 | 0.26 | +12 | +15 | +16 | +14 | 1.47 |
| 600 | 300 | 0.23 | 0.18 | +8 | +11 | +11 | +10 | 1.32 |

**After 20% dropout,** the 28% column becomes +54, +39, +25, +17 and +12 points. The rate ratio column becomes 3.72, 2.56, 1.83, 1.54 and 1.36.

These use normal approximations, which are rough at n = 15. A simulation of the 28% case gave 80% power at n = 15 and 81% at n = 75. The mean of 2 and k of 1 for "qualified conversations" are assumptions, not measured values.

**People needed for useful effects** (80% power):

| Change | Per group | Total | Total to enroll at 20% loss | Power with 30 people |
|---|---|---|---|---|
| 28% to 33% | 1,330 | 2,660 | 3,325 | 5% |
| 28% to 38% | 346 | 692 | 865 | 8% |
| 28% to 43% | 159 | 318 | 398 | 13% |
| 11.5% to 16.4% (as in [P-04]) | 784 | 1,568 | 1,960 | 6% |
| 70% to 77% (as in [P-05]) | 623 | 1,246 | 1,558 | 6% |

Two warnings follow. Suppose the true gain is 5 points and we run 30 people. About 6% of such studies reach significance. Those that do overstate the gain about eightfold on average, and about one in five has the wrong sign. And with 24 people and no true effect, a gap of 10 points or more in favor of treatment still appears about 29% of the time.

### Which comparison design

| Design | Strength | Problem here | Verdict |
|---|---|---|---|
| Before and after, no control | Easy | People join when things are bad and then recover. Market shifts look like effects | Feasibility only |
| Matched comparison | No one is refused | Motivation cannot be matched | Not for claims of effect |
| Individual randomization | Cleanest | Sharing of materials between friends | Preferred. Enroll one person per team or friend group |
| Waitlist | Fair, better sign-up | Controls may pause their own search while waiting. The comparison ends when they start | Usable at 90 days. Give controls a useful free guide now |
| Crossover | Efficient on paper | Learning cannot be undone and a job ends the search | Do not use |
| Stepped (groups start in random order) | Everyone is treated | Mixed up with time trends unless modeled [P-24]. Few groups | Only for a partner with many cohorts |
| Two-stage (vary share treated by market) | Measures displacement [P-03, P-15] | Needs many markets | Later, before any claim of social benefit |

**Contamination** means the control group gets the treatment. Ask what help each group used, and do not deny controls ordinary help. **Displacement** means a treated person takes a job another person would have won. A trial of a few hundred people in a large market will not measure it, so any gain should be called private.

The comparison should be an active one: a free checklist plus a general AI assistant. The question is whether the method beats what people can get for free.

### Outcomes and denominators

| Outcome | Definition | Denominator |
|---|---|---|
| Qualified conversation (primary for a trial) | Live or substantive written exchange with someone who can hire, refer or buy, about a role meeting criteria the participant wrote at baseline | Everyone randomized, over 90 days |
| Interview conversion | First human interview | Applications sent; also people who applied at least once |
| Referral | Named person submits or introduces the participant for a real role | Everyone randomized |
| Offer | Written offer meeting baseline criteria | Everyone randomized; also people who interviewed |
| Job quality | Pay against a baseline range, fit, remote need met, still there at 6 months | People who changed jobs, always shown with the share who did |
| Cost | Participant hours, staff hours, dollars | Everyone treated |
| Harm | Distress, employer retaliation, privacy event, scam contact, offer declined due to false hope | Everyone randomized |

Report results by original group, whether or not people finished. Never report conversion alone: a treatment that makes people apply less often can raise conversion and lower offers. A blinded reviewer should check each claimed conversation against the rule.

**Baseline.** Collect four weeks of diaries before randomization where possible. Record employment status, experience, role type, location and remote need, work authorization, weekly hours, network size band, past applications and interviews, use of AI tools or coaching, and savings pressure as a voluntary item. Randomize within blocks for employed or not and for experience above or below five years.

**Confounders.** Layoffs, season, job-board rules, new AI tools and outside coaching. Randomization balances these reliably only in large samples. In a small pilot, one well-connected person can create the whole result.

### Early test 1: blinded rating of materials

1. For each consenting person, produce three versions from the same verified facts: the original, a version made with a free checklist and AI, and a version made with the methodology.
2. Remove names, photos, schools where possible, and dates of production.
3. Each rater sees only one version per person, in random order. Raters score relevance, clarity, credibility and "would interview."
4. A second reviewer checks every claim. An invented or inflated claim counts as a failure, whatever the score.
5. Compare versions within person.

For a paired comparison the MDE in single-rating SD units is `K * sqrt((2 * q * (1 - c) + 2 * (1 - q) / m) / J)`, with J people, m raters per version, single-rater reliability q and correlation c between versions of the same person. We assumed q = 0.2, close to the agreement above, and c = 0.7.

| People | 3 raters | 6 raters | 10 raters |
|---|---|---|---|
| 24 | 0.46 | 0.36 | 0.30 |
| 40 | 0.36 | 0.28 | 0.23 |
| 60 | 0.29 | 0.22 | 0.19 |

So 40 people, three versions and six raters each (720 ratings) can detect a small to medium improvement. A rating is still a proxy. Recruiters' choices matched later mock interview results only 55% of the time [P-20], and better documents did not produce more jobs in [P-13].

### Early test 2: vignettes with recruiters and hiring managers

Do not send fake applications: they take employers' time without consent. Use **incentivized resume rating**: raters know the profiles are hypothetical, and their answers determine which real, consenting candidates they are shown [P-18]. Show profiles in pairs, since paired designs came closest to real behavior in one validation study about voting, not hiring [P-19].

Randomize a few features: evidence format (none, claim, sanitized case, reference, public code), outcome detail, specialization, dates or years of experience, and AI-polished tone. With 100 raters and 10 profiles each, split evenly between two conditions at a 50% base, the MDE is about 9 points. If ratings by one person correlate (0.05), it is about 11 points.

### Proposed 90-day pilot (design only)

- **People.** 24 to 30 developers, half employed and half searching if possible, randomized 2 to 1 to the methodology or to the free guide. Everyone gets the methodology at day 90.
- **Purpose.** Can we run it, will people finish it, what does it cost and is it safe?
- **Dose.** Up to 3 hours a week for participants. One coach session every two weeks. Log all staff minutes.
- **Schedule.** Days 1 to 14 baseline and evidence inventory. Days 15 to 35 positioning and materials, ending with the blinded test. Days 36 to 80 contact and applications. Days 81 to 90 exit interviews. Follow-up at 6 months by one short survey.
- **Data.** Two-minute weekly diary, participant-held calendar evidence, and artifacts.

| Pilot measure | Continue | Revise | Stop |
|---|---|---|---|
| Complete the core steps | 75% or more | 50% to 74% | under 50% |
| Weekly diaries returned | 80% or more | 60% to 79% | under 60% |
| Outcome data at day 90 | 85% or more | 70% to 84% | under 70% |
| Median participant time | 3 hours a week or less | up to 5 | over 5 |
| Staff time per person | 8 hours or less | up to 15 | over 15 |
| Unsupported claims after review | none | any, fixed before use | any published |
| Privacy breach or employer retaliation caused by the study | none | near miss | any |

These thresholds are proposals, and uncertainty stays wide: 18 of 24 completing (75%) has a 95% interval of 55% to 88%. If no harm is seen in 24 people, the true rate could still be about 12%.

**What this pilot can show:** gross failures of delivery, time and staff cost, unclear definitions, dropout reasons, common harms (a harm affecting 10% of people has a 92% chance of appearing at least once in 24), and materials for the blinded test.

**What it cannot show:** that the methodology works, that it does not work, how large the effect is, which part matters, who benefits most, or whether people would pay. It should not be used to set the size of the next trial [P-21, P-22].

### Ladder of experiments

Costs are rough planning assumptions, not quotes: raters at $75 an hour, coach time at $50 an hour, and participant payments of $75.

| Step | Cost | Duration | Decision it informs | Go | No-go |
|---|---|---|---|---|---|
| 0. Paper audit of claims and time | under $1,000 | 2 weeks | Is the method specific enough to test? | Two people apply it and agree on the main positioning in 8 of 10 cases | Under 6 of 10 |
| 1. Blinded rating, 40 people | About $20,000 with 16 raters (cycle 3 estimate) | 4 to 6 weeks | Better than a free AI version? | At least +0.25 SD against the free version, interval above 0, no invented claims | Upper limit of the interval under 0.25 SD |
| 2. Rating study, 100 to 200 raters | $15,000 to $40,000 | 6 to 10 weeks | Which evidence formats matter to hirers? | Best format adds 10 points or more, interval above 0 | Interval excludes 10 points |
| 3. Feasibility pilot, 24 to 30 people | $10,000 to $25,000 | 90 days plus 6-month survey | Can it be delivered safely? | All "continue" thresholds met | Any "stop" threshold |
| 4. Randomized trial on conversations, about 300 enrolled | $80,000 to $150,000 | 9 to 12 months | More qualified conversations? | Rate ratio interval above 1.0 and point estimate at least 1.25, hours acceptable | Interval excludes 1.25, or harm |
| 5. Randomized trial on interviews or offers, 865 or more enrolled | $300,000 or more | 18 to 24 months | Do careers improve? | Gain of at least 5 points on offers with interval above 0 | Interval excludes 5 points |
| 6. Two-stage trial across markets | highest | 2 years or more | Is the gain net or displaced? | Gain survives as more people are treated | Gain vanishes |

**Correction after adversarial review.** Steps 4 and 5 are too small for their own thresholds. If the true gain were exactly the useful amount, each would have only about a 30% chance of passing. Matching size to threshold takes about 1,140 enrolled for step 4 (a rate ratio of 1.25) and about 3,325 for step 5 (5 points). At similar cost per person that is very roughly $300,000 to $570,000 for step 4 and over $1,000,000 for step 5. If that is out of reach, career benefit may never be proven, and nobody should claim it. Results between "go" and "no-go" are inconclusive. Verified interviews should be a co-primary outcome in step 4, because qualified conversations are self-reported and easy to inflate.

**Update from cycle 2.** [Measured developer base rates](../cycle-2/developer-base-rates.md) replace the assumed mean of 2 and k of 1. Step 4 needs about **2,500** enrolled, not 1,140 (range 1,400 to 4,200), or very roughly $660,000 to $1,250,000 at the same cost per person. Step 5 needs about 3,400 at a 29% offer rate, so 3,325 stands. Both should enroll only people who are searching now. The two steps are now close in size, so consider one trial instead of two.

### Pre-registration, ethics, privacy and stopping

**Pre-register** before the first person enrolls: one primary outcome, the smallest effect that matters, sample size and rule for ending enrollment, exclusions, the analysis model, missing data handling, subgroups (at most two) and the exact text of the null result statement. Publish whatever the result.

**Ethics and consent.** Get independent ethics review. State that no job or income is promised, that controls receive a real alternative, and that anyone may leave without losing help. Do not use employer partners who can see who joined. If the seller runs the study, disclose it and use an outside analyst.

**Privacy.** Collect the least data possible. Many participants are employed and could face retaliation. Use study IDs, store contact details separately, and record people they spoke with by role, never by name. Disability, health and family items are voluntary, with a reason given. Do not upload confidential employer material to AI tools. Set a deletion date.

**Stopping rules for steps 4 and 5:**

- *Harm:* pause for review after any serious privacy event or retaliation, or if treated people have clearly worse employment at the interim look. The India result shows this can happen [P-06].
- *Futility:* one planned look at half the data. Stop if the chance of showing the smallest useful effect is under 15%.
- *Success:* no early stop for benefit in a small trial, because early estimates are inflated [P-23].
- *Cost:* stop if delivery exceeds twice the budgeted hours per person after one revision.

## Supporting evidence

The most relevant positive interventions are short and concrete. A written search plan [P-04] and four hours of platform training [P-05] both helped. Automated advice helped long-term unemployed people [P-02], and algorithmic writing help raised hires by 8% [P-26]. The older JOBS trials combined skills practice with preparation for setbacks and reported better jobs and mental health [P-07, P-09]. A meta-analysis likewise found that programs worked only when they joined skill and motivation support [P-11].

The authors of the Edinburgh trial, with about 300 people, stated that they lacked power for job finding and would need 1,045 people per group, even with a lenient one-sided 10% test [P-01].

Search effort alone is a weak target: its correlation with interviews is 0.23 and with offers 0.14, and it did not predict job quality [P-12].

## Contradictory evidence

- A randomized workshop with 659 people had no direct effect on reemployment [P-10], unlike the JOBS trials [P-07, P-09].
- In South Africa, the plan-making arm beat the control group, but the difference from the plain workshop was not significant for employment (p = 0.249) [P-04].
- Better documents without more jobs [P-13] conflicts with writing help that raised hires [P-26]. Settings differ.
- A small non-randomized study favored goal training [P-14].
- Average short-run effects across over 200 program studies are near zero [P-16].

## Examples

**A misleading success.** Twenty-four developers join. Six of 12 treated people get offers, and three of 12 controls do. The headline is "offers doubled." The gap is 25 points, and chance alone could produce it easily. The honest report is that the study could not detect effects on offers.

**A useful failure.** In step 1, the methodology version scores 0.05 SD above the free AI version, with an interval from -0.15 to 0.25. The document service is dropped, and references or relationships are tested instead.

## Limitations

- Base rates come from young, unemployed or low-wage groups. Developer rates may differ widely.
- Dispersion, reliability and correlation values are assumptions that change the sample sizes.
- Many sources were read only as abstracts. Full-text magnitudes for [P-02], [P-03], [P-08] and [P-15] are missing.
- Working paper numbers are used for [P-01], [P-04] and [P-06]. Published values may differ slightly.
- Our search found no randomized trial of professional marketing help for experienced software developers.

## Recommendations

**Fix these flaws in the charter's validation plan:**

1. **Gates the pilot cannot inform.** The plan says to stop if there is no practical lift. A pilot of 20 to 30 cannot tell lift from no lift. Use the feasibility gates above.
2. **A weak test for PME-H01.** "Matched trials show no practical improvement" allows weak designs and treats a non-significant result as no effect. Replace it with: "A randomized trial's 95% interval excludes the smallest useful effect."
3. **Too many primary endpoints.** The plan lists at least eight. With eight independent tests at 5%, the chance of at least one false positive is 34%. Name one.
4. **Crossover.** It does not fit a treatment that teaches or an outcome that ends the search. Remove it.
5. **Segments.** Splitting 20 to 30 people by experience, opportunity type and market leaves cells of one or two people.
6. **One change at a time.** This is sound for steps 1 and 2. It does not test the integrated method, which needs its own trial.
7. **No active comparison.** Free tools and AI are the real alternative.
8. **Short window.** Ninety days cuts off many offers. Add a 6-month check.
9. **No displacement or harm rule.** Add both.
10. **Order.** Test materials and hirer response before asking people for 90 days of effort.

**Next step if the owner approves:** step 0, then write the pre-registration for step 1.

## Outstanding questions

- What is the real 90-day rate of qualified conversations for developers? Cycle 2 found sourced rates for [interviews, offers and job finding](../cycle-2/developer-base-rates.md), but no published measure of qualified conversations.
- What is the smallest gain that justifies the hours? Participants should help set it.
- How large were displacement effects in [P-03] and [P-15]?
- The van Hooft and Noordzij (2009) goal orientation experiment was found only through secondary descriptions, so it is not used here.
- A choice experiment (Hensher-type) could measure what developers would trade in time or money. We did not review that literature.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| P-01 | Belot et al. (2018), [Providing Advice to Job Seekers at Low Cost: An Experimental Study on Online Advice](https://doi.org/10.1093/restud/rdy059) | randomized trial, 12 weekly lab sessions | full-text |
| P-02 | Belot et al. (2025), [Do the Long-term Unemployed Benefit from Automated Occupational Advice during Online Job Search?](https://doi.org/10.1093/ej/ueaf041) | randomized field experiment | abstract |
| P-03 | Altmann et al. (2026), [The Direct and Indirect Effects of Online Job Search Advice](https://doi.org/10.1093/restud/rdag112) | two-stage randomized trial with varying saturation | abstract |
| P-04 | Abel et al. (2019), [Bridging the Intention-Behavior Gap? The Effect of Plan-Making Prompts on Job Search and Employment](https://doi.org/10.1257/app.20170566) | individually randomized trial, three arms | full-text |
| P-05 | Wheeler et al. (2022), [LinkedIn(to) Job Opportunities: Experimental Evidence from Job Readiness Training](https://doi.org/10.1257/app.20200025) | cluster randomized trial | full-text |
| P-06 | Kelley et al. (2022), [How do Online Job Portals affect Employment and Job Search? Evidence from India](https://www.povertyactionlab.org/sites/default/files/research-paper/WP_3740_Online-Job-Portals_India_Magruder_June2022.pdf) | randomized controlled trial | full-text |
| P-07 | Caplan et al. (1989), [Job seeking, reemployment, and mental health: A randomized field experiment in coping with job loss](https://doi.org/10.1037/0021-9010.74.5.759) | randomized field experiment | abstract |
| P-08 | Vinokur et al. (1995), [Impact of the JOBS intervention on unemployed workers varying in risk for depression (JOBS II)](https://doi.org/10.1007/bf02506922) | randomized field experiment | abstract |
| P-09 | Vinokur et al. (2000), [Two years after a job loss: Long-term impact of the JOBS program on reemployment and mental health](https://doi.org/10.1037/1076-8998.5.1.32) | randomized field experiment, two-year follow-up | abstract |
| P-10 | Shirom et al. (2008), [Self-Efficacy as a Moderator of the Effects of Job-Search Workshops on Re-Employment: A Field Experiment](https://doi.org/10.1111/j.1559-1816.2008.00369.x) | randomized field experiment | abstract |
| P-11 | Liu et al. (2014), [Effectiveness of job search interventions: A meta-analytic review](https://doi.org/10.1037/a0035923) | meta-analysis of experiments and quasi-experiments | abstract |
| P-12 | van Hooft et al. (2021), [Job search and employment success: A quantitative review and future research agenda](https://doi.org/10.1037/apl0000675) | meta-analysis of correlations | abstract |
| P-13 | Berger et al. (2019), [Self-regulation Training and Job Search Behavior: A Natural Field Experiment Within an Active Labor Market Program](https://swopec.hhs.se/nhheco/abs/nhheco2019_013.htm) | randomized field experiment | abstract |
| P-14 | Noordzij et al. (2012), [The Effects of a Learning-Goal Orientation Training on Self-Regulation: A Field Experiment Among Unemployed Job Seekers](https://doi.org/10.1111/peps.12011) | two-group quasi-experiment | abstract |
| P-15 | Crepon et al. (2013), [Do Labor Market Policies have Displacement Effects? Evidence from a Clustered Randomized Experiment](https://doi.org/10.1093/qje/qjt001) | two-stage randomized trial with varying saturation | abstract |
| P-16 | Card et al. (2015), [What Works? A Meta Analysis of Recent Active Labor Market Program Evaluations](https://doi.org/10.3386/w21431) | meta-analysis | abstract |
| P-17 | Athey and Palikot (2024), [The Value of Non-Traditional Credentials in the Labor Market](https://doi.org/10.48550/arxiv.2405.00247) | randomized encouragement experiment | full-text |
| P-18 | Kessler et al. (2019), [Incentivized Resume Rating: Eliciting Employer Preferences without Deception](https://doi.org/10.1257/aer.20181714) | experimental method paper | abstract |
| P-19 | Hainmueller et al. (2015), [Validating vignette and conjoint survey experiments against real-world behavior](https://doi.org/10.1073/pnas.1416587112) | comparison of survey experiments with a natural experiment | abstract |
| P-20 | Lerner et al. (no date), [Are recruiters better than a coin flip at judging resumes? Here's the data](https://interviewing.io/blog/are-recruiters-better-than-a-coin-flip-at-judging-resumes) | rating study compared with mock interview results | full-text |
| P-21 | Leon et al. (2010), [The role and interpretation of pilot studies in clinical research](https://doi.org/10.1016/j.jpsychires.2010.10.008) | methods paper | full-text |
| P-22 | Kraemer et al. (2006), [Caution Regarding the Use of Pilot Studies to Guide Power Calculations for Study Proposals](https://doi.org/10.1001/archpsyc.63.5.484) | methods paper | abstract |
| P-23 | Gelman and Carlin (2014), [Beyond Power Calculations: Assessing Type S (Sign) and Type M (Magnitude) Errors](https://doi.org/10.1177/1745691614551642) | methods paper | abstract |
| P-24 | Hemming et al. (2015), [The stepped wedge cluster randomised trial: rationale, design, analysis, and reporting](https://doi.org/10.1136/bmj.h391) | methods paper | abstract |
| P-25 | Bodnaru et al. (2023), [iJobs: An online implementation of the JOBS II program for fostering reemployment: A feasibility and acceptability study](https://doi.org/10.1016/j.invent.2023.100674) | uncontrolled pre-post study | abstract |
| P-26 | Wiles et al. (2025), [Algorithmic Writing Assistance on Jobseekers' Resumes Increases Hires](https://doi.org/10.1287/mnsc.2024.04528) | randomized field experiment | abstract |

## Praxis work items

- WI-0017: this research stream (in progress; the lead closes it).
- WI-0065: replace the pilot success criterion with a feasibility gate and staged powered tests (high).
- WI-0066: obtain measured developer base rates and variance over 90 days (high).
- WI-0067: check congestion and displacement before claiming net benefit (medium).
