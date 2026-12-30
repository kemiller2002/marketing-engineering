# Developer Marketing Handbook

Status: proposed guidance, version 0.1, 2026-12-28. Findings carry sources. Templates and hour limits are proposals. All people in the examples are invented.

**The short version:** the best next step depends on how much experience you have and who already knows your work. If you have under about five years of experience, build proof. If you have more, contact people who have worked with you. In both cases, get two people who will confirm what you did.

Use it with the [diagnostic framework](diagnostic-framework.md) when you are stuck and the [action plans](action-plans.md) when you want a schedule.

## Part 1. Do these first, at any level

These take about six hours and are cheap to undo.

| Task | Time | Why |
|---|---|---|
| Complete your skills list with skills you really have | 30 min | Many developers leave real skills off [A-08]. Recruiters search by skill |
| Put your best matching fact, employer or result in the first lines of your résumé | 1 hour | In one vendor study, recruiters spent a median of 31 seconds and agreed with each other only 64% of the time [A-09] |
| Fix the writing | 1 hour | Clearer writing raised hires 8% in a large trial of freelancers [L-01] |
| Ask two people to confirm specific things you did | 1 hour | Letters raised callbacks in one trial and employment in another, both among less experienced workers [E-01] [E-05] |
| List five to eight pieces of work with your part, the team's part and the result | 2 hours | You will reuse this everywhere |
| Decide which contract terms limit what you can share | 30 min | Many developers cannot show code |

### A claim, improved

| Before | After |
|---|---|
| "Expert in cloud and microservices" | "I split a billing system into services at a mid-size insurer. My part was the data move. My former manager can confirm it." |
| "Improved performance by 80%" | "Nightly run time fell from about six hours to under one, measured from job logs over a month. Two others worked on it; I designed the partitioning." |
| "Passionate full-stack ninja" | "I build and run internal tools for warehouses, mostly in TypeScript and Postgres." |

If you do not have a number, say what changed and how you know. Never fill the gap with a guess.

## Part 2. By career stage

| Stage | Best first move | Proof that helps | Go light on | How sure are we? |
|---|---|---|---|---|
| **Junior, no paid work** | Employer-set work samples with deadlines and feedback; internships; direct contact with teams that hire juniors | Two or three finished tasks you can explain live | Ten tutorial clones; star counts | Moderate for samples [A-01]; low for the rest |
| **Early career, 1 to 5 years** | Work samples near the target job; first references; accurate applications | One work problem explained well | Long blog projects | Moderate |
| **Mid-level, 5 to 10** | A complete profile recruiters can find; former colleagues; selective applications | References plus one case | Referrals from strangers | Moderate [G-09] [A-08] [A-11] |
| **Senior and staff** | Warm introductions, former employers, recruiters in your field | Results and trade-offs, confirmed by someone | Side projects built only for hiring | Moderate |
| **Architect** | Former colleagues and clients | Decision records: options, choice, cost, what you would change | Certificates or diagrams without a result | Low; no direct data |
| **Engineering manager** | Network and recruiters | Team results, hiring, hard calls | Leading with GitHub | Low; no direct data |
| **Executive** | Search firms and trusted introductions | Organization results, including a failure | Mass applications [A-12] | Low to moderate |
| **Career changer** | Start next to your old industry. Under five years of total work: samples. Over five: mentors and introductions | Old domain knowledge applied to software | Bootcamps sold on headline job rates | Moderate, imprecise [A-01] |
| **Returner or older developer** | Former colleagues; a skills refresh | Recent work, including current tools | Long gap explanations; hiding dates, which is unresolved after a stricter recheck [R-02] [N-41] | Low; mostly by analogy |
| **Consultant or freelancer** | Past clients and colleagues | One case per problem you sell; one reference | Commodity platforms once you have proof | Low on channel |

**A plain word to juniors.** In early 2026 about 4.5% of US software postings on one large site were entry-level [A-18]. Better marketing does not add openings. Widen to nearby jobs such as support engineering, testing, data or internal tools, and to sectors outside technology. Set a date to review the plan.

