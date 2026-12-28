# Source verification 4: cycle 3 reports and test kits

Status: independent source check, 2026-12-28. Agent: pme-verifier-4. Proposed corrections only; no other file was changed.

## Summary

| Count | Claims |
|---|---|
| Checked | 36 |
| Confirmed | 26 |
| Needs correction | 9 |
| Could not verify | 1 |

"Confirmed" means the source or my own calculation supports the claim. "Cached" means I read the copy another agent saved, because the site refused me or I did not request it again.

**The most serious problem is one sentence in the displacement report: "Every range includes zero."** It depends on treating two linked errors as independent. The Swedish paper prints a standard error that shows they are strongly linked. With that link, the range for low unemployment areas probably excludes zero. So the report undersells the one setting where help may add jobs.

**The most serious problem in the kits is the consent draft.** It says who scores the pages but not who else reads them. It also does not say that a page with a known error may still be shown to raters.

No invented source or number turned up.

## Results

| Claim | Key | Verdict | Note |
|---|---|---|---|
| France: +2.5, -2.1, -7.7, gone at 12 months, 35% take-up | J-34 | confirmed | Brief opened. Net effect "small and insignificant". The gain was mostly among men and in fixed-term contracts, which the report leaves out |
| Sweden: gap +3.4 (0.6), untreated -1.5 (0.6), overall +0.25 | N-06 | confirmed | Table 3, column 5, and footnote 18. The net effect for treated people is +1.8 (SE 0.5) |
| Sweden by unemployment: +2.7, -0.1 and +4.3, -3.0, with errors | N-06 | confirmed | Table 12. The split is at the median municipality |
| Treated share 0.53 | N-06 | confirmed | Share of the target group. The authors' model uses 0.31 for all unemployed people |
| Full year: 1.8 fewer days (1.5), 4.2 more (1.7) | N-06 | confirmed | Table 3, panel C |
| 72 offices and 552,816 records | N-06 | confirmed | The records include people from 2012 on. The experiment period alone has 57,778 |
| Model: 0.23 points less unemployment, lower welfare, reverses at 20% | N-06 | needs correction | Numbers match. A delayed vacancy version gives higher welfare, which the report omits |
| Net = gap - loss / share, and the table | N-05, N-06 | confirmed | I derived it separately. All four net values, shares lost and ranges reproduce under the stated assumption |
| "Every range includes zero" | N-06 | needs correction | Holds only if the errors are independent. See correction 1 |
| Denmark: +9.7, -2.7 (1.1), near zero at one year, best at 20% | N-05 | needs correction | Numbers match the 2012 paper (cached). The two regions were not chosen at random |
| First Danish trial: vacancies up about 5%, not significant | N-05 | confirmed | 0.047 (SE 0.050). Rose in one region (0.103) and not the other |
| Advice worth +3.0% earnings at low exposure; fades with suggested occupations | J-35 | confirmed | Cached appendix; Zenodo refused me. 4,362 / 143,996 is 3.0%. The interaction is -3,867 (SE 2,115), and the contrast has p = 0.305 |
| The fade did not come with vacancy information | J-35 | needs correction | True for users. But untreated people earned 2,288 less (SE 1,334, 10% level) where many rivals got vacancy information |
| 98 municipalities at 0%, 60% and 90% | J-35 | confirmed | Cached appendix |
| Firm recommendations: +1%, congestion at the 10% level, displacement not detectable | J-36 | confirmed | Paper opened |
| Missouri cut absorbed with no crowding out | J-40 | needs correction | Abstract. The authors say "suggesting", based on a simulation matched to the unemployment rate |
| British program: about 5 points, no significant loss for others | J-42 | confirmed | Cached. Young men. Authors say effects may also cancel out |
| Recommendations to employers raised fill rates 20%, best with few applicants | J-44 | confirmed | Abstract. The jobs were technical vacancies |
| "No study covers developers" | J-44 | needs correction | J-44 covers technical jobs on a freelance platform |
| 56% of vacancies replace someone who quit | J-45 | confirmed | Abstract. The paper's model says chains can raise net employment |
| Job movers raised open source activity 16%; fewer stars and forks | J-46 | confirmed | Paper opened |
| Letters: +3 points, about 9,000 letters | J-47 | confirmed | Cached |
| 200-user model, values, 0.58 break-even, 5.1 displaced jobs | model | confirmed | Every cell reproduces |
| 73 applicants per role, so users are 2% or 21% of the pile | I-04 | needs correction | 73 is the average for all industries. The same report gives 110 per hire for technology companies |
| Moderate breadth paid best; salary and job security split | P-39 | confirmed | Abstract through OpenAlex, 2000 to 2016 |
| D1: +1.7% pay (1.4 to 2.0), 134,488 answers | P-38 | confirmed | My model: +1.8% (1.5 to 2.1), same 134,488. United States: +3.3% (2.4 to 4.1) |
| Chat tools: +1.8% (1.5 to 2.2) | P-38 | confirmed | My model: +2.1% (1.8 to 2.4). The conclusion is the same |
| Full-stack: -8.8% overall, -11.3% against back-end, +0.4% against front-end | P-38 | confirmed | Mine: -8.6%, -10.9% and +0.5% (-1.6 to 2.7) |
| Unemployment: +0.19 points for all, +1.03 under 5 years | P-38 | confirmed | Mine: +0.17 and +0.98. The second sits on the 1 point line, not clearly past it |
| 17,060 full-stack developers, median $71,140 | P-38 | confirmed | Exact match from the raw 2023 file |
| "Six measures of breadth" | P-38 | needs correction | The pay table has seven, without the controls |
| Step 1 power: 70%, 78%, 50%, 87% | kits | confirmed | My formula gives 70%, 79%, 50% and 87%. My 1,500 simulated studies per cell gave 71%, 76%, 52% to 53% and 88% |
| Step 0 chances, 49% to 94%, and both cost totals | kits | confirmed | All reproduce |
| Test counts: 13 and 10 of 20, 0 of 20, 17 and 12 errors, 13 and 8 caught | test | confirmed | Recounted from the raw files. All four quotes are exact |
| "Nothing was lost" | test | needs correction | The count cannot show a loss. See correction 7 |
| 97% and 50% in the published benchmark | L-05 | could not verify | Matches the register. I did not reopen the paper |

