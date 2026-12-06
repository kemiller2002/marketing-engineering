# One-way sensitivity (tornado)

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

## b2b_saas @ $1,000/mo (metric: net_economic, base -40,776)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 200 | 2,000 | -106,771 | 289,200 | 395,971 | assumption |
| organic_yield | 16.7 | 216 | -82,198 | 67,393 | 149,591 | assumption |
| content_returns_exponent | 0.5 | 1 | -106,943 | 32,022 | 138,965 | assumption |
| founder_wage | 30 | 120 | 30,792 | -98,808 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| capture_rate | 0.007 | 0.022 | -95,585 | 12,666 | 108,251 | SRC-EC-007 (visitor->lead 0.7% PPC to 2.2% LinkedIn/2.1% SEO) |
| evergreen_yield | 2.22 | 28.8 | -73,566 | 28,302 | 101,868 | assumption |

## b2b_saas @ $10,000/mo (metric: net_economic, base -241,662)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 200 | 2,000 | -381,526 | 457,657 | 839,182 | assumption |
| content_returns_exponent | 0.5 | 1 | -350,827 | -49,999 | 300,828 | assumption |
| organic_yield | 16.7 | 216 | -304,719 | -20,463 | 284,257 | assumption |
| capture_rate | 0.007 | 0.022 | -357,396 | -111,442 | 245,954 | SRC-EC-007 (visitor->lead 0.7% PPC to 2.2% LinkedIn/2.1% SEO) |
| evergreen_yield | 2.22 | 28.8 | -291,479 | -79,689 | 211,789 | assumption |
| stock_conversion | 0.0005 | 0.005 | -304,047 | -122,733 | 181,314 | assumption |

## consumer_app @ $1,000/mo (metric: net_economic, base -142,364)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -86,489 | -254,494 | 168,005 | assumption |
| founder_wage | 30 | 120 | -70,796 | -200,396 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| new_audience_conversion | 0.01 | 0.107 | -146,576 | -104,850 | 41,725 | SRC-EC-001 (download-to-paid D35: overall median 2.0%, freemium 2.1%, hard paywall 10.7%) |
| price_monthly | 5 | 15 | -145,515 | -135,010 | 10,505 | SRC-EC-001 (median monthly price $8; weekly $5-5.90; yearly $34.80) |
| capture_rate | 0.2 | 0.6 | -145,955 | -136,413 | 9,542 | assumption |
| organic_yield | 11.1 | 144 | -144,296 | -135,443 | 8,853 | assumption |

## consumer_app @ $10,000/mo (metric: net_economic, base -419,961)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| new_audience_conversion | 0.01 | 0.107 | -447,428 | -175,570 | 271,858 | SRC-EC-001 (download-to-paid D35: overall median 2.0%, freemium 2.1%, hard paywall 10.7%) |
| founder_hours_month | 20 | 80 | -363,850 | -532,401 | 168,551 | assumption |
| founder_wage | 30 | 120 | -348,393 | -477,993 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| price_monthly | 5 | 15 | -440,514 | -372,006 | 68,508 | SRC-EC-001 (median monthly price $8; weekly $5-5.90; yearly $34.80) |
| capture_rate | 0.2 | 0.6 | -442,992 | -383,045 | 59,946 | assumption |
| churn_monthly | 0.08 | 0.3 | -389,671 | -444,449 | 54,778 | assumption (informed by SRC-EC-001: year-1 realized LTV per payer median $23 vs $8/mo median price) |

## consumer_dtc @ $1,000/mo (metric: net_economic, base -112,843)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -62,563 | -215,179 | 152,615 | assumption |
| founder_wage | 30 | 120 | -41,275 | -170,875 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| capture_rate | 0.03 | 0.12 | -131,786 | -75,072 | 56,714 | assumption |
| organic_yield | 11.1 | 144 | -121,830 | -80,541 | 41,290 | assumption |
| new_audience_conversion | 0.15 | 0.5 | -128,995 | -89,828 | 39,167 | assumption |
| content_returns_exponent | 0.5 | 1 | -123,874 | -93,645 | 30,230 | assumption |

