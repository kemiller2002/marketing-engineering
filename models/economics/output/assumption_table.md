# Assumption table (generated from parameters.yaml)

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

`source` is a SRC-EC ID from `data/sources/ec.yaml` or 'assumption'. Value = base case (triangular mode / lognormal median).

## Global

| parameter | value | range | source | note |
|---|---|---|---|---|
| founder_hours_month | 40 | triangular 20 - 80 | assumption | Founder/operator hours per month on marketing (content + selling). |
| founder_wage | 79.7 | triangular 30 - 120 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption | Opportunity cost per founder hour. Valued separately from cash. |
| content_hours_share | 0.6 | fixed | assumption | Share of founder marketing hours on content; remainder on selling/onboarding. |
| hours_per_unit_manual | 4 | triangular 2 - 8 | assumption | Founder hours per content unit (~1,200-word article or equivalent) without AI. |
| ai_time_multiplier | 0.5 | triangular 0.3 - 0.9 | assumption | Hours with AI / hours without. No retrieved source; central to HY-ME-2026-004. |
| ai_cost_per_unit | 0.5 | triangular 0.05 - 3 | assumption (informed by SRC-EC-004: Sonnet 5 $2/$10, Opus 5.5 $4/$20, Haiku 5.5 $0.10/$0.50 per MTok in/out; ~100k in + 20k out tokens per unit assumed) | API compute per content unit. |
| ai_baseline_monthly | 20 | fixed | assumption | Minimum monthly AI spend (subscription/API floor) when AI is funded. |
| free_ai_fraction | 0.5 | fixed | assumption | Share of the AI time saving available from free tiers when AI cannot be funded from cash ($0 tier). |
| freelance_per_word | 0.15 | triangular 0.05 - 0.4 | SRC-EC-010, SRC-EC-011 (EFA 2026 blog $0.25-0.40/word; 2025 survey: ~half of writers $0.05-0.10/word); mode is assumption |  |
| words_per_unit | 1,200 | fixed | assumption |  |
| ai_quality_penalty | 0.05 | triangular 0 - 0.25 | assumption | Fractional reduction of organic yield for AI-assisted content (trust/quality). Only applied when AI-native. |
| content_returns_exponent | 0.8 | triangular 0.5 - 1 | assumption | Organic visitors scale as units^e (monthly output and published stock). e<1 = diminishing returns to volume (cf. HY-ME-2026-014). |
| sales_hour_cost | 60 | triangular 40 - 100 | assumption | Cost per bought hour of contract sales/onboarding capacity (only types with alloc_sales > 0). |
| creator_cost_per_1k | 10 | triangular 2 - 40 | assumption (informed by SRC-EC-009: Instagram nano 500-10k followers $20-100/post; micro 10k-100k $100-5,000/post) | Creator fee per 1,000 followers per sponsored post. |
| creator_follower_to_visit | 0.002 | triangular 0.0005 - 0.01 | assumption | Visitors generated per follower per sponsored post. |

| software_cost_by_tier | {0: 0.0, 100: 40.0, 500: 100.0, 1000: 150.0, 5000: 400.0, 10000: 800.0, 50000: 2500.0} | fixed | assumption (informed by SRC-EC-027: newsletter platforms ~$39-49/mo entry, free tiers to 2.5k-10k subscribers) | |

