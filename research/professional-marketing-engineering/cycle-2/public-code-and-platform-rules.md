# Public code, platform rules and disclosure labels

Status: research report, 2026-12-28. Agent: pme-developer (cycle 2).

## Short answer

- **No one has tested whether employers still trust GitHub.** We found no hiring experiment from 2024 to 2026 that varies public code. Employers still say they value it. That is opinion, not behavior.
- **The closest experiments say: explain the work.** When the code was the same and AI use was disclosed, a description showing real reasoning and checks moved a contribution up reviewers' queues [A-36].
- **Saying "I used AI" is not always punished.** One study of a company's engineers found a penalty. Another, where nearly everyone used AI, found none [A-44] [A-37].
- **Agents should prepare, not act.** Indeed bars automated applications outside its own or approved tools [A-46]. X bars browser automation [A-56]. LinkedIn bars unauthorized agents [L-27].
- **A safe evidence store needs four fields and six new checks.** The current Echelon check works on whole repositories and needs fixes first.

## WI-0021: Do employers still trust public code?

**What we asked.** Has anyone measured this since AI coding tools spread?

| Evidence | Who | What it shows | Confidence for hiring |
|---|---|---|---|
| Stated value | 222 US engineering leaders, 2025 | 34% named public code as a top readiness signal; 38% named side projects or portfolios [A-20] | Low: opinion |
| Stated value | 400 organizations, 2026 | 87% called portfolios and project examples at least important, but only 14% extremely [A-40] | Low: public code not separated |
| Specific demands | 20 US entry-level hiring managers | Asked for about 6 to 10 solved issues, initiative and visible review work, and promised interviews [A-38] | Moderate: real commitments, no hires tracked |
| Contrary view | About 650 people, 2026 | 11% of recruiters picked portfolio review as effective; 60% picked live coding [A-42] | Low: vendor of live coding tests |
| Explanation | 83 programmers | Average review rank improved from 2.99 to 2.23 out of 4 when effort was made visible (d = 0.43), with AI disclosed [A-36] | Moderate for review, low for hiring |
| AI disclosure | 447 Microsoft engineers | No detected change in rated competence. A "senior" title helped the same code [A-37] | Moderate there only |
| AI disclosure | Four general experiments, 4,439 people | AI users judged less competent, including as job candidates [A-43] | Moderate, not developers |

**What this means.** Public code is probably still read. In a 2024 survey of 32 recruiters and staff, 16 of 28 said AI tools make candidates harder to assess [A-39]. Raw activity is a weaker clue: maintainers estimate that 25% of incoming pull requests are low-quality AI output [A-41]. An explanation a person can defend looks more useful than volume. That last step, from code review to hiring, is our inference.

One warning: in the explanation study the better description was also longer and more helpful [A-36]. In the Microsoft study neither label changed the hiring recommendation question [A-37].

**What we could not find.** We searched the web, OpenAlex and arXiv for combinations of GitHub, portfolio, open source, recruiter, hiring manager, AI disclosure, vignette, conjoint and callback. No match varied a repository or portfolio. The largest recent recruiter experiment varied AI skills and certificates, not code [A-21]. The original "9% penalty" article was offline, so we used secondhand accounts [A-44].

**Proposed re-rating of PME-E03** (the 2013 interviews, [A-05]): **moderate** that some employers then read GitHub for skill and motivation; **low** as a guide to how they judge it now. Do not cite it alone for current advice.

### Ready protocol (not run; needs owner approval)

**Question.** Do hiring people rate the same real code higher when they see (1) the author's explanation, (2) its review history, (3) a statement of how AI was used?

