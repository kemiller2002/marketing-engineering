# Crowding and displacement: does marketing help add jobs or reorder the queue?

Status: research report, 2026-12-28. Agent: pme-economics. Cycle 3.

## Short answer

- **A gain for a user is not a gain for the market.** In the two trials that randomized help across whole local markets and reported losses, the point estimates say losses to other job seekers cancelled most or all of the average gain (confidence: moderate).
- **Market conditions seem to decide it.** In Sweden, untreated people lost ground where unemployment was high. Where it was low, no loss was detected [N-06].
- **Crowding is a separate problem.** In Denmark, advice helped at low coverage and stopped helping when many rivals got it. The fade came with suggested occupations, not with local vacancy information, though that contrast is imprecise. Where many rivals got vacancy information, people without help earned slightly less (10% level) [J-35].
- **Net gains are possible, but small or modeled.** The best cases fill jobs that draw few applicants or reveal skill nobody could see.
- **We found no displacement study of salaried developers, or of this method.** The closest is a trial on technical jobs on a freelance platform, where the help went to employers [J-44]. Echelon can claim a private benefit if a trial shows one. It cannot claim a net benefit.
- **A pilot cannot settle this.** With 200 users, the loss is spread too thinly over rivals to measure.

## Three channels

| Channel | What happens | Net gain? | Best evidence |
|---|---|---|---|
| Better matching | A person lands in a job that suits them and the employer better | Yes, even if the number of jobs is fixed | Showing hidden information improved sorting among freelancers [J-49]. A workshop with skill certificates raised earnings four years later [J-43]. Neither measured losses to others. |
| Faster filling | A vacancy closes sooner, or gets filled at all | Yes, but only for the time saved, unless new jobs follow | Recommending workers to employers raised fill rates 20% with no sign of crowding out, mostly where few people apply [J-44] |
| Queue jumping | The same job goes to a different person | No | Untreated people lost ground in France and Sweden [J-34, N-06] |

A trial that compares only users with non-users cannot tell these apart.

## WI-0067: how large is displacement?

### What we asked

We asked for the direct effect, the spillover and the net effect, by population and market.

### What we found (confidence: moderate)

"Points" means percentage points. SE is the standard error. "Gap" is what an ordinary trial reports: treated minus untreated in the same place.

| Study and population | Gap (direct) | Change for the untreated | Net, and market tightness |
|---|---|---|---|
| France, graduates in their twenties [J-34] | +2.5 on stable work at 8 months | -2.1, and -7.7 in very competitive markets | Near zero for people offered help. All gains gone at 12 months |
| Sweden, newly unemployed [N-06] | +3.4 on leaving unemployment in 3 months (SE 0.6) | -1.5 (SE 0.6) | +0.25 across everyone, by the authors' arithmetic |
| Sweden, low unemployment half | +2.7 (SE 0.9) | -0.1 (SE 0.8) | Mostly kept |
| Sweden, high unemployment half | +4.3 (SE 0.9) | -3.0 (SE 1.1) | Zero or negative |
| Denmark, newly unemployed, in two regions not chosen at random [N-05] | +9.7 at 3 months | -2.7 (SE 1.1), near zero at one year | Model: best for welfare at about 20% coverage |
| Denmark, online advice [J-35] | +3.0% earnings where rivals had little advice (our arithmetic) | No clear average change | Gain mostly cancelled for users where many rivals got suggested occupations |
| France, recommended firms [J-36] | +1% on finding short-term work | Too imprecise to say | Doubling recommendations to a firm lowered success per applicant (10% level) |
| Sweden, job board recommendations [J-37], second-hand | +0.8% employment for the unemployed | Not seen | +0.4% for the whole market |
| France, search tips website [J-38] | No effect | Not reported | No gain to share |
| Ethiopia, workshop [J-43] | Lasting pay gains | No average change nearby | Authors say the design could not detect displacement |

**Our reanalysis.** When a share `s` of a market is treated, the net gain per treated person is:

`net = gap - loss / s`

Here `loss` is the drop for an untreated person. The formula follows from adding up both groups. It assumes rivals are only the people in the study. We used the published estimates and treated the two errors as independent, so the ranges are rough.

| Case | Share treated | Net per treated person | Rough 95% range | Share of gap lost |
|---|---:|---:|---|---:|
| Sweden, all | 0.53 | +0.6 | -1.9 to +3.1 | 83% |
| Sweden, low unemployment | 0.53 | +2.5 | -0.9 to +6.0 | 7% |
| Sweden, high unemployment | 0.53 | -1.4 | -5.8 to +3.1 | 132% |
| Denmark, first program | 0.30 | +0.7 | -6.8 to +8.2 | 93% |

