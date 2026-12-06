# Failure conditions

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

## Probability of failure by tier

| type | cash/mo | P(no cash payback in 36 mo) | P(no economic payback in 36 mo) | P(founder labour cost > contribution) |
|---|---|---|---|---|
| b2b_saas | 0 | n/a | 31% | 31% |
| b2b_saas | 100 | 0% | 25% | 24% |
| b2b_saas | 500 | 0% | 28% | 22% |
| b2b_saas | 1000 | 0% | 32% | 20% |
| b2b_saas | 5000 | 0% | 61% | 13% |
| b2b_saas | 10000 | 0% | 83% | 11% |
| b2b_saas | 50000 | 0% | 100% | 10% |
| consumer_app | 0 | n/a | 98% | 98% |
| consumer_app | 100 | 0% | 97% | 96% |
| consumer_app | 500 | 0% | 97% | 95% |
| consumer_app | 1000 | 0% | 97% | 93% |
| consumer_app | 5000 | 0% | 97% | 67% |
| consumer_app | 10000 | 0% | 96% | 40% |
| consumer_app | 50000 | 0% | 95% | 1% |
| consumer_dtc | 0 | n/a | 90% | 90% |
| consumer_dtc | 100 | 0% | 83% | 82% |
| consumer_dtc | 500 | 0% | 82% | 77% |
| consumer_dtc | 1000 | 0% | 81% | 69% |
| consumer_dtc | 5000 | 0% | 70% | 15% |
| consumer_dtc | 10000 | 0% | 65% | 2% |
| consumer_dtc | 50000 | 0% | 56% | 0% |
| open_core | 0 | n/a | 60% | 60% |
| open_core | 100 | 0% | 49% | 48% |
| open_core | 500 | 0% | 50% | 43% |
| open_core | 1000 | 0% | 51% | 38% |
| open_core | 5000 | 0% | 67% | 18% |
| open_core | 10000 | 0% | 83% | 9% |
| open_core | 50000 | 0% | 100% | 1% |
| open_source | 0 | n/a | 100% | 100% |
| open_source | 100 | 0% | 100% | 100% |
| open_source | 500 | 0% | 100% | 100% |
| open_source | 1000 | 0% | 100% | 100% |
| open_source | 5000 | 0% | 100% | 100% |
| open_source | 10000 | 0% | 100% | 100% |
| open_source | 50000 | 0% | 100% | 100% |
| professional_services | 0 | n/a | 1% | 1% |
| professional_services | 100 | 0% | 1% | 1% |
| professional_services | 500 | 0% | 1% | 0% |
| professional_services | 1000 | 0% | 1% | 0% |
| professional_services | 5000 | 0% | 15% | 0% |
| professional_services | 10000 | 0% | 58% | 0% |
| professional_services | 50000 | 0% | 100% | 0% |
| research_publication | 0 | n/a | 99% | 99% |
| research_publication | 100 | 0% | 97% | 97% |
| research_publication | 500 | 0% | 97% | 96% |
| research_publication | 1000 | 0% | 98% | 95% |
| research_publication | 5000 | 0% | 98% | 79% |
| research_publication | 10000 | 0% | 98% | 57% |
| research_publication | 50000 | 0% | 98% | 4% |
| subscription | 0 | n/a | 89% | 89% |
| subscription | 100 | 0% | 81% | 80% |
| subscription | 500 | 0% | 80% | 75% |
| subscription | 1000 | 0% | 79% | 66% |
| subscription | 5000 | 0% | 67% | 15% |
| subscription | 10000 | 0% | 62% | 3% |
| subscription | 50000 | 0% | 52% | 0% |

## Parameter regions (Monte Carlo terciles)

Inputs with the largest gap in success probability between their bottom and top thirds of draws.

### b2b_saas @ $0/mo — success = economic_payback (overall 69%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| price_monthly | 662 | 39% | 1,064 | 92% |
| organic_yield | 38.4 | 53% | 91.9 | 85% |
| evergreen_yield | 5.16 | 54% | 12.3 | 82% |
| founder_wage | 68 | 82% | 84.7 | 56% |
| hours_per_unit_manual | 4 | 78% | 5.18 | 62% |

