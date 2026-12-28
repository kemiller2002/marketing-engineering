# Specialists, Generalists and Pay Among Employed Developers

Status: cycle 3 research report, 2026-12-28. Agent: pme-measurement. Covers WI-0042.

## Short answer

- **Using more languages barely tracks pay.** One standard deviation more languages goes with 1.7% higher pay (95% interval 1.4% to 2.0%) [P-38]. That is below the 3% we had set as worth acting on.
- **The number of chat apps a person uses "predicts" pay just as well: 1.8%** (1.5% to 2.2%). So the language result cannot be read as a reward for breadth.
- **The conclusion flips with the definition.** Seven measures of breadth gave results from 9% lower pay to 11% higher pay.
- **"Full-stack" developers earn less than back-end developers, but not less than front-end developers.** That is a gap between kinds of work, not proof that a generalist label costs money.
- **Broader developers were not safer.** Unemployment was very slightly higher among them, and we cannot say why.
- **PME-H04 should stay at low confidence.** These data record tools used, not how people present themselves. They cannot test the hypothesis.

## WI-0042: specialist versus generalist outcomes

**What we asked.** Do salaried developers with broader skills earn more, or lose work less often? Is there a design that could separate skill breadth from displayed breadth?

### Data and plan

All estimates in this section are our own analysis. We used the Stack Overflow Developer Survey raw files for 2021 to 2026 [P-38]. File fingerprints matched Stack Overflow's repository for all six years. Our code also reproduces a published figure: 17,060 full-stack developers with a median of $71,140 in 2023.

The plan was written before any table linked breadth to an outcome. We had already seen column names, option counts, item coverage and the overall pay distribution.

| Element | Plan |
|---|---|
| Pay sample | Professional developers who are employees. No freelancers. No students in 2021 to 2024; no full-time students in 2025 and 2026. Full-time only in 2021 to 2024; later years do not separate it. Pay of at least $1,000 and within 0.1 to 10 times the country median |
| Unemployment sample | Employees or not employed, under 65. "Looking for work" is known only for 2021 to 2024 |
| D1, languages (core) | Log of the number of general-purpose languages used in the past year. No SQL, HTML or shells |
| D2, families (core) | Effective number of technology families, such as .NET, Java or web. A person whose tools all sit in one family scores 1 |
| D3, roles | Number of developer roles ticked (2021, 2022), or of weekly work activities (2026) |
| D4, label | "Full-stack" against "back-end or front-end" (2023 to 2026) |
| D5, concentration | D2 with the number of languages and tools held fixed |
| Pay controls | Country, experience, age, education, company size, remote status (not asked in 2021), people manager (2022 on) |
| Unemployment controls | Country, total years of coding, age, education. The unemployed were not asked the rest in most years |
| Negative controls | Number of chat tools used; languages wanted but not used. Neither is a coding skill |
| Method | Least squares with robust errors, one model per year, pooled by random effects. D1, D2, D3 and D5 are per standard deviation |
| Decision rule | Robust only if D1 and D2 agree, each is clear in at least 4 of 6 years, and both beat the negative controls. Worth acting on: 3% of pay or 1 point of unemployment |

### Pay

| Measure | Pay difference, 95% interval | Years clear of zero |
|---|---|---|
| D1, languages | +1.7% (1.4 to 2.0) | 6 of 6 |
| D1, also counting SQL, HTML and shells | -0.4% (-0.7 to -0.1) | 0 of 6 |
| D2, technology families | +0.5% (0.1 to 1.0) | 3 of 6 |
| D5, families at fixed volume | -1.4% (-2.3 to -0.5) | 3 of 6 |
| D3, developer roles held, 2021 and 2022 | -2.0% (-2.7 to -1.4) | 2 of 2 |
| D3, weekly work activities, 2026 | +11.5% (9.7 to 13.3) | 1 of 1 |
| D4, full-stack label | -8.8% (-10.2 to -7.3) | 4 of 4 |
| Negative control: chat tools | +1.8% (1.5 to 2.2) | 4 of 5 |
| Negative control: languages wanted, not used | -0.6% (-1.1 to -0.1) | 3 of 6 |

