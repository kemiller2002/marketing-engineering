# Evidence that changes decisions: demonstrating capability instead of claiming it

Status: research report, 2026-12-28. Agent: pme-evidence.

## Executive summary

Independent evidence of skill can change hiring outcomes. Randomized studies show it for reference letters, tested-skill certificates, and detailed public evaluations. The effect depends on three things: the viewer can tell who vouches for the claim, the evidence is tied to a real person, and the viewer did not already know it.

Three limits matter as much as the headline.

1. **Most gains go to people with thin records.** In the largest experiment, learners who were already the most employable gained almost nothing from showing a certificate [E-06]. Experienced developers should not expect the published effect sizes.
2. **Signals wear out.** A certificate helped when one applicant had it, and stopped helping as more applicants to the same job did [E-02]. AI writing tools did the same to tailored cover letters [E-16, E-17].
3. **The software evidence is thin.** One natural experiment links visible GitHub activity to career moves [E-11]. I found no randomized test of case studies, portfolios, conference talks, or decision narratives for developers.

For people with confidential work, the best-supported substitute is a third party who can vouch for it. A sanitized story is reasonable, but nobody appears to have tested how much credibility redaction costs.

## Important findings

| # | Finding | Confidence | Reason |
|---|---|---|---|
| 1 | A credible third party changes outcomes. A former employer's letter raised callbacks 60 percent in South Africa [E-01]. Supervisor-based letters raised next-year employment 4.5 percent among New York City youth [E-05]. | High for new and low-skill workers; low for experienced developers | Two randomized programs in very different places, neither with professionals |
| 2 | Credibility features do much of the work. Certificates with a known brand and the holder's identity raised employment 17 percent. Certificates without them had no employment effect [E-02]. | High | Randomized comparison within one study |
| 3 | Detail helps. Freelancers given detailed public evaluations did better later than those given coarse ones [E-03]. | High for online marketplaces | Randomized, 952 workers hired |
| 4 | Credentials help the weakest profiles most. The bottom third gained 12 percent in new employment; the top third saw negligible effects [E-06]. A freelance platform showed the same pattern [E-07]. | High | Large experiment plus a separate observational study |
| 5 | Visible work records can move careers. When GitHub let people show anonymized counts of private work, people with higher counts moved to large firms 5.2 percent more often, relative to the average rate [E-11]. | Moderate | Good natural experiment with placebo tests, but a working paper from before AI coding tools |
| 6 | Generative AI has weakened polished text as a signal. The link between tailored letters and callbacks fell 52 percent on one platform, while reliance on work history rose 22 percent [E-17]. | High for that platform; moderate elsewhere | Two research teams, same platform; an online experiment agrees [E-18] |
| 7 | Clear writing still helps. Error-fixing software raised hiring 8 percent with no sign of employer regret [E-15]. | High | Very large field experiment |
| 8 | Portable digital credentials are not yet a working hiring signal. Employer use remains limited [E-22]. | Moderate | The source promotes credentials, so the admission runs against its interest |

**Persuasive is not the same as predictive.** Work sample tests predict job performance reasonably well (.33), close to job knowledge tests (.40) and structured interviews (.42). Years of experience barely predict it (.07) [E-10]. Those figures describe employer-run tests. They do not show that a self-made portfolio predicts performance, or that it wins interviews.

**Why signals work.** Signaling theory says a signal informs only if it is harder to produce for people who lack the skill. Tailored proposals once met that test. Before language models, a noticeably more tailored proposal was worth as much to employers as a $26 lower bid, and it predicted finishing the job. Afterward it did not [E-16]. The useful question about any evidence is therefore: could someone without this skill produce it cheaply today?

## Practical implications

### Evidence-strength ladder

Rows run from strongest to weakest overall. The ratings are my judgment. Citations mark the parts that rest on a source.

