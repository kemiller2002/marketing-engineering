# Professional Marketing Engineering

Status: research cycles 1 to 3 complete, 2026-12-28. Not implementation, spending, publication-campaign, or deployment authorization.

**New here? Read the [executive overview](executive-overview.md).** It takes five minutes.

## Find your way

| You want | Go to |
|---|---|
| The findings in brief | [Executive overview](executive-overview.md) |
| The method | [Methodology](deliverables/methodology.md), [diagnostic](deliverables/diagnostic-framework.md), [30, 60 and 90-day plans](deliverables/action-plans.md) |
| Advice for developers | [Developer handbook](deliverables/developer-marketing-handbook.md), [developer research](reports/software-developers.md) |
| Other professions | [Playbooks](playbooks.md), [transfer matrix](deliverables/cross-profession-transfer-matrix.md), [profession research](professions/) |
| Real examples, including failures | [Case studies](case-studies.md) |
| What we believe and why | [Hypotheses and Clarity reassessment](hypotheses.md) |
| Sources | [Evidence register](evidence-register.md) |
| AI and the evidence repository | [System concept](deliverables/ai-marketing-system-concept.md), [AI research](reports/ai-and-automation.md), [repository design](reports/evidence-repository-design.md) |
| Business questions | [Commercial assessment](deliverables/commercial-opportunity-assessment.md), [competitors](reports/competitive-landscape.md), [institutions](reports/institutional-opportunities.md) |
| How to test it | [Validation plan](deliverables/validation-plan.md), [full design](reports/experimental-validation.md) |
| What is wrong with it | [Adversarial review](reviews/adversarial-review.md), [response](reviews/response-to-review.md), source checks [1](reviews/source-verification-1.md), [2](reviews/source-verification-2.md), [3](reviews/source-verification-3.md) and [4](reviews/source-verification-4.md) |
| What later cycles added | [Cycle 2](cycle-2/README.md), [cycle 3](cycle-3/README.md), [cycle 4 simulations](cycle-4/README.md), [cycle 5 evidence step](cycle-5/README.md), [cycle 6 deciding round](cycle-6/README.md) |
| Tests ready to run | [Test kits](cycle-3/test-kits/README.md) |
| What is left to do | [Open questions](open-questions.md), [Praxis index](praxis-index.md), [final handoff](final-handoff.md) |

**All topic reports:** [developers](reports/software-developers.md), [hiring and buyer psychology](reports/hiring-and-buyer-psychology.md), [positioning](reports/positioning.md), [evidence-based marketing](reports/evidence-based-marketing.md), [websites](reports/websites-and-portfolios.md), [relationships](reports/relationships.md), [reputation](reports/reputation-and-authority.md), [pipelines](reports/sales-pipelines.md), [career economics](reports/career-economics.md), [competitors](reports/competitive-landscape.md), [AI](reports/ai-and-automation.md), [evidence repository](reports/evidence-repository-design.md), [institutions](reports/institutional-opportunities.md), [inclusion](reports/accessibility-and-inclusivity.md), [experiments](reports/experimental-validation.md).

---

# The original charter

Everything below was written before the research and is kept as a record. Two parts are out of date: the confidence ratings (see [hypotheses](hypotheses.md)) and the validation plan, which a small pilot cannot carry out (see the [validation plan](deliverables/validation-plan.md)).

## Executive understanding

Investigate professional marketing as an engineered, evidence-driven capability for individuals. Start with software developers, then test transferability to other occupations. A person is not a commodity; the business analogy describes how professional value is communicated, trusted, discovered, and matched to opportunities. A résumé, personal website, and LinkedIn profile are outputs, not the whole strategy.

Working proposition: help individuals identify and communicate genuine value, cultivate relationships, establish credible expertise, and continuously generate appropriate employment, promotion, consulting, speaking, and other professional opportunities. Investigate a continuous professional marketing operating system rather than another résumé generator or mass-application service.

## Cross-profession comparisons

These are candidate mechanisms, not universal descriptions or proven transfer effects.

| Profession | Mechanism to investigate | Potential developer adaptation |
|---|---|---|
| Photography | Curated portfolios, specialization, referrals | Select relevant examples, rather than every project or tool |
| Management consulting | Cases, sector expertise, educational publications | Communicate business problems solved and economic impact |
| Law | Reputation, practice specialization, referrals | Build credible authority in a defined problem domain |
| Architecture | Project portfolios, design rationale | Explain constraints, alternatives, choices and results |
| Real estate | Referral networks, local knowledge, repeat relationships | Maintain a continuing, permission-based professional network |
| Financial advice | Educational material, trust, continuing relationships | Build confidence before a buyer needs assistance |
| Academia | Publications, citations, conferences, peer contribution | Demonstrate original thinking, collaboration and peer validation |
| Executive leadership | Outcomes, judgment, reputation and networks | Explain strategic decisions, tradeoffs and organizational impact |
| Sales | Qualified leads, pipeline, follow-up | Track meaningful professional opportunities |
| Design and UX | Curated portfolios and process narratives | Show how decisions led to outcomes |
| Skilled trades and health professions | Credentials, references, demonstrable competence | Investigate appropriate credentials and independent verification without treating licensure as transferable |

