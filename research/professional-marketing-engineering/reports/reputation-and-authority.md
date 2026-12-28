# Reputation and authority: what recognition returns, and at what cost

Status: research report, 2026-12-28. Agent: pme-relationships.

## Executive summary

People become known for expertise in two ways. One is broad: many strangers see the work. The other is narrow: a few people whose judgment counts see it and say so. The evidence favors the narrow route for most working professionals.

- **Borrowed credibility can cause career gains.** In a randomized trial with 519 economics job seekers, a repost by an established economist led to about one extra campus interview on an average of 5.4 [H-01]. The effect was stronger when the endorser was highly cited. This is the best causal evidence we found that public promotion affects hiring.
- **Attention alone often does not convert.** Randomized tweeting raised downloads two to four times but did not detectably raise citations [H-02]. A medical journal's social media campaign did not even raise page views [H-03].
- **Presenting to peers works modestly.** When a hurricane canceled a conference, the affected papers were less likely to be cited [H-05].
- **Returns are extremely uneven.** Luck and early advantage matter once basic quality is met [H-07, H-08].
- **A social media persona is not required.** Contact with managers, rank within a peer community and access to respected institutions all carry reputation without one [H-21, H-14, H-20]. This is reasonable inference, not a tested comparison.

We found no causal estimate of what talks, blog posts, teaching or original frameworks return to a software developer. Advice to "build a personal brand" rests mostly on people for whom it worked.

## Important findings

### 1. Endorsement by a respected person beats reach (confidence: high in that market, low for transfer)

All 519 candidates had their paper posted from one account. Half the posts were then quote-posted, at random, by established economists. Views rose 441 percent and flyout invitations rose by one. Women received 0.9 more offers on a mean of 3. The gains were larger with highly cited endorsers and for candidates from top institutions [H-01].

Two lessons follow. Who vouches matters more than how many see. And promotion helped those already well placed the most. The academic economics market is small, runs on one calendar and has clear status ranks. Software hiring has none of these, so transfer is untested.

### 2. Views, stars and likes are poor stand-ins for results (confidence: high)

| Test | Attention | Outcome |
|---|---|---|
| Scientists tweeting papers at random [H-02] | Downloads up 2.6 to 3.9 times | Citations up 7 to 12 percent after three years, not significant |
| Medical journal posts [H-03] | Median 409 views against 392, no difference | Not applicable |
| TED talks by scholars [H-06] | Large public audiences | No apparent effect on citations |
| Fake GitHub stars [H-17] | Short boost, under two months | A liability later |

The outcome in the first three is standing among scholars, not income. A TED talk may still bring fees or book deals. That was not measured.

Popularity counts can also be manipulated. A single fake up-vote raised final ratings by 25 percent on average [H-13]. Skilled reviewers have reason to discount them.

### 3. Conferences help through people in the room (confidence: high for papers, moderate for careers)

Losing the 2012 meeting cut the chance of a paper being cited at all by about 3 points after two years, from a base near 7 percent. The authors conclude that less-established authors gained mainly because discussion improved the work. For better-known authors they found indications of extra citations from others in the same session [H-05].

At an IT conference, a tool that helped women find relevant people raised their odds of changing jobs by a factor of 1.6. Men saw no gain [H-25]. The value seems to come from specific meetings, not from having a talk on a resume.

### 4. Success feeds on itself, but less than the folklore says (confidence: high)

- Randomly given early success raised later success across four settings. Bigger first boosts added little more [H-08].
- Scientists just above a grant cutoff gained more than twice the later funding of those just below. Part of the gap arose because the losers stopped applying [H-09].
- A major award raised citations to a scientist's older work only slightly and briefly. It helped most when quality was uncertain and the winner was less known [H-10].

So a first credible signal is worth a lot to an unknown person, and further signals are worth less. Continuing to apply after a rejection is itself a cause of success.

### 5. Returns are skewed, and quality only partly decides (confidence: high for skew)

In a test with 14,341 listeners, seeing others' choices made hits bigger and harder to predict. The best songs rarely failed and the worst rarely won. Everything between was open [H-07].

Creator income shows the same shape. Patreon earnings follow a power law, with most income at the top, and grew more concentrated between 2018 and 2024. Platforms with more concentrated income also had lower median income [H-18]. Among UK writers, the top 10 percent take almost half of all income [H-19].

An average return on "content" therefore misleads. The typical result is far below the mean, and the people giving advice come from the top of the curve.

### 6. Open source rank is linked to pay, but the signal is noisy (confidence: moderate)