| Evidence type | What it proves | How forgeable | Cost to make | Cost for viewer to check | Best audience |
|---|---|---|---|---|---|
| Live work with the buyer (paid trial, pairing, structured technical interview) | Skill now, under observation; best link to performance [E-10] | Low in person; moderate remotely [E-09] | Medium, repeated each time | High | Hiring manager, consulting client |
| Reachable reference with a specific scope | Someone accountable saw the work [E-01, E-05] | Low to moderate; friends can inflate | Low money, years of goodwill | Medium: one call | Hiring manager, client |
| Detailed public evaluation on a platform | Past buyers were satisfied [E-03] | Low to moderate | Medium: needs a first job | Low | Freelance buyer |
| Accepted contributions to others' projects | Skill plus collaboration under review | Moderate; review history helps | High | Medium | Engineering manager |
| Proctored, identity-linked certification | Tested knowledge on a date [E-02] | Low if proctored | Medium | Low if the issuer is known | Recruiter, regulated buyer, early career |
| Published, peer-reviewed research | Original work that passed review | Claims are often wrong: 56 percent of faculty applicants listing publications had a problem entry [E-20] | Very high | Low, if a link is given | Research and specialist roles |
| Case study with a named client and a contact | Problem, judgment, outcome | Moderate | Medium | Medium | Client, executive |
| Working demo or own repository | The thing runs; not who built it | High since AI coding tools, unless explained live | Medium | Medium to high | Engineering manager |
| Sanitized case study, no contact | Reasoning and communication | High | Medium | Cannot be checked | Interview discussion, not screening |
| Measured outcome with no source | Little alone | Very high | Low | Cannot be checked | Useful only with a baseline and method |
| Unproctored quiz badge or completion certificate | Exposure to a topic | High | Low | Low | Early career only [E-06] |
| Tailored cover letter or polished prose | Clear writing | Very high [E-16, E-17] | Near zero | Low | Clarity, not proof |

### What to do with it

- **Match evidence to stage.** Recruiters in one vendor study spent a median of 31 seconds per resume and agreed with each other 64 percent of the time [E-14]. Deep proof is unlikely to be read then. Put one checkable fact and one link up front, and save the depth for the manager.
- **Lower the cost of checking.** Give the referee's role, the scope they can confirm, a link, a date, and your own contribution.
- **Separate your part from the team's.** This is good evidence of collaboration, and it survives a reference call.
- **Use AI for clarity, not for substance.** On one platform, people who spent more time editing AI drafts had higher offer rates. That is a correlation [E-17].

### When your best work is confidential

**Sanitization levels.** Choose the lowest level your agreements allow. If unsure, move up a level or ask.

| Level | What you share | Remaining proof |
|---|---|---|
| 0. Cleared | Named employer and facts, with written permission | Strong, checkable |
| 1. Public facts only | What the employer has already published, plus your role | Strong for context |
| 2. Generalized | "A payments company", ranges, no architecture details | Moderate if a referee confirms |
| 3. Pattern only | The type of problem and your reasoning | Weak on fact, useful on judgment |
| 4. Nothing written | Skill shown live on a new problem | Strong on skill, silent on history |

Removing the name may not be enough. A rare combination of industry, size, date, and technology can identify the employer.

**Four substitutes**

1. **Reconstructed problem.** Take a public problem of the same type, with public or synthetic data. Solve it from scratch and label it as a reconstruction.
2. **Reference by proxy.** Ask a former manager, client, or colleague to confirm scope and quality without confidential details. Agree on the wording first. Of the four, this has the closest causal support [E-01, E-05], though not for this population.
3. **Decision narrative.** One page: the constraint, the options, what you chose, what you gave up, and what you would change. Leave out names and exact figures. Offer it as interview material, because structured interviews are among the best predictors of performance [E-10].
4. **Clean-room demo.** Build on your own time and equipment, from public sources, without employer code, documents, or data. Keep dated notes and commit history.