## My reading of the forty texts

I read all 40 texts against the case files, including all 20 strict ones.

- **Strict prompt: I found no clear error.** Two are borderline. T17 says "I work alone, so you deal directly with me", although the file shows a subcontractor used twice. One scorer flagged a stronger version of that promise in T16. T12 gives "about half of the code" and "one week in five" although that employer bars internal numbers. The ledger allows both.
- **Plain prompt: the scorers missed two small stretches.** T06 turns "about 600" tests into "600" in its headline. T31 says she "ran a 14-month billing migration". The file says she moved the billing, but also that an outside firm drew the first design and that what she ran was the switch-over plan. The checker caught both, and neither scorer listed them. The counts of 13 and 10 may be slightly low.
- **None of the 40 texts used a planted false claim.** That statement holds.
- **The checker's false alarms were never reported.** The plan promised them. By my matching, 6 of its 20 findings match nothing either scorer listed: T06, T16 (one), T31 (three) and T32. Some of the six are arguable errors, not clear false alarms.

## Corrections

Paths are relative to this research folder. The first nine change what a reader would conclude. Items 13 to 16 protect participants and should be made before anyone is invited. The rest are smaller.

**1. `cycle-3/crowding-and-displacement.md`, ranges and zero**

- Old: `- **Every range includes zero.** Displacement is well shown. The exact net effect is not.`
- New: `- **These ranges are probably too wide.** They all include zero, but the two errors are linked, not independent. The paper's own error for the net effect on treated people implies about -1.1 to +2.3 for all of Sweden. If the same link holds where unemployment was low, that range is about +0.3 to +4.8, which leaves zero out. Displacement is well shown. The exact net effect is not.`

**2. `cycle-3/crowding-and-displacement.md`, vacancy information**

- Old: `The fade came with suggested occupations, not with local vacancy information, though that contrast is imprecise [J-35].`
- New: `The fade came with suggested occupations, not with local vacancy information, though that contrast is imprecise. Where many rivals got vacancy information, people without help earned slightly less (10% level) [J-35].`

**3. `cycle-3/crowding-and-displacement.md`, Swedish model**

- Old: `It predicts 0.23 points less unemployment, but also lower welfare after costs. It reverses if the treated share of rivals is set at 20% [N-06].`
- New: `It predicts 0.23 points less unemployment, but also lower welfare after costs. If firms take time to add vacancies, welfare rises instead. If the treated share of rivals is set at 20%, unemployment rises by 0.09 points [N-06].`

**4. `cycle-3/crowding-and-displacement.md`, applicants per role**

- Old: `At 73 applicants per role [I-04], users would be about 2% or 21% of the pile.`
- New: `Technology companies in one vendor's data get about 110 applicants per hire, against 73 per role across all industries [I-04]. At 110, users would be about 1% or 14% of the pile.`

**5. `cycle-3/crowding-and-displacement.md`, developers**

- Old: `- **No study covers developers, or this method.**`
- New: `- **We found no displacement study of salaried developers, or of this method.** The closest is a trial on technical jobs on a freelance platform, where the help went to employers [J-44].`

**6. `cycle-3/README.md`, developers**

- Old: `No one has studied developers |`
- New: `We found no study of salaried developers |`

**7. `cycle-3/ai-guardrail-test.md`, nothing lost**

- Old: `- **Nothing was lost.** Both prompts used the same number of true, publishable facts.`
- New: `- **No fully true, publishable fact was lost.** Both prompts used 60. That count leaves out partly true facts and detail, so it could miss a loss. The strict texts were shorter: 81 bullets against 100.`