## consumer_app — Consumer subscription app

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 8 | triangular 5 - 15 | SRC-EC-001 (median monthly price $8; weekly $5-5.90; yearly $34.80) |  |
| upfront_revenue | 0 | fixed | assumption |  |
| gross_margin | 0.8 | triangular 0.7 - 0.85 | assumption | App-store fees and hosting; store fee schedule not retrieved. |
| churn_monthly | 0.15 | triangular 0.08 - 0.3 | assumption (informed by SRC-EC-001: year-1 realized LTV per payer median $23 vs $8/mo median price) |  |
| cpc | 1.09 | triangular 0.7 - 1.92 | SRC-EC-008, SRC-EC-030 (Meta link CPC $1.09 Oct-2026 US; WordStream 2025 traffic $0.70, lead $1.92) |  |
| capture_rate | 0.35 | triangular 0.2 - 0.6 | assumption | Click -> install. |
| new_audience_conversion | 0.02 | triangular 0.01 - 0.107 | SRC-EC-001 (download-to-paid D35: overall median 2.0%, freemium 2.1%, hard paywall 10.7%) |  |
| stock_conversion | 0 | fixed | assumption | Most trials start on install day (SRC-EC-001), so late conversion of the free pool is set to zero. |
| stock_paid_share | 0 | fixed | assumption |  |
| audience_decay | 0.2 | triangular 0.1 - 0.35 | assumption (informed by SRC-EC-012: AppsFlyer D30 retention 2-4%) | Monthly loss of free users who could refer others. |
| audience_referral | 0.005 | triangular 0 - 0.03 | assumption |  |
| customer_referral | 0.05 | triangular 0 - 0.2 | assumption |  |
| organic_yield | 40 | lognormal sigma 1 (p10 11.1, p90 144) | assumption | Visitors in the month a content unit (post/video) is published. |
| evergreen_yield | 2 | lognormal sigma 1 (p10 0.555, p90 7.2) | assumption | Visitors per month per unit already published (search/recommendation tail). |
| sales_delay | 0 | fixed | assumption |  |
| hours_per_customer | 0 | fixed | assumption |  |
| capacity | >36 | fixed | assumption |  |
| market_size | 1,000,000 | lognormal sigma 1 (p10 277,606, p90 3,602,224) | assumption | Reachable prospective users. Captured audience saturates as cumulative reach approaches this. |
| alloc_paid | 0.6 | fixed | assumption |  |
| alloc_creator | 0.25 | fixed | assumption |  |
| alloc_freelance | 0.15 | fixed | assumption |  |

## consumer_dtc — DTC physical product

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 8 | triangular 4 - 15 | assumption | Repeat-purchase revenue per active customer per month. |
| upfront_revenue | 60 | triangular 40 - 100 | assumption | First-order value. |
| gross_margin | 0.55 | triangular 0.4 - 0.7 | assumption | After COGS, fulfilment, payment fees. |
| churn_monthly | 0.2 | triangular 0.1 - 0.35 | assumption | Monthly lapse of repeat buyers. |
| cpc | 1.09 | triangular 0.7 - 1.92 | SRC-EC-008, SRC-EC-030 |  |
| capture_rate | 0.06 | triangular 0.03 - 0.12 | assumption | Visitor -> email/SMS capture or purchase. |
| new_audience_conversion | 0.3 | triangular 0.15 - 0.5 | assumption | Captured -> first purchase (implies ~1-6% visitor purchase rate). |
| stock_conversion | 0.005 | triangular 0.002 - 0.01 | assumption |  |
| stock_paid_share | 0 | fixed | assumption |  |
| audience_decay | 0.02 | triangular 0.012 - 0.03 | assumption (informed by SRC-EC-016: ~23%/yr database decay, ~2%/mo) |  |
| audience_referral | 0.002 | triangular 0 - 0.01 | assumption |  |
| customer_referral | 0.05 | triangular 0 - 0.2 | assumption |  |
| organic_yield | 40 | lognormal sigma 1 (p10 11.1, p90 144) | assumption |  |
| evergreen_yield | 2 | lognormal sigma 1 (p10 0.555, p90 7.2) | assumption |  |
| sales_delay | 0 | fixed | assumption |  |
| hours_per_customer | 0 | fixed | assumption |  |
| capacity | >36 | fixed | assumption |  |
| market_size | 500,000 | lognormal sigma 1 (p10 138,803, p90 1,801,112) | assumption |  |
| alloc_paid | 0.55 | fixed | assumption |  |
| alloc_creator | 0.3 | fixed | assumption |  |
| alloc_freelance | 0.15 | fixed | assumption |  |

