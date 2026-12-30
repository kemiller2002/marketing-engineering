# Professional Marketing Engineering Methodology

Status: proposed method, version 0.1, 2026-12-28. Parts rest on evidence. The whole has never been tested.

## What this is

A repeatable way for one person to find, prove and communicate their professional value, and to stop doing what is not working. It was built for software developers first. The [transfer matrix](cross-profession-transfer-matrix.md) says which parts fit other fields.

**Who this is proven for: nobody yet.** The supporting trials cover young people, freelancers, academics and women changing careers. For experienced developers, treat every step as worth testing, not as shown to work.

It is **not** a promise of a job or higher income. Trials of related help found gains of about 1 to 8 percentage points in employment, and some found nothing or harm [P-04] [P-05] [P-17] [P-10] [P-06]. We found no trial of marketing help for experienced developers.

## The six ideas behind it

| # | Principle | Evidence behind it | Strength |
|---|---|---|---|
| 1 | **Diagnose before you prescribe.** Too few openings, weak access, weak proof and weak interviews need different fixes. | Career stage reversed which help worked in two trials [A-01] | Moderate, imprecise subgroups |
| 2 | **Start with people who have seen your work.** | Former coworkers raise hiring odds [G-09] [G-10] [G-11]; referred applicants do better [G-05] [I-08] | High that existing ties help; low to moderate that working at them adds more |
| 3 | **Prefer proof someone else can confirm.** | Reference letters and verified certificates raised callbacks or employment in field trials [E-01] [E-02] [E-05] | Moderate for people with thin records; unknown for senior developers |
| 4 | **Narrow what you display, not what you can do.** | Broad skill displays hurt on one platform [D-11]; linked diverse skills paid on another [D-10] | Moderate, transferred from freelancers |
| 5 | **Count hours, not just results.** | Our hours model changed its ranking when one missing input was added, so personal records matter more than general rules (career economics report) | Low: a reasoned rule |
| 6 | **Never say what you cannot support.** | Unchecked AI rewriting added unsupported claims in 96.7% of outputs in one benchmark [L-05] | Moderate for the risk; the rule itself is ethical |

## The cycle

```mermaid
flowchart LR
  A[1 Set goal and limits] --> B[2 Record evidence]
  B --> C[3 Read the market]
  C --> D[4 Choose a position]
  D --> E[5 Build the least that works]
  E --> F[6 Reach people]
  F --> G[7 Manage opportunities]
  G --> H[8 Diagnose and decide]
  H --> C
  H --> D
  H --> F
```

In words: set a goal, gather proof, check demand, choose a position, make the few things you need, contact people, run the resulting opportunities, then use the results to decide what to change. Most people should reach step 6 within two weeks.

### 1. Set the goal and limits

- **Do:** write down one goal (new job, promotion, clients), an income floor, location, weekly hours, whether you are employed, and what you may not disclose. Note anything you will not do, such as post publicly.
- **Why:** employed searchers get more from each unit of effort [J-07]. After a layoff, a broader position is safer [D-07].
- **Output:** a half-page brief.
- **Move on when:** you can say what a "good opportunity" is in one sentence.

### 2. Record the evidence

- **Do:** list 5 to 15 pieces of real work. For each: the problem, your part, the team's part, the result and how it was measured, who can confirm it, and what may be shared. Write "unknown" where you do not know.
- **Why:** everything later draws on this. The full format is in the [evidence repository design](../reports/evidence-repository-design.md).
- **Keep the basics too:** years of experience, current role, and the tools you can really use. In our [simulation](../cycle-5/evidence-step-report.md), files that dropped these scored lower than a free AI's questions.
- **Ask of every claim:** "How do you know?" If the only support is the person's word, find someone who can confirm it, or leave it out. Our [deciding simulation](../cycle-6/deciding-report.md) showed that asking alone misses claims people insist on.
- **Output:** an evidence list, private by default.
- **Move on when:** three items have a person or document that can confirm them. If none do, go and get a reference first.

### 3. Read the market

- **Do:** count real openings or buyers over 60 days. Talk to three people who hire or buy.
- **Why:** marketing cannot create openings. Only 4.5% of US software postings on one site were entry-level in early 2026 [A-18].
- **Output:** a short list of target employers or buyers, with a count.
- **Stop or widen when:** there are fewer than about 20 reachable employers, or 10 consulting buyers (proposed limits).

