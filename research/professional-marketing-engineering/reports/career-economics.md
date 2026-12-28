# Career economics: the return on professional marketing time

Status: research report, 2026-12-28. Agent: pme-economics. Results corrected in cycle 2, same date.

## Executive summary

This report asks what an hour of professional marketing is worth, and where a person's first 10, 25 and 50 hours should go. It combines published evidence with a simple expected value model. Every model input is sourced or marked as an assumption.

> **Correction, cycle 2, 2026-12-28.** The first version of this report charged nothing for finding a suitable opening. That made quick applications look best. It also used a June 2025 draft of the main negotiation study. Both are fixed. The old dollar rankings, the 20-minute cap on tailoring and the 10, 25 and 50 hour plan are withdrawn. Full results are in the [rebuilt model](../cycle-2/career-economics-model.md). The objections that led to this are R-O04 and R-O05 in the [review](../reviews/adversarial-review.md).

Five points matter most.

1. **Asking for more, once an offer exists, has the best supported evidence.** In an experiment with U.S. tech job seekers, one short encouraging message raised the share who got better pay from 30.0% to 35.7% [J-02]. The average gain was about 1.0 point of pay, and its size is uncertain (p = 0.057).
2. **More search raises the number of offers, not their quality.** Across 378 samples, search intensity predicted interviews and offers but not employment quality [J-09].
3. **Changing jobs pays less extra than folklore says, for now.** Median wage growth was 4.6% for switchers and 3.4% for stayers in November 2026: a 1.2 point gap [J-01]. It was 2.6 points in July 2022.
4. **Whether to send quick or tailored applications is unresolved.** In the model, quick ones win only while finding a role plus filling in its form takes under about 35 minutes. Published time data fall on both sides.
5. **Referral-led search beats cold applications in the base case** once finding a role takes more than about 2 minutes. This applies to people who have contacts to ask.

Networking has a sourced link to pay growth but no return per hour. Websites and content have neither.

## Important findings

| # | Finding | Confidence | Why |
|---|---|---|---|
| 1 | Encouragement to negotiate causes more pay gains: +7.9 points in attempts, +5.7 points in gains [J-02] | Moderate for this tech group, low elsewhere | Randomized and pre-registered, but a working paper with self-reported outcomes and uneven follow-up |
| 2 | Paid negotiation coaching did not raise attempts, even with take-up up 24 points in a high-demand group [R-01] | Moderate | Randomized. From the June 2025 version only. The November 2026 revision moves this result to a separate paper we could not find |
| 3 | Search intensity predicts interviews (.23), offers (.14) and employment status (.19), not job quality [J-09] | Moderate | Large meta-analysis, mostly correlational |
| 4 | Employed searchers are at least three times as effective as unemployed ones, and get better offers [J-07] | Moderate to high | Representative survey, but the groups differ |
| 5 | Search programs help when they combine skills with motivation. Odds of a job were 2.67 times higher [J-10] | Moderate | 47 experiments and quasi-experiments. Odds are not probabilities |
| 6 | Some of that gain is taken from other job seekers [J-12] | Moderate to high | Randomized across 235 French labor markets |
| 7 | Long current unemployment can hurt callbacks, but studies conflict [J-13, J-14, J-15] | Moderate | Three audit studies, different groups and results |
| 8 | Keeping up contacts inside one's employer goes with faster pay growth: about 2.1% a year between typical and one standard deviation higher networkers [J-17] | Moderate for the link, low for cause | Panel of 235 German employees. Hours were not measured |
| 9 | Face time with one's own manager raises promotion rates [J-18] | Moderate | Natural experiment in one financial firm |
| 10 | Public evidence of past work improves later employment for new online workers [J-20] | High in that market, low for salaried developers | Field experiment, 952 workers hired |

## Practical implications