## Part 3. Positioning, with examples

Narrow what you *show*. Keep the wider skills underneath. Lead with a problem, add the setting, then name the technology so searches still find you.

| Person (invented) | Weak | Stronger | Watch out |
|---|---|---|---|
| Junior, former nurse | "Aspiring web developer" | "Junior developer who worked six years in hospitals. I build forms and tools that clinical staff can use." | Do not claim health software experience you lack |
| Mid-level backend | "Java, Spring, Kafka, AWS, Docker, SQL" | "I keep payment queues from losing or repeating orders. Java and Kafka." | Check there are 20 or more suitable employers |
| Senior .NET | "Senior .NET developer" | "I move aging claims and order systems to modern platforms without stopping the business." | Keep .NET visible in the profile |
| Architect | "Cloud solutions architect" | "I help mid-size insurers decide what to replace, what to wrap and what to leave alone." | Needs one decision story you can share |
| Manager | "People-first engineering leader" | "I take over teams that are missing dates and get them shipping again within two quarters." | Only if two people will confirm it |
| Consultant | "Full-stack freelancer" | "I fix slow online stores before the holiday season." | Seasonal; keep a second offer |

**When to stay broad:** you were just laid off [D-07], your local market is small, your specialty is crowded [D-04], or the technology is fading [D-06].

## Part 4. Portfolios and proof

**Do you need a website?** For salaried roles, probably not. We found no experiment showing that it adds interviews. Build one if you sell services under your own name, can name ten people you will send it to within 90 days, and can publish two real examples. A one-page version takes about 8 to 10 hours.

### One-page case study

1. The problem, and who had it.
2. What made it hard.
3. Your part, and the team's part.
4. What you chose, and one option you rejected.
5. The result with a baseline, or "not measured".
6. What you would change.
7. Who can confirm it, or a link.

> **Example (invented).** *A regional distributor's order system stopped for a few minutes most Mondays.* I was one of three engineers and owned the fix. The cause was a report locking the orders table. We could buy a bigger server, move reports to a copy, or rewrite the report. I chose the copy because it was reversible. Stops ended over the next eight weeks, by the incident log. It added a second database to maintain. I would add a delay alert sooner. *My former team lead can confirm this.*

### If your work is confidential

- Agree with a former manager on what they can confirm.
- Tell the story with the type of company and no exact figures. Rare details can still identify a client.
- Solve a similar public problem from scratch, on your own time and equipment. Label it a reconstruction.
- Offer to work through a new problem live.

Read your contract first. This is general information, not legal advice. The [evidence-based marketing report](../reports/evidence-based-marketing.md) covers this in detail.

### Let a free AI ask you questions first

Paste your résumé and the job into any AI tool and say: "Ask me up to ten questions about my work first. For each claim, ask how I know. Ask what must stay private. Then write a one-page profile using only what I told you." Remove names and confidential details before you paste. In our [simulation](../cycle-5/evidence-step-report.md) with invented developers, questions first beat using the résumé alone and cut false claims sharply. In a [second one](../cycle-6/deciding-report.md), a prompt almost the same as this did as well as our full method. No one has tested this with real people yet.

### GitHub and AI

Public code is supporting evidence, not a scoreboard. One 2016 change that made private work visible did help productive developers move [A-02], but AI coding tools may weaken the signal [A-06]. For one repository you want people to see, add: the problem, the main choices, how it was tested, and what AI did. Be ready to change the code live. In one code review experiment, showing the reasoning and checks raised a contribution's priority even when AI use was disclosed [A-36]. No one has tested this in hiring.

## Part 5. Content, talks and open source

We found **no outcome evidence** that blogs, talks, teaching or frameworks lead to developer jobs. They may still be worth it for learning, contacts or enjoyment.

