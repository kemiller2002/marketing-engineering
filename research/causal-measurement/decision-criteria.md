# SCALE / REVISE / TERMINATE decision criteria

Status: proposed methodology, 2026-12-06. Applies to every protocol in
`experiments/`. Decisions are recommendations to the owner; none authorizes spend or
publication (AGENTS.md §3).

## 1. Pre-registration (before any data)

Each experiment record fixes, in writing and dated:

- hypothesis and the result that would falsify it;
- primary metric (one), guardrail metrics (≤ 4), secondary/exploratory metrics;
- unit of randomization and analysis; allocation ratio; seed or randomization procedure;
- MDE, planned n, maximum duration (time box), cash ceiling and labor ceiling;
- analysis method, look schedule, stopping rules (efficacy, futility, harm);
- decision thresholds below, with any experiment-specific numbers filled in.

Changes after launch are allowed only for safety/ethics and must be logged as
deviations; the original analysis is still reported.

## 2. Decision rules

Let Δ be the effect on the primary metric, MDE_d the decision-relevant effect,
P(·) the posterior (sceptical prior) or the always-valid/group-sequential test.

| Decision | All of the following hold |
|---|---|
| **SCALE** | (a) Δ > 0 with P(Δ > 0) ≥ 0.95 *or* group-sequential/always-valid rejection at α=0.05; (b) P(Δ ≥ MDE_d) ≥ 0.5 after shrinkage; (c) no guardrail breached; (d) effect persists in final third of time box (novelty check, EV-CM-017); (e) contribution-margin-positive at projected scale, including labor at a stated hourly rate; (f) evidence-ladder rung ≤ 4, or rung ≤ 6 plus documented infeasibility and EVSI argument. |
| **REVISE** | Not SCALE and not TERMINATE: e.g. direction positive but inconclusive (0.6 ≤ P(Δ>0) < 0.95); positive on proxy but not on primary; positive in one segment only (pre-registered segment only); guardrail warning (not breach). Revision must change something specific and is a *new* pre-registered experiment. Max 2 revisions per hypothesis line before forced TERMINATE review. |
| **TERMINATE** | Any of: (a) guardrail breach (harm stop); (b) futility: P(Δ ≥ MDE_d) < 0.10 at ≥ 50% information, or final interval excludes MDE_d; (c) cash or labor ceiling reached without SCALE evidence; (d) time box expired with P(Δ>0) < 0.6; (e) ethics/compliance problem; (f) the decision it informs is no longer live (EVSI ≈ 0). |

A TERMINATE is a result, not a failure: record it as a negative result with its MDE.

## 3. Guardrail metrics (defaults; experiments may tighten)

| Guardrail | Default breach threshold |
|---|---|
| Unsubscribe rate per send | > 2× control or > 1.0% absolute per send |
| Spam-complaint rate | > 0.1% per send (stop immediately) |
| Refund / chargeback rate (pre-orders) | > 10% of paid orders, or any chargeback pattern |
| Trust signals (blinded survey "trust this source", 1-7) | Mean drop ≥ 0.5 points vs control, P ≥ 0.9 |
| Engagement of existing audience (clicks/active rate) | Drop ≥ 15% relative vs control, P ≥ 0.9 |
| Cost per retained subscriber/customer | > 2× pre-registered ceiling |
| Ethics/compliance incident | Any → stop and escalate |

## 4. Cost ceilings and time boxes

- **Cash ceiling:** max_cash_budget_usd in front matter; hard stop at 100%, review at 50%.
- **Labor ceiling:** stated hours; labor valued at a stated shadow rate when computing
  contribution margin (AI-native cost claims, HY-ME-2026-004, require this).
- **Time box:** maximum calendar duration; an experiment that hits its time box is
  analysed as-is (never extended to "reach significance" unless the extension and its
  alpha cost were pre-registered).
- **Value-of-information gate:** total test cost (cash + labor) must be ≤ EVSI
  estimate; otherwise decide on priors (small-sample-methods §3).

## 5. Look schedule defaults

- Weekly looks with O'Brien-Fleming-type spending (4 looks: |Z| ≥ 3.92, 2.78, 2.30,
  2.04; EV-CM-027), or mSPRT always-valid p-values when monitoring continuously
  (EV-CM-008).
- Harm guardrails are monitored continuously with no alpha correction (asymmetric:
  false alarms on harm are acceptable).

## 6. Reporting template

```
EX id / hypothesis / rung / dates / n per arm / looks taken
Primary: estimate, 90% interval, P(Δ>0), P(Δ≥MDE_d), pre-registered MDE
Guardrails: each with value and threshold
Cost: cash, hours
Decision: SCALE | REVISE | TERMINATE, rule clause(s) triggered
Deviations from protocol
Evidence record(s) created: EV-...
```
