# How software developers actually get jobs, promotions and other opportunities

Status: research report, 2026-12-28. Agent: pme-developer.

## Executive summary

There is no single best channel for developers. The answer depends on career stage.

- **Marketing help can work, and we have randomized evidence.** Two trials in Poland raised technology employment among women by 15 points (mentoring) and 11 points (structured work samples) after a year [A-01]. This is the strongest evidence in this stream that a marketing-type intervention changes real outcomes.
- **The two interventions helped opposite groups.** Work samples helped people with under five years of professional experience and did about nothing for the rest. Mentoring did the reverse [A-01]. Portfolio advice given to everyone is probably wrong.
- **Online applications are low yield but not dead.** Company marketing and job boards supply about 78% of engineering applications and 53% of engineering hires in one vendor's data. Referrals supply about 2% of applications and 19% of hires [A-14].
- **Making real work visible matters more than activity.** When GitHub let users show private work counts, productive developers moved to large firms more often [A-02]. The study predates AI coding tools, and newer work suggests plain coding is losing value as a signal [A-06].
- **The junior market is the hardest part.** In early 2026 only 4.5% of US software postings on Indeed were entry-level [A-18]. Better marketing cannot fix a shortage of openings. How much AI caused is disputed.
- **Several popular tactics have no outcome evidence that we could find.** These include blogging, conference speaking and promotion packets.

## Important findings

### 1. Work samples and introductions raise employment, for different people

**Confidence: moderate.** Two randomized trials, but small, in one country, with women changing into technology in 2021 to 2023.

| Program | Control group in tech after 12 months | Effect | Under 5 years of experience | Over 5 years |
|---|---|---|---|---|
| Work samples: six assignments set by industry | 27% | +11 points (SE 4.8) | +28 points | about 0 |
| Mentoring: introductions and network help | 46% | +15 points (SE 5.7) | about 0 | +20 points |

Source: [A-01]. "Experience" means total professional experience, not years of coding. The subgroup estimates have wide error. Tech jobs included design and project roles. Work samples cost the provider about $15 a person; the time cost to participants was not found. Also, 22% of those admitted submitted nothing and still count in the result.

The assignments were designed with employers. That is different from a hobby project chosen alone. The finding does not show that any portfolio site works.

### 2. Referrals have the best yield, but applications still fill about half of roles

**Confidence: moderate.** Two vendors agree on the pattern. Neither can show cause, because referred people are preselected.

| Engineering channel | Share of applications | Share of hires |
|---|---|---|
| Direct sourcing (recruiter makes contact) | about 4% | 17.2% |
| Employee referral | about 2% | 18.7% |
| Company marketing and careers pages | about 38% | 31.6% |
| Job boards | about 40% | 21.9% |

Source: Gem customers, 2025 [A-14]. The engineering application-to-hire rate was 0.2%. That is an average over all applicants, including poor matches. It is not one person's odds.

Ashby data agree. Inbound was 43% to 52% of all hires, and tech roles used recruiter sourcing more than business roles did (24% against 18%) [A-12]. Across all jobs, 40% of referred candidates reached an interview, and 16% of those reached an offer. Offers per 1,000 inbound applications fell from 7 to 2 [A-13].

An older worker-side view came from 23,737 developers in 2017. Friends, family or former colleagues led to 26.8% of current jobs. Contact from inside the company led to 17.9%, and external recruiters to 13.4% [A-11]. So **about 58% of those jobs began with a person, not a listing** (our sum). The share was 46% for recent hires with under two years of paid coding and 68% for those with ten or more; most of the growth came from recruiters and company contact. JetBrains surveys from 2022 and 2023 show the same direction [P-28]. See [the cycle 2 analysis](../cycle-2/developer-base-rates.md).

Academic data from nine firms, some in high-tech, show referred applicants were more likely to be hired even with similar skill characteristics [A-15]. The referral gives access and trust, not only information about skill.

### 3. Visible real work changes careers; raw activity probably does not

**Confidence: moderate for 2016 conditions, low for today.**