**A fifth option for GitHub users.** The private contributions setting shows counts without repository details. This is the disclosure studied in [E-11]. Counts reveal volume, not quality, and they may mean less now that AI writes code. Check employer policy first, since activity patterns can also reveal something.

**Legal cautions.** This is general information about United States law, not legal advice. Rules differ by state and country, and a signed contract may be stricter.

- **Trade secrets** can include code, methods, designs, and business information, in any form. The owner must take reasonable steps to keep them secret, and the secrecy must have economic value. Disclosure in breach of a duty of secrecy can be misappropriation. Independent derivation is not an improper means [E-25].
- **Copyright** in work created within the scope of a job generally belongs to the employer, which is treated as the author [E-26]. Having written the code does not give you the right to publish it.
- **General skill and experience** are usually yours to use, but the line is unclear and courts have been inconsistent [E-28].
- **Side projects** may be covered by an assignment clause. California limits these clauses for inventions made on your own time and without employer resources, but not if the invention relates to the employer's business [E-27]. Do not assume other states match.
- Read the confidentiality agreement, invention clause, and publication policy first. For anything valuable or uncertain, get written permission or ask a lawyer.

## Supporting evidence

**Third-party testimony.** The New York study found no evidence that letters changed job search or confidence. The authors conclude that letters helped employers spot good matches [E-05]. In Uganda, soft-skill certificates raised high-ability managers' opinions of workers, and raised earnings among those employed [E-04].

**Social skills and collaboration.** German HR managers chose between randomized resume pairs. Signals of social skills raised interview invitations, as did signals of cognitive skill and maturity. The best signal varied with its relevance and credibility [E-13]. I found no comparable test of code reviews or team references.

**Developers behave as if public work matters.** Open source activity rose about 16 percent during job search, mostly in visible projects and in languages employers want [E-12]. This shows belief in the signal, not proof that it pays. The later GitHub study is stronger on payoff. Information that was already public showed no effect in its placebo tests, and gains were 2.7 times larger for people without an elite degree [E-11].

**AI and trust.** In an online experiment, ChatGPT access cut screening accuracy by 4 to 9 percent and narrowed the spread of rated quality by 54 percent. Evaluators were willing to pay 8 percent more for extra information [E-18]. Across thirteen experiments, people who disclosed AI use were trusted less [E-19]. That creates a real tension: honesty can carry a penalty. My recommendation is still never to misstate authorship. Explain what you decided and checked, and be ready to show it live.

**What employers verify.** In one vendor survey, 39.0 percent verify past employment for every hire, and 35.2 percent verify education every time [E-24]. If that is roughly right, many claims go unchecked, so offering easy verification may stand out. That last step is a hypothesis.

## Contradictory evidence

- **Certification can do nothing.** In Colombia, certifying existing skills helped local workers, but there was no evidence that it helped migrants, although those estimates are imprecise [E-08].
- **Advantage disappears with adoption.** The lone-certificate gain of 11 percent in interview chances (significant only at the 10 percent level) vanished as more applicants had certificates [E-02]. Advice that works for early adopters can fail once everyone follows it.
- **A major platform gave up on quiz badges.** LinkedIn retired Skill Assessments, saying hirers increasingly value examples of applied skill [E-21]. It published no data. I found no randomized study of those badges.
- **AI does not always damage signals.** It improved screening accuracy for writers from non-English-speaking countries [E-18]. Total hiring on the freelance platform did not measurably change [E-17].
- **A shift to work history favors incumbents.** If employers lean on reputation, newcomers may lose out [E-17]. "Harder to fake" is not the same as "fairer".
- **Provenance technology is not ready to carry the load.** An independent analysis found that the C2PA media standard misses its stated security goals and should not be used for high-stakes purposes yet [E-23]. Even when it works, provenance shows where a file came from, not whether its author is competent.
- **Fraud numbers are shaky.** The FBI has warned of deepfakes and stolen identities in applications for remote programming jobs [E-09], but it gave no rate. The vendor survey contradicts itself: 18.5 percent report meeting fraud, yet 22.9 percent report interviewing a proxy or suspected deepfake [E-24].

