# Developer Base Rates and How Developers Found Their Jobs

Status: cycle 2 research report, 2026-12-28. Agent: pme-measurement. Covers WI-0066 and WI-0022.

## Short answer

- **We now have measured numbers.** Of unemployed US computer workers in 2024 to 2026, 35% were employed three months later (95% interval 29% to 41%) [P-31]. Over four weeks, 23% of computer workers who were searching had an interview and 15% got an offer [P-29].
- **Outcomes are more uneven than we assumed.** A few people get most of the interviews. The dispersion value k is about 0.4, not the assumed 1.0.
- **Step 4 of the validation plan is too small.** It should enroll about 2,500 people, not 1,140 (plausible range 1,400 to 4,200). At 1,140 it would have only about a 47% chance of detecting its own target.
- **Step 5 can stay near 3,325.** Our best estimate is 3,400, with a range of 2,300 to 3,800. Both trials must enroll only people who are searching now.
- **Channel of hire by career stage exists.** "A person, not a listing" describes 46% of new hires with under two years of paid coding, and 68% of those with ten or more [A-11].
- **Referral shares barely rise with experience.** Recruiter and employer contact is what grows. Listings and campus routes shrink.

## WI-0066: base rates, spread and dropout

**What we asked.** How often do developers get interviews, offers and jobs in 90 days, how unevenly, and how many drop out of follow-up?

**How we worked.** We analyzed public microdata, not articles. "Computer workers" means US computer occupations (Census codes 1005 to 1108; code 151 in the New York Fed file). This is wider than developers: it includes support, security and network staff. "Core developers" means programmers, software developers, testers and web developers. All shares are weighted. Intervals are 95% Wilson intervals on the effective sample (Kish), so they reflect unequal weights but not household or area clustering. They are slightly too narrow.

### Base rates

| Outcome | Who | Window | Rate (95% interval) | People |
|---|---|---|---|---|
| Employed at the end | Unemployed computer workers, 2024 to 2026 [P-31] | 3 months | 35% (29 to 41) | 95 of 269 |
| Same, core developers | as above | 3 months | 32% (24 to 41) | 41 of 125 |
| Same, unemployed over 26 weeks | computer workers | 3 months | 16% (10 to 27) | 14 of 84 |
| Changed employer | Computer workers employed throughout [P-31] | 3 months | 3.7% (3.2 to 4.2) | 261 of 7,232 |
| At least one interview | Computer job seekers, mostly out of work, 2018 and 2022 [P-32] | 2 months | 64% (53 to 73) | 64 of 106 |
| At least one interview | Computer workers searching, mostly employed, 2013 to 2024 [P-29] | 4 weeks | 23% (17 to 31) | 35 of 152 |
| At least one offer | same [P-29] | 4 weeks | 15% (10 to 24) | 18 of 135 |
| At least one offer | same [P-29] | 6 months | 38% (30 to 46) | 60 of 170 |
| At least one interview | Employed computer workers **not** searching [P-29] | 4 weeks | 1.6% (0.6 to 4.4) | 5 of 260 |

**Confidence: moderate** for finding work, because the source is official, recent and independent. **Low to moderate** for interviews and offers, because cells are small and mix years.

**Offers over 90 days are our estimate, not a measurement.** A curve fitted through the four-week and six-month rates gives about 29% (the measured rates bound it between 15% and 38%). That is close to the 28% scenario from cycle 1, by luck: the 28% was job finding among Scottish job seekers.

**Interviews over 90 days** come out at about 43% to 58% when we extend the four-week figure. The low end assumes the same people keep getting the interviews.

Users of one job-tracking product took a median 52 days to a first interview and 102 days to a first offer. That counts only people who got one, and is not split out for technology workers [I-06].

### Spread

The mean and k below describe counts per person over four weeks, for computer workers who were searching [P-29]. A smaller k means more unequal. We capped each count at its 99th percentile and got intervals by resampling people 400 times.

