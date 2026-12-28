# Career economics: the return on professional marketing time

Status: research report, 2026-12-28. Agent: pme-economics.

## Executive summary

This report asks what an hour of professional marketing is worth, and where a person's first 10, 25 and 50 hours should go. It combines published evidence with a simple expected value model. Every model input is sourced or marked as an assumption.

Five points matter most.

1. **Negotiating an offer has the best supported return.** In an experiment with U.S. tech job seekers, one short message encouraging negotiation raised the share who got better pay from 30.3% to 36.8% [J-02]. (The paper's own chart shows a slightly smaller rise, to 36.0%.) Discounted coaching did not raise negotiation attempts in the June 2025 version; the November 2026 abstract no longer mentions coaching. The value exists only once there is an offer.
2. **More search raises the number of offers, not their quality.** Across 378 samples, search intensity predicted interviews and offers but not employment quality [J-09].
3. **Changing jobs pays less extra than folklore says, for now.** Median wage growth was 4.6% for switchers and 3.4% for stayers in November 2026: a 1.2 point gap [J-01]. It was 2.6 points in July 2022.
4. **Slowly tailored cold applications may not repay an employed person's time.** In our base case an hour returns about $36, against about $46 of after-tax pay for an hour of work. This is a model result, not an observed one.
5. **"Fewer, tailored applications" is not proven better per hour.** Vendor data show a doubled interview rate for tailored resumes [J-29]. In our base case that pays only if tailoring takes a total of 18 minutes or less per application.

> **Correction after adversarial review, 2026-12-28.** The model charges nothing for *finding* a suitable opening. Adding about 26 minutes of search per application makes 45-minute tailoring beat quick applications, and referral-led search leads from about 15 minutes up. So points 4 and 5 are unresolved, and no ranking of cold application styles should be used (WI-0069). The $3,000 per hour for negotiation compares trying with never trying. About half of people already try. Advice to try is worth roughly $660 per person holding an offer in our rough estimate. See objections R-O04 and R-O05 in the [review](../reviews/adversarial-review.md).

The model cannot separate referrals from quick applications with confidence. It can say that negotiation comes first when an offer is near, that slow tailoring is weak, and that networking, websites and content have no sourced dollar return.

## Important findings

| # | Finding | Confidence | Why |
|---|---|---|---|
| 1 | Encouragement to negotiate causes more pay gains: +7.3 points in attempts, +6.5 points in gains (5.7 in the paper's figure) [J-02] | Moderate to high for this tech group, moderate elsewhere | Randomized and pre-registered, but a working paper with self-reported outcomes, inconsistent figures and a newer revision we could not open |
| 2 | Paid negotiation coaching did not raise attempts, even with take-up up 24 points in a high-demand group [J-02] | Moderate | Randomized. Tests access to coaching, not every possible pay effect. From the June 2025 version only |
| 3 | Search intensity predicts interviews (.23), offers (.14) and employment status (.19), not job quality [J-09] | Moderate | Large meta-analysis, mostly correlational |
| 4 | Employed searchers are at least three times as effective as unemployed ones, and get better offers [J-07] | Moderate to high | Representative survey, but the groups differ |
| 5 | Search programs help when they combine skills with motivation. Odds of a job were 2.67 times higher [J-10] | Moderate | 47 experiments and quasi-experiments. Odds are not probabilities |
| 6 | Some of that gain is taken from other job seekers [J-12] | Moderate to high | Randomized across 235 French labor markets |
| 7 | Long current unemployment can hurt callbacks, but studies conflict [J-13, J-14, J-15] | Moderate | Three audit studies, different groups and results |
| 8 | Networking is associated with salary level and salary growth [J-17] | Moderate for the link, low for cause | Three-year panel. No effect size was retrievable |
| 9 | Face time with one's own manager raises promotion rates [J-18] | Moderate | Natural experiment in one financial firm |
| 10 | Public evidence of past work improves later employment for new online workers [J-20] | High in that market, low for salaried developers | Field experiment, 952 workers hired |

## Practical implications

**Ask when an offer arrives.** Offers are uncommon for most people: in November 2026 the average expected chance of getting one within four months was 18.7% [J-23]. So prepare lightly in advance and do the real work once an offer is close. The decision to ask matters more than polished technique. The perceived risk is larger than the reported one: 1.9% of respondents to one optional question said they had experienced backlash. That is a small, self-selected group, so the true risk is unknown. Offers made verbally (about 40%) are easier to withdraw [J-02].

**Start while employed.** Employed people get more and better offers per unit of effort [J-07, J-08]. An employed person can also decline weak offers at little cost.

**Do not hold out too long.** One week without pay costs about 1.9% of a year's pay. Waiting for a better offer pays only if the raise covers the delay:

`maximum extra weeks = raise x 2.859 x 52`

Here 2.859 is three years of gains discounted at 5%. A 5% better offer justifies about 7 more weeks. A 10% better offer justifies about 15. The formula ignores unemployment benefits and the risk that no better offer comes. Evidence from New Jersey suggests many people start with too high a minimum and lower it too slowly [J-06].

**Treat freelance pay as a utilization problem.** The required bill rate is:

`rate = (target salary x overhead factor) / (2,080 x share of hours billed)`

| Share of hours billed | Rate needed to match $135,980 salary |
|---|---|
| 50% (assumption for a solo worker) | $170 per hour |
| 66.4% (firm average for 2025 [J-25]) | $128 per hour |
| 75% (high-performing firms [J-25]) | $113 per hour |

The 1.3 overhead factor for benefits and taxes is an assumption. The billed shares come from consulting firms, not solo freelancers.

**Know the employer's costs, but do not lean on them.** The median cost to hire a non-executive was $1,300 in 2026, and $15,000 for an executive [J-24]. Saving an employer a recruiting fee is a weak pitch for most roles.

## Supporting evidence

### Time and effort

U.S. unemployed workers spent about 41 minutes a day searching in time-diary data. Those who searched on a given day spent 167 minutes [J-05]. A later survey found 8.4 hours a week for the unemployed and 1.2 for the employed. The unemployed made 40% of applications but received about 16% of offers [J-08].

One extra weekly hour was linked to a 0.31 point higher chance of finding a job in that week, or 1.83 points in a second method meant to capture delayed effects [J-05]. Neither is a clean causal estimate. Read as hours per job, they imply roughly 320 and 55 hours.

### Job changes

The Atlanta Fed series compares the same people a year apart. "Switcher" includes anyone who changed employer, occupation, industry or duties [J-01]. The gap is not the causal effect of switching. People choose to move when an offer is good, and some are forced to move.

Internal routes matter too. In one investment bank, external hires were paid around 18% more than people promoted into similar jobs, yet performed worse for two years and left more often [J-19].

### Negotiation

In the tech study, 47.6% of control subjects with an offer tried to negotiate, and 48.2% of those succeeded. Improved offers rose by 13.9% on average, or $34,817 a year. The paper separately reports an average gain of $7,377 per attempt [J-02]. These figures do not agree if simply multiplied (48.2% of $34,817 is about $16,800). We could not find the reason, so the model uses the lower figure.

An earlier study used a natural experiment on a platform for engineers. When the salary request box was prefilled with a market median, the gender gap in offers closed, and women did not receive fewer offers [J-03]. This supports anchoring a request to market data.

### Unemployment and scarring

Median unemployment duration in November 2026 was 13.1 weeks for management and professional workers and 38.3 weeks for the information industry [J-22]. These are lengths of spells still in progress, not completed ones. Men displaced in mass layoffs lost on average 1.4 years of earnings in present value when national unemployment was below 6%, and 2.8 years when it was above 8% [J-16]. That result covers men in mass layoffs, so it should not be applied to every job loss.

### Reputation

Hiring new online workers and giving them detailed public reviews improved their later employment [J-20]. Better resume writing, also randomized, raised hires by 8% [J-26]. Both come from online labor markets. We found no comparable trial for salaried developers.

## Contradictory evidence

- **Pushing people to negotiate can backfire.** In a lab study, people already knew when asking would pay, and forcing more negotiation did not help [J-04]. The tech field result points the other way. The difference may be that field subjects underestimated how often asking works.
- **Unemployment stigma is not universal.** One U.S. audit found callbacks fell mostly in the first eight months [J-13]. Another, for experienced college-educated women in administrative jobs, found no relationship [J-14]. A Swedish study found a penalty only for current spells of nine months or more, and none for past spells [J-15].
- **Assistance looks weaker in broad policy reviews.** Over 200 program studies found average short-run effects close to zero, with gains two to three years later [J-11]. The 2.67 odds figure comes from narrower and often smaller interventions [J-10].
- **Private gain is not social gain.** Displacement was worst in weak markets where educated workers compete with each other [J-12]. That may describe junior developers today.
- **Referral advantages may be partly selection.** Raw funnel gaps are huge: 40% against 3% from application to interview [J-27]. With controls, one firm showed only 7.3 points more interviews and 2.4 points more offers [J-28].

## Examples

### The model

**Value of an accepted offer**

`V(employed) = W x g x (1 - tax) x A`

`V(unemployed) = weeks saved x (W / 52) x (1 - tax)`

**Hours per offer, by channel**

`H = (hours to apply + interview rate x interview hours) / (interview rate x offer rate)`

For referrals, the hours to apply are those of a tailored application. Add `hours per ask / chance the ask yields a referral`.

**Value of negotiating one offer**

`N = W x average gain per attempt x (1 - tax) x A - backlash rate x V`

**Return per hour** is `V / H` for channels and `N / negotiation hours` for negotiation. For interview practice it is `rounds x referred offer rate x lift x V / preparation hours`. With the 6% cold offer rate instead, practice returns about $31 per hour, not $82.

A is 2.859: three years, discounted at 5%, following the horizon and rate used in the tech study [J-02]. Tax is 30%, as in that study.

### Inputs

| Input | Low | Base | High | Basis |
|---|---|---|---|---|
| W, annual pay | $82,460 | $135,980 | $214,670 | Sourced: 10th percentile, median, 90th [J-21] |
| g, raise from a move | 1.2% | 5% | 13.9% | Low: switcher gap [J-01]. Base: assumption. High: borrowed from negotiated gains [J-02] |
| Weeks of unemployment saved | 5 | 13.1 | 26 | Base: ongoing median [J-22], generous. Others: assumption |
| Interview rate, quick application | 1.035% | 2.07% | 2.6% | Base and high: vendor [J-29]. Low: half of base, an assumption |
| Interview rate, tailored | 2.07% | 4.23% | 8% | Base: vendor [J-29]. High: assumption within the vendor's range |
| Interview to offer, cold | 3% | 6% | 16% | Base: vendor chart [J-27]. Others: assumption |
| Interview rate, referred | 5.5% | 10.3% | 40% | Base: 3% plus 7.3 points [J-28]. High: raw vendor rate [J-27]. Low: assumption |
| Interview to offer, referred | 10% | 16% | 20% | Base: [J-27]. High: 6% plus 14 points [J-28]. Low: assumption |
| Hours per quick application | 0.25 | 0.15 | 0.10 | Assumption |
| Hours per tailored application | 1.25 | 0.75 | 0.5 | Assumption |
| Hours per referral ask | 1.5 | 1.0 | 0.5 | Assumption |
| Chance an ask yields a referral | 20% | 40% | 70% | Assumption |
| Candidate hours per interviewed application | 8 | 5 | 3 | Assumption |
| Average gain per negotiation attempt | 0.25% | 3.4% | 6.7% | Low: encouragement effect scaled to pay. Base: $7,377 of $217,039. High: 48.2% x 13.9%. All from [J-02] |
| Backlash, losing the offer's value | 3.8% | 1.9% | 0% | Base: reported backlash [J-02], treated as total loss, which is harsh. Others: assumption |
| Negotiation hours | 6 | 3 | 2 | Assumption |
| Lift in offers from interview practice | 0% | 10% | 25% | Assumption. No causal estimate found |
| Preparation hours, spread over rounds | 15 over 1 | 8 over 3 | 5 over 5 | Assumption |

### Results

| Activity | Hours per offer: low, base, high | Employed, base return per hour | Unemployed, base return per hour |
|---|---|---|---|
| Quick cold application | 1,072, 204, 43 | $67 | $118 |
| Tailored cold application (45 minutes) | 2,280, 379, 58 | $36 | $63 |
| Referral-led application | 1,671, 228, 30 | $60 | $105 |
| Interview practice | not applicable | $82 | $144 |
| Negotiation, **only with an offer in hand** | not applicable | $2,998 | $2,933 |

"Low" sets every input to its worst value at once, so it is a stress case. In that case no channel returned more than about $5 an hour. For comparison, an hour of work pays about $46 after tax at base pay.

### Sensitivity

Changing one input at a time, the return on referral-led search for an employed person moves as follows (base $60 per hour).

| Input | Return at low | Return at high |
|---|---|---|
| Raise from a move | $14 | $166 |
| Referred interview rate | $34 | $166 |
| Annual pay | $36 | $94 |
| Chance an ask yields a referral | $36 | $83 |
| Hours per ask | $45 | $89 |
| Referred interview to offer | $37 | $74 |

We also drew all inputs at random 20,000 times, using triangular ranges. This tests the model against our own ranges. It does not give real-world probabilities.

- Negotiation had the highest return per hour in 99.8% of draws.
- Referral-led search beat 45-minute tailoring in 85%.
- Quick applications beat 45-minute tailoring in 96%.
- Referral-led search beat quick applications in only 58%. That is close to a coin flip.

### Where the first 10, 25 and 50 hours should go

| Work | First 10 hours | By 25 hours | By 50 hours |
|---|---|---|---|
| Fix the resume and write 3 to 5 evidence stories | 4 | 4 | 4 |
| Learn market pay, set a target and a walk-away point | 1 | 2 | 4 (including live negotiation) |
| Referral-led applications to real openings | 3 | 9 | 20 |
| Quick, accurate applications to good matches | 2 | 5 | 14 |
| Interview practice, once interviews are likely | 0 | 5 | 8 |

| Plan, base case | Expected offers | Value if employed | Value if unemployed |
|---|---|---|---|
| Mixed plan, 10 hours | 0.03 | $560 | $812 |
| Mixed plan, 25 hours | 0.08 | $1,716 | $2,488 |
| Mixed plan, 50 hours | 0.19 | $4,193 | $6,080 |
| All slow tailoring, no negotiation, 50 hours | 0.13 | $1,796 | $3,165 |
| All quick applications, no negotiation, 50 hours | 0.24 | $3,334 | $5,874 |
| Quick applications plus 4 negotiation hours, 50 hours | 0.23 | $5,094 | $7,387 |

Note the last row. **On paper, quick applications plus negotiation beat our mixed plan.** We still suggest the mix for three reasons, none proven: suitable openings run out, mass applying may produce worse matches, and warm paths leave relationships behind. Anyone with few contacts should lean toward quick, accurate applications.

Fifty hours costs an employed person about $2,288 of after-tax time. Expected offers stay below one in every plan.

## Limitations

- The channel rates come from vendor systems, one with a tech-heavy user base [J-29]. The 3% and 6% cold rates come from the text labels of the vendor's charts. The vendor's main text supports their product: about 2 offers per 1,000 inbound applications [J-27]. Candidate time costs are assumptions.
- One survey implies roughly 4.5 search hours per application for unemployed people, including looking for openings [J-08]. Our time inputs are therefore probably too kind.
- The model values pay only. It omits flexibility, stress, equity risk, benefits, relocation and the chance the new job is worse.
- The unemployed value is an upper-side figure. It ignores benefits and jobs that would have come anyway. It also leaves out long-run scarring.
- Activities are treated as independent. In practice a referral can improve negotiation, and practice can improve every channel.
- Most evidence predates the 2023 to 2026 fall in developer hiring and the spread of AI-written applications.

## Recommendations

1. **Make "attempt a reasoned, market-anchored ask" the default** once a written offer exists. Do not sell coaching as proven to raise attempts.
2. **Measure your own time before choosing between quick and tailored applications.** An earlier version of this report advised a 20-minute cap on tailoring. That advice is withdrawn (see the correction above).
3. **Use break-even tests for unproven work.** Forty hours on a website costs $1,830 at base pay. It must add about 0.13 of an accepted better offer, or 0.7% higher pay for three years. One hour a month of relationship upkeep needs only a 0.2% gain. These are thresholds, not forecasts.
4. **For internal advancement, 10 hours of visible work with one's manager** needs to raise the chance of a 10% raise by only about 1.7 points to pay back.
5. **Record hours in any pilot.** Report offers per hour, not conversion rates alone.
6. **Report gains by whether others lose.** A tool that only moves people up the same queue has private value and little social value.

## Outstanding questions

- What is the pay effect of networking, in dollars? The full text of the main panel study was not retrieved (WI-0051).
- Why does the tech negotiation paper report two different average gains (WI-0052)?
- What share of hours do solo freelancers bill, and what do they spend winning work (WI-0054)? Searches returned vendor blogs without usable methods.
- What is the long-run value of a public reputation for salaried developers? Searches found online-market trials only.
- What do U.S. software developers gain from a voluntary move, net of selection? No occupation-specific causal estimate was found.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| J-01 | Atlanta Fed, wage growth: [switchers](https://fred.stlouisfed.org/data/FRBATLWGT3MMAUMHWGJMJSW), [stayers](https://fred.stlouisfed.org/data/FRBATLWGT3MMAUMHWGJMJST) | Official panel statistics | full-text |
| J-02 | Cullen, Pakzad-Hurson, Perez-Truglia (2025), [Pushing the Envelope](https://doi.org/10.3386/w33903) | Two field experiments | full-text (main sections) |
| J-03 | Roussille (2024), [The Role of the Ask Gap](https://doi.org/10.1093/qje/qjae004) | Platform data, natural experiment | abstract |
| J-04 | Exley, Niederle, Vesterlund (2019), [Knowing When to Ask](https://doi.org/10.1086/704616) | Lab experiment | abstract |
| J-05 | Krueger, Mueller (2010), [Job search and unemployment insurance](https://doi.org/10.1016/j.jpubeco.2009.12.001) | Time diaries, survey regressions | full-text (key sections) |
| J-06 | Krueger, Mueller (2016), [Empirics of Reservation Wages](https://doi.org/10.1257/pol.20140211) | Weekly panel survey | abstract |
| J-07 | Faberman et al. (2022), [Job Search Behavior](https://doi.org/10.3982/ECTA18582) | Survey and model | abstract |
| J-08 | Faberman et al. (2017), [How Do People Find Jobs?](https://libertystreeteconomics.newyorkfed.org/2017/04/how-do-people-find-jobs/) | Survey | full-text |
| J-09 | van Hooft et al. (2021), [Job search and employment success](https://doi.org/10.1037/apl0000675) | Meta-analysis | abstract |
| J-10 | Liu, Huang, Wang (2014), [Job search interventions](https://doi.org/10.1037/a0035923) | Meta-analysis of trials | abstract |
| J-11 | Card, Kluve, Weber (2015), [What Works?](https://doi.org/10.3386/w21431) | Meta-analysis | abstract |
| J-12 | Crépon et al. (2013), [Displacement Effects](https://doi.org/10.1093/qje/qjt001) | Clustered randomized trial | abstract |
| J-13 | Kroft, Lange, Notowidigdo (2013), [Duration Dependence](https://doi.org/10.1093/qje/qjt015) | Audit study | abstract |
| J-14 | Farber, Silverman, von Wachter (2016), [Determinants of Callbacks](https://doi.org/10.1257/aer.p20161010) | Audit study | abstract |
| J-15 | Eriksson, Rooth (2014), [Unemployment as a Sorting Criterion](https://doi.org/10.1257/aer.104.3.1014) | Audit study | abstract |
| J-16 | Davis, von Wachter (2011), [Recessions and the Costs of Job Loss](https://doi.org/10.1353/eca.2011.0016) | Administrative panel | abstract |
| J-17 | Wolff, Moser (2009), [Effects of networking](https://doi.org/10.1037/a0013350) | Three-year panel | abstract |
| J-18 | Cullen, Perez-Truglia (2023), [The Old Boys' Club](https://doi.org/10.1257/aer.20210863) | Natural experiment | abstract |
| J-19 | Bidwell (2011), [Paying More to Get Less](https://doi.org/10.1177/0001839211433562) | Personnel records | abstract |
| J-20 | Pallais (2014), [Inefficient Hiring](https://doi.org/10.1257/aer.104.11.3565) | Field experiment | abstract |
| J-21 | BLS (2026), [Software Developers](https://www.bls.gov/ooh/computer-and-information-technology/software-developers.htm) | Official statistics | full-text |
| J-22 | BLS (2026), [Unemployment duration, Table A-37](https://www.bls.gov/web/empsit/cpseea37.htm) | Official statistics | full-text |
| J-23 | New York Fed (2026), [SCE Labor Market Survey](https://www.newyorkfed.org/microeconomics/sce/labor) | Household survey | full-text (summary page) |
| J-24 | SHRM (2026), [Recruiting benchmarking](https://www.shrm.org/topics-tools/research/recruiting-benchmarking/full-data-brief) | Member survey | full-text |
| J-25 | Rocketlane on [SPI Research 2026 benchmark](https://rocketlane.com/blogs/professional-services-maturity-index-2026) | Firm survey, seen through a vendor | secondary |
| J-26 | Wiles, Munyikwa, Horton (2025), [Algorithmic Writing Assistance](https://doi.org/10.1287/mnsc.2024.04528) | Field experiment | abstract |
| J-27 | Ashby, [Are referred candidates more likely to get hired?](https://www.ashbyhq.com/talent-trends-report/reports/referrals) | Vendor telemetry | full-text; cold rates from chart labels |
| J-28 | Brown, Setren, Topa (2016), [Informal Referrals](https://doi.org/10.1086/682338) | One firm's records | full-text (working paper, key sections) |
| J-29 | Huntr, [Q1 2026 job search trends](https://huntr.co/research/job-search-trends-q1-2026) | Vendor telemetry and survey | full-text |

## Praxis work items

- WI-0011: this research stream.
- WI-0051: extract the networking salary effect.
- WI-0052: resolve the negotiation gain discrepancy.
- WI-0054: find solo consultant win and utilization data (shared with stream I).