The main models use 134,488 answers. **The planned test for a robust result fails.** D2 is not consistent across years, both effects are small, and neither beats the chat tool control. Confidence: high that the association is small here; low on cause.

The 11.5% for work activities is probably seniority. The list includes architecture decisions and coordinating teams, and senior people do more of both. That is our reading, not a test.

**By year.** Percent of pay, per standard deviation for D1 and D2. D4 compares labels.

| Year | D1, languages | D2, families | D4, full-stack label |
|---|---|---|---|
| 2021 | 1.4 (0.8 to 2.0) | -0.2 (-0.8 to 0.4) | not available |
| 2022 | 2.0 (1.3 to 2.7) | 0.4 (-0.3 to 1.1) | not available |
| 2023 | 1.7 (1.2 to 2.3) | 0.7 (0.2 to 1.2) | -7.9 (-9.0 to -6.7) |
| 2024 | 1.2 (0.3 to 2.1) | 0.9 (0.0 to 1.8) | -10.2 (-12.1 to -8.3) |
| 2025 | 2.0 (1.1 to 2.9) | 1.3 (0.4 to 2.2) | -9.7 (-11.8 to -7.6) |
| 2026 | 2.1 (0.6 to 3.5) | 0.5 (-0.9 to 1.9) | -6.8 (-10.2 to -3.2) |

**By experience.** All years pooled.

| Professional experience | D1, pay | D2, pay | D4, pay |
|---|---|---|---|
| Under 5 years | +1.1% (0.4 to 1.8) | -0.3% (-1.3 to 0.7) | -6.5% (-8.2 to -4.6) |
| 5 to 9 | +0.9% (0.3 to 1.4) | 0.0% (-0.6 to 0.5) | -9.9% (-12.3 to -7.4) |
| 10 to 19 | +2.2% (1.7 to 2.8) | +1.1% (0.5 to 1.8) | -9.4% (-12.6 to -6.2) |
| 20 or more | +2.4% (1.8 to 3.1) | +1.3% (0.6 to 2.0) | -9.3% (-12.0 to -6.6) |

Breadth tracks pay a little more for people with ten or more years. In the United States, D1 is +3.3% (2.4 to 4.1). Elsewhere it is +1.1% (0.8 to 1.5).

### The full-stack gap (follow-up, not planned)

- Against back-end developers: 11.3% lower pay (10.0 to 12.6 lower).
- Against front-end developers: no clear difference (+0.4%, -1.2 to 2.1).
- After adding industry and each language used: 3.6% lower (2.5 to 4.7 lower).

Full-stack developers sit level with one specialist group and below the other. Much of the gap shrinks once we account for which languages and industries people work in. Nothing here shows that removing "full-stack" from a profile raises pay.

### Unemployment

| Group | D1, points per SD | D2, points per SD |
|---|---|---|
| Everyone | +0.19 (0.12 to 0.27) | +0.15 (0.06 to 0.25) |
| Under 5 years of coding | +1.03 (0.59 to 1.47) | +0.86 (0.39 to 1.32) |
| 5 to 9 | +0.30 (0.14 to 0.45) | +0.22 (0.06 to 0.38) |
| 10 to 19 | +0.08 (-0.02 to 0.18) | +0.03 (-0.16 to 0.22) |
| 20 or more | +0.02 (-0.10 to 0.13) | +0.02 (-0.10 to 0.14) |

These bands use all years of coding, because most years did not ask the unemployed about professional experience.

The unemployed share of our sample ran from 1.7% (2022) to 6.1% (2026, wider definition). The early-career result reaches our 1 point line for D1. It fails the control test: *wanting* more languages goes with more unemployment too (+0.61 points for everyone, +0.83 for people under 5 years). People looking for work may simply be studying more, or listing every language they know.