Three warnings follow.

- **These ranges are probably too wide.** They all include zero, but the two errors are linked, not independent. The paper's own error for the net effect on treated people implies about -1.1 to +2.3 for all of Sweden. If the same link holds where unemployment was low, that range is about +0.3 to +4.8, which leaves zero out. Displacement is well shown. The exact net effect is not.
- **The authors' "net gain at full rollout" for Sweden comes from a model.** It predicts 0.23 points less unemployment, but also lower welfare after costs. If firms take time to add vacancies, welfare rises instead. If the treated share of rivals is set at 20%, unemployment rises by 0.09 points [N-06].
- **Early gains shrink.** Over a full year in Sweden, treated people had about 1.8 fewer unemployed days than people in untreated areas (SE 1.5). Untreated people had 4.2 more (SE 1.7).

### Evidence against large displacement

- A cut in benefits in Missouri sent more people into job search. The fall in unemployment was close to what a simulation without crowding out predicts, even with high unemployment [J-40].
- A British program raised moves into work by about 5 points, with no significant loss for ineligible people [J-42]. Wage subsidies were part of it.
- Two natural experiments point the other way. When some people searched less, rivals faced less competition [J-41] or found jobs sooner [J-39].
- Hiring untested freelancers had market-level benefits above its cost, under the author's assumptions [J-20]. Vacancies rose about 5% in the first Danish trial, but that estimate was not significant [N-05].

So displacement is common, not a law. It depends on whether employers have unfilled needs.

### Who loses

- **Close rivals without help.** Losses fell on the same target group, with little sign of loss outside it in Sweden [N-06].
- **People in slack markets**, as shown above.
- **Program members who do not take part.** In France 35% took up the offer. The rest of the offered group seem to have lost ground too [J-34].
- **People with thin networks.** Referrals can improve matches while hurting people with few employed contacts [O-23]. A model shows a smaller group loses even with equal ability [J-48]. In one trial, men asked for referrals named few women, even when they knew qualified ones [G-27]. Requests from Black profiles were accepted 13% less often [G-26].
- **Strong workers, when a signal dies.** See the next section.

Targeting can help. In Sweden the least attached job seekers seemed to gain most, though most subgroup differences were not significant [N-06].

## When everyone sends the same signal

**Confidence: moderate for generated text, low for other signals.**

| Signal | What happened as it became cheap | Net effect |
|---|---|---|
| AI cover letters | On one freelance platform, the link between tailoring and callbacks fell 52%. Reputation counted for more [C-21] | No change in total hiring |
| Written proposals | A simulation without this signal hires top-fifth workers 19% less and bottom-fifth 14% more [C-22] | A transfer, with worse sorting |
| Open source activity | Developers who moved for a job raised activity 16% while searching. The added projects were starred and forked less [J-46] | Some public code. Whether the signal fades is untested |
| GitHub stars | Fake stars helped for under two months, then hurt [H-17] | None |
| Supervisor letters | Letters raised youth employment 3 points at about 9,000 letters. The authors say scale could displace others or fill empty jobs [J-47] | Unknown |

A signal keeps its value at scale only if it still separates people. True, different records can do that. One shared phrase cannot. This is our inference. We found no trial that varied how many rivals held the same certificate, letter or portfolio style.

**Employed users are a different case.** Employers class 56% of vacancies as replacing someone who quit [J-45]. An employed user who moves may take one opening and create another. That could offset part of the displacement. It is an inference, not a measured effect.

## WI-0035: a rule for estimating net benefit

**This is a model, not a finding.**

| Symbol | Meaning | Low, base, high | Basis |
|---|---|---|---|
| N | Users in one local market | 200 | Example |
| D | Extra users in work by a set date, from a trial | 0.01, 0.03, 0.07 | High end: LinkedIn training for entry-level seekers [P-05]. Others assumed |
| L | Share of D lost by rivals | 0.07 tight, 0.85 middle, 1.3 slack | Our reanalysis above. Very uncertain |
| m | Months of work gained per early job | 3 | Assumed |
| w | Monthly value of the work | $8,000 | Assumed |
| M | Yearly value of better matches per user | 0 until measured | Conservative |
| C | Full cost per user, including time | $300 | Assumed |

1. Private gain in early jobs: `N x D`
2. Net gain in early jobs: `N x D x (1 - L)`
3. Net value per user: `D x (1 - L) x m x w + M - C`

**Net early jobs from 200 users:**