**Ask when an offer arrives.** Offers are uncommon for most people: in November 2026 the average expected chance of getting one within four months was 18.7% [J-23]. So prepare lightly in advance and do the real work once an offer is close. The decision to ask matters more than polished technique. Workers expected that asking would add about 6.5 points to the risk of losing the offer. Encouraged people accepted offers as often as others, but the true risk is unknown [J-02].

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

In the tech study, 53% of control subjects with an offer tried to negotiate, and 42% of those got more. Improved offers rose by 13% on average, or $32,170 a year [J-02]. These people chose to try, so this is not what a randomly chosen person would gain. The effect of encouragement sat in people who had underestimated how common and successful negotiation is.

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

The formulas, every input with its low, base and high value, and the source of each are in `scripts/pme/economics.mjs`. Tests confirm that the code returns the first version's figures when discovery time is zero.

Return per hour for an employed person at median developer pay. An hour of work pays about $46 after tax.

| Minutes to find one role | Quick application | Tailored application | Referral-led, role found for every ask |
|---|---|---|---|
| 0 (first version) | $67 | $36 | $60 |
| 20 | $29 | $27 | $49 |
| 60 | $13 | $18 | $36 |

Two estimates from published surveys put discovery time at about 7 and 61 to 68 minutes [J-07, J-30]. Neither comes from developers.

### Negotiation, with an offer in hand

| Comparison | Base value over three years |
|---|---|
| Trying against never trying | about $14,700, possibly too high because 13% of offers improved without asking |
| Being encouraged against not | about $1,600 |

The range for encouragement runs from $0 to $8,600. Neither figure should be ranked against search channels, which must first produce an offer.

### Where the first hours should go

The first version gave a plan for 10, 25 and 50 hours. The rebuilt model does not support it, because the order of quick and tailored applications is unknown. In every base case, 50 hours of search yields fewer than one expected offer.

## Limitations

- The channel rates come from vendor systems, one with a tech-heavy user base [J-29]. The 3% and 6% cold rates come from the text labels of the vendor's charts. The vendor's main text supports their product: about 2 offers per 1,000 inbound applications [J-27]. Candidate time costs are assumptions.
- National survey data imply about 4 hours of all search activity per application [J-07]. Our time inputs may still be too kind.
- The model values pay only. It omits flexibility, stress, equity risk, benefits, relocation and the chance the new job is worse.
- The unemployed value is an upper-side figure. It ignores benefits and jobs that would have come anyway. It also leaves out long-run scarring.
- Activities are treated as independent. In practice a referral can improve negotiation, and practice can improve every channel.
- Most evidence predates the 2023 to 2026 fall in developer hiring and the spread of AI-written applications.

## Recommendations

1. **Make "attempt a reasoned, market-anchored ask" the default** once a written offer exists. Do not sell coaching as proven to raise attempts.
2. **Measure your own time before choosing between quick and tailored applications.** Tailoring wins when finding time plus form time exceeds tailoring time divided by the extra interview rate (as a share). At a doubled interview rate, that is simply your tailoring time.
3. **Use break-even tests for unproven work.** Forty hours on a website costs $1,830 at base pay. It must add about 0.13 of an accepted better offer, or 0.7% higher pay for three years. One hour a month of relationship upkeep needs only a 0.2% gain. These are thresholds, not forecasts.
4. **For internal advancement, 10 hours of visible work with one's manager** needs to raise the chance of a 10% raise by only about 1.7 points to pay back.
5. **Record hours in any pilot.** Report offers per hour, not conversion rates alone.
6. **Report gains by whether others lose.** A tool that only moves people up the same queue has private value and little social value.

## Outstanding questions