| Part | Plan |
|---|---|
| Raters | 120 complete; invite 150 to allow 20% loss. Each has screened or interviewed developers in the past 12 months. Split evenly by weekly AI use |
| Materials | 16 packets from consenting developers, names removed. **Every** packet really has an explanation, a review history and some AI help, so hiding a part never requires a lie. Raters are told some packets leave out information |
| Design | 2 x 2 x 2. Each rater sees 8 different packets, one per combination. Two sets of 8, rotated so each packet appears equally in every combination |
| Length control | When the explanation is hidden, show neutral project text of the same length. This fixes the main flaw in [A-36] |
| Blinding | Raters are not told the hypotheses until the end. The analyst sees coded conditions. Developers do not know which version was shown |
| Main outcome | "How likely would you move this person to a technical interview?" (1 to 7) |
| Other outcomes | Advance yes or no; credibility; "Did this person understand the code?"; seconds spent; whether the rater noticed the AI statement |
| Real stakes | Ratings decide which consenting developers the rater is shown afterward, as in [P-18] |
| Analysis | Mixed model with rater and packet effects, including differing responses to each part. Three main tests, Holm corrected. One planned comparison: AI statement with and without explanation |
| Stop rule | Fixed sample. No peeking. Publish any result |

**Sample size.** This adapts the paired formula in the [experimental validation report](../reports/experimental-validation.md). Each rater gives four ratings per side, so in single-rating SD units the smallest detectable effect is `2.80 * sqrt((0.5 + a^2) / N + b^2 / P)`. N is raters and P is packets. We assumed effects vary by a = 0.30 across raters and b = 0.15 across packets.

| Raters | Main effect | Two-way interaction | Advance yes or no, from 50% |
|---|---|---|---|
| 60 | 0.30 | 0.53 | 13 points |
| 120 | **0.22** | 0.38 | 9 points |
| 200 | 0.18 | 0.30 | 7 points |

These are for one test at 5%. The strictest Holm step needs effects about 15% larger (0.26 at 120 raters). With 120 raters the study could also support "no meaningful difference" within about 0.23 SD, if the true effect is near zero. It cannot settle interactions. The last column ignores differences between raters and packets. A quick simulation under our assumptions gave a smaller error than the formula, so the formula is cautious. The assumed spreads are guesses; check them in a 10-person pilot whose data are not reused.

**Decision rule.** Recommend an element only if its gain is at least 0.25 SD and the interval excludes zero. If explanation fails, remove the handbook advice to write one for hiring purposes. A rating is still not a job offer.

## WI-0029: What each platform allows an agent to do

All rows were read on 2026-12-28. "Draft" means prepare text for the person to send. This is general information, not legal advice.

| Platform (terms dated) | Rule | Agent may | Agent must not |
|---|---|---|---|
| Indeed (2026-09-29) | No automated submission except by tools Indeed "explicitly offers" or approves in writing. Agentic AI access also needs permission. A beta "Permitted AI Connector" may exist [A-46] | Draft from a posting the person pastes in | Browse, collect or apply |
| Dice (2025-12-03) | Bars unapproved "robots, avatars, or intelligent agents", and replying to a job for someone else [A-47] | Draft | Search or apply |
| Wellfound (2020-06-05) | Bars scraping and heavier-than-human load. Silent on AI agents [A-48] | Draft | Scrape. Treat applying as not allowed until asked |
| LinkedIn (page updated about 3 weeks earlier) | Authorized tools allowed; unauthorized AI agents that copy data or automate barred [L-27] | Draft; use an authorized connection | Browse, connect, post or apply through the website |
| GitHub (terms 2026-04-27; use policy undated) | Machine accounts allowed under a responsible person [A-50]. No bulk activity, "automated starring or following", or using its data for unsolicited email [A-49] | Read by API; prepare changes for approval | Star, follow, mass-open pull requests, collect emails |
| Open source projects on GitHub | Of 281 AI policies, 83.3% allow AI in code and 48.8% require disclosure [A-45] | Draft after reading that project's policy | Submit without a person who understands the change |
| Gmail (2026-10-20; API policy 2026-09-03) | No unsolicited commercial mail or deceptive automation [A-51]. API apps need consent; confirming each agent action is Google's example of good disclosure [A-52] | Draft through the API with consent | Send in bulk; train general models on mail |
| Any sender to Gmail | Keep reported spam below 0.3%; one-click unsubscribe for marketing above 5,000 a day [A-53] | Not applicable to one-to-one mail | Treat the limit as a target |
| Outlook.com (2026-09-30) | No spam, which includes unsolicited bulk "contact requests" [A-54] | Draft | Send in bulk |
| Stack Overflow (2025-11-17) | No automated collection for AI tools or rival products without written consent [A-55] | Help the person learn; draft nothing to post | Collect content; post AI answers |
| X (undated) | API only; browser automation means "permanent suspension". Reply only after engagement [A-56]. Get explicit consent before automated messages [A-57] | Draft; use a labeled API account | Script the site, auto-like, message strangers |
| Hacker News (undated) | "Don't post generated text or AI-edited text" [A-58] | Nothing beyond finding threads | Write or edit posts |
| Luma, events (undated) | Use only "publicly supported interfaces". Imported contacts need explicit consent [A-59] | Draft event text | Script the site; import contacts |

