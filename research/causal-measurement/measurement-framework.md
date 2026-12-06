# Measurement framework for small organizations

Status: proposed methodology (research-agent), 2026-12-06. Evidence labels follow
AGENTS.md: **[L]** literature finding, **[M]** model output, **[I]** inference,
**[O]** observation.

## 1. Purpose and stance

The framework answers one operational question per initiative: *what decision would we
make differently, and how much would being wrong cost?* It is built for organizations
with small or zero audiences, short histories and cash budgets in the hundreds of
dollars — the regime where conventional significance testing usually fails
(EV-CM-002 [L], EV-CM-024 [M]).

Three principles:

1. **Causal claims require a counterfactual.** Attributed, last-click or self-reported
   numbers are descriptions of who did what, not of what marketing caused
   (EV-CM-001, EV-CM-003, EV-CM-006 [L]).
2. **Measure for decisions, not for p-values.** Size and stop tests by expected value of
   the decision (EV-CM-007 [L]); report uncertainty always.
3. **Pre-register, then obey.** Hypothesis, metric, analysis, thresholds and stopping
   rules are written before data arrive (see [decision-criteria.md](decision-criteria.md)).

## 2. Evidence ladder (strongest first)

| Rung | Design | When feasible for a small org | Main threat |
|---|---|---|---|
| 1 | Individual-level randomized holdout / A/B on owned channels (email, site, product) | Almost always for owned channels: randomization is free | Small n; contamination (forwarding); novelty (EV-CM-017) |
| 2 | Platform conversion-lift / ghost-ad style RCT (EV-CM-004) | Only where the ad platform offers it to small advertisers | Platform-defined outcomes; black-box |
| 3 | Cluster / geo randomization (EV-CM-015) | Rarely: needs many regions with measurable volume | Few clusters → low power; spillover |
| 4 | Switchback / randomized timing (randomize *when* an intervention runs) | Often: newsletters, partner placements, posting schedules | Carry-over; time trends |
| 5 | Synthetic control / BSTS / synthetic DiD on a single treated series (EV-CM-015) | When randomization is impossible (one launch, one partner) | Pre-period fit, unobserved shocks; Abadie's failure conditions |
| 6 | Difference-in-differences with matched comparison (EV-CM-016) | Matched products/segments with parallel pre-trends | Parallel-trends violation; staggered timing bias |
| 7 | Interrupted time series without comparison | Last resort | Any coincident shock |
| 8 | Attribution (last-click, multi-touch, platform-reported) | Always available | Selection: credits users who would convert anyway (EV-CM-003) |
| 9 | Self-reported attribution (HDYHAU) | Always available, cheap | Recall and salience bias (EV-CM-020); uncalibrated (EV-CM-021) |

Rule: a claim is labelled with the rung it rests on. A SCALE decision on spend greater
than the pre-set cost ceiling requires rung ≤ 4 evidence or a documented reason why a
higher rung is infeasible plus a value-of-information argument.

## 3. Method selection guide

```
Is the channel owned (list, site, product)?
 ├─ yes → randomize individuals (rung 1). Add CUPED if pre-period data exist (EV-CM-019).
 └─ no → Does the platform offer a lift test at your budget?
      ├─ yes → use it; also log your own downstream outcome.
      └─ no → Can you randomize timing (switchback)? → rung 4
            └─ no → single event? → synthetic control / BSTS with pre-registered
                    pre-period and placebo tests (rung 5); else matched DiD (rung 6).
Always: collect HDYHAU (rung 9) as a qualitative signal and calibrate it (EX-ME-2026-008).
```

## 4. Outcome hierarchy

Every experiment names one **primary** metric from the highest level it can measure
within the time box, plus **guardrails**. Proxies are allowed only as *leading* metrics
with a stated, tested link to the primary.