| Choose | If | Keep it small |
|---|---|---|
| A short post answering a question colleagues keep asking | You will send it to particular people | One a quarter |
| A talk at a small, focused event | You want to meet that group | One, then review |
| Open source fixes | You use the project at work | One accepted, reviewed contribution |
| Asking an expert to share your work | They truly know it, and it is specific | One request |

Being shared by a respected person has better evidence than posting yourself, though in academia [B2-16] [B2-17].

## Part 6. Relationships

Former coworkers have the best evidence of any network we studied [G-09] [G-10] [G-11].

**Reconnect (no request):**

> Hi Sam, I still use the rollback checklist you wrote for the billing move. We just did a similar one and it saved us a weekend. What are you working on now?

**Ask for a referral, easy to refuse:**

> Your team has a platform role open. It looks close to the queue work we did in 2023. Does it seem like a fit to you? If so, would you be comfortable referring me? A no is fine.

**Ask for a reference:**

> Could you confirm three things if asked: I led the billing workstream, the rollout finished, and you would work with me again? Please leave out client names and system details.

**Afterward,** always tell the person what happened.

**If your network is small,** you are not doing it wrong. Referrals favor people who already know people in good jobs, and requests from some groups are accepted less often [G-26]. Try structured mentoring, one small regular group, teachers, open source maintainers who reviewed your work, and employer-set samples.

**Do not** send bulk messages, let a tool connect or comment for you, or fake familiarity. LinkedIn bars unauthorized automation and can restrict accounts [L-27].

## Part 7. Applications, interviews and offers

- **Applications still work.** In one vendor's data, job boards and company marketing brought about 78% of engineering applications and 53% of hires. Referrals brought about 2% and 19% [A-14].
- **Tailor the parts that matter:** the first lines and the matching skills. We do not know the best amount of time. Count the time you spend finding the job too, and compare interviews per hour for quick and careful applications. If careful applications double your interview rate, they win once finding the job and filling in the form takes longer than the tailoring.
- **Apply once or twice per company,** and try former employers: people got interviews on 17.6% of those applications against 8.6% elsewhere, in one small vendor sample [I-06].
- **Practice for structured interviews.** Have five stories ready: a hard problem, a disagreement, a failure, a trade-off, a result.
- **If live coding goes badly,** ask whether there is a private or take-home format. Being watched cut performance by more than half in one trial of 48 students [O-17].
- **When a real offer comes, ask once.** "Based on pay for this role here, I was hoping for X. Is there room?" In one technology study, 48% of people who tried got something better [J-02]. About 2% of those who answered an optional question reported backlash. Do it in a friendly way and get terms in writing.

## Part 8. Promotion at your current employer

This is a different audience, and public fame seems to count for little inside.

1. Ask your manager what the next level requires and when the decision is made.
2. Agree in writing on two or three gaps.
3. Pick work that closes them. Send a short update every two weeks: what changed, for whom, who helped.
4. Find someone who will speak for you when ratings are discussed. Face time with managers raised promotion in one large bank [B2-27].
5. Ask before the decision date.
6. If two dates pass, or the criteria move after you met them, start looking outside.

## Part 9. Myths to drop

| Common advice | What we found |
|---|---|
| "Recruiters spend seven seconds on a résumé" | An unsupported vendor figure. Another vendor measured a median of 31 seconds [A-09] |
| "Everyone needs a portfolio" | Samples helped people with under five years and did about nothing for the rest [A-01] |
| "Your skills expire in 2.5 years" | It traces to unnamed experts with no published method [N-62] |
| "Networking beats applying" | Referrals convert better per application. Part of that gap reflects who gets referred. Whether *asking* more often helps is untested |
| "Pick a niche" | Helps in some markets, costs in others. Narrow the headline, not your skills |
| "Let AI apply for you" | No independent benefit found. It risks false claims and account limits |
| "Build your personal brand" | No outcome evidence for developers |

## Keep score

Each week, write down: hours by activity, qualified conversations, referrals, interviews, offers. Ignore followers and views unless you are trying to find out why the first list is empty.
