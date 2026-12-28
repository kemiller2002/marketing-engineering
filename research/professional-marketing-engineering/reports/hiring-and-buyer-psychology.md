# Hiring and Buyer Psychology: What Influences the People Who Decide

Status: research report, 2026-12-28. Agent: pme-psychology.

## Executive summary

People who screen professionals decide quickly, disagree with each other, and often misstate why they decided. In one study with 76 technical recruiters, two recruiters reading the same resume agreed 64% of the time, and their picks were right 55% of the time [C-06]. That study comes from a vendor, but it is the closest evidence we found to developer hiring.

Self-presentation works. It moves interview ratings more than it tracks later job performance [C-08] [C-09]. This cuts both ways. Clear communication helps a strong developer who has been too quiet. It also means a good impression is not proof of skill, and careful employers discount it.

Proof that costs something to fake is gaining value over polished text. On one freelance platform, the link between a tailored cover letter and a callback fell by 52% after an AI writing tool arrived. The link between reputation scores and callbacks rose by 22% [C-21]. Yet language models used as screeners preferred AI-written resumes in simulation [C-23]. A document may now face two readers with opposite tastes.

Much of the outcome is outside the candidate's control. Audit experiments show persistent discrimination at first contact, concentrated in some firms [C-16] [C-17]. A marketing method that ignores this will blame people for other people's bias.

**What is not known:** we found no randomized study showing that outcome statements, case studies or business framing raise interview rates for experienced software developers. That is the campaign's central advice, and it is still inference.

## Important findings

**1. First impressions carry real weight, but the famous numbers are weak. Confidence: moderate.** In structured interviews for internships, early impressions correlated with offers (r = .22) and interviewer ratings (r = .42). Perceived competence carried over to separate interviewers. Liking and similarity did not [C-05]. An older meta-analysis put the accuracy of judgments from under five minutes of behavior at r = .39, with no gain from watching longer [C-04]. Neither study is about written profiles. The popular "7.4 seconds per resume" figure comes from a job site report that does not state how many recruiters took part [C-07]. A better documented study found a median of 31 seconds [C-06]. Treat both as signs of brief attention, not as constants.

**2. Resume screening is noisy. Confidence: moderate.** When two recruiters judged the same resume, their estimates of its chance of passing differed by 41 percentage points on average [C-06]. One rejection therefore says little about the resume. Any test of a new resume needs many decisions, not a few anecdotes.

**3. Stated and actual reasons differ. Confidence: moderate.** Recruiters most often said they rejected a resume for a missing skill. The strongest predictor of rejection was the absence of a well-known employer. Experience at a top firm made a "yes" 35% more likely [C-06]. Interviews at elite professional service firms found that cultural similarity often outweighed concerns about productivity [C-18]. Employers' interest in a candidate also mixes with their belief that the candidate would accept [C-19]. Asking recruiters what they want is a weak research method on its own.

**4. The best predictors of performance are not the most common marketing claims. Confidence: high on rank, moderate on size.** A 2022 re-analysis cut many earlier estimates by .10 to .20 [C-01]. The table shows how well each method predicts rated job performance [C-02].

| Method | Older estimate | Revised estimate |
|---|---|---|
| Structured interview | .51 | .42 |
| Job knowledge test | .48 | .40 |
| Work sample test | .54 | .33 |
| General mental ability test | .51 | .31, later updated to .23 |
| Unstructured interview | .38 | .19 |
| Years of job experience | .18 | .07 |

The average hides a wide range: for structured interviews the 80% interval runs from .18 to .66 [C-02]. "Ten years of experience" is close to uninformative by itself. Work samples and job knowledge carry more. These figures describe employer tests, so they do not prove that a self-selected portfolio has the same value.

**5. Self-promotion helps in interviews, and the field effect is smaller than the lab effect. Confidence: moderate.** Self-focused tactics had a corrected correlation of .24 with interview ratings, against .17 for tactics that flatter or build rapport. The self-focused figure was .28 in labs and .16 in the field. On the job the pattern changes: other-focused tactics related to performance ratings (.25), while the self-focused link was not statistically significant [C-08]. Advice that works for getting hired may not work for getting promoted.

