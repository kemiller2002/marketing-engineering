# Assumptions and benchmark ranges

Machine-readable source of truth: `models/economics/parameters.yaml`; generated table:
`models/economics/output/assumption_table.md`. This page explains provenance and caveats.

Label key: **sourced** = range taken from a retrieved source; **informed** = our range,
anchored on a retrieved source; **assumption** = no retrieved source.

## Retrieved benchmark ranges (source-reported claims)

| Benchmark | Reported value(s) | Source | Verification | Caveat |
|---|---|---|---|---|
| App download → paid (D35) | median 2.0%; freemium 2.1%; hard paywall 10.7% | SRC-EC-001 (EV-EC-001) | verified-primary | RevenueCat customers above volume thresholds |
| App download → trial (D30) | category medians 4.0–9.1% | SRC-EC-001 | verified-primary | " |
| App trial → paid | category medians 22–44%; 17–32-day trials 42.5% | SRC-EC-001 | verified-primary | " |
| App price | median $8/mo, $34.80/yr | SRC-EC-001 | verified-primary | " |
| App realized LTV per payer, year 1 | global median $23 | SRC-EC-001 | verified-primary | " |
| App retention D1/D7/D30 | iOS 23.9/8.3/3.7%, Android 20.3/5.6/2.1% | SRC-EC-012 | partially-verified | secondary summary of AppsFlyer |
| Meta CPC | $1.09 (US link, Oct-2026); $0.70 traffic, $1.92 lead (2025) | SRC-EC-008, SRC-EC-027 (EV-EC-012) | secondary / partial | no official Meta benchmark |
| Google Ads CPC (all industries) | $5.26 avg; CVR 7.52%; CPL $70.11 | SRC-EC-002 | partially-verified | page 403; search summary |
| B2B LinkedIn CPC / CPM / CPL | $9.39 / $63.19 / $202 (medians, 153 advertisers) | SRC-EC-006 (EV-EC-004) | verified-primary | vendor customer sample |
| B2B funnel stage rates | visitor→lead 0.7–2.2%; stage rates 26–51% | SRC-EC-007 (EV-EC-005) | verified-primary | agency clients, grade E |
| B2B SQL→won cycle | ~95 days | SRC-EC-026 | partially-verified | secondary citation of Dreamdata |
| SaaS CAC payback | ~20 months median (2024) | SRC-EC-021 (EV-EC-011) | partially-verified | comparison only |
| SaaS GRR / NRR | ~88% / 101% median | SRC-EC-022 | partially-verified | comparison/churn anchor |
| Free-to-paid (B2B SaaS) | freemium "good" 3–5%; trial "good" 8–12% | SRC-EC-015 (EV-EC-010) | verified-primary | thresholds, not medians |
| Newsletter free → paid | beehiiv median 0.62%; Substack sample 0.83% (IQR 0.33–2.85%) | SRC-EC-018, SRC-EC-003 (EV-EC-002) | verified-primary | platform samples; 5–10% folklore not supported |
| Newsletter price / churn | $10/mo, $100/yr; churn 5.06–13.33%/mo | SRC-EC-018, SRC-EC-020 (EV-EC-003) | verified-primary | steady-state, not cohort |
| Newsletter time to first dollar | median 66 days (2025 launches) | SRC-EC-019 | verified-primary | beehiiv only |
| Subscription churn | B2B 4.91%, B2C 6.77% monthly (2021–22) | SRC-EC-014 | partially-verified | current page (SRC-EC-013) shows different, ambiguous figures |
| Email unsubscribe | 0.22% per campaign | SRC-EC-005 | verified-primary | Dec-2023 data |
| Database decay | ~23%/yr | SRC-EC-016 | partially-verified | underlying study unidentified |
| Founder opportunity cost reference | $79.70/h median (marketing managers, May 2025) | SRC-EC-017 (EV-EC-007) | verified-primary | reference only |
| Freelance writing | $0.25–0.40/word (EFA blog); ~half at $0.05–0.10 (survey) | SRC-EC-010, SRC-EC-011 (EV-EC-008) | partial | low confidence |
| Creator rates | IG nano $20–100/post; micro $100–5,000 | SRC-EC-009 (EV-EC-009) | verified-secondary | rate cards disagree ~10× |
| AI API list prices | Sonnet 5 $2/$10; Opus 5.5 $4/$20; Haiku 5.5 $0.10/$0.50 per MTok | SRC-EC-004 (EV-EC-006) | verified-primary | token volume per unit is assumed |
| Newsletter software | ~$39–49/mo entry; free tiers to 2.5k–10k subs | SRC-EC-025 | partially-verified | third-party summaries |
| Professional-services new business | referrals + outreach ≈ 2/3 | SRC-EC-024 | partially-verified | press release |
| Open-source free → paid | "often 0.5–3%" | SRC-EC-023 | partially-verified | grade E, no data named |

## Pure assumptions (no retrieved source)

These are labelled `assumption` in `parameters.yaml` and are the main reason results must not
be read as predictions:

- Founder hours (20–80/mo) and content share (60%); hours per content unit (2–8).
- **AI time multiplier (0.3–0.9) and AI quality penalty (0–25%)**.
- Organic yield per unit and evergreen yield per published unit (lognormal, σ = 1);
  content-returns exponent (0.5–1.0).
- Audience and customer referral rates; market size (lognormal); audience decay outside email.
- Capture and conversion rates for DTC, consumer subscription, professional services and open
  source; gross margins (store/platform fee schedules not retrieved); B2B and services prices.
- Creator follower → visit rate; sales-hour cost; capacity (6 clients); sales delay for
  services/open-core; budget allocation shares; software cost by tier.

## Methodology limits of the benchmarks

1. **Vendor samples** (RevenueCat, beehiiv, Metadata.io, Recurly, Mailchimp) describe each
   vendor's customers — firms that already chose and pay for a tool, above activity
   thresholds. Early-stage zero-base organizations are under-represented, so medians likely
   flatter them.
2. **Survivorship**: publications with zero paid subscribers, apps below thresholds and failed
   campaigns are dropped.
3. **Definitions differ** (MQL/SQL, trial vs freemium, monthly vs annual churn, open-rate
   distortion from Apple MPP).
4. **Search-summary-only** records are `partially-verified` with `confidence: low`; they inform
   ranges but do not support conclusions alone.
