# Professional websites and portfolios: do they create opportunities?

Status: research report, 2026-12-28. Agent: pme-websites.

## Executive summary

A personal site is usually a **checking tool, not a finding tool**. People who already have your name use it to decide whether to go further. It rarely makes strangers appear, except for independents who publish useful, specific material for years.

- **Developers seeking a job:** a site is optional. Small surveys say many reviewers would look, but that lacking a site rarely hurts, while a poor site can [F-05] [F-08]. We found no experiment on callbacks and no observed open rate.
- **Independents and consultants:** a site has a clearer job. In a 2014 vendor survey, 80.8% of professional-services buyers said they check the provider's website [F-11]. Yet in another vendor survey 70% of consultants said their site brings no leads in a month [F-12]. Both can be true: checked often, found rarely.
- **Designers and other visual professions:** a portfolio is close to an entry requirement, and a website is the preferred format in a vendor survey [F-09].
- **Looks matter, within limits.** Good design raises first-glance credibility. No study we found links it to interviews, offers or clients.
- **Face photos are a real risk for job seekers.** Field experiments show that photos on résumés change callbacks by appearance, sex and ethnicity [F-24] [F-25] [F-26].

**Rule:** build a site only if you can name who will be sent there, show at least two proofs you may publish, and keep it current. Otherwise put the hours into the résumé, one work sample, and relationships.

## Important findings

**1. No good evidence shows that a personal site causes more developer interviews. Confidence: high that the gap exists; low on the true effect.** We searched for field experiments, log data and regressions on personal sites and found surveys, interviews and anecdotes. Stated intention is not behavior: 72% of 85 recruiters said they would visit a portfolio link at the top of a résumé [F-05], but nobody checked whether they did.

**2. For salaried developer roles, the likely benefit is small and the downside is real. Confidence: moderate to low.** In a survey of 60+ recruiters and React leads, most would look at a site, but most did not think lacking one lowers a beginner's chances. They valued projects more, and several warned that a bad or stale site hurts [F-08]. The author sells courses and published no full data. School administrators also did not strongly favor e-portfolios in hiring [F-06].

**3. Buyers of services check sites far more than they discover people through them. Confidence: moderate.** The 80.8% checking figure is one of several checks: 62.4% also ask friends or colleagues, and buyers average 3.2 methods [F-11]. Even among SEO specialists, who are experts at being found, 77% named referrals as a client source and 39% named search [F-13]. One solo lawyer describes the usual path: someone saw her website and also talked to people who knew her [F-21].

**4. A site can be the main client source for an independent, but the accounts we found involve specialization, public material, or time. Confidence: moderate that it happens; low on how often.** The best record is from a UK PHP developer. He says the "vast majority" of his business comes from his site, which is over 15 years old, and that fewer than 0.1% of visitors become paying clients [F-16]. His yearly numbers show the scale:

| Year | New clients | Enquiries that led to no work | Incoming referrals |
|---|---|---|---|
| 2024 | 2 | 40 | 3 |
| 2025 | 3 | 22 | 2 |

These are self-reported, and enquiries are not split by channel [F-17]. Inference: at under 0.1%, each client takes more than 1,000 visitors. A new site with 50 visitors a month should expect less than one client a year from search.

**5. First impressions are fast, but the famous claim is narrower than its use. Confidence: high on the lab result; low on its career relevance.** Ratings of visual appeal after 50 ms matched ratings after 500 ms [F-01]. Follow-up work found quick trust ratings are also driven largely by appeal, though processed differently [F-02]. Nothing here shows that a hiring decision is made in 50 ms.

**6. The same content is judged more credible when it looks better. Confidence: moderate.** Better visual treatment won in 19 of 21 pairs, but with 20 students, and the authors call the raw difference small [F-03]. In a Stanford study of 2,684 people, design look appeared in 46.1% of comments about credibility [F-04]. That is a share of comments, not proof that design outweighs facts.

