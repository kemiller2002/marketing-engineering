# Distribution engineering (Workstream C, code `DE`)

Status: first research pass, 2026-12-06. Research, not authorization (AGENTS.md section 3).
Primary question: RQ-DE-01 (how should distribution assets be valued?), feeding RQ-02 and RQ-03.

## Files

| File | Contents |
|---|---|
| [asset-taxonomy.md](asset-taxonomy.md) | Taxonomy of 17 distribution asset types with control, portability and hazard profile |
| [valuation-framework.md](valuation-framework.md) | 11-dimension scorecard plus a quantitative PV model with decay and platform hazard |
| [audience-decay-and-trust.md](audience-decay-and-trust.md) | Evidence on list decay, reach decline and trust damage from commercialization |
| [`models/distribution/`](../../models/distribution/README.md) | Pure-Python deterministic valuation module and example output (model output only) |
| `data/sources/de.yaml`, `data/evidence/de.yaml` | SRC-DE-001..017, EV-DE-001..021 |

## Findings in brief

1. **"Owned vs rented" is a continuum of gatekeeper control.** Social and search reach can
   be cut unilaterally: Facebook page organic reach was reported at ~6% in 2014
   (EV-DE-007, low confidence); Meta's Canadian news block removed ~64%/~85% of national/local
   outlets' engagement (EV-DE-008); AI summaries coincide with roughly half the click-through
   to traditional results (EV-DE-001); ~58.5% of US Google searches end without a click
   (EV-DE-002); a whole platform can face legal removal (EV-DE-009). Email is more portable
   but still gatekept by mailbox providers' rules (EV-DE-006). See EV-DE-019.
2. **Owned audiences decay too, and the folklore rates are weakly sourced.** The "22.5% per
   year" figure traces to an unpublished B2B MarketingSherpa estimate (EV-DE-003); vendor
   figures are 23-28% (EV-DE-018, low). Unsubscribes alone at Mailchimp's 0.22% per campaign
   compound to ~10%/yr at weekly cadence (EV-DE-004, EV-DE-005).
3. **Commercialization intensity spends the asset.** The best causal evidence (Pandora,
   21-month RCT, ~35M listeners) shows ad load reduces usage, with long-run sensitivity ~3x
   the one-month estimate (EV-DE-010); Google found learned ad blindness and cut mobile ad load
   (EV-DE-011). Stated unsubscribe reasons centre on frequency (EV-DE-015, low).
4. **Relationship-based channels carry a quality premium.** Referred bank customers were at
   least 16% more valuable, with a persistent retention advantage (EV-DE-013).
5. **Pre-launch audiences:** correlational evidence that founders' networks predict
   crowdfunding success (EV-DE-016, low); no retrieved independent evidence that pre-launch
   audiences reduce acquisition cost (EV-DE-021).

## Hypothesis implications (for synthesis; hypothesis files not edited)

- HY-ME-2026-012: platform-dependency half **supported** (medium); value-per-acquisition-dollar
  half **untested** (EV-DE-019).
- HY-ME-2026-002: **qualified** - compounding is plausible only where additions outpace
  decay plus commercialization churn (EV-DE-005, EV-DE-010, EV-DE-020); no retrieved evidence
  shows falling marginal cost per qualified outcome as an owned audience grows.
- HY-ME-2026-003: **unresolved**, weak correlational support (EV-DE-016, EV-DE-021).

## Gaps

Independent multi-year cohort data on list retention by acquisition source; cost per
retained subscriber by channel; post-2024 organic reach panels (LinkedIn, Instagram, YouTube);
beehiiv/Substack primary benchmarks; independent viral-coefficient data; creator and
affiliate network durability; developer-ecosystem and open-source distribution metrics.