### b2b_saas @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40.2 | 100% | 51.9 | 100% |
| founder_wage | 68 | 100% | 84.7 | 100% |
| hours_per_unit_manual | 4 | 100% | 5.18 | 100% |
| ai_time_multiplier | 0.5 | 100% | 0.619 | 100% |
| ai_cost_per_unit | 0.784 | 100% | 1.43 | 100% |

### b2b_saas @ $10,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40.2 | 100% | 51.9 | 100% |
| founder_wage | 68 | 100% | 84.7 | 100% |
| hours_per_unit_manual | 4 | 100% | 5.18 | 100% |
| ai_time_multiplier | 0.5 | 100% | 0.619 | 100% |
| ai_cost_per_unit | 0.784 | 100% | 1.43 | 100% |

### consumer_app @ $0/mo — success = economic_payback (overall 2%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| new_audience_conversion | 0.0317 | 0% | 0.0534 | 4% |
| organic_yield | 25.3 | 1% | 60.6 | 4% |
| evergreen_yield | 1.3 | 1% | 3.03 | 4% |
| hours_per_unit_manual | 3.98 | 3% | 5.13 | 1% |
| founder_wage | 68.3 | 3% | 84.9 | 1% |

### consumer_app @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40 | 100% | 52.1 | 100% |
| founder_wage | 68.3 | 100% | 84.9 | 100% |
| hours_per_unit_manual | 3.98 | 100% | 5.13 | 100% |
| ai_time_multiplier | 0.498 | 100% | 0.617 | 100% |
| ai_cost_per_unit | 0.788 | 100% | 1.43 | 100% |

### consumer_app @ $10,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40 | 100% | 52.1 | 100% |
| founder_wage | 68.3 | 100% | 84.9 | 100% |
| hours_per_unit_manual | 3.98 | 100% | 5.13 | 100% |
| ai_time_multiplier | 0.498 | 100% | 0.617 | 100% |
| ai_cost_per_unit | 0.788 | 100% | 1.43 | 100% |

### consumer_dtc @ $0/mo — success = economic_payback (overall 10%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 26.2 | 3% | 61.2 | 21% |
| evergreen_yield | 1.32 | 4% | 3.1 | 18% |
| founder_wage | 68.4 | 16% | 85.4 | 5% |
| hours_per_unit_manual | 4.01 | 16% | 5.18 | 5% |
| capture_rate | 0.0598 | 5% | 0.0771 | 15% |

### consumer_dtc @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40 | 100% | 51.8 | 100% |
| founder_wage | 68.4 | 100% | 85.4 | 100% |
| hours_per_unit_manual | 4.01 | 100% | 5.18 | 100% |
| ai_time_multiplier | 0.499 | 100% | 0.613 | 100% |
| ai_cost_per_unit | 0.781 | 100% | 1.44 | 100% |

### consumer_dtc @ $10,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40 | 100% | 51.8 | 100% |
| founder_wage | 68.4 | 100% | 85.4 | 100% |
| hours_per_unit_manual | 4.01 | 100% | 5.18 | 100% |
| ai_time_multiplier | 0.499 | 100% | 0.613 | 100% |
| ai_cost_per_unit | 0.781 | 100% | 1.44 | 100% |

### open_core @ $0/mo — success = economic_payback (overall 40%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 51.4 | 25% | 122 | 62% |
| price_monthly | 1,166 | 23% | 1,690 | 57% |
| evergreen_yield | 6.44 | 26% | 15.3 | 60% |
| capture_rate | 0.0567 | 25% | 0.0836 | 56% |
| stock_paid_share | 0.0117 | 25% | 0.0171 | 55% |

### open_core @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40 | 100% | 51.8 | 100% |
| founder_wage | 68.9 | 100% | 85.4 | 100% |
| hours_per_unit_manual | 4 | 100% | 5.19 | 100% |
| ai_time_multiplier | 0.502 | 100% | 0.621 | 100% |
| ai_cost_per_unit | 0.786 | 100% | 1.43 | 100% |

### open_core @ $10,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 40 | 100% | 51.8 | 100% |
| founder_wage | 68.9 | 100% | 85.4 | 100% |
| hours_per_unit_manual | 4 | 100% | 5.19 | 100% |
| ai_time_multiplier | 0.502 | 100% | 0.621 | 100% |
| ai_cost_per_unit | 0.786 | 100% | 1.43 | 100% |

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

