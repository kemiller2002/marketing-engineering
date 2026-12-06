# Failure conditions

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

## Probability of failure by tier

| type | cash/mo | P(no cash payback in 36 mo) | P(no economic payback in 36 mo) | P(founder labour cost > contribution) |
|---|---|---|---|---|
| b2b_saas | 0 | n/a | 31% | 31% |
| b2b_saas | 100 | 0% | 25% | 24% |
| b2b_saas | 500 | 0% | 26% | 21% |
| b2b_saas | 1000 | 1% | 28% | 18% |
| b2b_saas | 5000 | 13% | 35% | 5% |
| b2b_saas | 10000 | 24% | 39% | 1% |
| b2b_saas | 50000 | 42% | 46% | 0% |
| consumer_app | 0 | n/a | 98% | 98% |
| consumer_app | 100 | 7% | 97% | 96% |
| consumer_app | 500 | 39% | 97% | 95% |
| consumer_app | 1000 | 58% | 97% | 93% |
| consumer_app | 5000 | 85% | 97% | 67% |
| consumer_app | 10000 | 90% | 96% | 40% |
| consumer_app | 50000 | 93% | 95% | 1% |
| consumer_dtc | 0 | n/a | 90% | 90% |
| consumer_dtc | 100 | 0% | 83% | 82% |
| consumer_dtc | 500 | 4% | 82% | 77% |
| consumer_dtc | 1000 | 10% | 81% | 68% |
| consumer_dtc | 5000 | 33% | 70% | 15% |
| consumer_dtc | 10000 | 42% | 65% | 2% |
| consumer_dtc | 50000 | 50% | 56% | 0% |
| open_core | 0 | n/a | 60% | 60% |
| open_core | 100 | 0% | 49% | 48% |
| open_core | 500 | 2% | 49% | 43% |
| open_core | 1000 | 7% | 51% | 38% |
| open_core | 5000 | 30% | 57% | 17% |
| open_core | 10000 | 44% | 61% | 9% |
| open_core | 50000 | 63% | 67% | 0% |
| open_source | 0 | n/a | 100% | 100% |
| open_source | 100 | 100% | 100% | 100% |
| open_source | 500 | 100% | 100% | 100% |
| open_source | 1000 | 100% | 100% | 100% |
| open_source | 5000 | 100% | 100% | 100% |
| open_source | 10000 | 100% | 100% | 100% |
| open_source | 50000 | 100% | 100% | 100% |
| professional_services | 0 | n/a | 1% | 1% |
| professional_services | 100 | 0% | 1% | 1% |
| professional_services | 500 | 0% | 1% | 0% |
| professional_services | 1000 | 0% | 1% | 0% |
| professional_services | 5000 | 1% | 15% | 0% |
| professional_services | 10000 | 26% | 58% | 0% |
| professional_services | 50000 | 100% | 100% | 0% |
| research_publication | 0 | n/a | 98% | 98% |
| research_publication | 100 | 6% | 97% | 97% |
| research_publication | 500 | 42% | 97% | 96% |
| research_publication | 1000 | 63% | 97% | 95% |
| research_publication | 5000 | 92% | 98% | 79% |
| research_publication | 10000 | 96% | 98% | 57% |
| research_publication | 50000 | 98% | 98% | 4% |
| subscription | 0 | n/a | 89% | 89% |
| subscription | 100 | 0% | 82% | 81% |
| subscription | 500 | 5% | 80% | 75% |
| subscription | 1000 | 11% | 79% | 66% |
| subscription | 5000 | 32% | 67% | 15% |
| subscription | 10000 | 40% | 62% | 3% |
| subscription | 50000 | 47% | 52% | 0% |

## Parameter regions (Monte Carlo terciles)

Inputs with the largest gap in success probability between their bottom and top thirds of draws.

### b2b_saas @ $0/mo — success = economic_payback (overall 69%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 662 | 39% | 1,064 | 92% |
| organic_yield | 38.4 | 54% | 91.9 | 85% |
| evergreen_yield | 5.16 | 55% | 12.3 | 83% |
| founder_wage | 68 | 82% | 84.7 | 57% |
| hours_per_customer | 16 | 76% | 22.9 | 60% |

### b2b_saas @ $1,000/mo — success = cash_payback (overall 99%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| evergreen_yield | 5.16 | 98% | 12.3 | 100% |
| price_monthly | 662 | 98% | 1,064 | 100% |
| organic_yield | 38.4 | 98% | 91.9 | 100% |
| stock_conversion | 0.002 | 99% | 0.00285 | 100% |
| new_audience_conversion | 0.0282 | 99% | 0.0349 | 100% |