In three Apache projects, rank earned through peer review was associated with up to 18 percent higher wages [H-14]. That is a correlation among elite contributors from before AI coding tools.

Developers do treat public work as a signal. Activity ran about 16 percent higher during job searches and leaned toward visible projects with less community use [H-15]. Reputation-building on Stack Overflow fell 23.7 percent once people found a job [H-16]. This shows that developers believe it pays. It does not show that it does. If employers learn that activity is staged, its value falls.

### 7. Blogs raise the profile of what they discuss (confidence: moderate)

Links from leading economics blogs brought papers about 70 to 470 extra abstract views in the month. Bloggers also had more standing than peers with similar publications [H-04]. The first result is well identified. The second compares people who chose to blog. Blogging was also new in 2011, with less competition. We found nothing equivalent for technical blogs.

### 8. Reputation without a public persona is plausible (confidence: moderate)

| Route | Evidence | Limit |
|---|---|---|
| Internal standing | More face time with managers led to faster promotion [H-21] | One bank; rewards access, not only merit |
| Peer rank | Apache merit rank linked to wages [H-14] | Correlation |
| Gatekeeper access | Artists who entered respected institutions early kept access for life [H-20] | Early access may reflect talent |
| Contacts at events | Targeted meetings raised job changes for women in IT [H-25] | One conference |

There is also a theoretical reason to make hidden skill visible. When ability can be seen only on the job, employers overpay known people and overlook new ones [H-24]. Evidence that reaches the right few people can address that without a mass audience.

### 9. Recognition fades and can change behavior (confidence: moderate)

Award effects on older work were short-lived [H-10]. Fields Medal winners produced less than similar contenders afterward [H-12]. After a prize, papers on nearby topics lost citations [H-11]. For positioning, that suggests avoiding the shadow of a dominant name in the same narrow topic.

## Practical implications

Time cost and verdicts below are our judgments, not measured values. "None found" means our searches turned up no outcome study.

| Activity | Who benefits | Evidence quality | Time cost | Skew of returns | Verdict |
|---|---|---|---|---|---|
| Endorsement from a respected peer | People with good work who are little known | High in economics [H-01]; none for developers | Low, but needs real relationships | Moderate; favors the well placed | Pursue first |
| Internal visibility: reviews, design documents, demos, time with leaders | Employees seeking promotion | Moderate [H-21] | Low; part of the job | Low to moderate | Pursue |
| Conference attendance with planned meetings | Underrepresented people; people changing jobs | Moderate [H-25] | Medium, plus travel | Moderate | Pursue selectively |
| Conference speaking | Authors wanting feedback or peers | High for papers [H-05]; none found for developer careers | High for a first talk; lower if reused | Moderate | Small events first; reuse the talk |
| Technical articles | People with a specific problem to explain | Moderate for economics blogs [H-04]; none found for developers | Medium | High | Write a few durable pieces to send to people |
| Open source contribution | Those who can earn rank in a used project | Moderate, correlational [H-14] | High and continuing | High | Only if useful or enjoyable by itself |
| Community membership and help | People who value peers | Low; shows motive, not payoff [H-16] | Medium, continuing | High | Choose one; do it for learning |
| Teaching and workshops | Consultants, career changers | None found | High | Unknown | Test small; charge or learn |
| Educational video or newsletter | A small minority | High for skew [H-18]; none found for hiring | Very high, continuing | Extreme | Treat as a separate business |
| Public commentary on social media | Senior people with a known field | Mixed: [H-01, H-22] against [H-02, H-03] | Medium, daily | High | Optional; never the base |
| Research publication | Researchers and specialists | High that status compounds [H-09] | Very high | High | Only for research-linked roles |
| Book | Experts with an existing audience | Moderate for low direct income [H-19]; none found for indirect value | Very high | Extreme | Not a starting move |
| Original framework | Consultants, in theory | None found | High | Unknown | Prove it on real cases before naming it |
| Awards | Less known people in fields where quality is hard to judge | High but small and short [H-10] | Low to enter | High | Enter if cheap and credible |

**A low-persona plan (proposed).** Pick one narrow problem. Produce two or three strong pieces of evidence. Show them to ten people who can judge the work. Ask for criticism first. Present once to a small, relevant group. Ask those who valued it to mention it to one other person. Judge the plan by conversations and referrals, not by views.

## Supporting evidence