- A 2016 GitHub change let users show how much private work they did. A one standard deviation higher level led to a 5.2% relative rise in moves to large firms. Gains were larger for people with less experience, less schooling or non-elite degrees [A-02]. Note what this tests: showing work **already done for an employer**, at no cost. It does not test starting side projects.
- Rank earned from peers in Apache projects went with up to 18% higher wages. The same team's early report found no wage gain from contribution volume alone [A-04]. Being selected by credible peers is the signal.
- Developers clearly believe in signaling. They add open source work while job hunting [A-03]. They cut reputation-earning Stack Overflow activity by 23.7% after landing a job [A-07]. **This shows motive, not results.** It is often quoted as proof that such work pays.
- After GitHub Copilot launched, junior movers with more innovative projects moved up. Those who mainly coded moved down. Seniors showed no effect, and nor did moves inside a firm [A-06]. This is one unreviewed paper.

### 4. Listed skills get you found, brand names get you picked

**Confidence: moderate.** Recruiters searching a platform respond strongly to self-reported skills. Women with real experience in a language were 11.07% less likely than men to list it [A-08]. That is a cheap error to fix.

When recruiters read engineers' resumes, they were right about interview ability 55% of the time. The median review took 31 seconds. They said they rejected people for missing skills. The best predictor of rejection was having no well-known employer [A-09]. The publisher sells an alternative, so treat this as moderate evidence at best.

In a hiring experiment with 1,725 recruiters, listing AI skills raised the chance of a software candidate being chosen from the 50% baseline to between about 60% and 71%, depending on the type of proof [A-21]. These were fictional candidates. Only claim skills you can show.

### 5. Entry-level openings are scarce, and the cause is contested

**Confidence: high that the market is tight, low on how much AI caused it.**

- Indeed: 4.5% of software postings were entry-level and 69.3% senior in early 2026 [A-18]. Postings rose almost 15% from February 2025 but stayed about 27.5% below the pre-pandemic level. Senior roles were 71% of the recent rise [A-19].
- Payroll data: workers aged 22 to 25 in AI-exposed jobs were 19% below the path of less-exposed peers by June 2026, mainly because fewer were hired [A-16]. This group is wider than developers.
- Against a simple AI story: the junior gap in postings opened in 2021 to 2022, before ChatGPT [A-33]. A four-country check also dates the slide in software postings to before its launch [A-17].

### 6. Promotion runs on ratings, sponsors and feedback, not public marketing

**Confidence: moderate on mechanism, low on what an engineer should do.**

- At an IT services firm, women gained less promotion benefit than men from better performance and more from training [A-23].
- In retail, ratings of "potential" explained about half of the gender promotion gap, though women performed better [A-24]. Doing good work is not enough if the person rating you misjudges your future. Transfer to software is our inference.
- Engineers near teammates got 18.3% more code feedback, mainly helping newer staff. Experienced engineers wrote less code as a result [A-22].
- The Copilot-era study found that public signals affected outside moves only. Current employers already know the work [A-06]. The GitHub study adds a twist: large firms promoted productive staff more once outsiders could see them [A-02].

We found no trial of promotion packets, brag documents or sponsorship among engineers.

### 7. Freelancing favors specialists, and easy platform work shrank

**Confidence: moderate on platforms, low on how independent clients are won.** Posts for automation-prone writing and coding work fell 21% within eight months of ChatGPT. What remained was harder, better paid and more contested [A-28]. Machine learning work grew 24%, while demand for novices fell [A-29]. In German-speaking countries, IT freelancers reported about 103 euros an hour in 2026. Developers reported 91 and management and IT consultants 121 [A-30]. These are stated rates, not income after idle time.

### 8. Blogging and speaking are plausible but unproven

**Confidence: low.** We searched for outcome studies and found motives and opinions. Bloggers named personal branding as a goal, but many saw little carryover inside companies [A-35]. Of 332 open source developers, 30% rated events of high value for finding jobs, and 40% saw slight or no value [A-31].

## Practical implications

### Best channel by career stage