### A second sample

JetBrains surveys draw their own respondents. We did not weight them.

- **Pay, 2023 [P-28].** JetBrains sorts respondents into pay groups balanced by country. One standard deviation more languages goes with a 2.4 point higher chance of being in the top group (1.5 to 3.3, 9,131 employees). The number of job roles shows nothing (0.0, -1.0 to 0.9).
- **Out of work [P-40].** D1 is +0.3 points in 2024 (0.0 to 0.7) and +0.4 in 2025 (0.1 to 0.6). The 2025 group also includes people who retired or are on leave.
- **Layoffs, 2024 [P-40].** Among 1,634 people whose employer cut staff, 233 lost their job. Breadth made no visible difference (-0.3 points, -2.1 to 1.4). The sample is too small to rule out a useful effect.

The second sample agrees: a small positive link with pay, and no sign of protection.

### What these data cannot tell us

- **Selection.** Respondents chose to take part. Employees with broader stacks were slightly less likely to report pay (about 0.5 to 0.8 points per SD). In 2025 and 2026, 33% to 52% of employed professionals skipped the language question.
- **Self-report.** Pay, tools and roles are unchecked. Some people tick many boxes. The chat tool control suggests this, or employer type, matters.
- **Reverse causation.** Better-paid or senior people may get to use more languages. The unemployed may study more. We have one snapshot per person.
- **Tools are not skill.** "Used in the past year" says nothing about depth.
- **Skills are not presentation.** This is the largest gap. PME-H04 is about how an offer is *shown* to buyers. No survey here records a headline, resume or profile. A broad developer can present a narrow offer, and the reverse.

### Published studies

| Study | Group | Finding | Fit with ours |
|---|---|---|---|
| Zhang and others [P-39] | IT workers, 2000 to 2016 | Moderate breadth paid best. Breadth went with salary, being unlike peers with job security | Same sign on pay. We see no peak: pay is highest at six or more languages (+3.3% against one), though the steps are small |
| Anderson [D-10] | Freelancers | Diverse skills earned more | Same sign, small here |
| Fu and others [D-11] | Freelancers | *Displayed* spanning lowered high-skill hiring | Cannot compare: we lack display |
| Byun and Raffiee [D-07] | Political staff | Generalists did better after forced job loss | Not reproduced, but our layoff test is weak |
| Eggenberger and Backes-Gellner [P-41] | Swiss workers | In specific occupations, generic IT skills helped after job loss; expert IT skills hurt | Leans the same way as [D-07] |
| Kiener and others [P-42] | Swiss workers | Specialized occupations gained more as IT spread | Points the other way |
| Zhang and others [P-44] | U.S. occupations | Occupations with far-apart technologies paid less | Mixed, occupation level only |

[P-39] is the closest study we found. Our cycle 1 search missed it. We read only its abstract. MBAs [D-04] and chief executives [D-05] remain weak guides for developers.

### A design that could answer it

| Design | What it isolates | What it needs | Verdict |
|---|---|---|---|
| Layoff cohort. Compare people let go by the same employer in the same month, using profiles saved *before* the notice. Outcome: time to next job and its level | Displayed breadth, holding work history breadth fixed | Dated snapshots of profiles, with headline and skills text | Sound, but not possible with public data |
| Randomized display test. Same work history, narrow or broad headline, shown to people who screen candidates | Displayed breadth alone | Willing recruiters or a pilot, and approval to run it | Best first step |
| Repeated surveys | Neither | Already available | Cannot answer it |

For the layoff cohort, the main threat is that people who choose a narrow headline differ in ways we cannot see. Matching on job history helps but does not remove it.

The best public resume file we found shows the obstacle. JobHop v2 covers 355,315 careers. Its authors extracted skills and job titles, but the public release leaves them out for privacy, and it has no pay [P-43].