## b2b_saas — Enterprise / B2B SaaS (sales-assisted)

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 500 | triangular 200 - 2,000 | assumption | ARPA; ACV $2.4k-24k. |
| upfront_revenue | 0 | fixed | assumption |  |
| gross_margin | 0.78 | triangular 0.7 - 0.85 | assumption |  |
| churn_monthly | 0.012 | triangular 0.007 - 0.04 | assumption (informed by SRC-EC-023: median GRR ~88%/yr ~= 1.1%/mo; SRC-EC-014: Recurly B2B monthly churn 4.91% 2021-22) |  |
| cpc | 9.39 | triangular 5.26 - 11 | SRC-EC-002, SRC-EC-006 (Google Ads avg $5.26; B2B LinkedIn median $9.39, Google $9.76 in B2B sample); high is assumption |  |
| capture_rate | 0.014 | triangular 0.007 - 0.022 | SRC-EC-007 (visitor->lead 0.7% PPC to 2.2% LinkedIn/2.1% SEO) |  |
| new_audience_conversion | 0.03 | triangular 0.015 - 0.05 | SRC-EC-007 (product of stage rates: LinkedIn ~1.8%, email ~3.0%, SEO ~3.7%); high is assumption |  |
| stock_conversion | 0.002 | triangular 0.0005 - 0.005 | assumption | Nurtured leads converting later. |
| stock_paid_share | 0 | fixed | assumption |  |
| audience_decay | 0.022 | triangular 0.015 - 0.03 | assumption (informed by SRC-EC-016) |  |
| audience_referral | 0.001 | triangular 0 - 0.005 | assumption |  |
| customer_referral | 0.02 | triangular 0 - 0.1 | assumption |  |
| organic_yield | 60 | lognormal sigma 1 (p10 16.7, p90 216) | assumption |  |
| evergreen_yield | 8 | lognormal sigma 1 (p10 2.22, p90 28.8) | assumption |  |
| sales_delay | 3 | fixed | assumption (informed by SRC-EC-028: ~95-day average SQL->closed-won, via secondary citation of Dreamdata) |  |
| hours_per_customer | 15 | triangular 5 - 40 | assumption |  |
| capacity | >36 | fixed | assumption |  |
| market_size | 20,000 | lognormal sigma 1 (p10 5,552, p90 72,044) | assumption | Reachable prospective buyers (people) in the niche. Captured audience saturates as cumulative reach approaches this. |
| alloc_paid | 0.5 | fixed | assumption |  |
| alloc_creator | 0.05 | fixed | assumption |  |
| alloc_freelance | 0.2 | fixed | assumption |  |
| alloc_sales | 0.25 | fixed | assumption | Cash share buying contract sales capacity (founder alone caps deals at ~1/month). |

## professional_services — Professional services (founder-delivered retainer)

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 5,000 | triangular 2,000 - 10,000 | assumption |  |
| upfront_revenue | 0 | fixed | assumption |  |
| gross_margin | 0.45 | triangular 0.3 - 0.6 | assumption | After delivery labour (contractors). Founder delivery time not separately valued. |
| churn_monthly | 0.08 | triangular 0.04 - 0.15 | assumption |  |
| cpc | 8.58 | triangular 5 - 15.2 | assumption (informed by SRC-EC-002: legal-services CPC $8.58; secondary report of $15.25 LinkedIn CPC for professional services) |  |
| capture_rate | 0.02 | triangular 0.01 - 0.04 | assumption | Visitor -> inquiry/lead. |
| new_audience_conversion | 0.12 | triangular 0.05 - 0.25 | assumption |  |
| stock_conversion | 0.002 | triangular 0.0005 - 0.006 | assumption |  |
| stock_paid_share | 0 | fixed | assumption |  |
| audience_decay | 0.022 | triangular 0.015 - 0.03 | assumption (informed by SRC-EC-016) |  |
| audience_referral | 0.001 | triangular 0 - 0.005 | assumption |  |
| customer_referral | 0.15 | triangular 0.05 - 0.4 | assumption (informed by SRC-EC-026: referrals + direct outreach ~2/3 of new business) | Referred inquiries per active client per month. |
| organic_yield | 30 | lognormal sigma 1 (p10 8.33, p90 108) | assumption |  |
| evergreen_yield | 4 | lognormal sigma 1 (p10 1.11, p90 14.4) | assumption |  |
| sales_delay | 1 | fixed | assumption |  |
| hours_per_customer | 10 | triangular 5 - 25 | assumption |  |
| capacity | 6 | fixed | assumption | Max concurrent clients a founder-led firm can deliver. |
| market_size | 10,000 | lognormal sigma 1 (p10 2,776, p90 36,022) | assumption |  |
| alloc_paid | 0.5 | fixed | assumption |  |
| alloc_creator | 0 | fixed | assumption |  |
| alloc_freelance | 0.5 | fixed | assumption |  |