| D | Private | Tight | Middle | Slack |
|---:|---:|---:|---:|---:|
| 0.01 | 2.0 | 1.9 | 0.3 | -0.6 |
| 0.03 | 6.0 | 5.6 | 0.9 | -1.8 |
| 0.07 | 14.0 | 13.0 | 2.1 | -4.2 |

At the base D, value before cost is $720 per user privately. After losses to others it is about $670, $108 or -$216. At a $300 cost, the program pays for its users in every market but pays for society only if L is below about 0.58. Early jobs are time saved, not permanent jobs.

**Short version:** take the trial result, keep nearly all of it in a tight market, about one seventh in a middling one, and none in a slack one. Then subtract cost.

**Crowding check among users.** If each user applies to `a` openings out of `V` suitable ones, the average opening gets `N x a / V` users. With 200 users and 30 applications each, that is 1.2 users per opening when V is 5,000, and 15 when V is 400. Technology companies in one vendor's data get about 110 applicants per hire, against 73 per role across all industries [I-04]. At 110, users would be about 1% or 14% of the pile. Averages hide hot spots.

**Why a pilot will not see it.** At base values, 5.1 displaced early jobs over 10,000 rivals is 0.05 points each. The Swedish trial had 72 offices and 552,816 records, and its error on that loss was still 0.6 points. An undetected loss is not proof of no loss.

## What Echelon could honestly say

| Claim | Allowed? |
|---|---|
| "In our trial, users got X more interviews than a comparison group." | Yes, after such a trial |
| "This is a benefit to users. We have not measured the effect on other job seekers." | Yes, and it should appear beside any result |
| "We limit how many users we point at the same opening." | Yes, if logs show it |
| "Results should hold as we grow." | No, not without varying coverage |
| "We create jobs" or "we reduce unemployment." | No |
| "Everyone wins" or "better matches for the whole market." | No |
| A society-wide return built from user gains | No. State it as a model with L shown |

## Which parts of the method create net value?

These are judgments drawn from the evidence above, not tested effects.

| More likely | Why |
|---|---|
| Finding suitable openings that draw few applicants | Best fit with faster filling [J-44, J-36] |
| Helping a person rule out poor fits | Frees interview time and improves matches |
| True, checkable evidence of hidden skill | Adds information instead of volume |
| Spreading users across targets | Avoids the Danish crowding pattern |
| Focus on people employers overlook | Fairer, even with some displacement |

| Less likely | Why |
|---|---|
| More applications per person | Adds to the pile |
| Shared templates, phrases and target lists | Same signal, same openings |
| Polish without new facts | Easily copied |
| Coaching to beat a known filter | Reorders the queue |
| Referral requests alone | Good for the user, but favors people with networks |

## Warning signs to log in a pilot

All use data a consented pilot would already hold. The limits are starting guesses to fix before launch.

| Log | Warning sign |
|---|---|
| Users applying to the same opening within 30 days | More than 1 per opening on average, or any opening with 3 or more |
| Users aiming at the same title and area | Over 25% in one group |
| Text similarity between users' materials | Rising each quarter |
| Interview rate by number of other users at that opening | Falls as the number rises |
| Openings per suitable job seeker in the area | Falling, or below the area's own median |
| Whether the opening was new, a replacement, or unfilled for 60 days | Few hard-to-fill roles among wins |
| Whether the user left a job to take it | Needed for the vacancy chain question |
| Results by network size at the start | Gains only for well-connected users |
| Job still held and judged a good fit at 6 and 12 months | Early gain, no lasting gain |

These detect crowding among users. They do not detect losses to strangers. That needs a two-stage trial: randomize markets to no, low or high coverage, then randomize people inside them. The Danish trial used 98 municipalities at 0%, 60% and 90% [J-35].

## What this changes

- **HY-PME-2026-0014 should be narrowed, with confidence kept at moderate.** Only the Danish advice trial is confirmed to show the gain shrinking with coverage. The French trial shows losses to others, a different claim. Proposed statement: "The private gain from help that points many people at the same targets shrinks as more competing job seekers receive it." Add J-35 and J-36 as support, and J-40 and J-42 as limiting evidence.
- **A new hypothesis is worth registering:** "Job search help costs untreated rivals more in slack markets than in tight ones." Two trials support it. A two-stage trial with equal losses in both would refute it. Suggested confidence: moderate.
- **HY-PME-2026-0001 needs no change in confidence.** It is about private gain, and already lists cancellation as an assumption. **HY-PME-2026-0010** also stays low.
- **`deliverables/validation-plan.md` never mentions displacement.** It should carry the claim limit and overlap log above.
- **`reports/experimental-validation.md`** asks how large the displacement effects were. The first table answers that in part.