### 4. Choose a position

- **Do:** write "I help [audience] with [problem], in [context], shown by [proof]." Draft three. Test each for demand, rivals, durability and whether strangers understand it.
- **Default for developers:** problem first, industry or context second, technology as proof. This is a proposal to test.
- **Do not turn one project into many.** Write "built a booking app", not "builds booking apps", unless you did it more than once. This was the most common false claim in our [simulation](../cycle-4/simulation-report.md).
- **Output:** one headline, plus one neighbor position kept warm.
- **Reject it when:** you cannot prove it, or most rivals could truthfully say the same. The full nine steps are in the [positioning report](../reports/positioning.md).

### 5. Build the least that works

| Asset | Who needs it | Who can skip it |
|---|---|---|
| Accurate résumé, complete skills list | Everyone | Nobody |
| Two or three confirmed references | Everyone | Nobody |
| Employer-style work sample | Under about five years of experience, or changing field | Senior people with references |
| One or two short case studies | Consultants, architects, leaders, interview preparation | Early juniors |
| Website | People selling services under their own name; visual fields | Most salaried developers |
| Blog, talks, open source for show | Those who enjoy it or need the contacts | Everyone else |

- **Move on when:** a target reader can say what you do and point to one proof. Do not wait for polish.

### 6. Reach people

Work down this list and stop when your hours run out.

1. Former colleagues, managers and clients.
2. Former employers.
3. People they introduce you to.
4. Accurate applications to good matches. Track the minutes.
5. Recruiters who work in your field.
6. One small, regular group.
7. Cold messages, only with a specific reason.

Ask for something easy to refuse. Do not automate messages, connections or applications on sites that forbid it [L-27] [A-46] [A-56].

### 7. Manage opportunities

- **Do:** log each one with source, stage, hours, next step and date. A spreadsheet is enough. Stage rules for jobs, promotion, consulting and freelance work are in the [pipelines report](../reports/sales-pipelines.md).
- **When an offer comes:** make one reasoned request based on market pay. It costs little and often works: about half of those who tried in one technology study got something better [J-02].

### 8. Diagnose and decide

Every four weeks, use the [diagnostic framework](diagnostic-framework.md). Check the market and employer bias before looking at yourself. "Nothing wrong with your approach" is a valid answer. Change one thing. Write down what you expected, what happened and what you now believe. Change your approach only when the same cause appears about three times.

## Clarity: keep beliefs honest

Hold your plan as a set of bets. For each important belief, record:

| Field | Example |
|---|---|
| Belief | "Payments companies want my migration experience" |
| Evidence for and against | Two former clients agree; one recruiter said it is too narrow |
| Confidence and why | Low: three people, all friendly |
| What would change my mind | Fewer than two qualified talks from 20 approaches |
| Review date | In four weeks |

Commit in steps: change a headline before you change your training, and test a page before you build a site.

## What to measure

**Judge the method by:** qualified conversations, relevant referrals, interviews per application, offers, consulting opportunities, pay, advancement, opportunity quality, hours and dollars.

**Use only as clues:** followers, views, profile visits and clicks.

A **qualified conversation** is a live talk or substantive written exchange with someone who can hire, refer or buy, about work that meets the criteria you wrote in step 1.

## Ethics

- No invented accomplishments, results, testimonials or titles.
- Name the team's part.
- Respect contracts and confidentiality. When unsure, share less or ask.
- No bulk outreach, impersonation or hidden automation.
- No one is told that a poor result proves they marketed themselves badly. Bias, layoffs and scarce openings are real, and some penalties do not respond to better evidence [O-04] [O-08].
- Offer routes that need no public posting, events, photos or unpaid code.

## Where it probably fails

- There are too few openings for the person's level or place.
- The person has no colleagues who can vouch, and cannot get a first one.
- The real problem is skill, health, work authorization or money, not marketing.
- Everyone nearby gets the same advice, so the advantage cancels out [L-11] [P-15].
- The process becomes the work: weeks of building assets, no conversations.

## How it could be proven wrong

The [validation plan](validation-plan.md) sets this out. In short: if blinded reviewers do not prefer materials made this way to those from a free AI tool, or a proper trial rules out a useful gain, the method should be cut back or dropped.
