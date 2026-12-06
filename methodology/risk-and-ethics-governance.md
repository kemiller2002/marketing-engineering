# Risk and ethical governance framework

Status: proposed, 2026-12-06. Consolidates `research/behavioral-science/ethical-boundaries.md`,
`research/ai-native-marketing/governance-controls.md`, the portfolio sharing rules and lessons
from the BrainCandy/Steppa case. Not legal advice; regulatory references marked
unverified in the source register must be checked against official texts before reliance.

## 1. Principles

1. **Truth** — no claim without a source record; performance claims require evidence of
   the stated strength.
2. **Disclosure** — sponsorship, material connections and realistic AI-generated media are
   disclosed prominently, not "at the very bottom" (the prominence dispute in the Steppa
   case, EV-BC-022, illustrates the risk).
3. **Symmetry** — it must be as easy to leave, cancel or unsubscribe as to join.
4. **Interest alignment** — techniques that work by exploiting a bias against the
   customer's interest are excluded even when they lift conversion.
5. **Guardrails** — every optimization has guardrail metrics, because dark patterns can
   multiply sign-ups (EV-BS-033) and an unconstrained optimizer will find them.
6. **Accountability** — a named human is accountable for every public action; firms are
   liable for what their AI systems say (EV-AI-023).

## 2. Technique classes

| Class | Examples | Rule |
|---|---|---|
| Permitted | demonstrated value, accurate social proof with denominators, repetition within wear-out limits, narrative, education, genuine scarcity | Normal review |
| Restricted | urgency, financial incentives, contests/prize framing, health/fitness claims, creator compensation, comparative claims, personalization | Compliance review + owner approval; regulatory check for contests (the Steppa case shows a "not gambling" terms position alongside gambling-style creative and a Gambling store content advisory, EV-BC-200, EV-BC-202, EV-BC-203) |
| Prohibited | fake reviews/testimonials (FTC 2024 rule, EV-AI-016), undisclosed sponsorship, fake timers/scarcity, hidden fees, roach-motel cancellation, AI personas presented as real people, coordinated inauthentic accounts presented as independent | Excluded from the experiment space |

## 3. Risk register (program level)

| ID | Risk | Likelihood | Impact | Controls |
|---|---|---|---|---|
| R-01 | Platform dependency: reach loss from policy/algorithm/legal change | high | high | own-before-rent rule; portability metric in asset valuation |
| R-02 | Trust erosion from over-commercialization | medium | high | commercialization-load cap; unsubscribe/complaint guardrails; EX-ME-2026-009 |
| R-03 | Misattribution leading to scaling non-incremental activity | high | medium | holdout requirement before scaling; evidence rung rules |
| R-04 | Goodhart drift toward attention proxies at small budgets (EV-CM-025) | high | medium | decision criteria require demand-level outcomes |
| R-05 | AI factual errors in public content (EV-AI-015) | medium | high | claim-evidence gate; verifier separate from producer |
| R-06 | AI homogenization reducing distinctiveness (EV-AI-005) | medium | medium | distinctiveness gate; human taste review |
| R-07 | Disclosure failure in creator/partner programs | medium | high | written terms; disclosure audit sampling |
| R-08 | Reputation contagion across portfolio brands (EV-PM-003, EV-PM-008) | low–medium | high | federated audiences; separate brands; incident isolation |
| R-09 | Privacy/consent violation in cross-entity audience use (EV-PM-005, EV-PM-006) | medium | high | consent scoped per entity; no list sharing without new consent |
| R-10 | Regulated categories (health, finance, gambling-adjacent, children) | context | high | sector review before any activity |
| R-11 | Measurement overhead exceeding decision value (EV-AR-007) | medium | medium | value-of-information gate |
| R-12 | Fabricated or misstated evidence by research agents | medium | high | integrity policy in `AGENTS.md`; validator; source verification states |
| R-13 | Public-repository leakage of confidential strategy | low | high | DEC-ME-2026-002; review before publication |

## 4. Approval gates

| Gate | Trigger | Approver |
|---|---|---|
| G-brief | new campaign/experiment | marketing lead |
| G-claims | any factual/performance claim | verifier (not the producer) |
| G-creative | brand, taste, distinctiveness | human creative owner |
| G-release | any public publication | accountable human |
| G-spend | any cash commitment | owner or delegated budget holder |
| G-contact | any outside contact (creators, partners, press, customers) | accountable human |
| G-contract | any agreement, including equity-for-distribution | owner + counsel |

Agents hold no credentials for publishing, spending, messaging or signing. A global pause
must stop all scheduled activity. Model or prompt changes trigger re-verification of
affected workflows.

## 5. Research ethics

Research on named individuals is limited to public professional activity. Third-party
allegations are attributed, not asserted. Fake-door/smoke tests disclose before any
payment and refund any deposit. No collection of personal data from public profiles
beyond what the research question requires.
