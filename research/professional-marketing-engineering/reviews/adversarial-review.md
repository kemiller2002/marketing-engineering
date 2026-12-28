# Adversarial Review of the Professional Marketing Engineering Research

Status: independent adversarial review, 2026-12-28. Agent: pme-adversary. Work item: WI-0019. Covers the charter, 15 topic reports and 4 profession reports. The reviewer took no part in the original research.

## Verdict

The reports are unusually candid about their limits. The weakness is what happens when their findings are added together. Read as a whole, they suggest a validated method for developers. They do not contain one.

- **Demand is not shown, and the best evidence found points the other way.** In a study of U.S. tech job seekers, 1.1% bought negotiation coaching at full price and 2.9% bought it at a discount of 80% or more [R-01].
- **Benefit to experienced developers is not shown.** The strongest trials cover young people, freelancers, academics and women changing careers.
- **One recommended tactic no longer holds up.** We read the replication report the team could not open. The resume format gain disappears when only interviews and offers count [R-02].
- **The economics model reverses one of its headline rankings** once finding a job takes about 26 minutes per application.

Changes are needed before synthesis. Research and cheap tests are justified. Building, selling or promising career results is not.

## Objections

Severity: critical means a program conclusion fails without the fix. Major means a claim or design must change. Minor means correct or label it.

### Critical

**R-O01. Demand is assumed.** *Target: PME-H08; competitive landscape; institutional opportunities.*

- **Objection:** The reports offer list prices, complaints and buyer categories. None has interviews, sales or renewals from developers.
- **Evidence:** The team cited the coaching trial only for its lack of effect on negotiation. The same paper has rare demand data. Median stated willingness to pay was $150 to $200, against prices of $1,250 to $2,450. Among people who said they would pay over $300, only 4.5% bought when offered the discount [R-01]. People recruited beside a "Book Now" button did buy more: 12.2% at full price. So a small, self-selected group exists.
- **Resolution:** Mark H08 "contradicted for one-time coaching in one tech sample, untested for continuing help". Do not accept stated interest as proof. Require paid take-up against a free option before any build (WI-0068).

**R-O02. The method has no direct evidence for its target user.** *Target: PME-H01, rated "High for plausible benefit"; every "transferable" verdict.*

- **Objection:** Component findings from other groups are being stacked into support for a whole method.
- **Evidence:** Reference letters were tested on South African job seekers and New York City youth [E-01, E-05]. LinkedIn training was tested on South African youth [P-05]. Public reviews were tested on new online workers [J-20]. Certificates did almost nothing for the strongest profiles [E-06]. In the closest technical trial, work samples did about nothing for people with over five years of experience [A-01]. The validation report itself found no trial for experienced developers.
- **Resolution:** Attach a population label to every synthesized claim. Reword H01 as "possible, untested for experienced developers". Reserve "transferable" for tested transfer and use "worth testing" elsewhere.

### Major

**R-O03. The "years instead of dates" resume format should be withdrawn.** *Target: software developers (career table, supporting evidence); accessibility (executive summary, finding 5, career gap row, recommendation 5).*

- **Objection:** The gain depends on a broad outcome called "positive feedback".
- **Evidence:** The replication reproduced the published numbers. When it counted only interviews and offers, no comparison was significant. Against an unexplained gap, the estimate fell from 4.9 to 1.8 points (p = 0.114). It also found no significant penalty for an unexplained gap in these data [R-02]. In fairness, the broad outcome was preregistered, the stricter test has less power, and some excluded responses may be real progress. We did not find the authors' response.
- **Resolution:** Lower confidence to low and stop calling this a tested gain in interviews. Never present it as a gap fix. This answers most of WI-0062.

**R-O04. The channel ranking rests on a missing input.** *Target: career economics, summary points 4 and 5, recommendation 2 (cap tailoring at 20 minutes).*

- **Objection:** The model charges 9 minutes for a quick application and nothing for finding or screening the job. The report admits its time inputs are "probably too kind" but does not test the effect.
- **Evidence:** We reproduced the base table, then added one input. Values are dollars per hour for an employed person.

