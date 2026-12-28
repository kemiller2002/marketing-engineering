# AI and automation: could one person have a marketing department?

Status: research report, 2026-12-28. Agent: pme-ai.

## Executive summary

An individual can already have a useful AI-assisted marketing **back office**. They cannot safely have an autonomous marketing department. The evidence supports a system that gathers, organizes, drafts and checks. It does not support one that claims, sends, connects or applies on its own.

Four results drive this conclusion:

1. **Help with clarity works.** In a randomized field experiment with nearly half a million jobseekers, non-generative writing help raised hires by 8% and wages by 10% [L-01]. That tool corrected writing. It did not invent content.
2. **Unchecked generation invents careers.** In one controlled benchmark, an automated resume pipeline made at least one unsupported claim in 96.7% of outputs. A strict prompt still left problems in 50.0%, and a human reviewer working alone left them in 75.0% [L-05].
3. **Polish loses value as it becomes cheap.** After one freelance platform added an AI cover-letter tool, the link between tailored text and callbacks fell by about half. Employers leaned more on reputation [L-02].
4. **Review is the main cost.** In the rough model below, a month of model use costs about $12 to $22. The person's own review takes about 10 hours. Review time per item is an assumption and needs measuring.

We found no trial of an integrated personal marketing system. The full concept remains unproven.

## Important findings

| # | Finding | Confidence | Reason |
|---|---|---|---|
| F1 | Correcting and clarifying true resume content can raise hires | High for that platform, moderate elsewhere | Very large randomized experiment, but one online labor market and mostly new entrants [L-01] |
| F2 | Generative resume rewriting adds unsupported claims by default | High for direction, low for the exact rate | Three separate studies agree on direction [L-05] [L-06] [L-07]; two used synthetic resumes and all used different detectors |
| F3 | Neither a strict prompt nor one human reviewer is enough alone | Moderate | One 180-run experiment with a single reviewer, who was also the author [L-05] |
| F4 | AI tailoring gives an early individual gain, then weakens the signal for everyone | Moderate | Platform study and structural model agree [L-02] [L-03]; the callback gain itself was not robust |
| F5 | Fully autonomous multi-step work is not reliable enough for actions that affect reputation | Moderate, and dated | The best agent finished 30% of simulated office tasks [L-17]; an earlier benchmark found consistency under 25% over eight tries [L-18]. Newer models may do better |
| F6 | AI advice does not help everyone, and can hurt weaker performers | Moderate | Randomized trial of 640 Kenyan entrepreneurs: no average effect, about 10% worse for low performers [L-13] |
| F7 | Agreeable AI is a real hazard for positioning advice | Moderate | Eleven models affirmed users 49% more often than people did, and users preferred this [L-19]; the setting was personal conflict, not careers |
| F8 | Using the EDF method as an AI reasoning procedure adds no measurable diagnostic benefit | High within its scope | Internal preregistered tests on 24 synthetic cases found practical equivalence in the sensitivity analysis; the primary analysis was less precise [L-29] |

### What this means for the thirteen proposed roles

"Automate" means it can run without asking. "Judgment" means the person decides from an AI draft. "Approve" means a specific yes is needed for each external act. The mode column is our proposal, inferred from the evidence.

