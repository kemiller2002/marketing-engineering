# One-way sensitivity (tornado)

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

## b2b_saas @ $1,000/mo (metric: net_economic, base 15,289)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 200 | 2,000 | -84,345 | 513,460 | 597,805 | assumption |
| hours_per_customer | 5 | 40 | 87,178 | -74,082 | 161,260 | assumption |
| founder_wage | 30 | 120 | 86,857 | -42,743 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| capture_rate | 0.007 | 0.022 | -37,399 | 38,992 | 76,391 | SRC-EC-007 (visitor->lead 0.7% PPC to 2.2% LinkedIn/2.1% SEO) |
| organic_yield | 16.7 | 216 | -19,121 | 55,325 | 74,446 | assumption |
| hours_per_unit_manual | 2 | 8 | 44,914 | -27,129 | 72,043 | assumption |

## b2b_saas @ $10,000/mo (metric: net_economic, base -270,359)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 200 | 2,000 | -393,004 | 342,867 | 735,872 | assumption |
| hours_per_customer | 5 | 40 | -26,007 | -397,483 | 371,476 | assumption |
| founder_wage | 30 | 120 | -198,791 | -328,391 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| founder_hours_month | 20 | 80 | -314,337 | -204,476 | 109,862 | assumption |
| churn_monthly | 0.007 | 0.04 | -259,728 | -317,414 | 57,686 | assumption (informed by SRC-EC-023: median GRR ~88%/yr ~= 1.1%/mo; SRC-EC-014: Recurly B2B monthly churn 4.91% 2021-22) |
| gross_margin | 0.7 | 0.85 | -291,324 | -252,015 | 39,309 | assumption |

## consumer_app @ $1,000/mo (metric: net_economic, base -138,266)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -84,599 | -245,599 | 161,000 | assumption |
| founder_wage | 30 | 120 | -66,698 | -196,298 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| new_audience_conversion | 0.01 | 0.107 | -144,532 | -82,487 | 62,044 | SRC-EC-001 (download-to-paid D35: overall median 2.0%, freemium 2.1%, hard paywall 10.7%) |
| price_monthly | 5 | 15 | -142,954 | -127,327 | 15,628 | SRC-EC-001 (median monthly price $8; weekly $5-5.90; yearly $34.80) |
| organic_yield | 11.1 | 144 | -141,506 | -126,594 | 14,912 | assumption |
| capture_rate | 0.2 | 0.6 | -143,624 | -129,336 | 14,288 | assumption |

## consumer_app @ $10,000/mo (metric: net_economic, base -411,287)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| new_audience_conversion | 0.01 | 0.107 | -443,104 | -127,825 | 315,279 | SRC-EC-001 (download-to-paid D35: overall median 2.0%, freemium 2.1%, hard paywall 10.7%) |
| founder_hours_month | 20 | 80 | -357,620 | -518,620 | 161,000 | assumption |
| founder_wage | 30 | 120 | -339,719 | -469,319 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| price_monthly | 5 | 15 | -435,092 | -355,741 | 79,351 | SRC-EC-001 (median monthly price $8; weekly $5-5.90; yearly $34.80) |
| capture_rate | 0.2 | 0.6 | -438,493 | -365,944 | 72,550 | assumption |
| churn_monthly | 0.08 | 0.3 | -376,925 | -439,399 | 62,474 | assumption (informed by SRC-EC-001: year-1 realized LTV per payer median $23 vs $8/mo median price) |

## consumer_dtc @ $1,000/mo (metric: net_economic, base -93,468)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_wage | 30 | 120 | -21,900 | -151,500 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| founder_hours_month | 20 | 80 | -53,632 | -173,140 | 119,509 | assumption |
| capture_rate | 0.03 | 0.12 | -122,118 | -36,168 | 85,950 | assumption |
| organic_yield | 11.1 | 144 | -108,460 | -39,464 | 68,996 | assumption |
| new_audience_conversion | 0.15 | 0.5 | -118,096 | -58,407 | 59,688 | assumption |
| evergreen_yield | 0.555 | 7.2 | -105,402 | -50,478 | 54,924 | assumption |