**7. Reviewers skim and choose; a few relevant cases beat an archive. Confidence: moderate for design roles, low for developers.** In a vendor survey of 100+ people who hire designers, 65% spend under four minutes on first open, 73% pick the case closest to the role, and 71% say three or four cases is right. Broken links stop 75%; heavy animation stops 35% [F-09]. NN/g advises 3 to 5 cases that cover problem, role, process, challenges and impact [F-10].

**8. Photos carry unequal risk. Confidence: high for résumés; moderate when extended to websites.** In 5,312 paired CVs, women with no photo got more callbacks than women with either an attractive or a plain photo, while attractive men gained [F-24]. Across 12,783 applications in three European countries, appearance in the photo affected responses in Germany and the Netherlands [F-25]. A headscarf in the photo added to discrimination in Germany [F-26]. US guidance tells employers not to ask for photos [F-27].

**9. Search is becoming a weaker way to be found. Confidence: moderate.** Google users clicked a normal result on 8% of visits with an AI summary against 15% without, and clicked a link inside the summary on 1% [F-30]. An agency found about 1% clickthrough on AI citations across 101 business sites [F-31]. The PHP developer suspects, but cannot prove, that this cut his enquiries, and he has had no paid work from ChatGPT visits [F-16] [F-17]. We found no study of AI visibility for personal sites.

## Practical implications

**Why sites fail**

| Failure | What is known | Fix |
|---|---|---|
| Nobody is sent there | Most consultants in one survey report zero monthly site leads [F-12] | Put a specific link in a specific message; 85% of recruiters said they would open a relevant link sent in follow-up [F-05] |
| Wrong audience | One consultant's engineering posts drew thousands of peers, not clients [F-19] | Write for the buyer's problem, not for fellow developers |
| No fit signal | A consultant lost a project of near $200k to a firm with a case study on that exact problem [F-23] | One case per problem you want to be hired for |
| Neglect | Stale or broken sites are held against candidates [F-08] [F-09] | Fewer pages, no dated blog, yearly review |
| Building instead of marketing | Developers can sink large effort into the site itself [F-08] | Template, fixed hours, no custom framework |

**How this fits Echelon guidance.** We reuse Visual Engineering (VE) and Communication Engineering (CE) rather than invent new rules.

| Guidance | Evidence |
|---|---|
| VE: one primary path; separate first glance from verification [F-33] | Agrees. Fast appeal judgments and four-minute reviews suggest two layers: a plain first screen, then proof. |
| VE: novelty must not beat recognition [F-33] | Mostly agrees: 35% stop at heavy animation. Partial tension: 40% of design reviewers consider visual ambition important [F-09], so visual professions may need more. |
| VE: visual quality is not decoration added later [F-33] | Tension: in the lab, surface treatment alone raised credibility [F-03]. Structure comes first, but finish still counts. |
| VE: accessibility from the start; contrast is a floor [F-33] | Supported as duty and quality. We found no evidence that it increases opportunities, and should not claim that it does. |
| CE: identify audience and proof before style [F-34] | Agrees with case-matching behavior [F-09] and the lost-project account [F-23]. |
| CE: build *warranted* trust; engagement is not success [F-34] | An ethical limit on finding 6. Polish can earn trust that the facts do not, so each claim needs proof beside it. |

**Case-study structure (proposed, combining [F-10] and CE).** One screen, 300 to 500 words: the problem and who had it; constraints; your part and the team's part; the choice made and one rejected; the result with baseline, or "not measured"; what you would change; a link to proof. State what was withheld for confidentiality.

**Messaging and calls to action.** First screen: name, what you do, for whom, one proof, one action. An employee's action is "see my résumé" or "email me". A consultant's is one contact method with expected reply time. We found no trustworthy button or form conversion data for individuals, and company landing-page benchmarks should not be borrowed.

**Search and AI answers.** Google's own advice is ordinary: unique content, crawlable pages, and structured data that matches what is visible [F-32]. Use your full name and specialty in the page title and text. Treat being cited by an AI tool as a bonus, not a plan.

## Supporting evidence