| Role | Feasible today? | Main failure modes | Mode |
|---|---|---|---|
| Professional discovery | Yes, as a guided interview. AI-led interviews were associated with more hiring-relevant information in a 70,000-person experiment [L-09]. That was employer screening, not self-discovery | Leading questions, flattery, forgetting unusual experience | Automate questions; judgment on answers |
| Market intelligence | Partly. Low-cost occupational suggestions raised interviews in one trial [L-12] | Stale postings, crowding: benefits vanished when many jobseekers got the same advice [L-11] | Automate gathering; judgment on conclusions |
| Positioning | Draft options only. No trial found | Sycophancy [L-19], generic claims | Judgment |
| Competitive intelligence | Yes for public pages the person may lawfully read | Copying rivals, prohibited scraping [L-27] | Automate within permitted sources |
| Accomplishment documentation | Yes, from the person's own notes | Invented metrics, lost qualifiers, team work claimed as individual work [L-05] | Judgment on every claim |
| Evidence verification | Partly. It can compare text with sources and flag gaps | Cannot know whether a source is true; false reassurance | Automate flags; judgment on truth |
| Portfolio management | Yes for freshness, links and version checks | Confidential detail, silent claim drift | Automate checks; approve publishing |
| Content development | Yes for drafts. A trial found 40% less time and 18% better quality on writing tasks [L-14] | Sameness [L-20], invented facts, loss of voice | Judgment; approve publishing |
| Relationship management | Yes for reminders and private drafts | Impersonation, contact privacy, tone, mass outreach | Automate reminders; approve every message |
| Opportunity discovery | Yes for a shortlist | Crowding [L-11], poor fit, narrow search | Automate shortlist; approve applications |
| Interview preparation | Yes for rehearsal. Evidence is mixed (below) | Memorized or invented answers | Automate practice; judgment on content |
| Clarity reassessment | Yes for scheduled prompts. No outcome trial found | Automatic optimism; quiet edits to criteria | Automate reminders; judgment on beliefs |
| EDF diagnosis | Not as an AI performance booster [L-29]. It may help people discuss a diagnosis, which is untested | Neat structure mistaken for truth | Judgment; use ordinary AI analysis first |

## Practical implications

**Build an evidence assistant before a content machine.** Drafting is the easy part. The scarce part is a set of true, permitted and well-described accomplishments. The [evidence repository design](evidence-repository-design.md) covers that record.

**Use two controls together.** Give the model only approved evidence and forbid additions. Then show the person a line-by-line comparison with the source. This pairing is a reasoned proposal: the study that tested each control did not test the pair [L-05].

**Check small words, not just big lies.** The reviewer caught every invented identity. Only 54.5% of dropped qualifiers and plausible new claims were removed [L-05]. Words such as "helped", "led", "about" and "in testing" need their own check.

**Expect volume to disappoint.** We found no independent trial showing that automated mass application improves offers. Advice given to a few jobseekers helped. The same advice given to many did not [L-11].

### Permission matrix

This is a proposed default. A person may tighten it. "Never" items should not have an override.

| Action | Read-only agent | Drafting agent | Person |
|---|---|---|---|
| Read approved evidence | Allowed, logged | Allowed, logged | Owns |
| Read private or restricted evidence | Not by default | Only for a named task | Grants and revokes |
| Search public sources where the site's terms allow automated access (Indeed does not without permission [A-46]) | Allowed | Allowed | Sets scope |
| Create a private draft | No | Allowed | Reviews |
| Add or raise the strength of a claim | No | Propose only | Must confirm |
| Mark a claim verified | No | Propose only | Must confirm, with a source |
| Edit a live profile, site or repository | No | Prepare a change | Approves each change |
| Send a message, connect, comment or post | No | Prepare text | Approves each item, sends personally by default |
| Submit an application | No | Prepare packet | Approves each item |
| Share contacts or calendar data with a new service | No | No | Explicit approval |
| Accept terms, spend money or negotiate | No | Prepare options | Acts personally |
| Impersonate, invent testimonials, share passwords, evade site limits | Never | Never | Not offered |

LinkedIn's current help page allows authorized agentic tools and official interfaces. It bars unauthorized software, including AI agents that copy data or automate activity on its website. Violations can lead to account restriction [L-27]. Terms change, so record the date checked.

### Rough cost model

**Known prices.** On 2026-12-28, one vendor listed its large model at $4 per million input tokens and $20 per million output tokens. Its mid-size model was $2 and $10. Web search was $10 per 1,000 searches [L-28]. One vendor is used for illustration. This is not a recommendation, and this research agent runs on a model from the same vendor.

**Assumptions, not measurements.** Every quantity below is ours. Review minutes include reading, correcting and approving. "Manual" means doing the same task without AI.

| Monthly task | Units | Input / output tokens per unit | Searches per unit | Review min. per unit | Manual min. per unit | Model cost (large model) |
|---|---|---|---|---|---|---|
| Evidence intake | 2 | 150k / 15k | 0 | 30 | 75 | $1.80 |
| Market and competitor scan | 4 | 300k / 10k | 40 | 15 | 60 | $7.20 |
| Opportunity shortlist | 4 | 300k / 10k | 10 | 20 | 60 | $6.00 |
| Tailored resume plus check | 6 | 60k / 12k | 0 | 20 | 60 | $2.88 |
| Content piece | 2 | 100k / 15k | 5 | 45 | 240 | $1.50 |
| Follow-up message | 12 | 10k / 1k | 0 | 4 | 8 | $0.72 |
| Interview preparation | 2 | 80k / 20k | 0 | 45 | 75 | $1.44 |
| Reassessment | 1 | 100k / 8k | 0 | 30 | 60 | $0.56 |
| **Total** | | 3.64M / 0.272M | 210 | **578 (9.6 h)** | **1,776 (29.6 h)** | **$22.10** |