## Limitations

- The full French article and the main Danish 2026 article refused download. We used the research network's brief and the authors' public appendix. Neither gives everything needed.
- We read the 2012 and 2019 working papers behind N-05 and N-06, not the final articles.
- The 2022 version of the Danish advice study was reported as showing hours and earnings gains of 8.5 to 9.5% at low coverage [J-51]. The 2026 appendix implies about 3% with a different measure. We use the newer one.
- Nearly all evidence is on unemployed people in Europe. Software hiring, employed movers and freelancers are gaps.
- Searches covered OpenAlex, web search and one job search study database. We found no displacement study of developers, career coaching or personal branding.

## Sources

New sources first. The rest were already registered.

| Key | Source | Design | Read as |
|---|---|---|---|
| J-34 | [J-PAL brief on Crepon et al.](https://www.povertyactionlab.org/sites/default/files/publication/briefcase_job-placement-and-displacement.pdf) (2013) | Two-step randomized | full text of the brief |
| J-35 | [Altmann et al., appendix and README](https://doi.org/10.5281/zenodo.22044169) (2026) | Two-stage randomized | full text of the appendix |
| J-36 | [Behaghel et al.](https://extranet.parisschoolofeconomics.eu/docs/gurgand-marc/lbb_2fev2024(1).pdf) (2024) | Two-sided randomized | full text |
| J-37 | [Le Barbanchon et al.](https://jobsearchstudies.ilr.cornell.edu/papers/4dec4257-dd5d-4585-9bde-dbf989dd3955) (2026) | Two-sided randomized | secondary |
| J-38 | [Ben Dhia et al.](https://doi.org/10.3386/w29914) (2022) | Randomized | abstract |
| J-39 | [Lalive et al.](https://doi.org/10.1257/aer.20131273) (2015) | Natural experiment | full text |
| J-40 | [Johnston and Mas](https://doi.org/10.1086/699973) (2018) | Regression discontinuity | abstract |
| J-41 | [Marinescu](https://doi.org/10.3386/w22447) (2016) | State panel | abstract |
| J-42 | [Blundell et al.](https://doi.org/10.1920/wp.ifs.2001.0120) (2002) | Area pilot | full text |
| J-43 | [Abebe et al.](https://doi.org/10.1093/restud/rdaa057) (2020) | Clustered randomized | full text, 2018 version |
| J-44 | [Horton](https://doi.org/10.1086/689213) (2016) | Randomized | abstract |
| J-45 | [Mercan and Schoefer](https://doi.org/10.1257/aeri.20190023) (2020) | Survey data and model | abstract |
| J-46 | [El-Komboz and Goldbeck](https://rationality-and-competition.de/wp-content/uploads/discussion_paper/453.pdf) (2023) | Difference in differences | full text |
| J-47 | [Heller and Kessler](https://doi.org/10.1257/pol.20220544) (2021 version) | Randomized | full text |
| J-48 | [Okafor](https://doi.org/10.1086/735081) (2025) | Model | abstract |
| J-49 | [Horton et al.](https://doi.org/10.3386/w29445) (2021) | Randomized | abstract |
| J-50 | [Ferracci et al.](https://doi.org/10.1162/rest_a_00428) (2013): outcomes varied with the share treated, size not given | Observational | abstract |
| J-51 | [Altmann et al., 2022 version](https://jobsearchstudies.ilr.cornell.edu/papers/f80a5e0a-1914-43ae-b11a-02b1e2250b81) | Two-stage randomized | secondary |
| N-05 | [Gautier et al.](https://doi.org/10.1086/697513), read as the [2012 paper](https://papers.tinbergen.nl/12071.pdf) | Experiment plus model | full text of the working paper |
| N-06 | [Cheung et al.](https://doi.org/10.1086/726384), read as the [2019 paper](https://www.ifau.se/globalassets/pdf/se/2019/wp-2019-25-does-job-search-assistance-reduce-unemployment.pdf) | Two-level randomized | full text of the working paper |
| C-21, C-22, G-26, G-27, H-17, I-04, J-20, O-23, P-05 | See the [evidence register](../evidence-register.md) | Various | as registered |

## Praxis work items

- **WI-0067: done, with a stated gap.** Effect sizes and a reporting rule are here. The French and Danish main articles remain unread. The report edits are proposed to the lead.
- **WI-0035: ready to close once the validation plan is edited.** The claim limit, overlap log and two-stage design are written above.
- **WI-0078 (new, low):** extract effects by coverage level from the two main articles.