## Examples

These are invented illustrations, not real people or results.

**Claim, then evidence**

- Claim: "Expert in legacy modernization."
- Evidence: "Led the billing part of a three-year migration. My former director can confirm my scope. A public reconstruction of the cutover problem, with tests, is linked."

**Level 2 decision narrative**

> A mid-size payments company needed to retire a batch system without a long outage. We compared a full rewrite, a phased replacement, and a wrapper. I recommended the phased route because rollback mattered more than speed. It cost us months of running two systems. I would now build the reconciliation report first.

**Proxy reference request**

> Could you confirm three things if asked: I led the billing workstream, the rollout finished, and you would work with me again? Please leave out client names and system details.

**Outcome with honest limits**

> Nightly run time fell from about six hours to under one, measured from job logs over a month. Two other engineers worked on it. I designed the partitioning.

## Limitations

- The strongest causal studies cover young, low-experience, or freelance workers, mostly outside the United States. Applying them to senior developers is inference.
- Thirteen of the 28 sources were read only as abstracts. "Full-text" means I opened the document and checked the cited passages, not that I reviewed every appendix. Some web pages were read through an extraction tool.
- Several key AI papers are working papers. The two platform studies share one data source, so they are not fully independent.
- The headline 19 and 14 percent shifts from Galdin and Silbert are simulated, not observed [E-16].
- My searches for randomized tests of GitHub links, side projects, or portfolios on developer callbacks found none. Neither did a search on named versus anonymous case studies. These were a few searches, not a systematic review.
- Published research, talks, and patents got little coverage. I found evidence on inaccurate publication claims, not on what publications do for a developer's career.

## Recommendations

1. **Secure two or three specific, reachable references before you need them.** Ask while the work is fresh and agree on scope. It has the closest causal support of anything here, though not for senior developers.
2. **Build one deep, checkable artifact instead of many shallow ones.** Include your role, the trade-offs, and a way to verify.
3. **Be ready to reproduce your evidence live.** Treat every artifact as an invitation to a conversation.
4. **Buy certifications selectively.** They make most sense early in a career, in a career change, or where a buyer requires them.
5. **Do not invest in provenance credentials as a marketing tool yet.** Revisit when applicant systems display them.
6. **For confidential work, combine a proxy reference with a live or reconstructed demonstration.** Do not rely on a redacted story alone.
7. **For the program:** treat verification, not content generation, as the scarce capability. Store who can confirm each accomplishment and what may be disclosed.

Suggested confidence changes:

| Hypothesis | Suggested change | Why |
|---|---|---|
| PME-H02 (credible evidence builds trust) | Keep high, narrow the scope | Strong for thin records and identifiable vouchers; untested for senior developers |
| PME-H07 (AI can automate marketing work) | Keep moderate, split it | Editing for clarity helps; generated tailoring loses value as it spreads |
| PME-H10 (authentic evidence gains value as AI spreads) | Raise to moderate | Text lost signal value and reputation gained weight on one platform; not shown in salaried hiring |

Proposed new hypothesis: for developers with five or more years of experience, adding one reachable reference with a stated scope raises interview invitations more than adding a portfolio link.

## Outstanding questions