"Evidence" rates how well the channel choice is supported for that stage.

| Stage | Likely best channel | Evidence | What to avoid |
|---|---|---|---|
| Junior, no paid experience | Employer-designed work samples, internships, campus routes, and direct contact with teams that hire juniors | Moderate for work samples [A-01]; low for the rest [A-20] | Mass applications alone; piles of similar tutorial projects; star counts |
| Mid-level | Recruiter search visibility, former colleagues, selective applications | Moderate [A-08] [A-11] [A-14] | Leaving real skills off a profile; asking strangers for referrals [A-10] |
| Senior and staff | Warm referrals and recruiter contact, backed by brief evidence of outcomes | Moderate [A-01] [A-14] | Large side projects built only for hiring |
| Architect | Former colleagues and clients, plus specific decision case studies | Low, inferred: no architect data found | Certificates or diagrams with no result attached |
| Engineering manager | Network and recruiter contact; evidence of team results | Low, inferred: no manager data found | Leading with GitHub activity |
| Executive | Search firms, sourcing and trusted introductions | Low to moderate: about 35% of executive hires were inbound, below other roles [A-12] | Relying on applications |
| Career changer | Start from the old industry or employer. Under five years of total experience: work samples. Over five years: mentors and introductions | Moderate, from subgroups [A-01] | Paying for a bootcamp on headline placement claims |
| Returner or older developer | Former colleagues; current skills, including AI | Low for any resume date format: an early gain did not hold in a stricter recheck [A-25] [R-02]; moderate for AI skills [A-21]; low for returnships [A-34] | Long gap explanations; assuming age bias is imaginary |
| Freelancer or consultant | Past clients and colleagues, with a specialty | Low on channel; moderate on specialty [A-28] [A-29] | Commodity platform work and competing on price |
| Seeking promotion | Agreed criteria, visible outcomes, a sponsor in the rating room | Low for tactics; moderate for the role of ratings [A-23] [A-24] | Expecting a public following to count inside |

### For the methodology

1. **Diagnose first.** Is the limit openings, access, evidence or interview skill? Each needs a different fix.
2. **Split by experience before prescribing.** Under five years, build evidence. Over five years, open doors.
3. **Do the free fixes first.** Complete the skills list. Put recognized employers and results where a 31-second reader sees them.
4. **Prefer proof others have checked.** Reviewed contributions, references and accepted work beat commit counts.
5. **Tell juniors the truth about the market.** Widen the search to nearby roles and sectors, and set time limits.

## Supporting evidence

- **Randomized:** the Polish trials [A-01]; the UK resume-format field experiment, where listing years worked in place of dates raised positive feedback by about 8% [A-25], a gain that is no longer significant when only interviews and offers count [R-02]; the recruiter choice experiment [A-21].
- **Natural experiment or comparable design:** GitHub visibility [A-02]; job-search signaling [A-03]; Copilot launch [A-06]; proximity [A-22]; freelance demand [A-28] [A-29].
- **Large descriptive data:** payroll [A-16]; postings [A-18] [A-19] [A-33]; hiring systems [A-12] [A-13] [A-14].
- **Qualitative:** seven employers and six job seekers explained how they read GitHub. They trusted contributions accepted by high-status projects, though these were hard to check. They did not trust watcher or fork counts [A-05].

## Contradictory evidence

- **Stated against observed.** Engineering leaders ranked side projects (38%) above school prestige (17%) [A-20]. In a resume study, brand names drove choices more than recruiters admitted [A-09]. The groups differ (engineering leaders and recruiters), so both may be true at different steps.
- **Do listed skills matter?** One study says yes for recruiter search [A-08]. The authors of another argue that new skills will not improve marketability [A-09]. A likely answer: skills decide who appears in a search, and brand decides who gets picked from a pile.
- **Are applications a waste?** Interviewing.io tells people to stop applying online [A-09]. Its own later survey of about 500 users still ranked applying as net effective, above cold outreach to hiring managers [A-10]. Vendor data put half of engineering hires there [A-14].
- **GitHub signaling size.** The job-search effect is about 16% in one version and 12% in another [A-03].
- **AI and juniors.** Payroll data show a widening gap [A-16]. Postings data place its start before ChatGPT [A-33] [A-17].
- **Bootcamps.** One school's in-field rate at 180 days reportedly fell to 43.6% for 2023 graduates, from roughly 80% for early 2022. Its headline 70.1% is a one-year figure [A-27]. We saw this second-hand. UK research found that gains went mostly to people who were already advantaged [A-26].