**6. Promotion has unequal costs. Confidence: high that gaps exist, moderate on what to do.** Women rated their own work lower than men on math and science tasks, even when potential employers would see it [C-11]. A replication confirmed a gap of about 13 points on a 100-point scale [C-12]. "Just promote yourself more" is not a safe fix. Women who behaved dominantly paid a larger penalty than men in likability (d = -0.19) and hireability (d = -0.58). The likability cost came from explicit dominance, not implicit forms, and perceived competence did not suffer [C-10]. One experiment found similar penalties for older women and younger men [C-13].

**7. Praise from others beats self-praise. Confidence: moderate.** In three experiments, a person was seen more favorably when someone else made the case, even a paid agent [C-15]. Humblebragging did worse than plain bragging because it seemed insincere [C-14].

**8. Verified performance changes outcomes for unknown workers. Confidence: high for entry-level online work.** In a randomized experiment, 952 inexperienced workers were hired and given public evaluations. Both the job and the more detailed evaluation improved later employment [C-28]. This is the strongest causal evidence here that credible third-party proof creates opportunity.

**9. Clear writing helps, but tailored writing is losing its value as a signal. Confidence: high for the first on platforms, moderate for the second.** Non-generative writing help raised hiring by 8% and wages by 10% in an experiment with nearly half a million jobseekers [C-20]. Before generative AI, one standard deviation more tailoring was worth about as much as a $26 lower bid. That value then fell sharply [C-22].

**10. Machine screeners have their own biases. Confidence: moderate in simulation, low for deployed systems.** After quality controls, large language models were 67 to 82 percentage points more likely to pick their own version of a resume than the human one. Smaller models showed much less bias [C-23]. Embedding models favored White-associated names in 85.1% of cases [C-24]. Neither study observed a real employer's pipeline.

**11. Business buyers decide in groups and look for safety. Confidence: low, because the sources are weak.** A Gartner survey of 632 buyers reported "unhealthy conflict" in 74% of buying teams, and better deals where the group agreed [C-29]. In a 1992 survey of 253 organizations, reputation and experience in the client's industry ranked as the top two criteria for choosing consultants [C-31]. Vendor and dated sources point the same way, but neither observed decisions.

## Practical implications

- **Write for a 30-second reader, then for a careful one.** Put role fit, strongest relevant evidence and context in the first few lines. Link to detail. (Inferred from [C-06].)
- **State facts, not adjectives.** "Cut the nightly batch from 6 hours to 40 minutes; I designed the partitioning, two colleagues built the loader" is a checkable claim. It is assertive about the work, not dominant over people. Whether this wording avoids backlash is a hypothesis, not a finding.
- **Move praise to other people.** Ask for specific, truthful references about one piece of work.
- **Replace years with samples.** Offer a work sample, a design record or a walk-through of a decision.
- **Explain unknown employers.** If pedigree drives screening, an unfamiliar company needs one line on its scale and difficulty. This is untested.
- **Prefer structured processes.** When candidates have a choice, employers with structured interviews and work samples offer a fairer reading of skill.
- **Use AI to edit, not to invent or to mass-produce.** Do not add hidden text or false keywords to influence a screening model.
- **Do not read one rejection as a verdict.** Track rates across many comparable applications.

### Audience guide: communicating value honestly

Audience needs below combine the cited evidence with judgment. The last column marks how strong the basis is.

| Audience | Main question | Give them | Avoid | Basis |
|---|---|---|---|---|
| Recruiter | Does this person fit the opening, and will the manager agree? | Exact role match, core skills used recently, level, location, context for unknown employers | Dense history, vague slogans, unexplained gaps in fit | Moderate [C-06] |
| Automated screener | Does the text match the posting? | Plain headings, standard skill names that are true, clean writing | Hidden prompts, copied postings, claimed skills you lack | Low for real systems [C-23] [C-24] |
| Hiring manager | Can this person do our work, with our team? | Work sample, a decision with tradeoffs, your part versus the team's part | Tool lists, claiming team results as your own | Moderate [C-02] [C-08] |
| Interview panel | Is the evidence consistent across interviewers? | Two or three prepared, detailed accounts that hold up under follow-up | Flattery, humblebragging, overclaiming | Moderate [C-05] [C-08] [C-14] |
| Executive | What changed for the business, and what was the risk? | One outcome, its baseline, the choice made and its cost | Technical inventory, invented financial figures | Low: no direct study retrieved |
| Consulting client | Have you solved this in a business like mine? Is hiring you safe? | Similar case, reference in the same industry, small first step, honest limits | Broad capability lists, pressure | Low to moderate [C-31] [C-28] |
| Buying committee | Can we all defend this choice? | One shared page each member can forward: problem, options, risk, cost, exit | Different promises to different members | Low [C-29] |
| Current manager | Is this person reliable and good to work with? | Regular short updates, credit to others, link to team goals | Interview-style self-promotion | Moderate [C-08] |