Study differences between employment, internal promotion, independent practice and business-to-business sales; compare failures, baseline conditions and selection effects.

## Preliminary evidence landscape

Source access date for the following initial literature review: 2026-12-28. These sources support individual mechanisms, not the effectiveness of an integrated product. Vendor and industry surveys may have sampling and commercial-interest limitations.

| ID | Source | Observation and limitations |
|---|---|---|
| PME-E01 | Rajkumar et al., *Science* (2022), [A causal test of the strength of weak ties](https://doi.org/10.1126/science.abl4476), [Stanford summary](https://www.gsb.stanford.edu/faculty-research/publications/causal-test-strength-weak-ties) | Randomized LinkedIn experiments involving over 20 million members support a nonlinear relationship between weaker connections and mobility; effects differ by industry. Strong causal evidence for that intervention, not proof that unsolicited networking works. |
| PME-E02 | Hinge Research Institute, [Referral Marketing Report](https://www.hingemarketing.com/uploads/hinge-referral-marketing-study.pdf) | Professional-services survey associates visible expertise, relationships and referral generation. Vendor research; referral mechanisms may not carry over to salaried hiring. |
| PME-E03 | Marlow and Dabbish (2013), [Activity traces and signals in software developer recruitment and hiring](https://doi.org/10.1145/2441776.2441794) | Interviews suggest public GitHub behavior communicates motivation, ability and working practices. Qualitative, dated, subject to selection bias and changes in AI-assisted development; public activity is not a universal competency proxy. *Cycle 2 rating: moderate for 2013 practice, low for current judgment.* |
| PME-E04 | [Visual Resume: Exploring developers' online contributions for hiring](https://doi.org/10.1016/j.infsof.2021.106633) (2021) | Investigates aggregating developer contribution evidence for hiring. Does not establish that building a new profile improves job placement. |
| PME-E05 | Nielsen Norman Group, [User Experience Careers, second edition](https://media.nngroup.com/media/reports/free/UserExperienceCareers_2nd_Edition.pdf), [UX portfolios](https://www.nngroup.com/articles/ux-design-portfolios/) | Hiring-related UX research and guidance emphasize explanation of process, contribution and business outcomes. Transfer to developers requires testing. |
| PME-E06 | NACE, [Employer Use of Skills-Based Hiring Practices Grows](https://www.naceweb.org/job-market/trends-and-predictions/employer-use-of-skills-based-hiring-practices-grows) (2026) | 70% of surveyed employers reported using skills-based hiring. Survey concerns graduate hiring and reported behavior, not proof of all employers' actual decisions. |
| PME-E07 | Harvard Business School and Burning Glass Institute, [Skills-Based Hiring: The Long Road from Pronouncements to Practice](https://www.burningglassinstitute.org/research/skills-based-hiring-the-long-road-from-pronouncements-to-practice) (2024) | Actual hiring behavior can lag announced changes to degree requirements. Counterevidence to assuming published criteria reflect hiring decisions. |
| PME-E08 | National Association of REALTORS, [2025 Home Buyers and Sellers Generational Trends](https://cms.nar.realtor/sites/default/files/2025-03/2025-home-buyers-and-sellers-generational-trends-report-04-01-2025.pdf) | 66% of surveyed recent sellers used a referral or a previous agent. Industry-specific descriptive evidence. |
| PME-E09 | Workday, [The Flood of AI-Generated Resumes Isn't the Problem: It's Finding the Right One](https://www.workday.com/en-us/perspectives/hr/ai-hiring-match-problem.html) (2026) | Reports 69 applications per offer, up 19% year over year, in October 2026 workforce report. Vendor-reported, not developer-specific; cannot establish that AI caused the increase. |
| PME-E10 | GitHub, [Using your GitHub profile to enhance your resume](https://docs.github.com/en/account-and-profile/tutorials/using-your-github-profile-to-enhance-your-resume) | Product guidance on selecting relevant projects, contextualizing work and demonstrating collaboration; not causal outcome evidence. |
| PME-E11 | MentorCruise, [Sessions](https://mentorcruise.com/sessions/), [Portfolio coaching](https://mentorcruise.com/coach/portfolio/) | Advertises $89 portfolio or résumé feedback sessions and $120–$450/month portfolio coaching. Listed prices establish offerings, not sales volume, realized prices or willingness to pay for this concept. |

## Clarity application

Use the Clarity Framework's evidence-first approach to beliefs, assumptions, confidence, ownership, monitoring, reconsideration criteria and progressive commitment. EDF provides diagnosis when observed results diverge; Clarity governs how much reasoning and commitment is justified. Neither should be reduced to an arbitrary score.

### Assumption landscape and calibration

Qualitative confidence labels are initial judgments, not estimated probabilities.

| ID | Working belief | Initial confidence | Reconsideration criterion |
|---|---|---|---|
| PME-H01 | Evidence-based professional marketing can benefit developers | High for plausible benefit; unknown magnitude | Matched trials show no practical improvement |
| PME-H02 | Credible evidence of contribution enhances trust | High for specific contexts | Recruiters ignore or distrust evidence in realistic evaluations |
| PME-H03 | Relevant relationships help generate employment opportunities | High within studied network settings | Target segment shows no added value from relationship efforts |
| PME-H04 | Specialization improves differentiation | Moderate | Narrow positioning reduces qualified opportunities or creates excessive market exposure |
| PME-H05 | Many developers undercommunicate economic value | Moderate | Representative audits show effective communication already widespread |
| PME-H06 | Personal websites improve qualified hiring outcomes | Moderate to low | Incremental conversion does not justify effort relative to cheaper alternatives |
| PME-H07 | AI can automate meaningful marketing work | Moderate | Quality, privacy, review effort or cost is worse than human baselines |
| PME-H08 | Developers will pay for continuing marketing assistance | Unvalidated | No paid conversion or renewal at sustainable prices |
| PME-H09 | Methodology transfers to other professions | Unvalidated | Profession-specific norms, regulation or channels dominate common mechanisms |
| PME-H10 | Authentic evidence and independent judgment become more valuable as AI-generated content proliferates | Plausible, unvalidated | Buyers cannot distinguish evidence from generic content or do not reward it |

Owner: research program lead to be assigned before experiments; each hypothesis must acquire a named accountable owner. Maintain dated evidence IDs, contradictory findings, uncertainty, and reassessment history. Reassess after material hiring-market changes, pilot results, source corrections, or changes in AI/platform behavior. Treat recommendations as reversible experiments, not fixed truths.

## Proposed reusable methodology

1. Professional discovery: skills, experience, interests, constraints, goals and accomplishments.
2. Market intelligence: audience, demand, decision makers, competitors, substitutes and opportunity types.
3. Evidence inventory: verify real contributions and outcomes, distinguish individual from team accomplishments, identify evidence gaps.
4. Positioning: define problems solved, audience, relevance, differentiation, credibility and honest limitations.
5. Professional assets: tailor résumé, LinkedIn, GitHub, case studies, professional website, articles, biographies, presentations and specialized work samples to the audience.
6. Distribution: cultivate authentic professional relationships, relevant communities, education, referrals, permission-based outreach and discoverability.
7. Opportunity management: track qualified conversations, referrals, applications, consulting inquiries, interviews, offers and follow-ups.
8. Measure, diagnose, reassess and refine. Investigate whether positioning, proof, audience, channel, interviewing, availability, market demand, or another factor drives the result.

A developer listing a language or cloud platform tells a buyer about tools. A truthful case study can show a meaningful business problem, technical reasoning, tradeoffs and a verifiable outcome. For example, a developer with demonstrated modernization experience could create a sanitized case study, compare replacement versus incremental migration, publish a working demonstration, and explain the associated business risks. Do not inflate expertise or claim unverified financial impact.

For different buyers, emphasize different views of the same verified evidence: recruiter (qualifications), engineering manager (judgment and collaboration), executive (organizational outcomes), consulting client (problem fit).

## Professional evidence repository concept

Investigate a portable, consent-controlled record, compatible with knowledge-store research, as a single evidence source for multiple audience-specific artifacts.

Candidate fields: stable accomplishment ID, context, original problem, constraints, individual contribution, team contribution, decisions, alternatives, methods, technologies, measurable outputs, business outcomes, baseline and units, measurement method, source provenance, confidence, date, independent validation, confidentiality and disclosure restrictions, consent, review status, update history.

Never invent missing metrics; record unknowns explicitly. Support approved redacted examples and non-code evidence for employees who cannot publish proprietary work. Do not treat public GitHub activity, posting frequency or unpaid labor as universal proxies for ability. Require review before public output, allow corrections and deletion, and preserve user control.

## AI-assisted personal marketing operations

Research roles, not assumptions that autonomous agents are required:

- Market research: identify relevant demand, emerging problems and opportunity types.
- Positioning: evaluate differentiated evidence-supported messages.
- Evidence: organize and verify authorized accomplishments and confidentiality.
- Competitive intelligence: study public positioning without copying competitors.
- Content: draft original educational pieces for review.
- Portfolio: maintain approved case studies and website assets.
- Relationships: suggest thoughtful follow-ups and helpful introductions with consent.
- Opportunity: surface relevant roles, clients and speaking opportunities.
- Interview: prepare evidence-backed explanations and practice.
- Clarity: monitor assumptions and evidence; recommend reassessment.
- EDF: diagnose disappointing outcomes before prescribing changes.

Compare automation against equivalent human service baselines, including review hours, quality, privacy, platform terms and cost. No automatic impersonation, fabricated testimonials, invented claims, unauthorized publication, unsolicited bulk outreach, credential sharing, or scraping restricted data. Human approval of external messages and changes. Monitor uneven effects across career stages, disabilities, geography, language and work-history patterns.

Research potential reuse of existing knowledge-store, marketing, writing and visual engineering approaches and presentation/document systems, without assuming a new system or integration has been authorized.

## Commercial opportunity research

Examine existing career coaching, résumé writing, interview preparation, portfolio feedback, professional branding, consulting lead generation, job tracking, and AI career assistance. Compare substitutes and free options as well as direct competitors. Test customer segments separately: early-career, experienced, specialist, manager, career changer, unemployed, employed seeking advancement, independent consultant.

Possible offering categories: one-time assessment, comprehensive positioning strategy, website and portfolio implementation, ongoing AI-assisted service, managed professional marketing, executive positioning, university/bootcamp licenses, professional association and outplacement programs. Evaluate B2C versus institutional distribution, acquisition cost, willingness to pay, renewal, trust, support cost, and unit economics. Pricing benchmarks above are source-reported; any new pricing hypotheses should be separately validated, and confidential company plans belong outside this public repository.

## Research backlog

| Stream | Question or output |
|---|---|
| Cross-career comparison | Mechanisms that transfer and those that do not; occupation-specific playbooks |
| Hiring psychology | Stated preferences versus actual decisions by recruiter, manager and founder |
| Signaling theory | Authentic evidence, independent validation, AI-generated content and credibility |
| Personal brand | Recall, differentiation, credibility and ethical boundaries |
| Positioning | Specialist versus generalist; geographic, industry and career-stage tradeoffs |
| Portfolio / websites | Incremental impact, case-study structure, discovery and visual design |
| Reputation | Peer validation, publication, speaking, open source and sustained credibility |
| Relationships | Network structure, referrals, reciprocity, permissions, outreach quality |
| Career economics | Incremental opportunities per hour and dollar; compensation and freelance economics |
| AI automation | Human/agent workflow comparison, review burden and safety |
| Internal advancement | Visibility and recognition without undermining confidentiality or teamwork |
| Consulting | Productized service, pricing, positioning and pipeline |
| Accessibility and career stages | Inclusive alternatives for limited public evidence, networking time, disability or career gaps |
| Competition | Products, service pricing, unmet needs, complaints, failures and substitutes |
| Measurement | Valid outcome metrics, evaluation protocols, confounders and uncertainty |
| Distribution | Universities, professional associations, consulting firms and outplacement |
| Adjacent careers | Photographers, consultants, designers, executives, independent professionals and small business owners |
| Research gaps | Follow emerging findings, competing explanations and negative results; update hypotheses |

## Validation plan

Candidate exploratory pilot: 20–30 consenting developers over 90 days; this is an initial design, not a statistically powered proof or recruitment commitment. Establish baseline, compare to matched or randomized comparison group where feasible, and consider a waitlist or crossover design. Segment by experience, opportunity type and market constraints. Interview hiring managers, recruiters and potential clients; separate what they report from observed decisions. Test an incremental change in positioning, evidence, format, channel or relationship strategy rather than confound all interventions at once.

Define primary endpoints and meaningful effect thresholds before collecting outcomes: qualified conversations, relevant referrals, interview conversion, offers, consulting opportunities, internal progression, compensation changes, and time/money cost. Track denominators, baselines, attribution windows, role relevance, candidate availability, market conditions, consent, privacy incidents, and quality. Use followers, impressions, profile visits and clicks only as intermediate diagnostic indicators. Report uncertainty, selection bias, attrition and negative findings. Do not promise employment or income.

Stage gates: (1) literature and structured customer discovery; (2) manual pilot; (3) paid willingness-to-pay tests where authorized; (4) replicated outcomes and sustainable economics; (5) only then consider software and agent implementation. Stop or revise if no practical lift, cost exceeds benefit, privacy risk is unacceptable, or the proposed pilot cannot distinguish treatment from external factors.

## Current best understanding

Professional marketing may benefit from combining credible evidence, targeted positioning, useful public contributions and authentic professional relationships. The mechanisms have varying supporting evidence; the integrated approach and commercial demand remain unproven. Begin with developers while testing transferability, and pursue continuous career development rather than reactive résumé optimization. Preserve corrections and negative results as first-class research outputs.