## Examples

- **Cheap work samples.** Participants completed six assignments over about twelve weeks, such as a React application, and cited them in applications [A-01]. The useful parts to copy are employer-set tasks, deadlines and peers.
- **Speaking without offers.** One mobile developer gave eight conference talks in two years and wrote about ten posts. He got no job offers or speaking invitations. He did meet people whose referrals sped him into interviews [A-32]. The value was in the contacts, not the fame. This is one account.
- **Same number, different clock.** The bootcamp above shows why every placement rate needs a time window and a denominator [A-27].

## Limitations

- The best trials cover women in Poland, before the present junior market. Applying them to all developers is a guess.
- Vendor data come from customers of hiring software, who skew toward tech and growth firms. Channel labels are crude: someone who met a manager and then applied online may count as inbound.
- Most public GitHub evidence predates capable AI coding tools.
- We found no direct data on architects, and almost none on engineering managers or executives. Those table rows are reasoning.
- Sources marked "abstract" were not read in full. For long papers marked "full-text", we opened the full document and read the abstract, introduction and the sections behind each cited figure, not every appendix.
- Sources are mostly from the US and Europe. We did not search in other languages.
- Our searches for speaking, blogging, promotion packets, returnship outcomes and age audits of developers used the open web and OpenAlex. Absence here does not prove that no study exists.

## Recommendations

1. **Make career stage a required input.** Do not offer one portfolio-first plan. Revisit if a larger trial finds no difference by experience.
2. **Test two arms in the pilot:** employer-set work samples and warm introductions, randomized within experience bands. Use interviews and offers as outcomes, not profile views.
3. **Ship a free skills and results audit first.** It costs little and does not depend on the harder claims.
4. **Treat public code as supporting evidence.** Add a short note on the problem, choices, review and AI use. This format is a proposal, not a proven method.
5. **Label blogging and speaking as optional.** Choose them for learning or contacts. Set a review date.
6. **Keep promotion separate from job search.** It has a different audience, and public signals seem to matter little inside.
7. **Do not quote behavior as proof.** "Developers contribute when job hunting" does not mean contributing gets jobs.

## Outstanding questions

- Do employer-set work samples still work for juniors after 2023, and for men? (WI-0020)
- How do hiring managers now read public code that AI may have written? (WI-0021)
- What are current channel shares by career stage? (WI-0022)
- Do promotion write-ups or sponsors change engineering promotion decisions? (WI-0023)
- What share of conference speakers gain work, against similar people who did not speak?
- How do independent developers find clients? We found no sound developer-specific survey.
- Is there an audit study of age bias in developer hiring? We found only general studies and the hypothetical choices in [A-21].
- Unretrieved leads: original CIRR school reports; the full Gem benchmark report; the full text of a 2024 Socius study of promotions in a software engineering workforce.

## Sources

