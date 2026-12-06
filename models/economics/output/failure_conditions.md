# Failure conditions

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

## Probability of failure by tier

| type | cash/mo | P(no cash payback in 36 mo) | P(no economic payback in 36 mo) | P(founder labour cost > contribution) |
|---|---|---|---|---|
| b2b_saas | 0 | n/a | 53% | 53% |
| b2b_saas | 100 | 0% | 47% | 45% |
| b2b_saas | 500 | 1% | 48% | 42% |
| b2b_saas | 1000 | 5% | 50% | 37% |
| b2b_saas | 5000 | 31% | 58% | 16% |
| b2b_saas | 10000 | 46% | 63% | 7% |
| b2b_saas | 50000 | 69% | 72% | 0% |
| consumer_app | 0 | n/a | 100% | 100% |
| consumer_app | 100 | 22% | 99% | 99% |
| consumer_app | 500 | 64% | 99% | 99% |
| consumer_app | 1000 | 78% | 99% | 98% |
| consumer_app | 5000 | 93% | 99% | 78% |
| consumer_app | 10000 | 96% | 99% | 50% |
| consumer_app | 50000 | 98% | 99% | 5% |
| consumer_dtc | 0 | n/a | 97% | 97% |
| consumer_dtc | 100 | 2% | 95% | 95% |
| consumer_dtc | 500 | 16% | 95% | 92% |
| consumer_dtc | 1000 | 26% | 94% | 87% |
| consumer_dtc | 5000 | 50% | 85% | 25% |
| consumer_dtc | 10000 | 57% | 79% | 4% |
| consumer_dtc | 50000 | 69% | 74% | 0% |
| open_core | 0 | n/a | 79% | 79% |
| open_core | 100 | 1% | 73% | 72% |
| open_core | 500 | 11% | 73% | 69% |
| open_core | 1000 | 23% | 75% | 65% |
| open_core | 5000 | 60% | 79% | 42% |
| open_core | 10000 | 72% | 83% | 27% |
| open_core | 50000 | 87% | 89% | 3% |
| open_source | 0 | n/a | 100% | 100% |
| open_source | 100 | 100% | 100% | 100% |
| open_source | 500 | 100% | 100% | 100% |
| open_source | 1000 | 100% | 100% | 100% |
| open_source | 5000 | 100% | 100% | 100% |
| open_source | 10000 | 100% | 100% | 100% |
| open_source | 50000 | 100% | 100% | 100% |
| professional_services | 0 | n/a | 3% | 3% |
| professional_services | 100 | 0% | 3% | 2% |
| professional_services | 500 | 0% | 2% | 2% |
| professional_services | 1000 | 0% | 2% | 1% |
| professional_services | 5000 | 1% | 16% | 0% |
| professional_services | 10000 | 26% | 58% | 0% |
| professional_services | 50000 | 100% | 100% | 0% |
| research_publication | 0 | n/a | 100% | 100% |
| research_publication | 100 | 22% | 99% | 99% |
| research_publication | 500 | 72% | 99% | 99% |
| research_publication | 1000 | 87% | 100% | 99% |
| research_publication | 5000 | 99% | 100% | 93% |
| research_publication | 10000 | 100% | 100% | 80% |
| research_publication | 50000 | 100% | 100% | 24% |
| subscription | 0 | n/a | 97% | 97% |
| subscription | 100 | 2% | 95% | 95% |
| subscription | 500 | 16% | 95% | 92% |
| subscription | 1000 | 27% | 93% | 86% |
| subscription | 5000 | 49% | 83% | 26% |
| subscription | 10000 | 56% | 77% | 6% |
| subscription | 50000 | 68% | 72% | 0% |

## Parameter regions (Monte Carlo terciles)

Inputs with the largest gap in success probability between their bottom and top thirds of draws.

### b2b_saas @ $0/mo — success = economic_payback (overall 47%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 659 | 21% | 1,043 | 71% |
| organic_yield | 39.1 | 26% | 92.5 | 71% |
| evergreen_yield | 5.23 | 32% | 12.5 | 64% |
| founder_wage | 68.8 | 60% | 85.5 | 35% |
| content_returns_exponent | 0.721 | 34% | 0.818 | 58% |

### b2b_saas @ $1,000/mo — success = cash_payback (overall 95%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 659 | 88% | 1,043 | 100% |
| organic_yield | 39.1 | 89% | 92.5 | 100% |
| evergreen_yield | 5.23 | 90% | 12.5 | 99% |
| content_returns_exponent | 0.721 | 91% | 0.818 | 98% |
| capture_rate | 0.0129 | 92% | 0.0157 | 97% |