## Supporting evidence

The strongest designs here are the randomized field experiments on writing help [C-20], hiring with public evaluations [C-28] and AI-led interviews [C-25], plus the large audit study [C-16]. In the interview experiment, 70,884 applications for customer service jobs were covered. Applicants interviewed by an AI voice agent, then judged by human recruiters, were 12% more likely to get an offer, with no loss of productivity [C-25]. The authors link the gain to more consistent interviews. That fits the ranking of structured over unstructured interviews [C-02].

Trust research supports showing three things, not one: ability, goodwill and integrity [C-26]. For a developer, the honest limits section of a case study may serve the third. That is a hypothesis.

Evidence also suggests that evaluators overrate their own judgment. Across 15 firms, managers who overruled job tests more often ended up with worse hires [C-27].

## Contradictory evidence

- **Quick impressions are partly valid.** It would be wrong to call them pure bias. Early competence ratings predicted other interviewers' views [C-05], and thin slices had moderate accuracy in other settings [C-04].
- **Selection validity is disputed.** Other researchers argue the revised figures correct too little for restricted samples [C-03]. The exact values may move. The low rank of years of experience held in both the older and the revised tables.
- **AI text helps and hurts.** Access to the AI cover letter tool raised a worker's callbacks by 5.2%, an estimate the authors call not robust, while the value of tailoring as a signal fell [C-21]. An individual may gain from a tool that makes everyone's text less informative.
- **Humans and machines may reward different things.** Employers shifted toward reputation [C-21]. Model screeners shifted toward model-like text [C-23]. This qualifies PME-H10: authentic evidence is not automatically rewarded.
- **The field effect of self-promotion is modest.** The .16 field estimate [C-08] is much lower than the .47 for impression management in an earlier meta-analysis [C-09], which defined tactics differently.
- **Average gender gaps in callbacks may be near zero.** The audit of 108 large firms found no significant average gap, but large differences by firm in both directions [C-16].

## Examples

**Illustrative rewrite (invented, not a real person).**

- Weak: "Passionate senior engineer with 12 years of experience in Java, AWS and Kubernetes."
- Recruiter version: "Senior backend engineer, payments. Java and AWS in production through 2026. Looking for staff-level platform roles, remote in the U.S."
- Manager version: "Led the split of a payment service handling refunds. I chose an incremental migration over a rewrite because we could not stop releases. Here is the decision record, including what I would change."
- Client version: "I help payment teams replace aging refund systems without stopping releases. A former client's engineering lead can describe the last one. We can start with a two-week review."

All versions draw on one set of facts. Only the emphasis changes. If the facts differ between versions, something is wrong.

**Real case of a signal losing value.** Freelancer.com employers used tailored proposals to spot able workers. After AI writing tools spread, tailoring stopped predicting who would finish the job [C-22].

## Limitations

- Most platform evidence covers freelancers, often from two studies of the same site [C-21] [C-22]. Salaried software hiring may differ.
- The most relevant developer study is vendor-run and scored recruiters against mock interviews, not job results [C-06].
- Many papers were read as abstracts only. The table below says which.
- Correlations in interview research mix persuasion with real ability.
- Buyer evidence is thin. Three of the buyer sources were seen only in search results because the pages refused access or were not available [C-29] [C-30] [C-31].
- Most samples are from the United States and other Western countries.
- Searches for controlled studies of experienced developers' resumes, and for conjoint studies of recruiter preferences, returned nothing usable. The search was not exhaustive.

## Recommendations