The same volume on the mid-size model costs $12.10. If a person values time at $60 an hour (assumed), review costs $578, or about 26 times the large-model bill. Five times the usage would cost $110.50, still below review cost. The assumed time saving disappears if hands-on time triples to about 30 hours. Setup, software, retries and maintenance are excluded.

Treat the savings with suspicion. In one randomized trial, experienced developers expected AI to cut their time by 24%. It increased it by 19%, and they still believed it had helped [L-15].

### AI-assisted compared with human workflows

| Dimension | Person alone | AI-assisted, person approves | Human coach or specialist | Autonomous agent |
|---|---|---|---|---|
| Cash cost | Low | About $12 to $22 of model use in this scenario, plus tools | One marketplace shows portfolio coaches from $40 to $600 a month [L-30] | Low model cost, high cost of errors |
| Quality | Varies with writing skill | Clearer text is well supported [L-01] [L-14]; accuracy depends on checks | Not measured here | Fabrication likely without controls [L-05] |
| Effectiveness | Baseline | Positive for some components, unknown for the whole system | No matched comparison found | No independent benefit found |
| Review burden | Self-editing | Moderate and constant | Meetings plus checking the coach's text | Appears low, but shifts to cleanup and reputation repair |
| Best use | Judgment, relationships, truth | Repetition, retrieval, drafting, practice | Challenge, accountability, market experience | Internal checks that can be undone |

## Supporting evidence

**Clarity help.** The resume experiment found no evidence that employers were less satisfied with treated workers [L-01]. The authors read this as clearer writing helping employers see ability. This is the best causal evidence in the stream.

**Drafting speed.** A preregistered experiment with 453 professionals found less time and higher rated quality [L-14]. Tasks were short and self-contained. A review of 106 experiments found human and AI combinations gained more in content creation than in decisions. On average the pair did worse than the better of the two alone (g = -0.23) [L-16]. That supports AI drafts and human decisions kept as separate steps, though it does not test marketing.

**Fabrication.** The three studies disagree on size but not on direction. One recorded 2.48 to 5.36 detected errors per resume without defenses [L-06]. Another flagged 37% to 74% of rewritten sentences as unsupported, using older real resumes and open-weight models [L-07]. In the third, a newer model still showed a 90.0% baseline rate across 20 outputs [L-05].

**Signal loss.** A structural model of another freelance market estimated what happens if written applications stop revealing ability. Workers in the top fifth of ability were hired 19% less often, and those in the bottom fifth 14% more often [L-03]. This is a simulated outcome, not an observed one.

**Editing.** On the freelance platform, over 75% of AI-generated letters appear to have been finalized within one minute. More editing went with more offers, even when comparing the same worker over time [L-02]. This is a correlation. Workers may edit more when a job suits them.

**Privacy.** In a test of agents passing messages to each other, unprotected handoffs leaked restricted context in 52.2% of cases. A purpose-built filter cut internal leakage to 1.8% [L-26]. A department of agents therefore adds privacy risk that a single assistant does not have.

**Employer-side AI.** In a natural field experiment, applicants interviewed by an AI voice agent were 12% more likely to receive an offer. People still made the hiring decisions [L-09]. This shows structured questioning can work. It does not show that a candidate-side agent works.

## Contradictory evidence