| Level | Consumer | B2B | Research/open source |
|---|---|---|---|
| 5 Profit | Contribution margin after CAC, refunds, payment fees | Gross-margin pipeline won | (n/a) |
| 4 Retained value | 90-day retained active customers; cohort CLV (BG/NBD, EV-CM-023) | Opportunities progressed | Repeat use, contributions |
| 3 Demand | Purchase, paid pre-order, refundable deposit | Qualified meeting/opportunity | Installs with activation |
| 2 Intent | Waitlist with friction, survey WTP, reply | Content-qualified reply, demo request | Star/watch with issue |
| 1 Attention | Impressions, views, opens, CTR, likes, follows | Downloads, page views | Stars, page views |

See [metric-distinctions-and-goodhart.md](metric-distinctions-and-goodhart.md) for why
levels 1-2 cannot substitute for 3-5 (HY-ME-2026-013).

## 5. Attribution: what it can and cannot do

- **Last-click / platform attribution** answers "which touch preceded conversion", not
  "what caused it". eBay brand-search ads produced attributed sales with no measurable
  incremental effect (EV-CM-003 [L]). Emailed offers produced large incremental spend
  of which ~90% never passed through redemption tracking (EV-CM-006 [L]) — attribution
  can *under*-state as well as over-state.
- **Multi-touch attribution** redistributes the same correlational credit with more
  assumptions; Facebook RCT comparisons show rich observational controls still often
  fail to recover experimental effects (EV-CM-001 [L]).
- **Use attribution** for operational debugging (broken links, funnel leaks) and as a
  prior to be calibrated by experiments, never as the basis for SCALE decisions.

## 6. Marketing mix modelling

Open-source Bayesian/regularized MMMs (Meta Robyn, Google Meridian) estimate channel
contributions from aggregate time series with adstock and saturation (EV-CM-013 [O]).
Google's own researchers note MMM estimates are causal only under narrow conditions
(EV-CM-012 [L]). Robyn is described as built for granular, rich datasets (EV-CM-013 [O]).

Small-data position [I] (EV-CM-014): do not use MMM as a primary tool until there are
several paid channels with independent spend variation and long weekly histories; when
used, calibrate with experiment results as priors (Meridian supports this) and report
posterior uncertainty, not point ROIs. Before then, MMM mostly returns the prior.

## 7. Funnels, cohorts, retention, CLV, contribution margin

- **Funnel:** report each stage as a conversion *rate with interval* by acquisition
  cohort, never pooled across time.
- **Cohorts:** group by acquisition week and source; retention curves by cohort expose
  novelty decay (EV-CM-017) and source quality differences that averages hide.
- **CLV:** non-contractual repeat purchase → BG/NBD + Gamma-Gamma (EV-CM-023);
  subscription → discrete-time survival (shifted-beta-geometric style) — choose once
  ≥ 3 renewal periods are observed; before that, report observed cumulative margin per
  cohort only.
- **Contribution margin:** revenue − COGS − payment fees − refunds − variable
  fulfillment − incremental marketing cost. Revenue lift without margin is a level-3,
  not level-5, result.

## 8. Uncertainty reporting standard

Every result reports: point estimate, 90% interval (credible or confidence, stated
which), n per arm, the pre-registered MDE, whether the test reached its planned sample,
number of looks taken, and the rung on the evidence ladder. "No significant effect"
must be accompanied by the MDE so readers see what *could* have been detected.

## 9. Interference, novelty and multiple comparisons

- **Interference** (EV-CM-018): shared lists across portfolio products, forwarding,
  referral programs and partner audiences violate no-interference; randomize clusters
  (households, companies, partner audiences) or measure spillover explicitly.
- **Novelty** (EV-CM-017): examine effect by exposure week; require persistence in the
  final third of the time box for SCALE.
- **Multiple comparisons:** pre-declare one primary metric per experiment; for k arms
  use Holm on the primary; treat secondary metrics as exploratory and control FDR
  (Benjamini-Hochberg) when screening many variants.