- How long does it take a developer to find and screen one suitable role? No direct measurement was found.
- How many hours does effective networking take? The main panel study did not record them (WI-0051).
- What share of hours do solo freelancers bill, and what do they spend winning work (WI-0054)? Searches returned vendor blogs without usable methods.
- What is the long-run value of a public reputation for salaried developers? Searches found online-market trials only.
- What do U.S. software developers gain from a voluntary move, net of selection? No occupation-specific causal estimate was found.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| J-01 | Atlanta Fed, wage growth: [switchers](https://fred.stlouisfed.org/data/FRBATLWGT3MMAUMHWGJMJSW), [stayers](https://fred.stlouisfed.org/data/FRBATLWGT3MMAUMHWGJMJST) | Official panel statistics | full-text |
| J-02 | Cullen, Pakzad-Hurson, Perez-Truglia (revised November 2026), [Pushing the Envelope](https://zoecullen.com/assets/docs/Negotiations_WP.pdf) | Field experiment | full-text (main text) |
| J-03 | Roussille (2024), [The Role of the Ask Gap](https://doi.org/10.1093/qje/qjae004) | Platform data, natural experiment | abstract |
| J-04 | Exley, Niederle, Vesterlund (2019), [Knowing When to Ask](https://doi.org/10.1086/704616) | Lab experiment | abstract |
| J-05 | Krueger, Mueller (2010), [Job search and unemployment insurance](https://doi.org/10.1016/j.jpubeco.2009.12.001) | Time diaries, survey regressions | full-text (key sections) |
| J-06 | Krueger, Mueller (2016), [Empirics of Reservation Wages](https://doi.org/10.1257/pol.20140211) | Weekly panel survey | abstract |
| J-07 | Faberman et al. (2022), [Job Search Behavior](https://doi.org/10.3982/ECTA18582) | Survey and model | full-text (key sections of the 2017 version) |
| J-08 | Faberman et al. (2017), [How Do People Find Jobs?](https://libertystreeteconomics.newyorkfed.org/2017/04/how-do-people-find-jobs/) | Survey | full-text |
| J-09 | van Hooft et al. (2021), [Job search and employment success](https://doi.org/10.1037/apl0000675) | Meta-analysis | abstract |
| J-10 | Liu, Huang, Wang (2014), [Job search interventions](https://doi.org/10.1037/a0035923) | Meta-analysis of trials | abstract |
| J-11 | Card, Kluve, Weber (2015), [What Works?](https://doi.org/10.3386/w21431) | Meta-analysis | abstract |
| J-12 | Crépon et al. (2013), [Displacement Effects](https://doi.org/10.1093/qje/qjt001) | Clustered randomized trial | abstract |
| J-13 | Kroft, Lange, Notowidigdo (2013), [Duration Dependence](https://doi.org/10.1093/qje/qjt015) | Audit study | abstract |
| J-14 | Farber, Silverman, von Wachter (2016), [Determinants of Callbacks](https://doi.org/10.1257/aer.p20161010) | Audit study | abstract |
| J-15 | Eriksson, Rooth (2014), [Unemployment as a Sorting Criterion](https://doi.org/10.1257/aer.104.3.1014) | Audit study | abstract |
| J-16 | Davis, von Wachter (2011), [Recessions and the Costs of Job Loss](https://doi.org/10.1353/eca.2011.0016) | Administrative panel | abstract |
| J-17 | Wolff, Moser (2009), [Effects of networking](https://doi.org/10.1037/a0013350) | Longitudinal survey | full-text (author version) |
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
| J-30 | Krueger, Mueller (2011), [Job Search, Emotional Well-Being, and Job Finding](https://doi.org/10.1353/eca.2011.0001) | Weekly panel survey | full-text (key sections) |
| R-01 | Same study as J-02, [June 2025 version](https://marketing.wharton.upenn.edu/wp-content/uploads/2025/10/Negotiations_WP.pdf), used only for the coaching result | Field experiment | full-text (relevant sections) |

## Praxis work items

- WI-0011: this research stream.
- WI-0051: extract the networking salary effect.
- WI-0052: resolve the negotiation gain discrepancy.
- WI-0069: rebuild the model with discovery time.
- WI-0054: find solo consultant win and utilization data (shared with stream I).