- **Machines may reward machine writing.** In simulated hiring, applicants who used the same model as the screener were 23% to 60% more likely to be shortlisted than equal applicants with human-written resumes [L-08]. This is a real private incentive to use AI. It is also a simulation.
- **Readers may not mind.** AI-altered LinkedIn-style posts showed no detectable trust loss. Readers identified them at 49% accuracy, near chance [L-24]. An observational study of nearly one million LinkedIn posts linked AI writing to more engagement [L-23]. Engagement is not a professional outcome.
- **But labels can hurt.** Another experiment (N = 547) found that people rated communication involving AI as less trustworthy and less useful [L-25]. Hidden use and labeled use are different treatments.
- **A strict prompt sometimes suffices.** One study reached zero detected errors with a capable model at low randomness. The result did not hold across weaker models or other settings, and its detector was narrow [L-06].
- **AI can improve screening for some groups.** Applicant access to ChatGPT lowered screening accuracy by 4% to 9% overall in experiments. It improved accuracy for senders from non-English-speaking countries [L-04].
- **Interview practice is mixed.** A simulator raised six-month employment odds in a small trial of people leaving prison (N = 101, odds ratio 3.76) [L-31]. In a negotiation study (N = 267), a plain handbook beat two AI coaches on usability and empowerment [L-22].

## Examples

**Safe use.** A developer supplies an approved record: "Contributed the retry logic to a team migration." The assistant drafts three resume lines. A checker flags "Led the migration" because "led" is not in the source. The developer rejects it, then approves the exact wording.

**Unsafe use.** An agent reads a posting that asks for two cloud platforms. The developer has used one. The agent adds the second to improve the match, submits the application and prepares interview answers around it. One early error now shapes the whole process. The fabrication study describes this path [L-05].

**Relationship boundary.** An agent may remind someone to thank a former colleague and suggest a topic from private notes. The person writes or edits the message, sends it, and answers honestly if asked whether AI helped.

## Limitations

- Most outcome studies tested one component. None tested the thirteen-role system.
- Freelance platforms, job applications and salaried software hiring differ.
- Several key papers are recent preprints. Many were read only as abstracts, as marked below.
- Agent benchmarks age quickly. The 30% figure should not be read as the ability of December 2026 models.
- LLM-written reference letters showed gender bias in language and content [L-21]. We did not find a matched test on self-written career records.
- The cost model uses assumed volumes and review times.

## Recommendations

1. Start with four functions: evidence intake, source-linked drafting, opportunity shortlist and interview rehearsal.
2. Require a source link for every factual claim. Block release when one is missing.
3. Make disagreement a feature. Ask for the strongest case against each positioning option, without showing the user's favorite first.
4. Set a cap on external actions, such as five considered applications a week. The number is a starting point, not a finding.
5. Keep one assistant with narrow permissions. Add separate agents only when a test shows benefit.
6. Do not market EDF as making AI diagnosis better. Test it as a human discussion format.
7. Compare the system with a checklist and a plain chatbot, not with doing nothing. Track review minutes, factual errors, qualified conversations and offers.

**Suggested hypothesis changes.** PME-H07: keep at moderate for drafting and preparation, and lower to low for autonomous external action. PME-H10: raise slightly to moderate. Employers moved toward harder-to-fake signals on one platform [L-02], but no study here shows they reward an evidence record.

## Outstanding questions