| Discovery time per application | Quick | Tailored, 45 minutes | Referral-led |
|---|---|---|---|
| 0 (as published) | $67 | $36 | $60 |
| 15 minutes | $34 | $29 | $56 |
| 30 minutes | $22 | $24 | $53 |
| 1 hour | $13 | $18 | $47 |
| 4.5 hours (the report's own survey-implied total, used here as an upper case) | $4 | $6 | $27 |

  Tailoring overtakes quick applications at about 26 minutes. Referral-led search leads from 15 minutes up. The mixed 50-hour plan's application hours yield about 0.16 offers as published and 0.10 at 30 minutes. The 20,000 random draws cannot reveal this, because they vary only the inputs already present.
- **Resolution:** Withdraw the 20-minute cap and the quick-over-tailored ranking until discovery time is measured (WI-0069). Our table inherits every other guess in the model.

**R-O05. The negotiation figure is not the value of negotiation advice.** *Target: career economics, about $3,000 per hour; "highest return in 99.8% of draws".*

- **Objection:** The figure compares trying with never trying, given an offer. About half of people already try. It should not sit in the same ranking as search channels, which must first produce an offer.
- **Evidence:** Encouragement raised attempts by 7.3 points [J-02]. Applying that to the model's value per attempt gives about $660 per offer holder, not $9,000. This is our rough calculation. It assumes prompted attempts are worth an average attempt.
- **Resolution:** Report both numbers and drop the shared ranking. The advice still looks worthwhile because it is nearly free.

**R-O06. Shared studies look like independent agreement.** *Target: any synthesis that counts sources.*

- **Evidence:** The registers hold 527 records but about 447 distinct titles by our title match. The resume writing experiment on one freelance site [L-01] appears under seven keys, each time read as an abstract. One bank study appears under five. The two papers behind "AI weakened tailored text" use the same platform, as the evidence report says.
- **Resolution:** Count distinct studies and datasets per hypothesis, never citations (WI-0071).

**R-O07. The endorsement trial is carrying too much weight.** *Target: reputation; institutional careers ("strongest evidence in this report").*

- **Objection:** This is one season of one small academic market, read as an abstract. Volunteers were a minority of those invited. The abstract reports extra offers for women but gives no overall offer result. Gains were larger for candidates from top institutions [H-01].
- **Resolution:** Treat it as a lead for a developer test, not as support for H01. Obtain the full paper before quoting it in a summary.

**R-O08. A private gain may be a social loss.** *Target: the charter's proposition; institutional channel ranking.*

- **Objection:** The team reports displacement well, then recommends tactics with no check on it. A referral or better resume often changes who gets a job, not how many jobs exist.
- **Evidence:** Displacement appeared in France and Denmark [N-01, N-05]. Advice stopped helping as more people received it [N-07]. One trial still expected a net gain [N-06]. Junior developers face the weakest conditions: few openings and many similar candidates.
- **Resolution:** Call every benefit "private" until tested. Separate match-improving work, such as accurate skills and honest scope, from rank-improving work. Do not claim public benefit.

**R-O09. The method can shift blame to the individual.** *Target: charter steps 7 and 8; pipeline "stop and diagnose" rules.*

- **Objection:** The accessibility report says never to blame users. Yet the workflow answers silence by examining the person's positioning, proof and practice.
- **Evidence:** Interviews found that unemployed U.S. white-collar workers tend to read failure as a personal flaw, and link this to how hiring works [R-03]. A later study of 43 job seekers found them mostly blaming structural causes [R-04]. The risk is plausible, not settled. Neither tested marketing advice.
- **Resolution:** Put market conditions and employer bias first in any diagnosis, make "no fault found" a valid result, and measure self-blame and distress (WI-0070).

**R-O10. Two trial gates would often reject a program that works.** *Target: experimental validation, steps 4 and 5.*

- **Evidence:** We confirmed the report's main sample size and power figures. But step 4 enrolls 300 and treats a rate ratio of 1.25 as useful. With 120 per group finishing, such a program would meet the "go" rule only about 30% of the time. Significance would need an observed ratio near 1.35. Adequate power needs about 1,140 enrolled. Step 5 at 865 enrolled has about 30% power for its own 5-point threshold. The report admits both are underpowered, but the costs shown are for the smaller trials.
- **Resolution:** Match size to threshold, or raise the threshold. Reprice both steps. If the honest price is unaffordable, say that career benefit may never be proven.

**R-O11. The primary outcome is easy to inflate.** *Target: "qualified conversations" as the primary trial endpoint.*

- **Objection:** Participants define "qualified", report it themselves and know their group. The method also teaches them to seek and log conversations. A blinded reviewer cannot see unreported ones. More conversations need not mean more offers: search intensity did not predict job quality [J-09].
- **Resolution:** Make verified interviews co-primary, use the same diary for both groups, and fix the definition centrally.

**R-O12. "Relationships first" has a survivor problem.** *Target: PME-H03 "raise to high"; relationships recommendation 1.*

- **Objection:** Referral gaps come mostly from hired or preselected people. Plant-closure studies are stronger, but they show the value of already having a contact in a hiring firm. They do not show that asking for help works. The report says no such experiment exists.
- **Evidence:** The networking course raised activity and confidence but not job finding [G-15]. Networks also pass on inequality [G-26].
- **Resolution:** Split H03. Existing coworker ties: high. Effort spent activating or building ties: low to moderate.

### Minor

| ID | Target and claim | Objection | Proposed resolution |
|---|---|---|---|
| R-O13 | Pipelines: diagnose after 40 applications without an interview | At the economics model's 2.07% rate, this happens by chance 43% of the time, not 20% | State the false alarm rate for several base rates |
| R-O14 | Evidence repository: over 20 required fields | The burden is untested and favors people with time and writing skill. The report's own brag document rival may be enough | Make quick capture the default and test it first |
| R-O15 | Repository mapping to Echelon components | The sponsor's tools frame the answer, which is a conflict like any vendor's | Disclose it and compare with a plain document |
| R-O16 | "High" confidence on abstract-only sources | 305 of 527 records (58%) were not read in full. Abstracts hide subgroup, attrition and robustness problems, as R-O03 shows | Cap abstract-only claims at moderate unless independently replicated |
| R-O17 | AI cost model: 9.6 hours against 29.6 | All times are guesses, and few people would do the 29.6-hour version. The real choice may be zero hours | Compare with doing less, not with doing it all by hand |

## Contradictions between reports

| Topic | Conflict | Suggested settlement |
|---|---|---|
| Resume format | Software developers rates it moderate. Accessibility says "under review" | Neither stands (R-O03) |
| Tailoring | Economics favors quick applications. Accessibility favors a short list. Pipelines calls the matter untested | Adopt "untested", with discovery time measured |
| Interview rate | Economics uses 2.07% for quick applications. Pipelines uses 4% for its stopping rule | Publish a range and use it in both |
| Preparation time | Economics allots 4 hours for a resume plus 3 to 5 evidence stories. Accessibility allots 2 hours plus 3 hours per account, or 11 to 17 hours | Time real people before quoting either |
| Case studies for experienced people | Several reports advise them. The closest trial found about no effect of work samples above five years | Keep as interview material, not as a proven way to get interviews |
| LinkedIn training | Accessibility lists it as a tested option for people with few connections. Relationships says its referral evidence is mixed | Describe it as job readiness training for youth |
| Job search programs | Economics and institutional reports cite 2.67 times higher odds. Validation calls that too optimistic | Plan with the 1 to 8 point range |
| H10 | AI and evidence reports raise it to moderate. Repository, advisory and trades reports do not | Moderate only for "generated text loses value on platforms". Low for "buyers reward authentic evidence" |
| H02 | Evidence keeps it high. Trades and advisory show trust rising without quality | Split trust from accuracy |

One apparent conflict is not real. The conference study's gains of 3 points and 5 points refer to two and four years [H-05].

## Failure scenarios

| What happens | Early warning | What would prevent it |
|---|---|---|
| **Polite interest, no buyers.** Interviews go well, then nobody pays or returns | Praise without payment; use stops when a job is found | Paid test before building, with a stop line set in advance |
| **A false pilot win.** A few well-connected people get offers and the result becomes marketing | Success rates quoted without a comparison group | Publish feasibility measures only |
| **Net loss for the user.** Fifty hours go into records, a site and posts with no change in interviews | Hours rise while verified interviews do not | Weekly hour cap, free fixes first, dated stop rule |
| **False hope in a closed market.** Juniors spend months on positioning when openings are scarce | Long silence across many well-matched roles | Market check first; advise nearby roles |
| **Exposure at work.** An employer notices a search or finds confidential detail in a case study | Sudden public activity; unclear permission | Private routes by default, written clearance, no employer partner access |
| **Crowding.** Many users adopt the same phrases and targets | Users' materials start to look alike | Limit shared templates; track overlap in targets |
| **Referral burnout.** Contacts tire of prompted requests | Slower replies; refusals | Contact caps; ask only for real fit |
| **Advantage to the advantaged.** Average gains hide none for people with small networks | Gains differ by network size or group | Report by group; fund routes without networks |

On exposure, one search found no study measuring employer retaliation for visible job searching. The likelihood is unknown, not low.

## What survives

These conclusions withstood our attack:

1. **Do not build another resume generator, tracker or auto-applier.** Free rivals, platform bans and missing outcome proof all support this.
2. **A 20 to 30 person pilot cannot show career benefit.** Our recalculation agrees.
3. **Staffed job search help can work.** We looked for a null result and found support instead: a large U.S. trial raised earnings by 7 to 20 percent, with larger gains for more educated people [R-05]. This is the best steelman for the initiative. It supports human help for unemployed adults, not software or branding. A German brochure trial of cheaper help was mostly insignificant overall, with gains for people at higher risk of long unemployment [R-06].
4. **Existing coworker ties have real value.** Closure studies in three countries agree.
5. **Asking for a better offer is cheap and often works,** even at our lower estimate.
6. **Likes, stars and followers are not success measures.**
7. **Never let AI invent, strengthen or send claims without approval.** This holds on ethics alone.
8. **A personal site is optional for salaried developers.**
9. **Some barriers are not marketing problems.** Audit studies of employer behavior are among the strongest evidence here.

## Hypothesis-by-hypothesis challenge

| ID | Best attack | Proposed status after attack |
|---|---|---|
| H01 benefit | No trial of the method or of experienced developers | Plausible, low confidence in size or direction of net benefit |
| H02 evidence builds trust | Works mainly for thin records; trust can rise without quality | Moderate for new workers with a known voucher; untested for seniors |
| H03 relationships | Having ties is not the same as working at them | High for existing coworker ties; low to moderate for effort |
| H04 specialization | No salaried developer study; pure focus hurt elite MBAs | Low to moderate; keep the conditional rewrite |
| H05 undercommunication | No audit of developer materials exists. Omitted skills are not the same as missing economic value | Unvalidated; lower from moderate |
| H06 websites | No callback or open-rate data; success stories are survivors | Low for employees; moderate for checking by service buyers |
| H07 AI automation | Fabrication, guessed review time, no whole-system test | Moderate for editing and drafting; low for autonomous action |
| H08 will pay | Observed take-up was 1.1% to 2.9% in the closest general sample | Low; the burden is on the proposer |
| H09 transfer | No transfer has been tested; verdicts are analogy | Unvalidated |
| H10 authenticity gains value | One freelance platform; AI screeners may prefer AI text | Low to moderate, split as above |

## Limitations of this review

- One reviewer read the reports in full except the source tables of 13 of them, which were sampled through the registers. Individual source records were not checked one by one.
- The search was small and aimed at contradictions. It was not a literature review.
- [R-03], [R-04] and [R-05] were read as abstracts. [R-06] was seen only in search results.
- [R-01] is one coaching product and a high-paid sample averaging about $221,000 a year. Low demand there does not prove low demand for every service.
- Our model checks use the reports' own assumptions, so they test logic, not truth. Normal approximations were used for power.
- The reviewer is an AI agent, probably with blind spots shared by the agents that wrote the reports. A human reviewer from recruiting and one from labor economics should also try to break this.

New work items: WI-0068 (paid demand), WI-0069 (economics model), WI-0070 (self-blame), WI-0071 (distinct studies).