## subscription — Consumer subscription / membership (non-app)

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 15 | triangular 8 - 30 | assumption |  |
| upfront_revenue | 0 | fixed | assumption |  |
| gross_margin | 0.6 | triangular 0.4 - 0.8 | assumption |  |
| churn_monthly | 0.068 | triangular 0.04 - 0.12 | SRC-EC-014 (Recurly B2C average monthly churn 6.77%, 2021-22); range is assumption |  |
| cpc | 1.09 | triangular 0.7 - 1.92 | SRC-EC-008, SRC-EC-030 |  |
| capture_rate | 0.1 | triangular 0.05 - 0.2 | assumption |  |
| new_audience_conversion | 0.08 | triangular 0.03 - 0.15 | assumption |  |
| stock_conversion | 0.005 | triangular 0.002 - 0.01 | assumption |  |
| stock_paid_share | 0 | fixed | assumption |  |
| audience_decay | 0.02 | triangular 0.012 - 0.03 | assumption (informed by SRC-EC-016) |  |
| audience_referral | 0.002 | triangular 0 - 0.01 | assumption |  |
| customer_referral | 0.03 | triangular 0 - 0.1 | assumption |  |
| organic_yield | 40 | lognormal sigma 1 (p10 11.1, p90 144) | assumption |  |
| evergreen_yield | 3 | lognormal sigma 1 (p10 0.833, p90 10.8) | assumption |  |
| sales_delay | 0 | fixed | assumption |  |
| hours_per_customer | 0 | fixed | assumption |  |
| capacity | >36 | fixed | assumption |  |
| market_size | 500,000 | lognormal sigma 1 (p10 138,803, p90 1,801,112) | assumption |  |
| alloc_paid | 0.6 | fixed | assumption |  |
| alloc_creator | 0.2 | fixed | assumption |  |
| alloc_freelance | 0.2 | fixed | assumption |  |

## research_publication — Research publication (free newsletter + paid tier)

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 10 | triangular 7 - 27 | SRC-EC-019, SRC-EC-021 (beehiiv median $10/mo; travel $7; investing $27) |  |
| upfront_revenue | 0 | fixed | assumption |  |
| gross_margin | 0.9 | triangular 0.85 - 0.95 | assumption | Platform + payment fees; fee schedules not retrieved. |
| churn_monthly | 0.08 | triangular 0.05 - 0.133 | SRC-EC-019 (median monthly paid churn by vertical 5.06% food & drink to 13.33% AI) |  |
| cpc | 1.09 | triangular 0.7 - 1.92 | SRC-EC-008, SRC-EC-030 |  |
| capture_rate | 0.25 | triangular 0.1 - 0.45 | assumption | Visitor -> free subscriber. |
| new_audience_conversion | 0.002 | triangular 0 - 0.01 | assumption |  |
| stock_conversion | 0 | fixed | assumption |  |
| stock_paid_share | 0.0062 | triangular 0.003 - 0.0285 | SRC-EC-019, SRC-EC-003 (beehiiv median 0.62%; Substack sample median 0.83%, top quartile >=2.85%) | Steady-state paid/free ratio; monthly free->paid rate = share x churn. |
| audience_decay | 0.02 | triangular 0.012 - 0.03 | assumption (informed by SRC-EC-016, SRC-EC-005: unsubscribe 0.22%/send) |  |
| audience_referral | 0.005 | triangular 0 - 0.02 | assumption |  |
| customer_referral | 0 | fixed | assumption |  |
| organic_yield | 50 | lognormal sigma 1 (p10 13.9, p90 180) | assumption |  |
| evergreen_yield | 4 | lognormal sigma 1 (p10 1.11, p90 14.4) | assumption |  |
| sales_delay | 0 | fixed | assumption |  |
| hours_per_customer | 0 | fixed | assumption |  |
| capacity | >36 | fixed | assumption |  |
| market_size | 200,000 | lognormal sigma 1 (p10 55,521, p90 720,445) | assumption |  |
| alloc_paid | 0.3 | fixed | assumption |  |
| alloc_creator | 0.3 | fixed | assumption |  |
| alloc_freelance | 0.4 | fixed | assumption |  |