- Checking behavior: buyers [F-11], recruiters by stated intention [F-05], eleven engineering employers who saw value when shown one portfolio [F-07].
- Clients attributed to sites or public work: a PHP developer [F-16], a front-end developer who got half of eight clients through his site in one year [F-18], a data consultant who credits three content pieces with nearly $500,000 [F-23], and a small architecture firm whose intake form showed most prospects came from the internet, in 2011 [F-20].
- Among lawyers who blog, 49% said blogging had brought clients [F-14].

## Contradictory evidence

- 70% of consultants reported zero monthly website leads; 5% reported eight or more [F-12]. The gap suggests a skewed payoff: a few win most of it.
- Of the same blogging lawyers, 34% did not know whether it had worked, and 43% of solo lawyers had no website at all in 2019 [F-14]. Many practices evidently run without one.
- In a large thread, some developers credit their site for a career, while one kept a maintained site and got nothing from it. Another was hired for projects, not the portfolio site. Commenters note the selection bias themselves [F-19].
- Photographers, the classic portfolio profession, still lean on referrals: 85% rely on them [F-15]. That survey page gives no website figure.
- The recruiter survey behind the 72% figure prints significance marks that do not fit its own t values, so we use its simple counts only [F-05].

## Examples

We reviewed 13 live sites on 2026-12-28 at desktop (1366 px) and mobile (390 px) width [F-35]. A fourteenth was dropped because its bot protection refused our browser, and we did not try to get around it.

**Rubric, 0 to 2 each.** We give no totals or ranking. These are one-day hygiene checks of public pages, not judgments of the people behind them.

| Item | 2 | 1 | 0 |
|---|---|---|---|
| Clarity: who, what, for whom on first desktop screen | all three | two, or implied | one or none |
| Proof | named work with outcome, award or signed testimonial | work shown, little context | none |
| Contact path | direct action on first screen | through a menu | not found on home page |
| Accessibility (automated check only) | at most 1 failing rule type and under 20 elements | 2 to 3 types, or 20+ elements | 4+ types |
| Performance (one load) | under 1.5 MB and main content within 2.5 s | one of these | neither |

**Scores.** "Documented" means the owner or press published evidence of opportunities. All of it is self-reported and unaudited.