## consumer_dtc @ $10,000/mo (metric: net_economic, base -229,570)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| capture_rate | 0.03 | 0.12 | -351,355 | 9,211 | 360,566 | assumption |
| new_audience_conversion | 0.15 | 0.5 | -333,302 | -81,892 | 251,410 | assumption |
| cpc | 0.7 | 1.92 | -122,094 | -313,843 | 191,749 | SRC-EC-008, SRC-EC-027 |
| upfront_revenue | 40 | 100 | -281,182 | -126,348 | 154,834 | assumption |
| founder_hours_month | 20 | 80 | -178,395 | -332,961 | 154,566 | assumption |
| gross_margin | 0.4 | 0.7 | -296,442 | -162,698 | 133,744 | assumption |

## open_core @ $1,000/mo (metric: net_economic, base -122,653)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -74,457 | -221,111 | 146,654 | assumption |
| founder_wage | 30 | 120 | -51,085 | -180,685 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| capture_rate | 0.02 | 0.15 | -139,501 | -66,940 | 72,561 | assumption |
| price_monthly | 500 | 3,000 | -136,710 | -66,422 | 70,288 | assumption |
| stock_paid_share | 0.005 | 0.03 | -136,704 | -66,575 | 70,129 | assumption (informed by SRC-EC-023: open-source free->paid often 0.5-3%; SRC-EC-015: B2B freemium self-serve 3-5% 'good') |
| organic_yield | 22.2 | 288 | -134,113 | -81,582 | 52,532 | assumption |

## open_core @ $10,000/mo (metric: net_economic, base -396,572)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| capture_rate | 0.02 | 0.15 | -443,332 | -244,050 | 199,282 | assumption |
| price_monthly | 500 | 3,000 | -435,670 | -240,179 | 195,490 | assumption |
| stock_paid_share | 0.005 | 0.03 | -435,652 | -240,612 | 195,040 | assumption (informed by SRC-EC-023: open-source free->paid often 0.5-3%; SRC-EC-015: B2B freemium self-serve 3-5% 'good') |
| founder_hours_month | 20 | 80 | -346,436 | -497,526 | 151,090 | assumption |
| founder_wage | 30 | 120 | -325,004 | -454,604 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| content_returns_exponent | 0.5 | 1 | -437,370 | -310,271 | 127,099 | assumption |

## open_source @ $1,000/mo (metric: audience_end, base 1,819)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| capture_rate | 0.02 | 0.15 | 732 | 5,352 | 4,620 | assumption |
| content_returns_exponent | 0.5 | 1 | 573 | 4,566 | 3,993 | assumption |
| evergreen_yield | 2.78 | 36 | 1,089 | 4,406 | 3,317 | assumption |
| organic_yield | 22.2 | 288 | 1,290 | 3,693 | 2,403 | assumption |
| founder_hours_month | 20 | 80 | 1,244 | 2,839 | 1,595 | assumption |
| hours_per_unit_manual | 2 | 8 | 2,839 | 1,244 | 1,595 | assumption |

## open_source @ $10,000/mo (metric: audience_end, base 5,021)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| content_returns_exponent | 0.5 | 1 | 1,630 | 14,092 | 12,462 | assumption |
| capture_rate | 0.02 | 0.15 | 2,042 | 14,263 | 12,222 | assumption |
| evergreen_yield | 2.78 | 36 | 3,251 | 11,148 | 7,896 | assumption |
| freelance_per_word | 0.05 | 0.4 | 9,419 | 3,350 | 6,069 | SRC-EC-010, SRC-EC-011 (EFA 2026 blog $0.25-0.40/word; 2025 survey: ~half of writers $0.05-0.10/word); mode is assumption |
| organic_yield | 22.2 | 288 | 3,746 | 9,445 | 5,699 | assumption |
| audience_decay | 0.02 | 0.08 | 6,571 | 3,220 | 3,352 | assumption |

## professional_services @ $1,000/mo (metric: net_economic, base 247,461)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 2,000 | 10,000 | 8,524 | 645,690 | 637,166 | assumption |
| gross_margin | 0.3 | 0.6 | 114,718 | 380,204 | 265,486 | assumption |
| founder_hours_month | 20 | 80 | 282,957 | 151,202 | 131,755 | assumption |
| founder_wage | 30 | 120 | 319,029 | 189,429 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| new_audience_conversion | 0.05 | 0.25 | 192,146 | 274,141 | 81,994 | assumption |
| content_returns_exponent | 0.5 | 1 | 195,906 | 267,145 | 71,239 | assumption |