### b2b_saas @ $10,000/mo — success = cash_payback (overall 76%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 662 | 43% | 1,064 | 98% |
| organic_yield | 38.4 | 66% | 91.9 | 87% |
| evergreen_yield | 5.16 | 67% | 12.3 | 85% |
| hours_per_customer | 16 | 83% | 22.9 | 67% |
| capture_rate | 0.0129 | 69% | 0.0157 | 82% |

### consumer_app @ $0/mo — success = economic_payback (overall 2%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| new_audience_conversion | 0.0317 | 0% | 0.0534 | 4% |
| organic_yield | 25.3 | 1% | 60.6 | 4% |
| evergreen_yield | 1.3 | 1% | 3.03 | 4% |
| hours_per_unit_manual | 3.98 | 3% | 5.13 | 1% |
| founder_wage | 68.3 | 3% | 84.9 | 1% |

### consumer_app @ $1,000/mo — success = cash_payback (overall 42%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| new_audience_conversion | 0.0317 | 15% | 0.0534 | 71% |
| organic_yield | 25.3 | 27% | 60.6 | 63% |
| evergreen_yield | 1.3 | 30% | 3.03 | 58% |
| price_monthly | 8.21 | 30% | 10.2 | 54% |
| capture_rate | 0.341 | 31% | 0.418 | 53% |

### consumer_app @ $10,000/mo — success = cash_payback (overall 10%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| new_audience_conversion | 0.0317 | 0% | 0.0534 | 25% |
| churn_monthly | 0.151 | 17% | 0.194 | 3% |
| price_monthly | 8.21 | 4% | 10.2 | 17% |
| capture_rate | 0.341 | 4% | 0.418 | 16% |
| organic_yield | 25.3 | 6% | 60.6 | 15% |

### consumer_dtc @ $0/mo — success = economic_payback (overall 10%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 26.2 | 3% | 61.2 | 22% |
| evergreen_yield | 1.32 | 4% | 3.1 | 18% |
| hours_per_unit_manual | 4.01 | 16% | 5.18 | 5% |
| founder_wage | 68.4 | 16% | 85.4 | 5% |
| capture_rate | 0.0598 | 5% | 0.0771 | 15% |

### consumer_dtc @ $1,000/mo — success = cash_payback (overall 90%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| capture_rate | 0.0598 | 79% | 0.0771 | 98% |
| organic_yield | 26.2 | 80% | 61.2 | 98% |
| evergreen_yield | 1.32 | 81% | 3.1 | 98% |
| new_audience_conversion | 0.281 | 81% | 0.346 | 96% |
| founder_hours_month | 40 | 85% | 51.8 | 94% |

### consumer_dtc @ $10,000/mo — success = cash_payback (overall 58%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| capture_rate | 0.0598 | 31% | 0.0771 | 82% |
| new_audience_conversion | 0.281 | 37% | 0.346 | 76% |
| upfront_revenue | 59.9 | 47% | 71.6 | 69% |
| cpc | 1.1 | 69% | 1.34 | 47% |
| organic_yield | 26.2 | 49% | 61.2 | 69% |

### open_core @ $0/mo — success = economic_payback (overall 40%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 51.4 | 24% | 122 | 61% |
| evergreen_yield | 6.44 | 25% | 15.3 | 60% |
| price_monthly | 1,166 | 24% | 1,690 | 57% |
| stock_paid_share | 0.0118 | 26% | 0.0171 | 55% |
| capture_rate | 0.0567 | 25% | 0.0836 | 55% |

### open_core @ $1,000/mo — success = cash_payback (overall 93%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| evergreen_yield | 6.44 | 85% | 15.3 | 99% |
| organic_yield | 51.4 | 86% | 122 | 99% |
| capture_rate | 0.0567 | 87% | 0.0836 | 98% |
| price_monthly | 1,166 | 87% | 1,690 | 98% |
| stock_paid_share | 0.0118 | 88% | 0.0171 | 98% |

### open_core @ $10,000/mo — success = cash_payback (overall 56%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 1,166 | 32% | 1,690 | 77% |
| organic_yield | 51.4 | 40% | 122 | 75% |
| stock_paid_share | 0.0118 | 41% | 0.0171 | 72% |
| capture_rate | 0.0567 | 41% | 0.0836 | 72% |
| evergreen_yield | 6.44 | 43% | 15.3 | 72% |