### b2b_saas @ $10,000/mo — success = cash_payback (overall 54%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 659 | 20% | 1,043 | 86% |
| organic_yield | 39.1 | 39% | 92.5 | 72% |
| content_returns_exponent | 0.721 | 42% | 0.818 | 66% |
| capture_rate | 0.0129 | 41% | 0.0157 | 66% |
| evergreen_yield | 5.23 | 44% | 12.5 | 67% |

### consumer_app @ $0/mo — success = economic_payback (overall 0%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 26 | 0% | 60.6 | 1% |
| new_audience_conversion | 0.0324 | 0% | 0.0541 | 1% |
| hours_per_unit_manual | 3.99 | 1% | 5.14 | 0% |
| capture_rate | 0.341 | 0% | 0.418 | 1% |
| founder_wage | 69 | 1% | 85.6 | 0% |

### consumer_app @ $1,000/mo — success = cash_payback (overall 22%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| new_audience_conversion | 0.0324 | 4% | 0.0541 | 46% |
| organic_yield | 26 | 11% | 60.6 | 40% |
| price_monthly | 8.19 | 13% | 10.2 | 32% |
| capture_rate | 0.341 | 13% | 0.418 | 32% |
| churn_monthly | 0.151 | 31% | 0.194 | 15% |

### consumer_app @ $10,000/mo — success = cash_payback (overall 4%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| new_audience_conversion | 0.0324 | 0% | 0.0541 | 12% |
| capture_rate | 0.341 | 1% | 0.418 | 9% |
| price_monthly | 8.19 | 1% | 10.2 | 9% |
| churn_monthly | 0.151 | 8% | 0.194 | 1% |
| cpc | 1.1 | 7% | 1.34 | 2% |

### consumer_dtc @ $0/mo — success = economic_payback (overall 3%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 25.4 | 0% | 60.7 | 7% |
| capture_rate | 0.0598 | 1% | 0.0771 | 5% |
| founder_wage | 68.2 | 5% | 84.9 | 1% |
| hours_per_unit_manual | 3.98 | 4% | 5.16 | 1% |
| content_returns_exponent | 0.724 | 1% | 0.818 | 4% |

### consumer_dtc @ $1,000/mo — success = cash_payback (overall 74%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| capture_rate | 0.0598 | 52% | 0.0771 | 91% |
| organic_yield | 25.4 | 58% | 60.7 | 91% |
| new_audience_conversion | 0.282 | 59% | 0.347 | 87% |
| evergreen_yield | 1.29 | 66% | 3.03 | 83% |
| upfront_revenue | 59.9 | 66% | 71.3 | 82% |

### consumer_dtc @ $10,000/mo — success = cash_payback (overall 43%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| capture_rate | 0.0598 | 18% | 0.0771 | 68% |
| new_audience_conversion | 0.282 | 23% | 0.347 | 63% |
| cpc | 1.09 | 57% | 1.34 | 30% |
| upfront_revenue | 59.9 | 32% | 71.3 | 55% |
| gross_margin | 0.523 | 32% | 0.578 | 54% |

### open_core @ $0/mo — success = economic_payback (overall 21%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 50.8 | 8% | 122 | 40% |
| price_monthly | 1,178 | 10% | 1,709 | 33% |
| stock_paid_share | 0.0116 | 11% | 0.0169 | 33% |
| capture_rate | 0.0567 | 11% | 0.0836 | 32% |
| evergreen_yield | 6.33 | 13% | 15.1 | 33% |

### open_core @ $1,000/mo — success = cash_payback (overall 77%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 50.8 | 59% | 122 | 93% |
| stock_paid_share | 0.0116 | 63% | 0.0169 | 89% |
| capture_rate | 0.0567 | 63% | 0.0836 | 88% |
| price_monthly | 1,178 | 65% | 1,709 | 88% |
| evergreen_yield | 6.33 | 65% | 15.1 | 88% |

### open_core @ $10,000/mo — success = cash_payback (overall 28%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 1,178 | 11% | 1,709 | 46% |
| organic_yield | 50.8 | 15% | 122 | 46% |
| capture_rate | 0.0567 | 15% | 0.0836 | 43% |
| stock_paid_share | 0.0116 | 15% | 0.0169 | 43% |
| content_returns_exponent | 0.726 | 18% | 0.817 | 40% |