| Count | Mean (95% interval) | k (95% interval) |
|---|---|---|
| Interviews | 0.38 (0.26 to 0.50) | 0.41 (0.22 to 0.95) |
| Employer contacts of any kind | 2.73 (1.62 to 3.87) | 0.34 (0.25 to 0.53) |
| Employer contacts, excluding unsolicited ones | 0.77 (0.53 to 1.05) | 0.33 (0.22 to 0.56) |

**Does a longer window even things out? Mostly not.** We checked offers among searchers of all occupations. The k was 0.43 over four weeks [P-29] and 0.51 over four months [P-30]. For people with two linked reports, it rose only from 0.51 over four months to 0.64 over eight. Offers in one report correlated 0.37 with offers in the next (3,365 pairs). So we carry the four-week k forward to 90 days. If luck reset every month instead, k would be about 1.3 and step 4 would need only about 1,170 people. The panel evidence speaks against that.

### Dropout

- The Census survey lost 17% of unemployed computer workers by month three (13% to 22%; 55 of 324). It lost 14% of employed ones (1,443 of 10,403) [P-31]. Movers are not followed, and this is an official survey with paid interviewers.
- A paid online panel of 192 software engineers kept 184 at two weeks, 144 at about ten months and 101 at two years [P-35].

**The 20% loss assumption is reasonable for 90 days.** It would be too low for a one-year follow-up.

### What we could not find

**No dataset measures "qualified conversations."** The nearest measured item is employer contact, which includes recruiter mail that a developer would ignore. Interviews are the safer floor. We also found no 90-day diary study of developers, and no trial with a developer control group reporting interview counts. Two web searches for developer panels, diaries and logs returned anecdotes and vendor posts without denominators.

### What sample sizes follow

We used the formulas in [the validation report](../reports/experimental-validation.md): 80% power, two-sided 5% test, 20% loss. They reproduce the current 1,140 and 3,325.

| Step 4: gain in the rate of interviews | Enrolled (mean 1.24, k 0.41) |
|---|---|
| 1.25 times | **2,500** (was 1,140) |
| 1.5 times | 740 |
| 2 times | 250 |

| Step 5: gain of 5 points | Base rate | Enrolled |
|---|---|---|
| Offers, low bound | 15% | 2,300 |
| **Offers, best estimate** | 29% | **3,400** |
| Employed at 3 months | 35% | 3,700 |
| Offers, high bound | 38% | 3,800 |

- Counting employer contacts that were not unsolicited, instead of interviews, gives about 2,700 for step 4.
- Adjusting for each person's count in the four weeks before the trial could cut step 4 by about 14%, if that count correlates 0.37 with the later one.
- Developers who are not searching have interview rates near zero. Trial members should be **actively searching**, employed or not.

**What changes.** Steps 4 and 5 are now similar in size. Paying for both in turn makes little sense. One trial of about 3,400 active searchers could use interviews as its first outcome and offers as its second. The honest alternative is to aim only at large effects (1.5 times or more), and to say that smaller ones will be missed.

## WI-0022: how developers found their job, by career stage

**Best table.** Stack Overflow's 2017 raw file asks both the channel and the years coded on the job. We kept employees who joined a new employer within the past year, so experience now is close to experience at hire. Unweighted, worldwide. Our code reproduces the published totals (23,737 answers; 26.8% friend or colleague) [A-11].

| How they learned of the job | Under 2 years (n = 1,454) | 2 to 4 (n = 1,516) | 5 to 9 (n = 1,041) | 10 or more (n = 755) |
|---|---|---|---|---|
| Friend, family or former colleague | 23% | 22% | 23% | 22% |
| Contacted by the company | 14% | 20% | 21% | 21% |
| External recruiter | 9% | 17% | 20% | 24% |
| Job board or company website | 34% | 31% | 28% | 24% |
| Career fair or campus | 13% | 5% | 2% | 1% |
| Other | 7% | 6% | 5% | 8% |
| **First three combined** | **46%** (43 to 48) | **58%** (56 to 61) | **65%** (62 to 67) | **68%** (64 to 71) |