- **PME-H01 (marketing can help):** supported by the economics job market trial [H-01] and the canceled conference [H-05].
- **PME-H02 (credible evidence builds trust):** supported by the larger effect of highly cited endorsers [H-01] and by awards mattering most when quality was uncertain [H-10].
- **PME-H03 (relationships matter):** supported by the session effect [H-05] and the IT conference trial [H-25]. In both, recognition traveled through people who met.

## Contradictory evidence

- **In favor of a social persona.** Executives who promoted their expertise on Twitter were reported as 32 percent more likely to get higher-paying offers [H-22]. We saw this only in a university press summary. The sample is top executives from 2010 to 2013, not randomized.
- **A survey links personal branding to career satisfaction** [H-23]. Both sides are self-reported, and the path ran through people's own sense of being employable.
- **The null results are not proof of zero.** The tweeting trial could have missed a small gain [H-02]. An earlier trial reported a large citation gain (3.1 against 0.7), but an outside reanalysis disputed it (described in [H-02]).
- **The best positive trial used the same platform** as the null one [H-01, H-02]. The difference seems to lie in who promoted, for whom, and which outcome was counted. That reading is ours.
- **Early success compounds** [H-08, H-09]. So a slow, quiet approach may cost something in winner-take-most fields.

## Examples

- **Same reach, different source.** The economics candidates all had a post. What changed was whether a respected person in their field added their name [H-01]. A developer's version might be a maintainer or a former technical lead commenting on a case study. That is untested.
- **The hollow signal.** Repositories with bought stars gained attention for under two months and then suffered for it [H-17].
- **The discouraged runner-up.** Near-miss grant applicants fell behind partly because they applied less often later [H-09]. For developers: set a fixed number of talk proposals or applications, so one rejection does not end the effort.

## Limitations

- Much of the causal work comes from academia, where citations are countable and prestige is formal. Transfer to software is an assumption.
- Most sources were read as abstracts. One, the executive study, was seen only second-hand.
- Selection runs through this subject. Capable, connected people publish and speak more.
- Time costs are our estimates. No source measured career return per hour.
- Older platform results may not hold in 2026. X, Stack Overflow and GitHub have all changed, and AI has made content cheap.
- Searches that found no outcome study: developer conference speaking, developer blogging, professional teaching, original frameworks, books as lead generation, and randomized tests of GitHub activity on developer resumes. We ran a small number of searches on each, so these are gaps in our search, not proof that no study exists.

## Recommendations

1. Replace "build an audience" with "become known to the right few people" as the default advice.
2. Offer a plan that needs no social media. Treat public posting as an option for people who enjoy it.
3. Tell users about skew before they commit to video, a newsletter or a book.
4. Put a time limit on each activity and set the stop rule in advance.
5. Never count stars, views or followers as success.
6. Do not buy or trade engagement, or ask for insincere endorsements.
7. Test endorsement and small-group presentation for developers before advising large investments.

**Hypotheses.** PME-H01: slightly more confidence that promotion can work, less that self-promotion does. PME-H02: strengthen where quality is hard to judge. PME-H04: no direct test found here; leave unchanged.

**New hypothesis (proposed):** a developer case study shared with a comment from a respected engineer will win more qualified conversations than the same study shared by its author alone. It fails if the two do about equally well.

## Outstanding questions

- What do talks, posts and teaching return per hour for developers? (WI-0059)
- Does expert endorsement transfer to developer hiring? (WI-0060)
- Does internal reputation beat public reputation for advancement? (WI-0061)
- Does a reputation built before AI-generated content became common hold its value?
- Unretrieved leads: the full PNAS article and appendix for [H-01], and the full MIS Quarterly article behind [H-22].

## Sources