| Site | Field | Cl | Pr | Co | Ac | Pe | Documented to produce opportunities? |
|---|---|---|---|---|---|---|---|
| [phpdeveloper.org.uk](https://www.phpdeveloper.org.uk/) | Developer | 2 | 2 | 2 | 2 | 2 | Yes, with counts [F-16] [F-17] |
| [csswizardry.com](https://csswizardry.com/) | Performance consultant | 1 | 2 | 2 | 1 | 2 | Yes, a comment from the site's namesake account [F-19] |
| [silvestar.codes](https://www.silvestar.codes/) | Developer | 1 | 2 | 2 | 2 | 2 | Yes, 4 of 8 clients in one year [F-18] |
| [theseattledataguy.com](https://www.theseattledataguy.com/) | Data consultant | 1 | 2 | 2 | 0 | 1 | Partly: credits content, including video [F-23] |
| [jonathanstark.com](https://jonathanstark.com/) | Consulting educator | 2 | 2 | 1 | 2 | 2 | None found |
| [aprildunford.com](https://www.aprildunford.com/) | Positioning consultant | 1 | 2 | 2 | 1 | 1 | None found |
| [jessicahische.is](https://jessicahische.is/) | Lettering artist | 1 | 1 | 1 | 0 | 0 | Partly: credits a public side project [F-22] |
| [danmall.com](https://danmall.com/) | Designer, educator | 1 | 1 | 0 | 1 | 1 | None found |
| [joemcnally.com](https://joemcnally.com/) | Photographer | 1 | 1 | 1 | 1 | 2 | None found |
| [jeremycowart.com](https://www.jeremycowart.com/) | Photographer | 1 | 2 | 1 | 2 | 0 | None found |
| [fivecat.com](https://fivecat.com/) | Architect | 2 | 1 | 1 | 1 | 0 | Yes, but 2011 and an earlier market [F-20] |
| [lifeofanarchitect.com](https://www.lifeofanarchitect.com/) | Architect, publisher | 1 | 1 | 1 | 1 | 1 | Not verified |
| [lawofficesofcarolynelefant.com](https://lawofficesofcarolynelefant.com/) | Energy lawyer | 2 | 2 | 2 | 2 | 2 | Partly: site plus word of mouth [F-21] |

**What the review teaches**

1. **Attractive is not the same as effective.** The site with the best published record is a plain template: 73 KB, a list of services, an email address and a phone number. A highly regarded artist's site scored low on several checks, yet that artist's public project brought clients. Our rubric measures hygiene, not success.
2. **Specific beats general.** "National energy law firm" for renewables, consumers and landowners tells a visitor at once whether they belong. The architect's line about homes for growing North Carolina families does the same.
3. **Put proof one click away, in the buyer's terms.** The PHP developer says over £600 million has passed through invoicing systems he built. The energy lawyer lists results with amounts.
4. **Sites have different jobs.** Educators here lead with a newsletter, and a low contact score fits that goal. A job seeker should not copy an educator's or a celebrity photographer's site.
5. **Image-heavy pages get expensive.** One photography home page transferred about 72 MB. That suits a full-screen showcase and works poorly on a phone plan.
6. **Contrast is the common gap.** It failed on 9 of the 13 sites, matching the wider web, where 95.9% of top home pages have detectable failures and low contrast affects 83.9% [F-28].

## Limitations

- Survey evidence is mostly small, vendor-run or self-selected, and reports intentions.
- Site-success accounts come from survivors. People who abandoned a site rarely write about it.
- The review is purposive, by one rater, with one load per page from a data center. Automated checks find only some accessibility problems. One photographer's opening image did not appear in our browser; we did not score that against the site.
- The photo experiments concern résumés, mostly outside the US. Applying them to a linked website is an inference.
- Most evidence predates heavy use of AI in both applications and search.

## Recommendations

**When NOT to build a site.** Do not build if any answer is no:

1. **Audience:** can you name ten people or roles who will be sent the link in the next 90 days?
2. **Proof:** can you publish at least two truthful, permitted examples of your work?
3. **Upkeep:** will you check it twice a year and take it down if it goes stale?

Also hold off if you are applying for salaried jobs and your résumé, main profile and one work sample are not finished. Use a good README or a two-page PDF instead. Build sooner if you sell services under your own name or work in a visual field.

**Minimum viable professional site (proposed; hours are our estimates, not measured)**

| Part | Content | Hours |
|---|---|---|
| Home | Name; what you do and for whom in one sentence; one proof; one action; links to cases | 3 |
| Two or three case pages | Structure above; the best match for the target role first | 8 to 12 |
| About and contact | Short biography, résumé link, email in plain text, location or time zone | 2 |
| Build | Static template, own domain, no animation, no blog | 3 to 4 |
| Checks | See below | 2 to 3 |
| **Total** | 4 to 5 pages | **18 to 24**, then about 6 a year |

A one-page version with a single case should take 8 to 10 hours, and is the better first test.

**Launch checks**

- Text contrast at least 4.5:1, or 3:1 for large text [F-29]; alternative text on images; works by keyboard and at 200% zoom.
- Under 1 MB, readable at 390 px, no broken links, no password without the password supplied.
- Three people outside your team look for five seconds, then say who you are, what you do and for whom. Fix the first screen if two cannot.
- Every number has a source you could show in an interview.

**Photos.** Job seekers: leave your face off the site by default, and make it your informed choice. Independents: a photo may help clients recognize you, but we found no outcome evidence for that. Show the work either way.

**Measure outcomes, not visits.** Ask each new contact "how did you find me, and what did you look at?" Record enquiries, qualified conversations, wins and hours. Stop adding to the site after six months with no conversation in which it was mentioned.

**Hypothesis change.** Split PME-H06 in two. For salaried developers: *low* confidence that a site improves outcomes. For independents selling a defined service: *moderate* confidence that it helps conversion of people who already have the name, and *low* that it generates discovery.

## Outstanding questions

- How often do real reviewers open portfolio links? (WI-0024)
- Does adding a site link change developer callbacks? (WI-0025)
- What do independents earn per hour of site work, including those who gave up? (WI-0026)
- Unretrieved leads, no figures used: surveys of hiring managers on portfolios by Hover and Format; Nominet's UK report (blocked); the original ABA survey volumes (blocked); a podcast in which the publisher of Life of an Architect discusses finding clients.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| F-01 | Lindgaard, Fernandes, Dudek, Brown, 2006. [Attention web designers: You have 50 milliseconds to make a good first impression!](https://doi.org/10.1080/01449290500330448) | laboratory experiments (3), repeated ratings | abstract |
| F-02 | Lindgaard and colleagues, 2011. [An exploration of relations between visual appeal, trustworthiness and perceived usability of homepages](https://doi.org/10.1145/1959022.1959023) | laboratory experiments (3) | abstract |
| F-03 | Robins, Holmes, 2007. [Aesthetics and credibility in web site design](https://doi.org/10.1016/j.ipm.2007.02.003) | within-subject laboratory experiment, same content with high and low aesthetic treatment | full-text |
| F-04 | Fogg and colleagues, Stanford Persuasive Technology Lab, 2002. [How Do People Evaluate a Web Site's Credibility?](https://advocacy.consumerreports.org/research/how-do-people-evaluate-a-web-sites-credibility) | online evaluation study with coded comments | abstract |
| F-05 | Leahy, Filiatrault, 2017. [Employers' Perceptions of the Benefits of Employment Electronic Portfolios](https://files.eric.ed.gov/fulltext/EJ1159830.pdf) | survey of stated intentions | full-text |
| F-06 | Zhou, Helms, 2015. [Perceptions of Preservice Teachers' E-Portfolios for Hiring Decisions](https://doi.org/10.20429/ger.2015.120106) | mixed-methods survey | abstract |
| F-07 | Weber, 2018. [Employer Perceptions of an Engineering Student's Electronic Portfolio](https://files.eric.ed.gov/fulltext/EJ1177608.pdf) | interviews after viewing one portfolio | abstract |
| F-08 | Profy.dev author, undated. [This survey among 60+ hiring managers reveals: Don't waste your time on a (React) portfolio website](https://dev.to/profydev/this-survey-among-60-hiring-managers-reveals-don-t-waste-your-time-on-a-react-portfolio-website-17ge) | online survey plus quoted comments | full-text |
| F-09 | Sara K., 2026. [What happens to your UX portfolio after you hit send](https://blog.uxfol.io/how-hiring-managers-review-ux-portfolios/) | survey plus 8 interviews | full-text |
| F-10 | Nielsen Norman Group, undated. [UX design portfolios](https://www.nngroup.com/articles/ux-design-portfolios/) | practitioner guidance citing a survey | full-text |
| F-11 | Hinge Research Institute, 2014. [Beyond Referrals](https://kevin.lexblog.com/wp-content/uploads/sites/111/2014/02/HIN-BeyondReferrals-Report-021314-1.pdf) | survey | full-text |
| F-12 | Consulting Success, 2024. [Consultant marketing study](https://www.consultingsuccess.com/consultant-marketing-study) | online survey | full-text |
| F-13 | Search Engine Journal, reporting Aleyda Solis, 2024. [Survey shows where SEOs get their clients (SEOFOMO)](https://www.searchenginejournal.com/survey-shows-where-seos-get-their-clients/525399) | online survey, self-selected | secondary |
| F-14 | Slaw, reporting the 2019 ABA Legal Technology Survey, 2019. [The ABA Reports on Lawyer Websites and Lawyer Marketing](https://www.slaw.ca/2019/12/03/the-aba-reports-on-lawyer-websites-and-lawyer-marketing/) | survey, reported second hand | secondary |
| F-15 | ShootProof / Zenfolio, 2026. [2026 State of the Photography Industry](https://www.shootproof.com/sopi-2026-april) | online survey | full-text |
| F-16 | Paul Waring, 2025. [How do you find clients as a freelancer?](https://www.phpdeveloper.org.uk/?p=5011) | first-person account | full-text |
| F-17 | Paul Waring, 2025. [2025 review of the year](https://www.phpdeveloper.org.uk/?p=5282) | first-person business record | full-text |
| F-18 | Silvestar Bistrovic, 2019. [My second year of freelancing](https://dev.to/starbist/my-second-year-of-freelancing-1o2k) | first-person account | full-text |
| F-19 | Hacker News commenters, 2024. [Ask HN: Did your personal website help you get hired?](https://news.ycombinator.com/item?id=41656015) | open discussion thread | full-text |
| F-20 | Mark R. LePage, 2011. [How do your clients find YOU?](https://entrearchitect.com/2011/03/31/how-do-your-clients-find-you/) | first-person account based on a client intake question | full-text |
| F-21 | ABA Journal, undated. [Social media helps Legal Rebel grow her practice](https://www.abajournal.com/legalrebels/article/social_media_helps_legal_rebel_grow_her_practice) | journalist profile | full-text |
| F-22 | Creative Bloq, undated. [Jessica Hische on typography, logos and more](https://www.creativebloq.com/netmag/jessica-hische-typography-logos-and-more-8116877) | journalist interview | full-text |
| F-23 | Dcubed Consulting (Ben Rogojan), 2023. [How I Landed More Than 1 Million Dollars In Revenue For Seattle Data Guy](https://dcubed.substack.com/p/how-i-landed-more-than-1-million) | first-person account | full-text |
| F-24 | Ruffle, Shtudiner, 2014. [Are Good-Looking People More Employable?](https://doi.org/10.1287/mnsc.2014.1927) | randomized correspondence experiment | abstract |
| F-25 | Polavieja, Lancee, Ramos, Veit, 2023. [In your face: a comparative field experiment on racial discrimination in Europe](https://doi.org/10.1093/ser/mwad009) | randomized correspondence experiment | abstract |
| F-26 | Weichselbaumer, 2019. [Multiple Discrimination against Female Immigrants Wearing Headscarves](https://doi.org/10.1177/0019793919875707) | correspondence test | abstract |
| F-27 | US Equal Employment Opportunity Commission, undated. [Prohibited Employment Policies/Practices](https://www.eeoc.gov/prohibited-employment-policiespractices) | official guidance (not statistics) | full-text |
| F-28 | WebAIM, 2026. [The WebAIM Million, 2026](https://webaim.org/projects/million/) | automated scan | full-text |
| F-29 | W3C, undated. [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/) | technical standard | full-text |
| F-30 | Pew Research Center, 2025. [Google users are less likely to click on links when an AI summary appears in the results](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) | observed browsing data | full-text |
| F-31 | Orbit Media, 2026. [AI Citations and Clickthrough Rates](https://www.orbitmedia.com/blog/ai-citation-clickthrough-rates/) | Search Console analysis | full-text |
| F-32 | Google, 2025. [Top ways to ensure your content performs well in Google's AI experiences on Search](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search) | platform guidance | full-text |
| F-33 | Echelon Visual Engineering, undated. [Visual Engineering UI Foundations (GV-VE-2026-28A1), with UI Anti-Patterns and Decision Checklist](https://github.com/kemiller2002/visual-engineering/blob/main/agent-context/UI-FOUNDATIONS.md) | internal synthesis | full-text |
| F-34 | Echelon Communication Engineering, undated. [Communication Engineering Foundations, with Anti-Patterns](https://github.com/kemiller2002/communication-engineering/blob/main/agent-context/COMMUNICATION-FOUNDATIONS.md) | internal synthesis | full-text |
| F-35 | pme-websites (this stream), 2026. Review of 13 public professional sites | structured observation: Chromium at 1366 and 390 px, axe-core WCAG A/AA rules, one load each | full-text |

## Praxis work items

- WI-0007: this stream (active; the lead completes it).
- WI-0024: measure how often developer résumé links to a personal site are opened (high).
- WI-0025: randomize résumé with versus without a site link (medium).
- WI-0026: build a lead-source ledger of independents with denominators (medium).
