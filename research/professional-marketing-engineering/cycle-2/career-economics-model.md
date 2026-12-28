# Career economics model, rebuilt with discovery time

Status: research report, 2026-12-28. Agent: pme-economics. Cycle 2. Code: `scripts/pme/economics.mjs`, tests in `scripts/pme/economics.test.mjs`.

## Short answer

- **Quick against tailored applications: unresolved.** Quick ones win only while finding a role plus filling in its form takes under about 35 minutes. Published time data fall on both sides of that line.
- **Referral-led search beats both cold styles in the base case** once finding a role takes more than about 2 minutes. This holds only for people who have contacts to ask, and it leans on referral rates that partly reflect who gets referred.
- **Below one expected offer per 50 hours** in every base case, for every channel and discovery time tested.
- **The negotiation study is now settled on one set of figures.** We read the November 2026 revision. Encouragement raised pay gains from 30.0% to 35.7% of offer holders [J-02].
- **Trying to negotiate and being told to negotiate are different values:** about $14,700 and $1,600 over three years in our base case. Neither belongs in a ranking with search channels.
- **Networking has a sourced link to pay growth, but no return per hour.** The study did not measure hours [J-17].

## WI-0069: the model with discovery time

### What we asked

The first model charged nothing for finding and screening a role. A reviewer showed that this decided the ranking (R-O04). We added discovery time, split form time from tailoring time, and looked for measured hours. With discovery at zero, the new code returns the published cycle 1 figures. One was off by a dollar from rounding ($117, not $118).

### What the time evidence says

| Source | Population | Measured or reported |
|---|---|---|
| Survey of benefit recipients [J-30] | 6,025 unemployed people, New Jersey, 2009 to 2010 | Of 97.6 minutes a day: looking at ads 26.6, sending applications 23.0, answering ads 13.4 |
| National survey [J-07] | 508 employed people looking for work and 163 unemployed, 2013 to 2015 | 4.35 hours a week, 4.63 applications in four weeks. Unemployed: 8.46 hours, 8.14 applications |
| Timed forms [J-31] | One writer, 46 large U.S. employers | 31 minutes per form, 21 at the fastest |
| Job board logs [J-33] | Over 120,000 applicants per experiment, mostly outside the U.S. | Median of 2 applications and 6 to 7 detailed vacancy views |

We found **no direct measurement of discovery time per application**. Two rough estimates come from combining these sources:

- **Upper: about 61 to 68 minutes.** The national survey implies 3.8 to 4.2 hours of all search activity per application. The New Jersey survey gives 27% of search time to looking at ads. The product mixes two samples.
- **Lower: about 7 minutes.** The New Jersey ratio of looking to applying is 0.73. Applied to our 9-minute quick form, that gives 7 minutes.

Both predate one-click forms and AI tools. The base value of 20 minutes is our assumption, near the geometric midpoint. **It is not a finding.** Read the ranges.

### Results by discovery time

After-tax return per hour for an employed person at median developer pay, in dollars. An hour of work pays about $46 after tax.

| Minutes to find one role | Quick | Tailored | Referral, role found once | Referral, role found for every ask |
|---|---|---|---|---|
| 0 (cycle 1) | 67 | 36 | 60 | 60 |
| 10 | 40 | 31 | 57 | 54 |
| 20 | 29 | 27 | 55 | 49 |
| 30 | 22 | 24 | 53 | 45 |
| 60 | 13 | 18 | 47 | 36 |

The last column is new. If 40% of asks work, a person must find 2.5 roles per referral.

### Ranges over which each ranking holds

| Comparison | Base case | Range of the switch point when one input changes |
|---|---|---|
| Quick against tailored | Quick leads below 26 minutes, tailored above | 3 to 49 minutes. With no tailoring effect, quick always leads |
| Quick against referral, role found once | Quick leads below 2 minutes | 0 to 38 minutes |
| Quick against referral, role found per ask | Quick leads below 2 minutes | 0 to 61 minutes |
| Tailored against referral, either version | Referral always leads | Tailored leads up to 60 minutes, or at all times in the per-ask version, if cold interviews convert at 16%. A weak referral interview rate (5.5%) lets it lead up to 5 or 12 minutes |

**A simple rule explains the first row.** Tailoring wins when:

`minutes to find the role + minutes on the form > tailoring minutes / (interview uplift - 1)`

Here uplift is the tailored interview rate divided by the quick rate. Offer rates and interview hours cancel out. With 36 minutes of tailoring and the vendor's 2.04 times uplift [J-29], the line is 35 minutes. With the same vendor's earlier 1.6 times, it is 60 minutes. With 10 minutes of tailoring at 2.04 times, it is about 10. If the form alone takes 31 minutes [J-31], only 3 minutes of searching tips the balance.