| Key | Citation | Design | Verification |
|---|---|---|---|
| H-01 | Qiu et al. (2026), [Social media promotion improves job market outcomes](https://doi.org/10.1073/pnas.2528289123) | randomized field experiment | abstract |
| H-02 | Branch et al. (2024), [Controlled experiment finds no detectable citation bump from Twitter promotion](https://doi.org/10.1371/journal.pone.0292201) | randomized experiment | full-text |
| H-03 | Fox et al. (2014), [A Randomized Trial of Social Media From Circulation](https://doi.org/10.1161/circulationaha.114.013509) | randomized trial | abstract |
| H-04 | McKenzie and Ozler (2011), [The Impact of Economics Blogs](https://doi.org/10.1596/1813-9450-5783) | event study, surveys and an experiment | abstract |
| H-05 | Lopez de Leon and McQuillin (2018 manuscript, published 2020), [The role of conferences on the pathway to academic impact: Evidence from a natural experiment](https://ueaeprints.uea.ac.uk/id/eprint/67085/) | natural experiment, conference canceled by a hurricane | full-text |
| H-06 | Sugimoto et al. (2013), [Scientists Popularizing Science: Characteristics and Impact of TED Talk Presenters](https://doi.org/10.1371/journal.pone.0062403) | observational bibliometrics | abstract |
| H-07 | Salganik et al. (2006), [Experimental Study of Inequality and Unpredictability in an Artificial Cultural Market](https://doi.org/10.1126/science.1121066) | randomized online experiment | abstract |
| H-08 | van de Rijt et al. (2014), [Field experiments of success-breeds-success dynamics](https://doi.org/10.1073/pnas.1316836111) | randomized field experiments | abstract |
| H-09 | Bol et al. (2018), [The Matthew effect in science funding](https://doi.org/10.1073/pnas.1719557115) | regression discontinuity | abstract |
| H-10 | Azoulay et al. (2013), [Matthew: Effect or Fable?](https://doi.org/10.1287/mnsc.2013.1755) | matched quasi-experiment | abstract |
| H-11 | Reschke et al. (2017), [Status Spillovers: The Effect of Status-conferring Prizes on the Allocation of Attention](https://doi.org/10.1177/0001839217731997) | difference in differences | abstract |
| H-12 | Borjas and Doran (2015), [Prizes and Productivity: How Winning the Fields Medal Affects Scientific Output](https://doi.org/10.3368/jhr.50.3.728) | matched comparison | abstract |
| H-13 | Muchnik et al. (2013), [Social Influence Bias: A Randomized Experiment](https://doi.org/10.1126/science.1240466) | randomized experiment | abstract |
| H-14 | Hann et al. (2013), [All Are Not Equal: An Examination of the Economic Returns to Different Forms of Participation in Open Source Software Communities](https://doi.org/10.1287/isre.2013.0474) | six-year panel, observational | abstract |
| H-15 | Abou El-Komboz and Goldbeck (2025), [Career concerns as a public good: The role of signaling for open source software development](https://doi.org/10.1016/j.labeco.2025.102800) | difference in differences | abstract |
| H-16 | Xu et al. (2019), [What Makes Geeks Tick? A Study of Stack Overflow Careers](https://doi.org/10.1287/mnsc.2018.3264) | before and after comparison | abstract |
| H-17 | He et al. (2026), [Six Million (Suspected) Fake Stars on GitHub](https://doi.org/10.1145/3744916.3764531) | large-scale measurement | abstract |
| H-18 | Strauss et al. (2026), [Rich-get-richer? Platform attention and earnings inequality using Patreon earnings data](https://doi.org/10.1093/icc/dtag044) | distribution analysis | abstract |
| H-19 | Creative PEC (2023), [Authors' Earnings in the UK (policy briefing on the 2022 ALCS and CREATe survey)](https://pec.ac.uk/policy-briefings/authors-earnings-in-the-uk) | survey | full-text |
| H-20 | Fraiberger et al. (2018), [Quantifying reputation and success in art](https://doi.org/10.1126/science.aau7224) | observational network analysis | abstract |
| H-21 | Cullen and Perez-Truglia (2023), [The Old Boys' Club: Schmoozing and the Gender Gap](https://doi.org/10.1257/aer.20210863) | quasi-experiment, manager rotation | abstract |
| H-22 | Chen et al. (undated), [Tweet to the Top? Social Media Personal Branding and Career Outcomes](https://news.mccombs.utexas.edu/?p=693) | matched observational study using platform upgrades | secondary |
| H-23 | Gorbatov et al. (2019), [Get Noticed to Get Ahead: The Impact of Personal Branding on Career Success](https://doi.org/10.3389/fpsyg.2019.02662) | surveys | abstract |
| H-24 | Tervio (2009), [Superstars and Mediocrities: Market Failure in the Discovery of Talent](https://doi.org/10.1111/j.1467-937x.2008.00522.x) | economic theory | abstract |
| H-25 | Bapna and Funk (2021), [Interventions for Improving Professional Networking for Women: Experimental Evidence from the IT Sector](https://doi.org/10.25300/misq/2021/15620) | randomized field experiment | abstract |
## Praxis work items

| ID | Purpose |
|---|---|
| WI-0009 | This stream |
| WI-0059 | Career returns to talks, posts and teaching |
| WI-0060 | Transfer of expert endorsement to developer hiring |
| WI-0061 | Internal compared with public reputation |