1. Build the method around **checkable claims plus third-party confirmation**, not around polish.
2. Teach **two registers**: self-focused evidence for interviews, and team-focused communication inside a job.
3. **Never prescribe uniform assertiveness.** Offer several honest styles, and state the backlash evidence openly.
4. Treat employer or buyer **interviews as hypothesis sources**. Confirm with observed choices.
5. Remove "recruiters spend 7 seconds" from any Echelon material, or label it as an undocumented vendor figure.
6. Do not sell "beat the ATS" tactics. The evidence is simulated and the ethics are poor.
7. Track vendor claims such as "95% of hidden buyers are more receptive after strong thought leadership" [C-30] as stated attitudes only.
8. Run the randomized rating study in WI-0036 before making strong claims about case studies.

## Outstanding questions

- Which evidence format changes real decisions for experienced developers? (WI-0036)
- Does the fall in the value of tailored text hold for salaried software jobs? (WI-0038)
- How do small firms choose a software consultant? (WI-0040)
- Do honest statements of limits raise or lower trust in a professional profile? Not researched here.
- Which screening models do employers actually use, and how do they rank human-edited AI text? Unknown.
- Unretrieved leads: the original Ladders eye-tracking report, and a Sheffield Hallam paper on how clients buy consultancy (access blocked).

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| C-01 | Sackett, Zhang, Berry, Lievens (2022), [Revisiting meta-analytic estimates of validity in personnel selection: Addressing systematic overcorrection for restriction of range](https://doi.org/10.1037/apl0000994) | re-analysis of meta-analyses | abstract |
| C-02 | Sackett, Zhang, Berry, Lievens (2023), [Revisiting the design of selection systems in light of new findings regarding the validity of widely used predictors](https://doi.org/10.1017/iop.2023.24) | meta-analytic summary table and commentary | full-text |
| C-03 | Oh, Le, Roth (2023), [Critique of the Sackett et al. (2022) advice on range restriction corrections in concurrent validation studies](https://doi.org/10.1037/apl0001078) | methodological critique | search-snippet |
| C-04 | Ambady, Rosenthal (1992), [Thin slices of expressive behavior as predictors of interpersonal consequences: A meta-analysis](https://doi.org/10.1037/0033-2909.111.2.256) | meta-analysis | abstract |
| C-05 | Barrick, Swider, Stewart (2010), [Initial evaluations in the interview: Relationships with subsequent interviewer evaluations and employment offers](https://doi.org/10.1037/a0019918) | observational field study of interviews | abstract |
| C-06 | interviewing.io with Learning Collider (2024), [Are recruiters better than a coin flip at judging resumes?](https://interviewing.io/blog/are-recruiters-better-than-a-coin-flip-at-judging-resumes) | incentivized rating study compared with mock interview outcomes | full-text |
| C-07 | Susan Gygax (2020), [Is the 6-Second Resume Scan a Myth?](https://www.ere.net/articles/is-the-6-second-resume-scan-a-myth) | practitioner critique of a vendor study | full-text |
| C-08 | Peck, Levashina (2017), [Impression Management and Interview and Job Performance Ratings: A Meta-Analysis of Research Design with Tactics in Mind](https://doi.org/10.3389/fpsyg.2017.00201) | meta-analysis | full-text |
| C-09 | Barrick, Shaffer, DeGrassi (2009), [What you see may not be what you get: Relationships among self-presentation tactics and ratings of interview and job performance](https://doi.org/10.1037/a0016532) | meta-analysis | abstract |
| C-10 | Williams, Tiedens (2016), [The subtle suspension of backlash: A meta-analysis of penalties for women's implicit and explicit dominance behavior](https://doi.org/10.1037/bul0000039) | meta-analysis | abstract |
| C-11 | Exley, Kessler (2022), [The Gender Gap in Self-Promotion](https://doi.org/10.1093/qje/qjac003) | online experiments | abstract |
| C-12 | Cameron, Chadim, Heine, Palut (2026), [A Comment On: The Gender Gap in Self-Promotion (Exley and Kessler, QJE 2022)](https://doi.org/10.5281/zenodo.24894832) | replication report | full-text |
| C-13 | Krings, Manoharan, Mendes de Oliveira (2022), [Backlash for high self-promotion at hiring depends on candidates' gender and age](https://doi.org/10.1111/ijsa.12410) | experiment | abstract |
| C-14 | Sezer, Gino, Norton (2018), [Humblebragging: A distinct and ineffective self-presentation strategy](https://doi.org/10.1037/pspi0000108) | 9 studies including a diary study and a field experiment | abstract |
| C-15 | Pfeffer, Fong, Cialdini, Portnoy (2006), [Overcoming the Self-Promotion Dilemma: Interpersonal Attraction and Extra Help as a Consequence of Who Sings One's Praises](https://doi.org/10.1177/0146167206290337) | three experiments | abstract |
| C-16 | Kline, Rose, Walters (2022), [Systemic Discrimination Among Large U.S. Employers](https://doi.org/10.1093/qje/qjac024) | correspondence audit experiment | abstract |
| C-17 | Quillian, Lee (2023), [Trends in racial and ethnic discrimination in hiring in six Western countries](https://doi.org/10.1073/pnas.2212875120) | meta-analysis of field experiments | abstract |
| C-18 | Rivera (2012), [Hiring as Cultural Matching: The Case of Elite Professional Service Firms](https://doi.org/10.1177/0003122412463213) | interviews and participant observation | abstract |
| C-19 | Kessler, Low, Sullivan (2019), [Incentivized Resume Rating: Eliciting Employer Preferences without Deception](https://doi.org/10.1257/aer.20181714) | incentivized rating experiment | abstract |
| C-20 | Wiles, Munyikwa, Horton (2025), [Algorithmic Writing Assistance on Jobseekers' Resumes Increases Hires](https://doi.org/10.1287/mnsc.2024.04528) | randomized field experiment | abstract |
| C-21 | Cui, Dias, Ye (2026), [Signaling in the Age of AI: Evidence from Cover Letters](https://arxiv.org/abs/2509.25054) | difference-in-differences | full-text |
| C-22 | Galdin, Silbert (2025), [Making Talk Cheap: Generative AI and Labor Market Signaling](https://arxiv.org/abs/2511.08785) | reduced-form demand model and structural simulation | full-text |
| C-23 | Xu, Li, Jiang (2026), [AI Self-preferencing in Algorithmic Hiring: Empirical Evidence and Insights](https://arxiv.org/abs/2509.00462) | controlled resume experiment and simulation | full-text |
| C-24 | Wilson, Caliskan (2024), [Gender, Race, and Intersectional Bias in Resume Screening via Language Model Retrieval](https://doi.org/10.1609/aies.v7i1.31748) | simulated resume audit | full-text |
| C-25 | Jabarian, Henkel (2026), [Voice AI in Firms: A Natural Field Experiment on Automated Job Interviews](https://arxiv.org/abs/2607.28222) | natural field experiment | full-text |
| C-26 | Colquitt, Scott, LePine (2007), [Trust, trustworthiness, and trust propensity: A meta-analytic test of their unique relationships with risk taking and job performance](https://doi.org/10.1037/0021-9010.92.4.909) | meta-analysis | abstract |
| C-27 | Hoffman, Kahn, Li (2017), [Discretion in Hiring](https://doi.org/10.1093/qje/qjx042) | observational study of job test introduction | abstract |
| C-28 | Pallais (2014), [Inefficient Hiring in Entry-Level Labor Markets](https://doi.org/10.1257/aer.104.11.3565) | randomized field experiment | abstract |
| C-29 | Gartner (2025), [Gartner Sales Survey Finds 74% of B2B Buyer Teams Demonstrate Unhealthy Conflict During the Decision Process](https://www.gartner.com/en/newsroom/press-releases/2025-05-07-gartner-sales-survey-finds-74-percent-of-b2b-buyer-teams-demonstrate-unhealthy-conflict-during-the-decision-process) | vendor survey | search-snippet |
| C-30 | Edelman and LinkedIn (2025), [2025 B2B Thought Leadership Impact Report](https://www.edelman.com/expertise/Business-Marketing/2025-b2b-thought-leadership-report) | vendor survey | search-snippet |
| C-31 | Dawes, Dowling, Patterson (1992), [Criteria used to select management consultants](https://doi.org/10.1016/0019-8501(92)90015-l) | survey | search-snippet |

## Praxis work items

| ID | Role |
|---|---|
| WI-0004 | This stream |
| WI-0036 | Test which evidence formats change recruiter and manager decisions |
| WI-0038 | Replicate the cover letter result outside Freelancer.com |
| WI-0040 | Find independent evidence on how small firms choose software consultants |