## consumer_dtc @ $10,000/mo (metric: net_economic, base -194,084)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| capture_rate | 0.03 | 0.12 | -334,426 | 86,599 | 421,026 | assumption |
| new_audience_conversion | 0.15 | 0.5 | -313,447 | -23,923 | 289,524 | assumption |
| cpc | 0.7 | 1.92 | -83,062 | -280,228 | 197,166 | SRC-EC-008, SRC-EC-030 |
| upfront_revenue | 40 | 100 | -253,332 | -75,588 | 177,744 | assumption |
| gross_margin | 0.4 | 0.7 | -270,634 | -117,534 | 153,100 | assumption |
| price_monthly | 4 | 15 | -245,554 | -104,012 | 141,541 | assumption |

## open_core @ $1,000/mo (metric: net_economic, base -90,632)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 500 | 3,000 | -120,700 | 29,641 | 150,341 | assumption |
| founder_wage | 30 | 120 | -19,064 | -148,664 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| capture_rate | 0.02 | 0.15 | -126,713 | 2,220 | 128,934 | assumption |
| stock_paid_share | 0.005 | 0.03 | -120,687 | 2,119 | 122,806 | assumption (informed by SRC-EC-025: open-source free->paid often 0.5-3%; SRC-EC-015: B2B freemium self-serve 3-5% 'good') |
| founder_hours_month | 20 | 80 | -56,495 | -158,905 | 102,411 | assumption |
| organic_yield | 22.2 | 288 | -111,173 | -19,146 | 92,027 | assumption |

## open_core @ $10,000/mo (metric: net_economic, base -312,410)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 500 | 3,000 | -393,589 | 12,306 | 405,895 | assumption |
| capture_rate | 0.02 | 0.15 | -395,817 | -239,452 | 156,365 | assumption |
| stock_paid_share | 0.005 | 0.03 | -376,503 | -239,471 | 137,033 | assumption (informed by SRC-EC-025: open-source free->paid often 0.5-3%; SRC-EC-015: B2B freemium self-serve 3-5% 'good') |
| founder_wage | 30 | 120 | -240,842 | -370,442 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| organic_yield | 22.2 | 288 | -351,457 | -244,267 | 107,190 | assumption |
| freelance_per_word | 0.05 | 0.4 | -255,006 | -360,087 | 105,081 | SRC-EC-010, SRC-EC-011 (EFA 2026 blog $0.25-0.40/word; 2025 survey: ~half of writers $0.05-0.10/word); mode is assumption |

## open_source @ $1,000/mo (metric: audience_end, base 4,672)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| capture_rate | 0.02 | 0.15 | 1,869 | 14,016 | 12,147 | assumption |
| evergreen_yield | 2.78 | 36 | 2,272 | 13,318 | 11,046 | assumption |
| founder_hours_month | 20 | 80 | 2,859 | 8,299 | 5,440 | assumption |
| hours_per_unit_manual | 2 | 8 | 8,299 | 2,859 | 5,440 | assumption |
| organic_yield | 22.2 | 288 | 3,746 | 8,010 | 4,264 | assumption |
| ai_time_multiplier | 0.3 | 0.9 | 7,090 | 3,060 | 4,030 | assumption |

## open_source @ $10,000/mo (metric: audience_end, base 15,187)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| capture_rate | 0.02 | 0.15 | 6,075 | 45,560 | 39,485 | assumption |
| evergreen_yield | 2.78 | 36 | 7,661 | 42,297 | 34,636 | assumption |
| freelance_per_word | 0.05 | 0.4 | 36,797 | 8,433 | 28,364 | SRC-EC-010, SRC-EC-011 (EFA 2026 blog $0.25-0.40/word; 2025 survey: ~half of writers $0.05-0.10/word); mode is assumption |
| organic_yield | 22.2 | 288 | 12,281 | 25,652 | 13,371 | assumption |
| audience_decay | 0.02 | 0.08 | 19,297 | 10,208 | 9,089 | assumption |
| audience_referral | 0 | 0.04 | 13,618 | 22,000 | 8,382 | assumption |

