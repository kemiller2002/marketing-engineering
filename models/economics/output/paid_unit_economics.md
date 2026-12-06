# Paid-channel unit economics (closed form)

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

CAC = CPC / (capture rate x conversion). LTV = (price / churn + first-order value) x gross margin, undiscounted, no horizon cap. 'Optimistic'/'pessimistic' put every input at its favourable / unfavourable bound simultaneously — an extreme envelope, not a confidence interval. For stock-converting types (publication, open-core) the steady-state paid share is used as conversion.

| type | paid_cac_base | ltv_base | ltv_to_cac_base | paid_cac_optimistic | ltv_optimistic | ltv_to_cac_optimistic | paid_cac_pessimistic | ltv_pessimistic | ltv_to_cac_pessimistic |
|---|---|---|---|---|---|---|---|---|---|
| consumer_app | 156 | 42.7 | 0.274 | 10.9 | 159 | 14.6 | 960 | 11.7 | 0.0122 |
| consumer_dtc | 60.6 | 55 | 0.908 | 11.7 | 175 | 15 | 427 | 20.6 | 0.0482 |
| b2b_saas | 22,357 | 32,500 | 1.45 | 4,782 | 242,857 | 50.8 | 104,952 | 3,500 | 0.0333 |
| professional_services | 3,575 | 28,125 | 7.87 | 500 | 150,000 | 300 | 30,500 | 4,000 | 0.131 |
| subscription | 136 | 132 | 0.971 | 23.3 | 600 | 25.7 | 1,280 | 26.7 | 0.0208 |
| research_publication | 532 | 112 | 0.212 | 40.4 | 513 | 12.7 | 6,400 | 44.7 | 0.00699 |
| open_core | 6,000 | 52,000 | 8.67 | 222 | 364,286 | 1,639 | 93,900 | 11,667 | 0.124 |