## professional_services @ $10,000/mo (metric: net_economic, base -48,530)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 2,000 | 10,000 | -304,273 | 377,708 | 681,981 | assumption |
| gross_margin | 0.3 | 0.6 | -190,609 | 93,550 | 284,159 | assumption |
| founder_wage | 30 | 120 | 23,038 | -106,562 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| founder_hours_month | 20 | 80 | -24,957 | -138,107 | 113,149 | assumption |
| hours_per_customer | 5 | 25 | -28,271 | -102,320 | 74,050 | assumption |
| churn_monthly | 0.04 | 0.15 | -28,613 | -77,071 | 48,459 | assumption |

## research_publication @ $1,000/mo (metric: net_economic, base -145,865)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -89,680 | -258,528 | 168,847 | assumption |
| founder_wage | 30 | 120 | -74,297 | -203,897 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| stock_paid_share | 0.003 | 0.0285 | -147,703 | -133,275 | 14,428 | SRC-EC-018, SRC-EC-003 (beehiiv median 0.62%; Substack sample median 0.83%, top quartile >=2.85%) |
| price_monthly | 7 | 27 | -147,336 | -137,530 | 9,806 | SRC-EC-018, SRC-EC-020 (beehiiv median $10/mo; travel $7; investing $27) |
| organic_yield | 13.9 | 180 | -147,443 | -140,288 | 7,155 | assumption |
| capture_rate | 0.1 | 0.45 | -148,791 | -142,039 | 6,752 | assumption |

## research_publication @ $10,000/mo (metric: net_economic, base -451,916)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -395,412 | -565,028 | 169,616 | assumption |
| founder_wage | 30 | 120 | -380,348 | -509,948 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| stock_paid_share | 0.003 | 0.0285 | -460,620 | -392,329 | 68,291 | SRC-EC-018, SRC-EC-003 (beehiiv median 0.62%; Substack sample median 0.83%, top quartile >=2.85%) |
| price_monthly | 7 | 27 | -458,771 | -413,066 | 45,705 | SRC-EC-018, SRC-EC-020 (beehiiv median $10/mo; travel $7; investing $27) |
| capture_rate | 0.1 | 0.45 | -465,270 | -435,632 | 29,637 | assumption |
| new_audience_conversion | 0 | 0.01 | -457,830 | -428,268 | 29,562 | assumption |

## subscription @ $1,000/mo (metric: net_economic, base -111,266)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| founder_hours_month | 20 | 80 | -61,243 | -213,125 | 151,882 | assumption |
| founder_wage | 30 | 120 | -39,698 | -169,298 | 129,600 | SRC-EC-017 (mode = BLS May-2025 median hourly wage, advertising/promotions/marketing managers); range is assumption |
| capture_rate | 0.05 | 0.2 | -130,991 | -71,967 | 59,025 | assumption |
| price_monthly | 8 | 30 | -129,700 | -71,763 | 57,937 | assumption |
| organic_yield | 11.1 | 144 | -120,223 | -79,085 | 41,137 | assumption |
| new_audience_conversion | 0.03 | 0.15 | -126,107 | -89,967 | 36,140 | assumption |

## subscription @ $10,000/mo (metric: net_economic, base -220,358)

| parameter | low_value | high_value | at_low | at_high | swing | source |
|---|---|---|---|---|---|---|
| price_monthly | 8 | 30 | -339,083 | 34,052 | 373,135 | assumption |
| capture_rate | 0.05 | 0.2 | -346,517 | 25,841 | 372,358 | assumption |
| new_audience_conversion | 0.03 | 0.15 | -314,421 | -85,377 | 229,044 | assumption |
| cpc | 0.7 | 1.92 | -105,955 | -310,315 | 204,360 | SRC-EC-008, SRC-EC-027 |
| gross_margin | 0.4 | 0.8 | -305,161 | -135,555 | 169,607 | assumption |
| founder_hours_month | 20 | 80 | -169,216 | -323,580 | 154,364 | assumption |