Intervals on single cells are about 2 to 3 points either way. The 1,135 US recent hires show the same pattern: 44%, 53%, 68% and 66%.

**A newer check.** JetBrains asked the same kind of question in 2022 and 2023, and its raw files are public [P-27, P-28]. People could tick several answers. Figures use JetBrains weights and cover employees and working students. Without the students, junior friend referral in 2023 is 24%, not 28%; the pattern by level holds. They cover the current job, whenever it began, so a senior's job may have started when they were junior.

| 2023, worldwide | Junior (n = 932) | Middle (n = 1,744) | Senior (n = 2,714) |
|---|---|---|---|
| Referral from a friend | 28% (24 to 32) | 29% (26 to 32) | 33% (30 to 35) |
| Any recruiter | 27% (23 to 31) | 29% (26 to 32) | 34% (32 to 37) |
| Sought it out directly | 33% (29 to 37) | 25% (22 to 28) | 18% (16 to 20) |
| LinkedIn | 14% (12 to 18) | 11% (10 to 14) | 11% (9 to 12) |
| Career fair | 10% (7 to 12) | 7% (6 to 9) | 3% (2 to 4) |
| Friend or any recruiter | 52% (48 to 57) | 55% (52 to 58) | 65% (63 to 68) |

The 2022 file gives 48%, 59% and 65% for the last row. In the United States and Canada, recruiters account for 13% to 15% of junior jobs (n = 74 and 83) and 33% to 35% of senior jobs (n = 527 and 476). Those junior cells are small.

**Two more checks.** Stack Overflow's 2016 file (36,458 employees with stated experience) shows friend referral at 27% under one year and 32% at 11 or more, external recruiters rising from 8% to 17%, and career fairs falling from 11% to 2% [P-33]. In the New York Fed data, 41% (35 to 46) of 391 US computer workers ticked some kind of referral, with no clear difference between those under 40 and over [P-29].

**Confidence: high** that recruiter and employer contact grows with experience and that campus routes and listings shrink. Four files agree on the direction where they ask. **Moderate** on the sizes. All developer surveys here are self-selected, and none is newer than 2023.

**These shares do not show which channel works best.** They count successes only. They say nothing about how many people tried each route.

**What we could not find: anything for 2024 to 2026.**

| Dataset checked | Channel item? |
|---|---|
| Stack Overflow raw files or question lists, 2018 to 2026 [P-34] | No. Dropped after 2017 |
| JetBrains 2024 and 2025 question lists [P-36] | No. Dropped after 2023 |
| JetBrains 2021 question list [P-36] | No |
| Census monthly survey and its 2018 and 2022 job-search supplement [P-31, P-32] | Search methods of the unemployed only, not how a job was found |
| PIAAC, Ireland's 2023 questionnaire [P-37] | No |
| New York Fed job search file [P-29] | Yes, but too few computer workers to split finely |

## What this changes

**Hypotheses.** No confidence change for PME-H01: base rates are not effects. The practical chance of testing it falls, because a step 4 trial would cost about twice what we said.

**Sentences now wrong or improvable:**

- `deliverables/validation-plan.md`: step 4 "About 1,140, randomized" should be about 2,500. At the same cost per person, "$300,000 to $570,000" becomes roughly $660,000 to $1,250,000.
- `reports/software-developers.md`: "about 58% of those jobs began with a person, not a listing" is right on average but hides a range of 46% to 68% by stage. "This is old, and we found no current equivalent" can now point to 2022 and 2023 data.
- `reports/software-developers.md`: the mid-level row stresses "Former colleagues." The data suggest recruiter visibility is the part that grows after the first two years.
- `deliverables/developer-marketing-handbook.md`: the early-career row omits listings and campus routes, which led to 47% of new hires with under two years.

## Limitations