The uplift itself is weak evidence. Users chose when to tailor, so it is not a causal effect.

**When good openings run out, a different question matters.** Is it worth tailoring a role already found? In the base case each extra hour returns about $25 to an employed person and $44 to an unemployed one. Discovery time does not affect this figure. It moves widely with the raise and conversion rates assumed.

### One-way sensitivity

Return per hour for an employed person, at 20 minutes of discovery. Each row changes one input to its unfavorable and favorable value. The code prints the smaller effects too.

| Input | Quick (base $29) | Tailored (base $27) | Referral, per ask (base $49) |
|---|---|---|---|
| Raise from a move: 1.2%, 12.7% | 7 to 74 | 6 to 68 | 12 to 124 |
| Interview to offer rate | 14 to 77 | 13 to 71 | 31 to 61 |
| Interview rate | 16 to 35 | 14 to 44 | 28 to 143 |
| **Discovery: 68, 7 minutes** | 12 to 46 | 17 to 32 | 34 to 56 |
| **Form time: 31, 6 minutes** | 18 to 32 | 21 to 28 | 45 to 49 |
| Chance an ask works: 20%, 70% | none | none | 28 to 71 |

The raise from a move matters most, and its base value of 5% is still a guess.

In 20,000 random draws at 20 minutes, referral-led search (per ask) beat quick applications in 93% and tailored ones in 89%. Quick beat tailored in 35%, down from 83% with discovery at zero. These shares test our own ranges. They are not real-world probabilities.

### Negotiation, in both framings

These values apply only to a person who holds an offer. We give no return per hour, because the hours are a guess.

| Framing | Low | Base | High | Basis |
|---|---|---|---|---|
| Trying against never trying, value over three years | about $0 | $14,700 | $54,600 | 42% of attempts succeed, average gain 13% [J-02] |
| Being encouraged against not, per offer holder | $0 | $1,600 | $8,600 | Measured gain of 1.0 point of pay, counted for the 59% who accepted an offer [J-02] |

The encouraged figure replaces the reviewer's rough $660, which used the older paper. Counting the gain for every offer holder gives $2,700. The interval around the 1.0 point just touches zero (p = 0.057), so the size is uncertain. "Trying" compares people who chose to try. It is not a clean causal estimate. It also assumes no gain without trying, but 13% of offers improved with no reported attempt [J-02], so the figure may be too high.

### Robust and not robust

| Conclusion | Verdict |
|---|---|
| Quick beats tailored per hour, or the reverse | **Unresolved** |
| Referral-led search beats cold search, for people with willing contacts | **Fairly robust to time inputs.** Not robust if cold interviews convert as well as referred ones |
| Search time costs an employed person more than it returns | **Unresolved.** It turns on the size of the raise |
| Fewer than one expected offer in 50 hours | **Robust in the base case**, not in the most favorable case (32 to 69 hours per offer) |
| Asking for more once an offer exists has positive average value | **Fairly robust in direction, uncertain in size** |
| Negotiation outranks search channels | **Withdrawn.** It is conditional on an offer |
| The cycle 1 plan for 10, 25 and 50 hours | **Not supported.** It also included an 8% resume lift missing from its input table |

### What we could not find

We searched for application length data, clickstream studies, developer job search time surveys and time diaries. Employer-side benchmarks appeared only through blogs quoting vendor reports, with averages from 5 to 50 minutes, so we did not use them. A 2026 job seeker survey page refused access. No source times screening, tailoring or referral requests for software developers.

## WI-0052: the negotiation study

**Asked:** which figures are right? **Found:** the November 2026 revision, on an author's own page. NBER and SSRN refused downloads. Main text and tables were read, not the supplements.

| Measure, tech job seekers with an offer | June 2025 version | November 2026 revision |
|---|---|---|
| Attempted, control to encouraged | 53.7% to 61.0% | **53.3% to 61.2%** (p = 0.005) |
| Pay gain, control to encouraged | 30.3% to 36.8% in text, 36.0% in figure | **30.0% to 35.7%** (p = 0.029) |
| Average gain in pay | not used | **+1.0 point** from 4.0% (p = 0.057); about $1,700 (p = 0.234) |
| Control attempts that succeeded | 48.2% | **42%** |
| Average size of an improved offer | 13.9%, $34,817 | **13%, $32,170** |
| Reported backlash | 1.9% | **Not given in the main text** |

Confidence: **moderate** for the direction. It was randomized and pre-registered, with 2,399 people. Follow-up differed by group: 66.6% against 59.7%. The sample earned about $216,000 on average, so other groups may differ.