**Confidence:** high for the quoted text, moderate for our reading of it.

**Not reached.** ZipRecruiter, Glassdoor, Monster, CareerBuilder, Upwork, Eventbrite, Meetup and X's main automation page refused access, so we stopped. Their status is **unknown**, which a tool must treat as "no". Our tool could not open Stack Overflow's help site. Search results say AI-written answers are banned there, so we default to that.

**The simple default:** a person sends, posts and applies. Recheck each row every 90 days and before any new automation. Store platform, date, rule and link. An expired row becomes "no".

## WI-0031: Smallest disclosure rules for an evidence store

**What exists.** The compiler labels each *repository* Public or Private and raises `EKS0020` when a private one enters a public build [M-16]. A [draft security model](https://github.com/kemiller2002/echelon-knowledge-store/blob/main/research/2026-knowledge-representation/architecture/security-model.md) adds record labels that may only tighten the repository's. Neither covers claims, named audiences, consent or expiry.

**Fix first.** The current check has gaps that must be closed before it can guard career records. Details went to the owner, not into this public report.

**Four new fields,** allowed on a record and on each claim:

| Field | Values | If missing |
|---|---|---|
| `audience` | `self`, or a list such as `mentor:x`, `employer:x`, `client:x`, `public` | `self` |
| `form` | `full`, `rounded`, `role-only`, `sector-only`, `none` | `none` |
| `expires` | Date | Not releasable |
| `approval` | Who, date, purpose, fingerprint (hash) of the approved text and labels | Not releasable |

**Six rules**

1. **Narrowest wins.** A claim can tighten its record's limits, never loosen them. An output takes the limits its audiences share.
2. **Audiences do not nest.** `employer:x` does not include `client:y`. Only `public` includes everyone.
3. **Release means a new file.** Write a clean extract of approved claims. Never publish the private record with fields hidden.
4. **The extract is the only bridge.** A private repository stays blocked as a whole.
5. **Approval covers exact words.** Any edit, expiry or withdrawal ends it.
6. **Fail closed.** On any error, write nothing. Public messages give a code, not the private name.

These rules cover permission only. The separate support test in the [repository design](../reports/evidence-repository-design.md) must also pass.

**Checks reused and added**

| Need | Reuse | Change needed |
|---|---|---|
| Private repository in public build | `EKS0020` | Fail closed at every output |
| Unreadable or too-new record | `EKS0011`, `EKS0004` | None |
| Misspelled label | `EKS0022` | Add the four names to the known fields; make it an error for them |
| Broken link; missing source file | `EKS0002`, `EKS0027` | Run on the private side only, so messages do not leak |
| Text giving orders to an agent | `EKS0015` | None |
| Release built from old input | Manifest freshness check | Include labels and approvals |
| Private names in public text | `privacy-check-private` | Run before release. It caught 4 of 6 lines in a past leak; the simpler check caught 0 [A-60] |
| Weak claims | `EKS0014`, `EKS0019` | Not reusable as is: they check only hypotheses and theories |

| New check (working name) | Level | Fires when |
|---|---|---|
| `label-missing` | Error | A selected item has no label or an unknown value |
| `audience-exceeded` | Error | The output reaches anyone not allowed |
| `approval-invalid` | Error | Approval is absent, expired, withdrawn or for different words |
| `private-pointer` | Error | Output holds a private ID, path, holder, verifier or note |
| `form-exceeded` | Error for `none`, else review | Output is more exact than allowed |
| `combination-review` | Review, blocks release | Several details together could identify someone |

**Test cases** (all invented; expected results, not run)

| # | Input | Expected |
|---|---|---|
| 1 | Public claim, valid approval, clean extract | Released |
| 2 | Private repository added to a public build | `EKS0020`, no files |
| 3 | Same repository, missing from the private list | Blocked, no files |
| 4 | Record is `public`, claim is `client:a`, output is public | `audience-exceeded` |
| 5 | Record is `self`, claim says `public` | `audience-exceeded` |
| 6 | Claim for `employer:x` used in a proposal to `client:y` | `audience-exceeded` |
| 7 | `audiance: self` | `EKS0022` error and `label-missing` |
| 8 | Approval expired yesterday | `approval-invalid` |
| 9 | "Helped build" edited to "Led" after approval | `approval-invalid` |
| 10 | Colleague withdraws consent | `approval-invalid`; list past uses |
| 11 | Public text cites private record `PER-0007` | `private-pointer`; message omits the ID |
| 12 | `rounded` claim shows "14 to 3" | `form-exceeded`, review |
| 13 | Sector, city and month point to one client | `combination-review` |
| 14 | Private title appears in a hidden comment, file data, index or error log | `private-pointer` |

**Limits.** No check reliably catches paraphrase or a rare combination of facts, so a person must review each release. Labels are not access control. Released copies cannot be recalled.

## What this changes

- **PME-H02** (proof builds trust): keep **moderate**. The new support is about code review, not hiring.
- **PME-H10** (real evidence gains value): keep **low**. Visible effort helped in one experiment. Nobody showed employers pay more for it.
- **New hypothesis:** "At equal length, a truthful explanation of public code raises interview ratings by at least 0.25 SD, whether or not AI use is stated." Rejected if the whole interval sits below 0.25.
- **Handbook:** `developer-marketing-handbook.md` says "Public code is supporting evidence, not a scoreboard." This holds. Add that explanation has experimental support in code review only.
- **AI report:** `ai-and-automation.md` allows a read-only agent to "Search public sources within site terms". On Indeed, that now means no automated browsing without permission.
- **AI system concept:** its site rule names only LinkedIn. It should point to the table above.

## Limitations

- Three key studies are preprints. Two concern code review, and one was run by Microsoft staff on Microsoft engineers.
- We read key clauses of long terms, not every section. Regional versions differ, and several pages carry no date.
- The label rules are a design. No code was run or changed.
- Protocol assumptions come from judgment, not pilot data.

## Sources

| Key | Source | Design | Verification |
|---|---|---|---|
| A-05 | Marlow and Dabbish (2013), [Activity traces and signals](https://doi.org/10.1145/2441776.2441794) | Interviews | Full text (cycle 1) |
| A-20 | CodePath (2025), [Early-career hiring survey](https://www.codepath.org/news/what-do-tech-companies-want-from-new-hires) | Survey | Full text (cycle 1) |
| A-21 | Stephany et al. (2026), [AI skills experiment](https://arxiv.org/abs/2601.13286) | Randomized choice experiment | Full text (cycle 1) |
| A-36 | Chopra (2026), [Not Worth the Effort](https://arxiv.org/abs/2612.00544) | Field data and preregistered experiment | Full text, key sections |
| A-37 | Butler et al. (2026), [Seniority but not AI disclosure](https://arxiv.org/abs/2611.18572) | Randomized experiment | Full text |
| A-38 | Saha et al. (2025), [The Open Source Resume](https://arxiv.org/abs/2510.25180) | Interviews | Full text, key sections |
| A-39 | Chen et al. (2024), [AI code tools and hiring](https://arxiv.org/abs/2409.00875) | Survey | Full text, key sections |
| A-40 | Linux Foundation (2026), [State of Tech Talent](https://www.linuxfoundation.org/hubfs/Research%20Reports/LFTraining_Tech_Talent_Report_Global_2026_web.pdf?hsLang=en) | Survey | Full text, key sections |
| A-41 | Linux Foundation (2026), [Open source and generative AI](https://www.linuxfoundation.org/hubfs/Research%20Reports/Navigating-Open-Source-Software-Development-in-the-Generative-AI-Era.pdf?hsLang=en) | Survey | Full text, key sections |
| A-42 | CoderPad (2026), [State of Tech Hiring](https://coderpad.io/survey-reports/coderpad-state-of-tech-hiring-2026/) | Vendor survey | Full text |
| A-43 | Reif et al. (2025), [Social penalty for using AI](https://doi.org/10.1073/pnas.2426766122) | Preregistered experiments | Abstract |
| A-44 | Acar et al. (2025), [Hidden Penalty of Using AI](https://hbr.org/2025/08/research-the-hidden-penalty-of-using-ai-at-work) | Randomized experiment | Secondary |
| A-45 | Hora et al. (2026), [AI policies in open source](https://arxiv.org/abs/2609.07542) | Content analysis | Abstract |
| A-60 | Echelon Knowledge Store, [privacy review](https://github.com/kemiller2002/echelon-knowledge-store/blob/main/research/2026-compiler-integration/security/privacy-review.md) | Internal review | Full text |
| L-27 | LinkedIn, [Prohibited software](https://www.linkedin.com/help/linkedin/answer/a1341387) | Terms | Rechecked today |
| M-16 | Echelon Knowledge Store, security model and `Pipeline.fs` | Design and code | Key sections |
| P-18 | Incentivized resume rating; see the [experimental validation report](../reports/experimental-validation.md) | Method | Cycle 1 |

**Platform terms** (key clauses read in full text): A-46: [Indeed terms](https://www.indeed.com/legal?hl=en); A-47: [Dice terms](https://www.dice.com/about/terms-and-conditions); A-48: [Wellfound terms](https://wellfound.com/terms); A-49: [GitHub acceptable use](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies); A-50: [GitHub terms](https://docs.github.com/en/site-policy/github-terms/github-terms-of-service); A-51: [Gmail program policies](https://support.google.com/mail/answer/16734397); A-52: [Workspace API data policy](https://developers.google.com/workspace/workspace-api-user-data-developer-policy); A-53: [Gmail sender guidelines](https://support.google.com/mail/answer/81126?hl=en); A-54: [Microsoft Services Agreement](https://www.microsoft.com/en-us/servicesagreement); A-55: [Stack Overflow acceptable use](https://policies.stackoverflow.co/stack-overflow/acceptable-use-policy); A-56: [X developer guidelines](https://docs.x.com/developer-guidelines); A-57: [X developer policy](https://docs.x.com/developer-terms/policy); A-58: [Hacker News guidelines](https://news.ycombinator.com/newsguidelines.html); A-59: [Luma terms](https://luma.com/terms).

## Praxis work items

- **WI-0021: done.** Gap confirmed, protocol ready, re-rating proposed.
- **WI-0029: done** for 11 named platforms with dated or explicitly undated rows. Seven more platforms refused access and are marked unknown.
- **WI-0031: done** as a design with reuse map and tests.
- **WI-0076 (new, high):** confirm by test the gaps found in the Knowledge Store audience check.