### professional_services @ $0/mo — success = economic_payback (overall 99%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 4,819 | 98% | 6,333 | 100% |
| founder_wage | 68.8 | 100% | 85.3 | 98% |
| founder_hours_month | 39.9 | 100% | 52.1 | 98% |
| organic_yield | 19.5 | 98% | 46.2 | 100% |
| gross_margin | 0.423 | 99% | 0.479 | 100% |

### professional_services @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 39.9 | 100% | 52.1 | 100% |
| founder_wage | 68.8 | 100% | 85.3 | 100% |
| hours_per_unit_manual | 3.99 | 100% | 5.16 | 100% |
| ai_time_multiplier | 0.5 | 100% | 0.616 | 100% |
| ai_cost_per_unit | 0.791 | 100% | 1.44 | 100% |

### professional_services @ $10,000/mo — success = cash_payback (overall 74%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 4,819 | 32% | 6,333 | 100% |
| gross_margin | 0.423 | 59% | 0.479 | 86% |
| hours_per_customer | 10.8 | 78% | 15 | 70% |
| founder_hours_month | 39.9 | 70% | 52.1 | 77% |
| churn_monthly | 0.0784 | 77% | 0.0991 | 71% |

### research_publication @ $0/mo — success = economic_payback (overall 2%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 32.9 | 1% | 76.9 | 3% |
| capture_rate | 0.232 | 0% | 0.296 | 3% |
| evergreen_yield | 2.63 | 1% | 6.24 | 3% |
| price_monthly | 11.9 | 1% | 16.3 | 3% |
| founder_wage | 69.2 | 3% | 85.5 | 1% |

### research_publication @ $1,000/mo — success = cash_payback (overall 37%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 32.9 | 20% | 76.9 | 59% |
| evergreen_yield | 2.63 | 22% | 6.24 | 58% |
| stock_paid_share | 0.00909 | 22% | 0.0148 | 53% |
| price_monthly | 11.9 | 23% | 16.3 | 51% |
| capture_rate | 0.232 | 24% | 0.296 | 49% |

### research_publication @ $10,000/mo — success = cash_payback (overall 4%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| stock_paid_share | 0.00909 | 1% | 0.0148 | 9% |
| price_monthly | 11.9 | 1% | 16.3 | 9% |
| organic_yield | 32.9 | 2% | 76.9 | 10% |
| capture_rate | 0.232 | 1% | 0.296 | 9% |
| evergreen_yield | 2.63 | 2% | 6.24 | 9% |

### subscription @ $0/mo — success = economic_payback (overall 11%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 26 | 4% | 61.4 | 23% |
| evergreen_yield | 1.92 | 5% | 4.63 | 22% |
| hours_per_unit_manual | 3.99 | 17% | 5.18 | 6% |
| price_monthly | 15.2 | 6% | 19.6 | 17% |
| capture_rate | 0.101 | 6% | 0.13 | 17% |

### subscription @ $1,000/mo — success = cash_payback (overall 89%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| capture_rate | 0.101 | 79% | 0.13 | 97% |
| organic_yield | 26 | 80% | 61.4 | 98% |
| price_monthly | 15.2 | 80% | 19.6 | 96% |
| evergreen_yield | 1.92 | 81% | 4.63 | 97% |
| new_audience_conversion | 0.0747 | 82% | 0.0975 | 94% |

### subscription @ $10,000/mo — success = cash_payback (overall 60%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| capture_rate | 0.101 | 35% | 0.13 | 81% |
| price_monthly | 15.2 | 38% | 19.6 | 80% |
| new_audience_conversion | 0.0747 | 44% | 0.0975 | 73% |
| organic_yield | 26 | 50% | 61.4 | 73% |
| cpc | 1.1 | 71% | 1.34 | 49% |

## Deterministic churn x conversion grids (other inputs at base)

### consumer_app @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.01 | 0.0262 | 0.0423 | 0.0585 | 0.0747 | 0.0908 | 0.107 |
|---|---|---|---|---|---|---|---|
| 0.08 | >36 | >36 | 31 | 20 | 14 | 11 | 9 |
| 0.117 | >36 | >36 | >36 | 26 | 17 | 13 | 10 |
| 0.153 | >36 | >36 | >36 | 36 | 22 | 15 | 12 |
| 0.19 | >36 | >36 | >36 | >36 | 30 | 20 | 14 |
| 0.227 | >36 | >36 | >36 | >36 | >36 | 26 | 18 |
| 0.263 | >36 | >36 | >36 | >36 | >36 | 36 | 23 |
| 0.3 | >36 | >36 | >36 | >36 | >36 | >36 | 31 |