For scale, a randomized test needs about 1,800 views per version to detect a rise from 10% to 13% in positive responses (80% power, 5% two-sided). Those two rates are illustrative, not measured. Having each screener rate several profiles would reduce the number of people needed.

**What we could not find.** Web and OpenAlex searches on developer specialists, T-shaped developers, skill breadth and pay, and resume datasets turned up no study of *displayed* breadth among salaried developers.

## What this changes

- **PME-H04: keep at low confidence. No change in direction.** Add that actual tool breadth has only a small link with pay among employed developers, and that displayed breadth is still untested in this group.
- **Do not advise "learn more languages to earn more", or "drop full-stack to earn more".** Neither follows.
- **`reports/positioning.md` is now out of date** where it says "No retrieved study follows salaried software developers" and "we found no study of positioning breadth among salaried software developers. Everything here is transferred from other groups." The narrow claim about display still holds. The wider one does not, given [P-38] and [P-39].

## Limitations

- Cross-sections only. Some people probably answered in several years, so the pooled intervals are somewhat too narrow.
- Experience means years of professional coding up to 2024, and all professional work after that.
- Our grouping of tools into families is a judgment. Moving a language to another family would change D2.
- Many estimates were run. Single results near zero should be ignored.
- The full-stack splits and the JetBrains checks were added after the main results. A dated addendum lists them.
- P-39, P-42 and P-44 were read as abstracts, and P-41 as abstract and data section.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| D-04 | Merluzzi, Phillips (2015), [The Specialist Discount](https://doi.org/10.1177/0001839215610365) | observational cohorts | abstract |
| D-05 | Custodio, Ferreira, Matos (2013), [Generalists versus specialists](https://doi.org/10.1016/j.jfineco.2013.01.001) | observational panel | abstract |
| D-07 | Byun, Raffiee (2023), [Career Specialization, Involuntary Separations](https://doi.org/10.1177/00018392221143762) | regression discontinuity | abstract |
| D-10 | Anderson (2017), [Skill networks](https://doi.org/10.1073/pnas.1706597114) | observational network analysis | abstract |
| D-11 | Fu, Feng, Ye (2022), [Skill Spanning in the Online Labor Market](https://doi.org/10.17705/1jais.00739) | observational platform data | abstract |
| P-28 | JetBrains, [Developer Ecosystem 2023 raw data](https://www.jetbrains.com/lp/devecosystem-2023/) | self-selected survey, our analysis | full-text |
| P-38 | Stack Overflow, [Developer Survey raw files, 2021 to 2026](https://github.com/StackExchange/Survey) | self-selected survey, our analysis | full-text |
| P-39 | Zhang, Zheng, Gu (2024), [Omnificence or Differentiation?](https://doi.org/10.1287/isre.2022.0634) | observational career data | abstract |
| P-40 | JetBrains, [Developer Ecosystem 2024 and 2025 raw data](https://www.jetbrains.com/lp/devecosystem-2025/) | self-selected survey, our analysis | full-text |
| P-41 | Eggenberger, Backes-Gellner (2022), [IT Skills, Occupation Specificity and Job Separations](https://docs.iza.org/dp15694.pdf) | observational panel | abstract |
| P-42 | Kiener, Eggenberger, Backes-Gellner (2023), [Occupational skill sets in the digital transformation](https://doi.org/10.1007/s11573-023-01153-9) | individual fixed effects | abstract |
| P-43 | Johary and others (2026), [JobHop v2](https://doi.org/10.48550/arxiv.2607.11715) | dataset description | full-text |
| P-44 | Zhang, Yan, Herve, Nickerson, [Software Technology Diversity and the Value of Occupations](https://par.nsf.gov/servlets/purl/10463590) | occupation-level regression | abstract |

## Praxis work items

| ID | Verdict |
|---|---|
| WI-0042 | Done. A design and its data needs are documented. A longitudinal analysis with public data is recorded as not feasible. The effect of displayed breadth is still unknown |