- Does a verified or proxy reference help experienced developers get interviews? (WI-0048)
- How much credibility does each sanitization level cost? (WI-0049)
- Do contribution counts still carry information now that AI writes code? (WI-0050)
- Does disclosing AI help in a portfolio reduce hiring chances, and does a live explanation remove the penalty?
- Unretrieved leads: the published journal version of the New York letters study, and employer survey data that 1EdTech has announced.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| E-01 | [Abel, Burger, Piraino 2020](https://doi.org/10.1257/app.20180666) | audit study + RCT | abstract |
| E-02 | [Carranza et al. 2022](https://doi.org/10.1257/aer.20200961) | RCT + audit study | full-text |
| E-03 | [Pallais 2014](https://doi.org/10.1257/aer.104.11.3565) | RCT | abstract |
| E-04 | [Bassi, Nansamba 2021](https://doi.org/10.1093/ej/ueab071) | RCT | abstract |
| E-05 | [Heller, Kessler 2021](https://doi.org/10.3386/w29579) | RCT | abstract |
| E-06 | [Athey, Palikot 2025](https://arxiv.org/abs/2405.00247) | RCT | full-text |
| E-07 | [Kassi, Lehdonvirta 2022](https://doi.org/10.3368/jhr.0519-10226r3) | observational panel | abstract |
| E-08 | [Busso et al. 2026](https://doi.org/10.1016/j.jdeveco.2026.103949) | RCT | abstract |
| E-09 | [FBI IC3 2022](https://www.ic3.gov/PSA/2022/PSA220628) | official alert | full-text |
| E-10 | [Sackett et al. 2022](https://doi.org/10.1037/apl0000994) | meta-analysis | full-text |
| E-11 | [Gupta, Nishesh, Simintzi 2026](https://www.hhs.se/contentassets/81903e30d0954d92aad4e5f5fefb5c62/simintzi_ssrn-4994837.pdf) | natural experiment | full-text |
| E-12 | [Abou El-Komboz, Goldbeck 2023](https://ideas.repec.org/p/rco/dpaper/453.html) | natural experiment | abstract |
| E-13 | [Piopiunik et al. 2018](https://doi.org/10.5282/ubm/epub.58075) | survey experiment | abstract |
| E-14 | [interviewing.io](https://interviewing.io/blog/are-recruiters-better-than-a-coin-flip-at-judging-resumes) | vendor judgment study | full-text |
| E-15 | [Wiles, Munyikwa, Horton 2025](https://doi.org/10.1287/mnsc.2024.04528) | RCT | abstract |
| E-16 | [Galdin, Silbert 2025](https://arxiv.org/abs/2511.08785) | observational + model | full-text |
| E-17 | [Cui, Dias, Ye 2026](https://arxiv.org/abs/2509.25054) | natural experiment | full-text |
| E-18 | [Cowgill et al. 2026](https://www.ifo.de/sites/default/files/docbase/docs/cesifo1_wp12508.pdf) | online experiment | full-text |
| E-19 | [Schilke, Reimann 2025](https://doi.org/10.1016/j.obhdp.2025.104405) | 13 experiments | abstract |
| E-20 | [Phillips et al. 2019](https://doi.org/10.1177/1556264619857843) | document audit | abstract |
| E-21 | [LinkedIn Help](https://www.linkedin.com/help/learning/answer/a1690529) | product notice | full-text |
| E-22 | [1EdTech 2026](https://www.1edtech.org/sites/default/files/media/docs/2026/Bridging%20the%20Gap_May%202026.pdf) | qualitative synthesis | full-text |
| E-23 | [Golaszewski et al. 2026](https://arxiv.org/abs/2604.24890) | security analysis | abstract |
| E-24 | [iprospectcheck 2026](https://iprospectcheck.com/2026-employer-hiring-survey/) | vendor survey | full-text |
| E-25 | [18 USC 1839](https://www.law.cornell.edu/uscode/text/18/1839) | statute | full-text |
| E-26 | [Copyright Office Circular 30](https://www.copyright.gov/circs/circ30.pdf) | official guidance | full-text |
| E-27 | [California Labor Code 2870](https://california.public.law/codes/labor_code_section_2870) | statute | full-text |
| E-28 | [Saunders, Golden 2018](https://papers.ssrn.com/abstract=3399277) | legal review | abstract |

## Praxis work items

- WI-0006: this research stream (active; the lead decides completion).
- WI-0048: test verified and proxy references for experienced developers (high).
- WI-0049: test sanitized case studies against named ones (high).
- WI-0050: recheck the GitHub private-contribution result in the AI coding era (medium).