### consumer_dtc @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.15 | 0.208 | 0.267 | 0.325 | 0.383 | 0.442 | 0.5 |
|---|---|---|---|---|---|---|---|
| 0.1 | 30 | 19 | 12 | 7 | 4 | 2 | 1 |
| 0.142 | 36 | 22 | 13 | 8 | 5 | 2 | 1 |
| 0.183 | >36 | 25 | 15 | 9 | 5 | 2 | 1 |
| 0.225 | >36 | 29 | 17 | 9 | 5 | 2 | 1 |
| 0.267 | >36 | 32 | 19 | 10 | 5 | 2 | 1 |
| 0.308 | >36 | 35 | 21 | 11 | 6 | 2 | 1 |
| 0.35 | >36 | >36 | 23 | 12 | 6 | 2 | 1 |

### b2b_saas @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.015 | 0.0208 | 0.0267 | 0.0325 | 0.0383 | 0.0442 | 0.05 |
|---|---|---|---|---|---|---|---|
| 0.007 | 18 | 17 | 15 | 14 | 13 | 12 | 12 |
| 0.0125 | 19 | 17 | 15 | 14 | 13 | 12 | 12 |
| 0.018 | 19 | 17 | 15 | 14 | 13 | 12 | 12 |
| 0.0235 | 19 | 17 | 16 | 14 | 13 | 13 | 12 |
| 0.029 | 19 | 17 | 16 | 14 | 13 | 13 | 12 |
| 0.0345 | 19 | 17 | 16 | 15 | 14 | 13 | 12 |
| 0.04 | 20 | 18 | 16 | 15 | 14 | 13 | 12 |

### professional_services @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.05 | 0.0833 | 0.117 | 0.15 | 0.183 | 0.217 | 0.25 |
|---|---|---|---|---|---|---|---|
| 0.04 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| 0.0583 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| 0.0767 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| 0.095 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| 0.113 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| 0.132 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |
| 0.15 | 3 | 3 | 2 | 2 | 2 | 2 | 2 |

### subscription @ $1,000/mo — cash payback month

| churn \ new_audience_conversion | 0.03 | 0.05 | 0.07 | 0.09 | 0.11 | 0.13 | 0.15 |
|---|---|---|---|---|---|---|---|
| 0.04 | 31 | 26 | 22 | 19 | 17 | 15 | 13 |
| 0.0533 | 33 | 28 | 24 | 20 | 18 | 15 | 14 |
| 0.0667 | 35 | 30 | 25 | 21 | 19 | 16 | 14 |
| 0.08 | >36 | 32 | 27 | 23 | 20 | 17 | 15 |
| 0.0933 | >36 | 34 | 29 | 24 | 21 | 18 | 16 |
| 0.107 | >36 | 36 | 30 | 26 | 22 | 19 | 17 |
| 0.12 | >36 | >36 | 33 | 28 | 24 | 20 | 18 |

### research_publication @ $1,000/mo — cash payback month

| churn \ stock_paid_share | 0.003 | 0.00725 | 0.0115 | 0.0158 | 0.02 | 0.0243 | 0.0285 |
|---|---|---|---|---|---|---|---|
| 0.05 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.0638 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.0777 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.0915 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.105 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.119 | >36 | >36 | >36 | >36 | >36 | >36 | >36 |
| 0.133 | >36 | >36 | >36 | >36 | >36 | >36 | 36 |

### open_core @ $1,000/mo — cash payback month

| churn \ stock_paid_share | 0.005 | 0.00917 | 0.0133 | 0.0175 | 0.0217 | 0.0258 | 0.03 |
|---|---|---|---|---|---|---|---|
| 0.007 | >36 | >36 | 36 | 32 | 30 | 28 | 26 |
| 0.0108 | >36 | 35 | 31 | 28 | 26 | 24 | 23 |
| 0.0147 | >36 | 32 | 28 | 25 | 23 | 22 | 20 |
| 0.0185 | >36 | 29 | 25 | 23 | 21 | 20 | 19 |
| 0.0223 | 35 | 27 | 24 | 22 | 20 | 19 | 18 |
| 0.0262 | 33 | 26 | 23 | 20 | 19 | 18 | 17 |
| 0.03 | 31 | 25 | 22 | 20 | 18 | 17 | 16 |