### professional_services @ $0/mo — success = economic_payback (overall 97%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 19.2 | 92% | 44.9 | 99% |
| price_monthly | 4,863 | 92% | 6,374 | 99% |
| evergreen_yield | 2.61 | 93% | 6.18 | 99% |
| new_audience_conversion | 0.118 | 94% | 0.157 | 99% |
| founder_wage | 68.6 | 99% | 85.1 | 94% |

### professional_services @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40.1 | 100% | 51.8 | 100% |
| founder_wage | 68.6 | 100% | 85.1 | 100% |
| hours_per_unit_manual | 4.01 | 100% | 5.16 | 100% |
| ai_time_multiplier | 0.5 | 100% | 0.616 | 100% |
| ai_cost_per_unit | 0.791 | 100% | 1.44 | 100% |

### professional_services @ $10,000/mo — success = cash_payback (overall 74%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 4,863 | 31% | 6,374 | 100% |
| gross_margin | 0.422 | 57% | 0.478 | 87% |
| founder_hours_month | 40.1 | 70% | 51.8 | 77% |
| hours_per_customer | 10.8 | 76% | 15 | 70% |
| churn_monthly | 0.0784 | 76% | 0.0991 | 70% |

### research_publication @ $0/mo — success = economic_payback (overall 0%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 32.6 | 0% | 77.2 | 1% |
| content_returns_exponent | 0.722 | 0% | 0.817 | 1% |
| price_monthly | 12 | 0% | 16.4 | 1% |
| founder_wage | 68.5 | 1% | 85.1 | 0% |
| hours_per_unit_manual | 4 | 1% | 5.17 | 0% |

### research_publication @ $1,000/mo — success = cash_payback (overall 13%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 32.6 | 4% | 77.2 | 27% |
| stock_paid_share | 0.00901 | 5% | 0.0147 | 23% |
| price_monthly | 12 | 5% | 16.4 | 22% |
| content_returns_exponent | 0.722 | 6% | 0.817 | 20% |
| capture_rate | 0.232 | 6% | 0.296 | 19% |

### research_publication @ $10,000/mo — success = cash_payback (overall 0%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| stock_paid_share | 0.00901 | 0% | 0.0147 | 1% |
| price_monthly | 12 | 0% | 16.4 | 1% |
| content_returns_exponent | 0.722 | 0% | 0.817 | 1% |
| market_size | 131,585 | 0% | 307,572 | 1% |
| capture_rate | 0.232 | 0% | 0.296 | 1% |

### subscription @ $0/mo — success = economic_payback (overall 3%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 25.7 | 1% | 60.9 | 7% |
| content_returns_exponent | 0.722 | 1% | 0.817 | 5% |
| price_monthly | 15.2 | 1% | 19.5 | 5% |
| capture_rate | 0.101 | 1% | 0.13 | 5% |
| founder_wage | 68.8 | 5% | 85.2 | 1% |

### subscription @ $1,000/mo — success = cash_payback (overall 73%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| capture_rate | 0.101 | 54% | 0.13 | 89% |
| price_monthly | 15.2 | 55% | 19.5 | 88% |
| organic_yield | 25.7 | 59% | 60.9 | 88% |
| new_audience_conversion | 0.075 | 62% | 0.0976 | 83% |
| evergreen_yield | 1.95 | 65% | 4.6 | 84% |

### subscription @ $10,000/mo — success = cash_payback (overall 44%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 15.2 | 20% | 19.5 | 68% |
| capture_rate | 0.101 | 20% | 0.13 | 68% |
| cpc | 1.09 | 59% | 1.34 | 30% |
| new_audience_conversion | 0.075 | 30% | 0.0976 | 58% |
| gross_margin | 0.562 | 33% | 0.637 | 56% |

## Deterministic churn x conversion grids (other inputs at base)

### consumer_app @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.01 | 0.0262 | 0.0423 | 0.0585 | 0.0747 | 0.0908 | 0.107 |
|---|---|---|---|---|---|---|---|
| 0.08 | >36 | >36 | >36 | 32 | 21 | 16 | 12 |
| 0.117 | >36 | >36 | >36 | >36 | 31 | 20 | 15 |
| 0.153 | >36 | >36 | >36 | >36 | >36 | 31 | 20 |
| 0.19 | >36 | >36 | >36 | >36 | >36 | >36 | 30 |
| 0.227 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.263 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.3 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |

### consumer_dtc @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.15 | 0.208 | 0.267 | 0.325 | 0.383 | 0.442 | 0.5 |
|---|---|---|---|---|---|---|---|
| 0.1 | >36 | >36 | 23 | 15 | 10 | 6 | 4 |
| 0.142 | >36 | >36 | 30 | 18 | 11 | 7 | 4 |
| 0.183 | >36 | >36 | >36 | 22 | 12 | 7 | 4 |
| 0.225 | >36 | >36 | >36 | 27 | 15 | 8 | 4 |
| 0.267 | >36 | >36 | >36 | 33 | 17 | 9 | 5 |
| 0.308 | >36 | >36 | >36 | >36 | 21 | 10 | 5 |
| 0.35 | >36 | >36 | >36 | >36 | 25 | 11 | 5 |

### b2b_saas @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.015 | 0.0208 | 0.0267 | 0.0325 | 0.0383 | 0.0442 | 0.05 |
|---|---|---|---|---|---|---|---|
| 0.007 | 25 | 22 | 20 | 19 | 17 | 16 | 15 |
| 0.0125 | 25 | 23 | 21 | 19 | 18 | 16 | 16 |
| 0.018 | 26 | 23 | 21 | 19 | 18 | 17 | 16 |
| 0.0235 | 26 | 23 | 21 | 19 | 18 | 17 | 16 |
| 0.029 | 26 | 24 | 21 | 20 | 18 | 17 | 16 |
| 0.0345 | 27 | 24 | 22 | 20 | 18 | 17 | 16 |
| 0.04 | 27 | 24 | 22 | 20 | 19 | 17 | 16 |

### professional_services @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.05 | 0.0833 | 0.117 | 0.15 | 0.183 | 0.217 | 0.25 |
|---|---|---|---|---|---|---|---|
| 0.04 | 4 | 3 | 3 | 3 | 2 | 2 | 2 |
| 0.0583 | 4 | 3 | 3 | 3 | 2 | 2 | 2 |
| 0.0767 | 4 | 3 | 3 | 3 | 2 | 2 | 2 |
| 0.095 | 4 | 3 | 3 | 3 | 2 | 2 | 2 |
| 0.113 | 5 | 3 | 3 | 3 | 2 | 2 | 2 |
| 0.132 | 5 | 3 | 3 | 3 | 2 | 2 | 2 |
| 0.15 | 5 | 3 | 3 | 3 | 2 | 2 | 2 |

### subscription @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.03 | 0.05 | 0.07 | 0.09 | 0.11 | 0.13 | 0.15 |
|---|---|---|---|---|---|---|---|
| 0.04 | >36 | 35 | 30 | 26 | 22 | 20 | 17 |
| 0.0533 | >36 | >36 | 33 | 28 | 24 | 21 | 18 |
| 0.0667 | >36 | >36 | 36 | 30 | 26 | 23 | 20 |
| 0.08 | >36 | >36 | >36 | 33 | 28 | 25 | 21 |
| 0.0933 | >36 | >36 | >36 | >36 | 31 | 27 | 23 |
| 0.107 | >36 | >36 | >36 | >36 | 35 | 30 | 25 |
| 0.12 | >36 | >36 | >36 | >36 | >36 | 33 | 28 |

### research_publication @ $1,000/mo — cash payback month

| churn \ stock_paid_share | 0.003 | 0.00725 | 0.0115 | 0.0158 | 0.02 | 0.0243 | 0.0285 |
|---|---|---|---|---|---|---|---|
| 0.05 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.0638 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.0777 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.0915 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.105 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.119 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.133 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |

### open_core @ $1,000/mo — cash payback month

| churn \ stock_paid_share | 0.005 | 0.00917 | 0.0133 | 0.0175 | 0.0217 | 0.0258 | 0.03 |
|---|---|---|---|---|---|---|---|
| 0.007 | >36 | >36 | >36 | >36 | >36 | >36 | 34 |
| 0.0108 | >36 | >36 | >36 | 36 | 33 | 31 | 29 |
| 0.0147 | >36 | >36 | 36 | 32 | 29 | 27 | 26 |
| 0.0185 | >36 | >36 | 33 | 29 | 27 | 25 | 24 |
| 0.0223 | >36 | 36 | 31 | 27 | 25 | 23 | 22 |
| 0.0262 | >36 | 34 | 29 | 26 | 24 | 22 | 21 |
| 0.03 | >36 | 33 | 28 | 25 | 23 | 21 | 20 |