| Key | Citation | Design | Verification |
|---|---|---|---|
| A-01 | [Effective and Scalable Programs to Facilitate Labor Market Transitions for Women in Technology](https://arxiv.org/abs/2211.09968), Susan Athey et al., 2026 | two randomized experiments among oversubscribed applicants | full-text |
| A-02 | [Big Data and Bigger Firms: A Labor Market Channel](https://www.hhs.se/contentassets/81903e30d0954d92aad4e5f5fefb5c62/simintzi_ssrn-4994837.pdf), Abhinav Gupta et al., 2026 | natural experiment (May 2016 GitHub option to show private contribution counts) | full-text |
| A-03 | [Career Concerns As Public Good: The Role of Signaling for Open Source Software Development](https://doi.org/10.1016/j.labeco.2025.102800), Lena Abou El-Komboz et al., 2025 | difference-in-differences, job movers versus other movers | full-text |
| A-04 | [All Are Not Equal: An Examination of the Economic Returns to Different Forms of Participation in Open Source Software Communities](https://doi.org/10.1287/isre.2013.0474), Il-Horn Hann et al., 2013 | six-year cohort with individual and wage controls | abstract |
| A-05 | [Activity Traces and Signals in Software Developer Recruitment and Hiring](https://doi.org/10.1145/2441776.2441794), Jennifer Marlow et al., 2013 | semi-structured interviews with think-aloud | full-text |
| A-06 | [Task Efficiency and Signaling in the Age of GenAI: Effort Reallocation and Firm Value Effects](https://www.aeaweb.org/conference/2026/program/paper/t8AnaAf9), Shiwei Ye, 2025 | difference-in-differences around GitHub Copilot launch, matched to LinkedIn | full-text |
| A-07 | [What Makes Geeks Tick? A Study of Stack Overflow Careers](https://doi.org/10.1287/mnsc.2018.3264), Lei Xu et al., 2019 | before-and-after comparison around finding a new job | abstract |
| A-08 | [Missing Women in Tech: The Labor Market for Highly Skilled Software Engineers](https://doi.org/10.1287/mnsc.2021.4077), Raviv Murciano-Goroff, 2021 | observational analysis of recruiter messages matched to code history | abstract |
| A-09 | [Are recruiters better than a coin flip at judging resumes? Here's the data](https://interviewing.io/blog/are-recruiters-better-than-a-coin-flip-at-judging-resumes), Aline Lerner et al., 2024 | evaluation study comparing recruiter ratings with mock-interview results | full-text |
| A-10 | [How to get in the door at top companies, part 1](https://interviewing.io/blog/how-to-get-in-the-door-at-top-companies-part-1), interviewing.io, 2024 | self-selected user survey | full-text |
| A-11 | [Developer Survey Results 2017](https://survey.stackoverflow.co/2017), Stack Overflow, 2017 | self-selected online survey | full-text |
| A-12 | [How many hires really come from inbound?](https://www.ashbyhq.com/talent-trends-report/reports/inbound), Ashby Talent Trends, 2025 | vendor hiring-system telemetry | full-text |
| A-13 | [Are referred candidates more likely to get hired?](https://www.ashbyhq.com/talent-trends-report/reports/referrals?read=full), Ashby Talent Trends, 2025 | vendor hiring-system telemetry | full-text |
| A-14 | [Talent Intelligence Report 2026 (tech hiring guide)](https://www.gem.com/resource/tech-hiring-guide), Gem, 2026 | vendor hiring-system telemetry | full-text |
| A-15 | [The Value of Hiring through Employee Referrals](https://doi.org/10.1093/qje/qjv010), Stephen Burks et al., 2015 | observational personnel data | abstract |
| A-16 | [Canaries in the Coal Mine? Six Facts about the Recent Employment Effects of Artificial Intelligence](https://digitaleconomy.stanford.edu/app/uploads/2026/08/Canaries_August2026.pdf), Erik Brynjolfsson et al., 2026 | administrative payroll panel, descriptive | full-text |
| A-17 | [The Future of Junior Software Developers in an AI-Driven Industry: An Evidence Audit of Entry and Progression](https://doi.org/10.5281/zenodo.25013367), Miroslav Todorovski, 2026 | trend analysis of posting indices in four countries plus evidence appraisal | abstract |
| A-18 | [The Labor Market Is Tilting Toward Seniority](https://www.hiringlab.org/2026/07/23/the-labor-market-is-tilting-toward-seniority/), Indeed Hiring Lab, 2026 | job posting classification | full-text |
| A-19 | [Software development job postings are rebounding](https://hiringlab.indeed.com/?p=20708), Indeed Hiring Lab, 2026 | job posting index | full-text |
| A-20 | [What Do Tech Companies Want From New Hires? 2025 Early-Career Hiring Survey](https://www.codepath.org/news/what-do-tech-companies-want-from-new-hires), CodePath, 2025 | stated-preference survey | full-text |
| A-21 | [AI Skills Improve Job Prospects: Causal Evidence from a Hiring Experiment](https://arxiv.org/abs/2601.13286), Fabian Stephany et al., 2026 | paired conjoint survey experiment | full-text |
| A-22 | [The Power of Proximity to Coworkers](https://doi.org/10.1093/qje/qjag027), Natalia Emanuel et al., 2026 | difference-in-differences around office closure and return | abstract |
| A-23 | [Onward and Upward? An Empirical Investigation of Gender and Promotions in Information Technology Services](https://doi.org/10.1287/isre.2019.0892), Nishtha Langer et al., 2020 | econometric analysis of personnel records | abstract |
| A-24 | [Potential and the Gender Promotion Gap](https://doi.org/10.1257/aer.20220831), Alan Benson et al., 2026 | analysis of ratings and promotion records | abstract |
| A-25 | [Reducing discrimination against job seekers with and without employment gaps](https://pmc.ncbi.nlm.nih.gov/articles/PMC7614241), Ariella Kristal et al., 2022 | preregistered audit field experiment plus lab studies | abstract |
| A-26 | [Who's coding? An analysis of UK bootcamp experiences and outcomes](https://doi.org/10.1177/20539517251412373), Kate Miltner et al., 2026 | study of attendees, motivations and outcomes | abstract |
| A-27 | [Codesmith entry, bootcamp directory (reporting CIRR data)](https://www.techinterview.org/bootcamp_directory/p/codesmith/), techinterview.org, undated | secondary report of audited school outcomes | secondary |
| A-28 | [Who Is AI Replacing? The Impact of Generative AI on Online Freelancing Platforms](https://econpapers.repec.org/RePEc:ces:ceswps:_11276), Ozge Demirci et al., 2024 | difference-in-differences on job posts | abstract |
| A-29 | [Winners and losers of generative AI: Early Evidence of Shifts in Freelancer Demand](https://doi.org/10.1016/j.jebo.2024.106845), Ole Teutloff et al., 2025 | difference-in-differences on 116 skill clusters | abstract |
| A-30 | [The IT Freelance Market in Germany: Market Insights 2026](https://www.freelancermap.com/blog/freelance-market-study-germany/), Natalia Campana, freelancermap, 2026 | platform member survey | full-text |
| A-31 | [2024 Open Source Software Developer Report](https://www.linuxfoundation.org/hubfs/LF%20Research/OSS_Developer_Report_2024.pdf?hsLang=en), Stephen Hendrick et al., 2024 | self-selected survey | full-text |
| A-32 | [Is Conference Speaking Worthwhile?](https://maltzj.github.io/posts/is-speaking-useful), Jonathan Maltz, 2019 | first-person account | full-text |
| A-33 | [Generative AI and Posted Labor Demand: Volume, Seniority and Timing](https://hdl.handle.net/11585/1083670), Fabio Cerina et al., 2026 | difference-in-differences | abstract |
| A-34 | [Returnships Can Help Unemployed Ease Back into Workforce](https://www.shrm.org/mena/topics-tools/news/organizational-employee-development/returnships-can-help-unemployed-ease-back-workforce), SHRM, undated | trade news report of provider figures | secondary |
| A-35 | [Blogging developer knowledge: Motivations, challenges, and future directions](https://doi.org/10.1109/icpc.2013.6613850), Chris Parnin et al., 2013 | interviews and blog content analysis | abstract |

## Praxis work items

- WI-0002: this stream (started, awaiting lead review).
- WI-0020: replicate the portfolio-challenge trial with software developers after 2023 (high).
- WI-0021: post-2023 evidence on employer trust in GitHub and public code (high).
- WI-0022: current developer channel-of-hire shares by career stage (high).
- WI-0023: test promotion write-ups and sponsorship in engineering (medium).