- **The effect sits in people who underestimated negotiation.** Pay gains rose 7.4 points for them and 0.1 for others. The gap between the groups was not itself significant.
- **Encouraged people accepted offers as often as others.** That is mild evidence against serious harm. Workers expected trying to add 6.5 points to the risk of losing an offer.
- **The coaching result has moved to a separate paper**, which we could not find. The revision says only that 3.0% of those offered the discount signed up. The claim that coaching does not raise attempts rests on the 2025 version alone [R-01].

## WI-0051: networking and pay

**Asked:** what is the size of the effect? **Found:** the authors' version of the 2009 paper on a university server.

- The study followed German employees, with 235 in the pay models and salary for 2000 to 2003 [J-17].
- **Only keeping up contacts inside one's own employer predicted pay growth.** One extra point on a 4-point scale went with 0.045 log points (about 4.6%) faster growth a year. The standard error was 0.017. A typical difference between people (one standard deviation, 0.46 points) is about 2.1% a year.
- Keeping up outside contacts went with higher pay at a point in time, not with faster growth.
- A 2026 follow-up on the same sample found the internal link for men and an external link for women [J-32]. We read only its abstract, because the publisher and two repositories refused access.

**In dollars:** if the typical difference held at median U.S. developer pay, it would be worth about $5,500 after tax over three years, with an interval of about $1,400 to $9,800. That would repay up to about 121 hours, or 40 a year. This is a break-even limit, not a return. The study did not record hours, and the authors say cause is not proven. Confidence: **moderate** for the link in this sample, **low** for developers or for effort.

**Verdict:** the size is sourced. The return per hour is confirmed unquantifiable from published evidence we could reach.

## What this changes

| Hypothesis | Suggested change |
|---|---|
| HY-PME-2026-0013, long tailoring lowers results per hour | Stay **low**. Restate as conditional: true only below the threshold in the rule above |
| HY-PME-2026-0016, working at relationships | Stay **low**. The one pay growth link is for internal contacts, differs by gender, and is not causal |

Sentences now wrong or improvable:

- `reports/career-economics.md`: corrected in this cycle.
- `reports/sales-pipelines.md`: "48.2% of control subjects who tried got an improvement [I-20]" is now 42%.
- `open-questions.md`: "The November 2026 revision of the negotiation study [J-02] (WI-0052)" and "The current model is broken on this point" are both closed.
- `deliverables/developer-marketing-handbook.md`: the tailoring advice is still right and could add the rule above.

## Limitations

- Every channel rate still comes from vendor systems or one firm. Vendor tailoring rates are not causal.
- Discovery time is inferred from old surveys of general job seekers, not developers.
- One rate per channel hides fit. A person who screens harder may spend more time and convert better. The model treats these as separate.
- The model values pay only and assumes openings do not run out.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| J-02 | Cullen, Pakzad-Hurson, Perez-Truglia, [Pushing the Envelope](https://zoecullen.com/assets/docs/Negotiations_WP.pdf), revised November 2026 | Field experiment and survey | full-text (main text) |
| J-07 | Faberman et al., [Job Search Behavior](https://doi.org/10.3982/ECTA18582); hours from the [2017 paper](https://business.columbia.edu/sites/default/files-efs/pubfiles/20320/FMST_WP.pdf) | Representative survey | full-text (key sections) |
| J-17 | Wolff, Moser (2009), [Effects of networking](https://laser.uni-erlangen.de/papers/paper/72.pdf) | Longitudinal survey | full-text (author version) |
| J-29 | Huntr, [Q1 2026 job search trends](https://huntr.co/research/job-search-trends-q1-2026) | Vendor telemetry | full-text |
| J-30 | Krueger, Mueller (2011), [Job Search, Emotional Well-Being, and Job Finding](https://doi.org/10.1353/eca.2011.0001) | Weekly panel survey, about 10% response | full-text (key sections) |
| J-31 | Zippia, [51 hours filling out applications](https://www.zippia.com/advice/job-hunters-51-hours-applying/) | One person's timed forms | full-text |
| J-32 | Wolff, Moser (2026), [Differential returns from networking](https://doi.org/10.1111/joop.70090) | Eight-year panel | abstract |
| J-33 | Fradkin, Bhole, Horton (2026), [Competition Avoidance vs. Herding](https://doi.org/10.1287/mnsc.2023.02483) | Platform logs from experiments | full-text (key tables) |
| R-01 | Same study as J-02, [June 2025 version](https://marketing.wharton.upenn.edu/wp-content/uploads/2025/10/Negotiations_WP.pdf), old figures | Field experiment | read in cycle 1 |

Other rates and pay inputs are listed with their keys in the code and in [the cycle 1 report](../reports/career-economics.md).

## Praxis work items

- WI-0069: **done.** Rankings are reported with the discovery times over which they hold. Measured time by step for developers does not exist in what we could reach.
- WI-0052: **done.** The November 2026 figures replace the older set.
- WI-0051: **done.** Effect size sourced; return per hour confirmed unquantifiable.
