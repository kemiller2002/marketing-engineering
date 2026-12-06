# Metric distinctions and Goodhart risks

Status: proposed methodology, 2026-12-06. Relevant to HY-ME-2026-013 (engagement is not
demand) and HY-ME-2026-001.

## 1. Six distinctions that must not be collapsed

| Distinction | Left side measures | Right side measures | Why they diverge | Test that separates them |
|---|---|---|---|---|
| **Attention vs demand** | Impressions, views, opens, follows | Purchases, paid pre-orders, qualified meetings | Attention is cheap to produce with novelty, controversy or entertainment that is unrelated to the product's value; demand requires need, budget and trust | Randomized exposure with demand outcome (EX-ME-2026-004, -006) |
| **Engagement vs purchase intent** | Likes, comments, shares, CTR | Waitlist with friction, deposits, demo requests | Engaged audiences may be peers, fans of the creator, or bargain-seekers; intent requires a costly signal | Demand ladder: measure drop-off from free to costly actions (EX-ME-2026-004) |
| **Acquisition vs activation** | New subscribers/sign-ups | First meaningful use (read ≥ 1 issue, complete onboarding, first order) | Incentivized or swap-driven sign-ups often never activate | Cohort activation by source (EX-ME-2026-001, -012) |
| **Activation vs retention** | First use | Still active at 30/90 days | Novelty decays (EV-CM-017); first-use spikes can hide churn | Cohort retention curves; final-third persistence rule |
| **Revenue vs profitability** | Gross revenue, ROAS | Contribution margin after CAC, refunds, fees, labor | Discount-driven or ad-driven revenue can be margin-negative; Shapiro et al. find most marginal TV spend unprofitable (EV-CM-005) | Contribution-margin primary metric (EX-ME-2026-005, -009) |
| **Correlation vs causation** | Attributed conversions, HDYHAU shares, engaged-vs-not comparisons | Randomized lift | Selection: people already likely to buy are more likely to see, click and recall marketing (EV-CM-001, EV-CM-003) | Holdouts and calibration (EX-ME-2026-005, -008) |

Rule: a report that cites a left-side metric as evidence for a right-side claim is
rejected in review unless a calibrated link from this organization's own experiments is
cited.

## 2. Goodhart mechanisms applied to marketing

Manheim & Garrabrant distinguish four mechanisms (EV-CM-022 [L]); the marketing
instances are our inference [I]:

| Mechanism | Definition (paraphrase) | Marketing instance | Control |
|---|---|---|---|
| Regressional | Selecting on a noisy proxy also selects the noise | Picking the "best" hook by CTR in a small test picks the luckiest; Type M exaggeration (EV-CM-010) | Shrinkage; re-test winners; primary = demand metric |
| Extremal | Proxy-goal relationship fails at extreme values | Viral reach brings audiences unlike buyers; 10× follower growth does not mean 10× demand | Segment outcomes by source; cap optimization on proxies |
| Causal | Intervening on a proxy breaks its link to the goal | Buying followers, engagement bait, giveaway sign-ups raise list size without demand | Only intervene on proxies with experimentally established causal links |
| Adversarial | Other agents exploit the metric | Partners/creators optimizing for click-based payouts; bots on lead forms; AI agents optimizing dashboards | Pay on verified downstream outcomes; fraud filters; independent audit of agent-reported metrics |

## 3. Structural pressure toward proxies in small organizations

Model output (EV-CM-025): at ~$150 per creative arm, CTR differences of ~0.4pp are
detectable but landing-conversion differences must exceed ~11pp. Small budgets make
attention metrics the only ones that "reach significance", so a team rewarded for
significant results will drift to optimizing attention. This is a mechanism consistent
with HY-ME-2026-013, not evidence that it happens.

## 4. Anti-gaming controls (adopt in all protocols)

1. One pre-registered primary metric at the highest feasible outcome level.
2. Proxy metrics labelled "leading" and never used alone for SCALE.
3. Guardrails on audience health (unsubscribes, complaints, trust) in every test.
4. Agent and human operators do not see primary-metric dashboards for arms mid-test
   unless the look schedule permits it.
5. Metric definitions versioned; any definition change resets the experiment.
6. Periodic "metric audit": correlate each proxy with experimentally measured lift
   across completed experiments (pooled); retire proxies with no demonstrated link.
7. Payouts to partners or creators (if ever authorized) tied to verified incremental or
   retained outcomes, not clicks.