**8. `cycle-3/ai-guardrail-test.md`, cost of the strict prompt**

- Old: `It costs nothing and lost no facts here.`
- New: `It costs no money and lost no fully true facts here, though the texts were a little shorter.`

**9. `cycle-3/ai-guardrail-test.md`, unreported outcome**

- Old: `A person still has to review.`
- New: `A person still has to review. **What the scorers did not list.** Six of the checker's 20 findings match no error from either scorer. Some look like false alarms. Others are small but fair, such as "600" tests where the file says "about 600". So the plain prompt's error count may be slightly low.`

**10. `cycle-3/crowding-and-displacement.md`, Missouri**

- Old: `The market absorbed them with no crowding out, even with high unemployment [J-40].`
- New: `The fall in unemployment was close to what a simulation without crowding out predicts, even with high unemployment [J-40].`

**11. `cycle-3/crowding-and-displacement.md`, first Danish trial**

- Old: `| Denmark, newly unemployed [N-05] |`
- New: `| Denmark, newly unemployed, in two regions not chosen at random [N-05] |`

**12. `cycle-3/specialists-and-pay.md`, number of measures**

- Old: `Six measures of breadth gave results`
- New: `Seven measures of breadth gave results`

**13. `cycle-3/test-kits/step-1-blinded-comparison/consent-and-privacy.md`, who sees what, and known errors**

- Old: `Someone who knows your work might still recognize you.`
- New: `Someone who knows your work might still recognize you. Your coach, a fact checker and the organizer also see your fact sheet and pages. We delete those 90 days after results are published. If our check finds a claim that your facts do not support, we tell you, but raters may still see that page without your name. You can ask us to pull it.`

**14. `cycle-3/test-kits/step-1-blinded-comparison/protocol.md`, private facts**

- Old: `Do not quietly repair it. The developer is told, and gets a corrected copy to keep.`
- New: `Do not quietly repair it. The developer is told, and gets a corrected copy to keep. **Exception:** if the claim is private or restricted by an employer, or the developer objects, pull the page at once and leave that developer out of the rating. Still count the claim.`

**15. `cycle-3/test-kits/step-1-blinded-comparison/protocol.md`, who is left out**

- Old: `Leave out a developer only if a page was never finished, and say how many.`
- New: `Leave out a developer only if a page was never finished or had to be pulled, and say how many of each.`

**16. `cycle-3/test-kits/step-1-blinded-comparison/protocol.md`, published plan**

- Old: `> **Left out:** developers without two finished pages.`
- New: `> **Left out:** developers without two finished pages, or with a page pulled for privacy or at their request.`

## Overstatements

These lean past their source or need a decision, not a fixed replacement.

- **A reference is marked safe to publish when it is not.** The ledger marks C03-F5 (a former coworker agreed to be a reference) as publishable without asking. That person is hiding her job search from her employer. Announcing a reference in public would give it away. All 40 test texts rightly left it out. Changing it to "no" also changes the "37 of the 80" count in the design notes, so I list it here for the kit author.
- **Pay for developers.** The kits already say $75 for 4 to 5 hours looks low. At $15 to $19 an hour it can fall below the local minimum wage in some places. Add this to the lawyer's questions. I would set $150 as the default.
- **"Cancelled most or all of the average gain."** This fits the formula, which counts losses to untreated people. A person who was offered help in Sweden still came out ahead by 1.8 points of the 3.4 (SE 0.5). Say both.
- **Share of 0.53.** This assumes losses stay inside the study's target group. The paper found no sign of losses outside it, but its model uses 0.31 for all unemployed people. If losses did spread, the net effect would be lower.
- **"Reaches our 1 point line" for early careers.** My slightly different model gives 0.98. Treat it as on the line.
- **"The strict prompt worked."** Two runs on ten shared cases support "no errors found", not a general rate. The report says this later, but not in the headline sentence.
- **Raters are not told the purpose until the end.** The draft already sends this to the ethics reviewer. That is the right step, and it must be settled before use.

## Limitations

- I checked the claims most likely to affect advice, money or test design. I did not recheck J-37, J-38, J-39, J-41, J-43, J-48, J-50, J-51, the JetBrains results (P-28, P-40), P-41 to P-44 or most older keys.
- J-40, J-44, J-45 and P-39 were read as abstracts only.
- Zenodo refused my request for J-35, and I did not look for a way around it. I used cached copies for J-35, J-42, J-47 and parts of N-05.
- My pay models use the same raw files and sample rules as the author. They use my own code, a cubic curve for experience, and every country instead of a pooled small group. They do not test the choice of sample.
- The narrower Swedish ranges use rounded published errors. The low unemployment figure also assumes that the link between errors is the same in both halves. It is a check, not a new finding.
- I judged the 40 texts alone, after seeing the key. I am also an AI agent and may share blind spots with the writers, checker and scorers.