### professional_services @ $10,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 39.9 | 100% | 52.1 | 100% |
| founder_wage | 68.8 | 100% | 85.3 | 100% |
| hours_per_unit_manual | 3.99 | 100% | 5.16 | 100% |
| ai_time_multiplier | 0.5 | 100% | 0.616 | 100% |
| ai_cost_per_unit | 0.791 | 100% | 1.44 | 100% |

### research_publication @ $0/mo — success = economic_payback (overall 1%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 32.9 | 0% | 76.9 | 3% |
| capture_rate | 0.232 | 0% | 0.296 | 3% |
| evergreen_yield | 2.63 | 1% | 6.24 | 3% |
| price_monthly | 11.9 | 1% | 16.3 | 3% |
| founder_wage | 69.2 | 3% | 85.5 | 1% |

### research_publication @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 39.8 | 100% | 51.3 | 100% |
| founder_wage | 69.2 | 100% | 85.5 | 100% |
| hours_per_unit_manual | 3.99 | 100% | 5.14 | 100% |
| ai_time_multiplier | 0.501 | 100% | 0.619 | 100% |
| ai_cost_per_unit | 0.78 | 100% | 1.42 | 100% |

### research_publication @ $10,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 39.8 | 100% | 51.3 | 100% |
| founder_wage | 69.2 | 100% | 85.5 | 100% |
| hours_per_unit_manual | 3.99 | 100% | 5.14 | 100% |
| ai_time_multiplier | 0.501 | 100% | 0.619 | 100% |
| ai_cost_per_unit | 0.78 | 100% | 1.42 | 100% |

### subscription @ $0/mo — success = economic_payback (overall 11%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| organic_yield | 26 | 4% | 61.4 | 23% |
| evergreen_yield | 1.92 | 5% | 4.63 | 22% |
| capture_rate | 0.101 | 5% | 0.13 | 17% |
| hours_per_unit_manual | 3.99 | 17% | 5.18 | 6% |
| price_monthly | 15.2 | 6% | 19.6 | 17% |

### subscription @ $1,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 39.8 | 100% | 51.6 | 100% |
| founder_wage | 68.5 | 100% | 85.3 | 100% |
| hours_per_unit_manual | 3.99 | 100% | 5.18 | 100% |
| ai_time_multiplier | 0.501 | 100% | 0.619 | 100% |
| ai_cost_per_unit | 0.776 | 100% | 1.43 | 100% |

### subscription @ $10,000/mo — success = cash_payback (overall 100%)

| parameter | bottom-tercile upper bound | P(success) bottom tercile | top-tercile lower bound | P(success) top tercile |
|---|---|---|---|---|
| founder_hours_month | 39.8 | 100% | 51.6 | 100% |
| founder_wage | 68.5 | 100% | 85.3 | 100% |
| hours_per_unit_manual | 3.99 | 100% | 5.18 | 100% |
| ai_time_multiplier | 0.501 | 100% | 0.619 | 100% |
| ai_cost_per_unit | 0.776 | 100% | 1.43 | 100% |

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
| 0.007 | 18 | 16 | 15 | 14 | 13 | 12 | 12 |
| 0.0125 | 18 | 16 | 15 | 14 | 13 | 12 | 12 |
| 0.018 | 19 | 17 | 15 | 14 | 13 | 12 | 12 |
| 0.0235 | 19 | 17 | 15 | 14 | 13 | 12 | 12 |
| 0.029 | 19 | 17 | 15 | 14 | 13 | 12 | 12 |
| 0.0345 | 19 | 17 | 16 | 14 | 13 | 13 | 12 |
| 0.04 | 19 | 17 | 16 | 14 | 13 | 13 | 12 |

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
| 0.007 | >36 | >36 | 35 | 32 | 29 | 27 | 26 |
| 0.0108 | >36 | 35 | 30 | 27 | 25 | 24 | 22 |
| 0.0147 | >36 | 31 | 27 | 24 | 23 | 21 | 20 |
| 0.0185 | 36 | 29 | 25 | 23 | 21 | 20 | 19 |
| 0.0223 | 34 | 27 | 23 | 21 | 20 | 18 | 18 |
| 0.0262 | 32 | 26 | 22 | 20 | 19 | 18 | 17 |
| 0.03 | 31 | 24 | 21 | 19 | 18 | 17 | 16 |