- Computer workers are not only developers. The core developer cells are small (125 unemployed people).
- New York Fed interview and offer figures pool 2013 to 2024. From 2021 on, the interview rate was 20% (11 to 33; 12 of 61), so we cannot see a trend.
- The k value is the weakest number here and drives step 4 the most. It depends on capping two extreme counts. An independent check without the cap gave k of 0.32 and about 3,000 people for step 4.
- Being employed at month three can mean a job outside computing. Some employer changes are missed when a different household member answers.
- October 2025 has no Census file, so our starting months are January 2024 to June 2025 and November 2025 to August 2026.
- Stack Overflow's raw files were read from public copies on Hugging Face. For the years analyzed, file fingerprints matched those in Stack Overflow's own repository.

The one-off analysis scripts were not kept in this repository.

**To repeat this work.** Census survey: take people aged 16 or older in interview 1 or 5. Match one, two and three months ahead on both household codes and line number. Require the same sex and an age change of -1 to 2. Weight with PWSSWGT at the start. Employer change means PUIODP1 = 2 in any of the three months, among people asked every time. Supplement: PEA1 is applications, PEA5 is interviews, and people with zero applications count as zero interviews. New York Fed: computer workers are those with 151 as current, last or sought occupation, and searching means the four-week search question was answered yes. Fit k by weighted maximum likelihood, with weights scaled to the effective sample.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| A-11 | Stack Overflow, [Developer Survey 2017](https://survey.stackoverflow.co/2017), raw file reanalyzed | self-selected survey, 51,392 rows | full-text |
| I-06 | Huntr, [Job Search Trends Q3 2026](https://huntr.co/research/job-search-trends-q3-2026) | vendor user logs | full-text |
| P-27 | JetBrains, [Developer Ecosystem 2022 raw data](https://blog.jetbrains.com/blog/2023/02/28/developer-ecosystem-survey-2022-discover-raw-data/) | self-selected survey, vendor weights | full-text |
| P-28 | JetBrains, [Developer Ecosystem 2023 raw data](https://www.jetbrains.com/lp/devecosystem-2023/) | self-selected survey, vendor weights | full-text |
| P-29 | New York Fed, [SCE Job Search Survey microdata](https://www.newyorkfed.org/microeconomics/databank.html) | national household survey, yearly | full-text |
| P-30 | New York Fed, [SCE Labor Market Survey microdata](https://www.newyorkfed.org/microeconomics/sce/labor) | rotating household panel | full-text |
| P-31 | US Census Bureau and BLS, [Current Population Survey monthly files](https://www2.census.gov/programs-surveys/cps/datasets/) | official household panel | full-text |
| P-32 | US Census Bureau and BLS, [Unemployment Insurance Nonfilers Supplement, 2018 and 2022](https://www2.census.gov/programs-surveys/cps/techdocs/cpsfebmay22.pdf) | official survey supplement | full-text |
| P-33 | Stack Overflow, [Developer Survey 2016 raw file](https://survey.stackoverflow.co/2016) | self-selected survey, 56,030 rows | full-text |
| P-34 | Stack Overflow, [survey question lists, 2018 to 2026](https://github.com/StackExchange/Survey) | questionnaire review | full-text |
| P-35 | Russo, Hanel and van Berkel, [two-year study of software engineers](https://arxiv.org/abs/2111.10349) | six-wave paid online panel | full-text |
| P-36 | JetBrains, [2021](https://blog.jetbrains.com/blog/2021/09/28/developer-ecosystem-survey-2021-raw-data-available/), 2024 and [2025](https://www.jetbrains.com/lp/devecosystem-2025/) question lists | questionnaire review | full-text |
| P-37 | Central Statistics Office Ireland, [PIAAC 2023 questionnaire](https://www.cso.ie/en/media/csoie/methods/programmefortheinternationalassessmentofadultcompetencies/piaac2023cycle2/PIAAC_Background_Questionnaire_Part1.pdf) | questionnaire review by keyword | full-text |

## Praxis work items

- **WI-0066: done, with one gap confirmed.** Sourced base rates, spread and dropout replace the scenarios. "Qualified conversations" has no published measure. Only a consented diary study can supply it.
- **WI-0022: done.** A table of channel by stage exists for 2017, with 2022 and 2023 checks. The absence of later data is documented by dataset.