- Does a strict prompt plus source comparison beat either control alone? (WI-0027)
- How long does careful review really take for each artifact? (WI-0028)
- What do other job boards, code hosts and mail services permit? (WI-0029)
- Do gains from AI tailoring survive once most applicants use it?
- Searches for a randomized trial of AI career coaching with job outcomes, and for independent trials of automated mass application, found none. Vendor blogs and individual accounts report conflicting results and were not used.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| L-01 | Wiles, Munyikwa, Horton (2025), [Algorithmic writing assistance](https://doi.org/10.1287/mnsc.2024.04528) | Randomized field experiment | Abstract |
| L-02 | Cui, Dias, Ye (2026 version), [Signaling in the age of AI](https://arxiv.org/abs/2509.25054) | Difference-in-differences, platform data | Full text, key sections |
| L-03 | Galdin, Silbert (2025), [Making talk cheap](https://arxiv.org/abs/2511.08785) | Platform data and structural model | Abstract |
| L-04 | Cowgill, Hernandez-Lagos, Wright (2026), [Does AI cheapen talk?](https://doi.org/10.65864/fv89rs795s) | Experiments | Abstract |
| L-05 | Takano (2026), [Mitigating fabrication](https://arxiv.org/abs/2608.26171) | Controlled benchmark, 180 runs | Full text |
| L-06 | Indukuri, Agrawal (2026), [Grounded optimization](https://arxiv.org/abs/2607.01457) | Controlled benchmark | Full text, key sections |
| L-07 | Di Vece et al. (2026), [Resume optimization](https://arxiv.org/abs/2612.05930) | Simulation, real resumes | Abstract |
| L-08 | Xu, Li, Jiang (2026 version), [AI self-preferencing](https://arxiv.org/abs/2509.00462) | Controlled test and simulation | Abstract |
| L-09 | Jabarian, Henkel (2026 version), [Voice AI in firms](https://arxiv.org/abs/2607.28222) | Natural field experiment | Abstract |
| L-11 | Altmann et al. (2026), [Online job search advice](https://doi.org/10.1093/restud/rdag112) | Two-stage randomized field experiment | Abstract |
| L-12 | Belot, Kircher, Muller (2018), [Advice at low cost](https://doi.org/10.1093/restud/rdy059) | Randomized experiment | Abstract |
| L-13 | Otis et al. (2026), [Uneven impact](https://doi.org/10.1287/mnsc.2024.06909) | Randomized field experiment | Abstract |
| L-14 | Noy, Zhang (2023), [Productivity effects](https://doi.org/10.1126/science.adh2586) | Randomized online experiment | Abstract |
| L-15 | Becker et al. (2025), [Experienced developer productivity](https://arxiv.org/abs/2507.09089) | Randomized trial | Abstract |
| L-16 | Vaccaro, Almaatouq, Malone (2024), [Human and AI combinations](https://doi.org/10.1038/s41562-024-02024-1) | Meta-analysis | Abstract |
| L-17 | Xu et al. (2025 version), [TheAgentCompany](https://arxiv.org/abs/2412.14161) | Agent benchmark | Abstract |
| L-18 | Yao et al. (2024), [tau-bench](https://arxiv.org/abs/2406.12045) | Agent benchmark | Abstract |
| L-19 | Cheng et al. (2026), [Sycophantic AI](https://doi.org/10.1126/science.aec8352) | Model audit and experiments | Abstract |
| L-20 | Moon, Green, Kushlev (2025), [Homogenizing effect](https://doi.org/10.1016/j.chbah.2025.100207) | Three preregistered studies of essays | Abstract |
| L-21 | Wan et al. (2023), [Reference letter bias](https://doi.org/10.18653/v1/2023.findings-emnlp.243) | Model audit | Abstract |
| L-22 | Duddu et al. (2025), [AI negotiation coaching](https://arxiv.org/abs/2509.22545) | Between-subjects experiment | Abstract |
| L-23 | Wu et al. (2026), [AI writing and engagement](https://arxiv.org/abs/2611.35492) | Observational platform data | Abstract |
| L-24 | Joos et al. (2026), [Trust in altered posts](https://arxiv.org/abs/2611.06660) | Preregistered experiment | Abstract |
| L-25 | Sahebi, Formosa, Bankins (2026), [The AI penalty](https://doi.org/10.1016/j.chbah.2026.100304) | Preregistered experiment | Abstract |
| L-26 | Hu et al. (2026), [CI-Relay](https://doi.org/10.18653/2026.findings-emnlp.2421) | Agent privacy benchmark | Abstract |
| L-27 | LinkedIn, [Prohibited software](https://www.linkedin.com/help/linkedin/answer/a1341387) | Platform rule | Page, through fetch tool |
| L-28 | Anthropic, [Pricing](https://platform.claude.com/docs/en/about-claude/pricing) | Vendor price list | Full text |
| L-29 | Echelon Diagnostic Framework, [OD2 report](https://github.com/kemiller2002/echelon-diagnostic-framework/blob/main/research/2026-comparative-program/REPORT.md) | Internal preregistered benchmark | Full text, key sections |
| L-30 | MentorCruise, [Portfolio coaching](https://mentorcruise.com/coach/portfolio/) | Vendor listing | Page, through fetch tool |
| L-31 | Smith et al. (2025), [Interview simulator in prisons](https://doi.org/10.1007/s11292-025-09684-7) | Randomized trial | Abstract |

## Praxis work items

- WI-0013: this stream.
- WI-0027: test the combined fabrication controls.
- WI-0028: measure review minutes.
- WI-0029: review terms beyond LinkedIn.