## professional_services @ $1,000/mo (metric: net_economic, base 267,170)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 2,000 | 10,000 | 16,407 | 685,109 | 668,702 | assumption |
| gross_margin | 0.3 | 0.6 | 127,858 | 406,483 | 278,626 | assumption |
| founder_wage | 30 | 120 | 338,738 | 209,138 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| founder_hours_month | 20 | 80 | 296,738 | 172,013 | 124,725 | assumption |
| churn_monthly | 0.04 | 0.15 | 289,432 | 241,178 | 48,254 | assumption |
| hours_per_customer | 5 | 25 | 268,097 | 221,680 | 46,418 | assumption |

## professional_services @ $10,000/mo (metric: net_economic, base -48,530)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 2,000 | 10,000 | -304,273 | 377,708 | 681,981 | assumption |
| gross_margin | 0.3 | 0.6 | -190,609 | 93,550 | 284,159 | assumption |
| founder_wage | 30 | 120 | 23,038 | -106,562 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| founder_hours_month | 20 | 80 | -24,957 | -138,156 | 113,199 | assumption |
| hours_per_customer | 5 | 25 | -23,388 | -102,320 | 78,933 | assumption |
| churn_monthly | 0.04 | 0.15 | -28,613 | -77,071 | 48,459 | assumption |

## research_publication @ $1,000/mo (metric: net_economic, base -142,102)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -87,779 | -250,749 | 162,970 | assumption |
| founder_wage | 30 | 120 | -70,534 | -200,134 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| stock_paid_share | 0.003 | 0.0285 | -145,287 | -120,271 | 25,016 | SRC-EC-019, SRC-EC-003 (beehiiv median 0.62%; Substack sample median 0.83%, top quartile >=2.85%) |
| price_monthly | 7 | 27 | -144,702 | -127,370 | 17,332 | SRC-EC-019, SRC-EC-021 (beehiiv median $10/mo; travel $7; investing $27) |
| organic_yield | 13.9 | 180 | -144,832 | -132,267 | 12,566 | assumption |
| new_audience_conversion | 0 | 0.01 | -144,572 | -132,226 | 12,346 | assumption |

## research_publication @ $10,000/mo (metric: net_economic, base -440,504)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -386,181 | -549,151 | 162,970 | assumption |
| founder_wage | 30 | 120 | -368,936 | -498,536 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| stock_paid_share | 0.003 | 0.0285 | -453,285 | -352,945 | 100,341 | SRC-EC-019, SRC-EC-003 (beehiiv median 0.62%; Substack sample median 0.83%, top quartile >=2.85%) |
| price_monthly | 7 | 27 | -450,783 | -382,256 | 68,528 | SRC-EC-019, SRC-EC-021 (beehiiv median $10/mo; travel $7; investing $27) |
| capture_rate | 0.1 | 0.45 | -461,062 | -413,093 | 47,969 | assumption |
| new_audience_conversion | 0 | 0.01 | -449,900 | -402,940 | 46,960 | assumption |

## subscription @ $1,000/mo (metric: net_economic, base -90,476)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_wage | 30 | 120 | -18,908 | -148,508 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| founder_hours_month | 20 | 80 | -51,448 | -168,532 | 117,085 | assumption |
| capture_rate | 0.05 | 0.2 | -120,622 | -30,184 | 90,438 | assumption |
| price_monthly | 8 | 30 | -118,612 | -30,184 | 88,429 | assumption |
| organic_yield | 11.1 | 144 | -105,485 | -36,411 | 69,073 | assumption |
| evergreen_yield | 0.833 | 10.8 | -104,143 | -41,243 | 62,900 | assumption |

## subscription @ $10,000/mo (metric: net_economic, base -177,248)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| capture_rate | 0.05 | 0.2 | -326,008 | 120,271 | 446,279 | assumption |
| price_monthly | 8 | 30 | -316,091 | 120,271 | 436,362 | assumption |
| new_audience_conversion | 0.03 | 0.15 | -288,652 | -17,320 | 271,332 | assumption |
| cpc | 0.7 | 1.92 | -58,146 | -269,661 | 211,516 | SRC-EC-008, SRC-EC-030 |
| gross_margin | 0.4 | 0.8 | -276,422 | -78,075 | 198,346 | assumption |
| stock_conversion | 0.002 | 0.01 | -244,579 | -71,169 | 173,410 | assumption |
