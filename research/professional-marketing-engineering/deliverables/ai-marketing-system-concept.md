# AI Personal Marketing System: concept

Status: concept only, version 0.1, 2026-12-28. Nothing here is built, authorized or tested as a whole.

## The idea in one paragraph

A private assistant that remembers your real accomplishments, helps you say them clearly, finds a short list of good opportunities and prepares you for conversations. It drafts, checks and reminds. **You** decide, approve and send. It is a back office, not a marketing department that acts in your name.

## Why this shape

| Finding | Design consequence |
|---|---|
| Help with clear writing raised freelance hires 8% [L-01] | Do edit for clarity |
| Unchecked AI rewriting added unsupported claims in 96.7% of outputs; a strict prompt left them in 50%, one human reviewer in 75% [L-05] | Every claim links to a record; a comparison step comes before approval |
| Tailored letters lost much of their signal once a platform offered AI letters [L-02] | Do not compete on polish or volume |
| LinkedIn bars unauthorized bots and AI agents that copy data or act on the site [L-27] | No automatic posting, connecting or applying there |
| Being exposed for hidden AI use cost more trust than disclosing it [G-29] | Tell the truth when asked |
| Our cost model: about $12 to $22 a month in model use, about 10 hours of the person's review, all assumed. The real alternative may be doing none of it | Design to save review time, not tokens |

## What it does

| Function | Input | Output | Who approves |
|---|---|---|---|
| 1. Evidence intake | Notes, documents the person may share | Structured accomplishment records, gaps marked "unknown" | Person confirms each claim |
| 2. Source-linked drafting | Approved claims, target reader | Résumé, case study, message, with each fact linked | Person, line by line |
| 3. Opportunity shortlist | Goals, postings the person pastes in or a permitted interface supplies | Five to ten options with reasons for and against | Person picks |
| 4. Interview rehearsal | Records, job description | Questions, blunt feedback, "do not say" list | Not needed: private |
| 5. Relationship prompts | The person's own contact notes | "You have not spoken to Sam since March. You promised the checklist." | Person writes and sends |
| 6. Review and diagnosis | Log of hours and outcomes | First weak stage, rival explanations, a cheap test | Person decides |

Start with 1 to 4. Add 5 and 6 only if the first four save time without adding errors.

## How it fits together

```mermaid
flowchart LR
  P((Person)) -->|notes, consent| E[(Private evidence record)]
  E -->|approved claims only| D[Drafting]
  D --> C[Claim check: every fact has a source]
  C -->|side-by-side comparison| P
  P -->|approves and sends| O[Employers, clients, contacts]
  O -->|outcomes, hours| R[Review and diagnosis]
  R -->|one suggested change| P
```

In words: the private record feeds drafts. Each draft is checked against its sources and shown to the person. Only the person sends anything out. Results come back into a review that suggests one change at a time.

## Controls

1. **Two gates per claim:** enough support, and permission to share.
2. **Views cannot strengthen claims.** "Helped" never becomes "led".
3. **No outside action without approval of that item.** No setting turns this off.
4. **Never:** impersonate, invent testimonials, evade site limits, share passwords.
5. **Private by default.** Employer material stays out. Export and delete at any time.
6. **Check for unequal effects.** Lab audits found language models that penalize disability or name signals [O-26] [O-27]. Do not let the assistant tell someone to hide a disability without showing the trade-off.

The full permission table is in the [AI and automation report](../reports/ai-and-automation.md). Rules for 11 platforms, checked on 2026-12-28, are in the [platform table](../cycle-2/public-code-and-platform-rules.md). A platform we could not check counts as "no".

## What Echelon already has

**Conflict to note:** Echelon wrote both this page and these tools. A plain document may do as well, and step 0 should compare them.

Checked in local copies on 2026-12-28. Details and file paths are in the [evidence repository design](../reports/evidence-repository-design.md).

| Need | Existing component | Ready to use? | Missing |
|---|---|---|---|
| Store records, links and checks | Echelon Knowledge Store | Partly: working research compiler, no stable format or release | A career record type; claim-level privacy |
| History and authorship | Praxis | Yes for research and work tracking; heavy for one person | Consent, contribution split |
| Beliefs, review dates | Clarity Framework | As a written method | Career prompts; proof that it helps |
| Working out why results are poor | Echelon Diagnostic Framework | As a written method | Its own test showed no measurable AI benefit [M-18] |
| Audience and proof | Communication Engineering | As guidance | Tests on résumés and proposals |
| Print résumé and biography | Folio | Yes, recipes exist | Selection and approval |
| Website and case study pages | Forma, Visual Engineering | Patterns exist; marked uncertified | A case-study content model |

No repository called "Writing Engineering" was found; Communication Engineering is the closest.

**Reuse first.** The smallest useful version needs no new software: a Markdown record, a prompt that may use only approved claims, a comparison checklist and a Folio résumé.

## Build in steps, and stop early if needed

| Step | What | Continue if | Stop if |
|---|---|---|---|
| 0 | Paper: three people record three accomplishments each | Under 30 minutes per quick record; they reuse them | They prefer a simple list |
| 1 | A chatbot with a strict prompt plus a comparison checklist | No unsupported claims get through, 20 minutes or less of review per document | Errors persist, or review takes as long as writing |
| 2 | Compare with a free AI tool in blinded ratings | At least 0.25 standard deviations better | No clear gain |
| 3 | Only then, small software for the parts that saved time | People still use it after 90 days | Under 10% do |

## What we do not know

- Whether strict prompts and side-by-side checks together remove invented claims in real, messy files. In our [small test on invented people](../cycle-3/ai-guardrail-test.md), a strict prompt left no errors in 20 texts, against 10 to 13 of 20 with a plain one. A published benchmark found far more left over [L-05].
- How long real review takes (WI-0028).
- Whether employers care about source-linked claims (WI-0030).
- Whether any of this brings more offers than a checklist and a free chatbot.