## open_source — Open-source initiative (adoption is the outcome)

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 0 | fixed | assumption |  |
| upfront_revenue | 0 | fixed | assumption |  |
| gross_margin | 0 | fixed | assumption |  |
| churn_monthly | 0 | fixed | assumption |  |
| cpc | 3 | triangular 1 - 9.39 | assumption (informed by SRC-EC-006: B2B LinkedIn CPC $9.39 as upper bound) |  |
| capture_rate | 0.05 | triangular 0.02 - 0.15 | assumption | Visitor -> active adopter (installs and keeps using). |
| new_audience_conversion | 0 | fixed | assumption |  |
| stock_conversion | 0 | fixed | assumption |  |
| stock_paid_share | 0 | fixed | assumption |  |
| audience_decay | 0.04 | triangular 0.02 - 0.08 | assumption | Monthly loss of active adopters. |
| audience_referral | 0.01 | triangular 0 - 0.04 | assumption |  |
| customer_referral | 0 | fixed | assumption |  |
| organic_yield | 80 | lognormal sigma 1 (p10 22.2, p90 288) | assumption |  |
| evergreen_yield | 10 | lognormal sigma 1 (p10 2.78, p90 36) | assumption |  |
| sales_delay | 0 | fixed | assumption |  |
| hours_per_customer | 0 | fixed | assumption |  |
| capacity | >36 | fixed | assumption |  |
| market_size | 200,000 | lognormal sigma 1 (p10 55,521, p90 720,445) | assumption | Reachable prospective adopters (developers). Captured audience saturates as cumulative reach approaches this. |
| alloc_paid | 0.1 | fixed | assumption |  |
| alloc_creator | 0.2 | fixed | assumption |  |
| alloc_freelance | 0.7 | fixed | assumption |  |

## open_core — Commercial open-core (adoption -> paid organizations)

| parameter | value | range | source | note |
|---|---|---|---|---|
| price_monthly | 1,000 | triangular 500 - 3,000 | assumption |  |
| upfront_revenue | 0 | fixed | assumption |  |
| gross_margin | 0.78 | triangular 0.7 - 0.85 | assumption |  |
| churn_monthly | 0.015 | triangular 0.007 - 0.03 | assumption (informed by SRC-EC-023) |  |
| cpc | 3 | triangular 1 - 9.39 | assumption (informed by SRC-EC-006) |  |
| capture_rate | 0.05 | triangular 0.02 - 0.15 | assumption |  |
| new_audience_conversion | 0 | fixed | assumption |  |
| stock_conversion | 0 | fixed | assumption |  |
| stock_paid_share | 0.01 | triangular 0.005 - 0.03 | assumption (informed by SRC-EC-025: open-source free->paid often 0.5-3%; SRC-EC-015: B2B freemium self-serve 3-5% 'good') | Steady-state paying orgs / active adopters. |
| audience_decay | 0.04 | triangular 0.02 - 0.08 | assumption |  |
| audience_referral | 0.01 | triangular 0 - 0.04 | assumption |  |
| customer_referral | 0.02 | triangular 0 - 0.1 | assumption |  |
| organic_yield | 80 | lognormal sigma 1 (p10 22.2, p90 288) | assumption |  |
| evergreen_yield | 10 | lognormal sigma 1 (p10 2.78, p90 36) | assumption |  |
| sales_delay | 3 | fixed | assumption (informed by SRC-EC-028) |  |
| hours_per_customer | 20 | triangular 5 - 40 | assumption |  |
| capacity | >36 | fixed | assumption |  |
| market_size | 200,000 | lognormal sigma 1 (p10 55,521, p90 720,445) | assumption |  |
| alloc_paid | 0.2 | fixed | assumption |  |
| alloc_creator | 0.15 | fixed | assumption |  |
| alloc_freelance | 0.5 | fixed | assumption |  |
| alloc_sales | 0.15 | fixed | assumption |  |
