# Hypothesis scenarios

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

## HY-ME-2026-004 — AI-native vs traditional production

Same budget and founder hours; traditional = no AI time saving, no AI cost, no quality penalty. Break-even quality penalty = the organic-yield reduction at which AI-native and traditional outcomes are equal (`>36` printed as inf means AI-native stays ahead even at 99% penalty).

| type | cash/mo | metric | AI-native | traditional | AI cost/audience | trad. cost/audience | AI compute share of cash | break-even quality penalty | P(AI better) MC |
|---|---|---|---|---|---|---|---|---|---|
| b2b_saas | 0 | net_economic | 11,193 | -8,504 | 147 | 186 | 0 | 0.25 | 0.858 |
| b2b_saas | 1000 | net_economic | 15,289 | -22,645 | 115 | 195 | 0.026 | 0.452 | 0.907 |
| b2b_saas | 10000 | net_economic | -270,359 | -273,430 | 170 | 205 | 0.0026 | 0.24 | 0.46 |
| consumer_app | 0 | net_economic | -109,787 | -110,836 | 15.6 | 19.7 | 0 | 0.25 | 0.907 |
| consumer_app | 1000 | net_economic | -138,266 | -141,623 | 8.34 | 11.5 | 0.026 | 0.454 | 0.971 |
| consumer_app | 10000 | net_economic | -411,287 | -414,416 | 5.31 | 5.6 | 0.0026 | 0.293 | 0.894 |
| consumer_dtc | 0 | net_economic | -91,264 | -96,212 | 85.4 | 108 | 0 | 0.25 | 0.915 |
| consumer_dtc | 1000 | net_economic | -93,468 | -109,363 | 46.6 | 64.8 | 0.026 | 0.455 | 0.976 |
| consumer_dtc | 10000 | net_economic | -194,084 | -208,903 | 30.4 | 32.1 | 0.0026 | 0.294 | 0.903 |
| open_core | 0 | net_economic | -83,706 | -90,245 | 29.9 | 37.8 | 0 | 0.25 | 0.908 |
| open_core | 1000 | net_economic | -90,632 | -111,647 | 20.5 | 31.7 | 0.026 | 0.393 | 0.966 |
| open_core | 10000 | net_economic | -312,410 | -319,041 | 20.2 | 21.9 | 0.0026 | 0.13 | 0.614 |
| open_source | 0 | audience_end | 2,423 | 1,913 | 29.9 | 37.8 | 0 | 0.25 | 0.911 |
| open_source | 1000 | audience_end | 4,672 | 3,036 | 20.3 | 31.2 | 0.026 | 0.388 | 0.965 |
| open_source | 10000 | audience_end | 15,187 | 14,068 | 19.6 | 21.1 | 0.0026 | 0.124 | 0.603 |
| professional_services | 0 | net_economic | 278,747 | 265,774 | 198 | 249 | 0 | 0.25 | 0.728 |
| professional_services | 1000 | net_economic | 267,170 | 251,364 | 144 | 225 | 0.026 | 0.412 | 0.656 |
| professional_services | 10000 | net_economic | -48,530 | -48,530 | 158 | 175 | 0.0026 | 0.883 | 0.0638 |
| research_publication | 0 | net_economic | -110,675 | -111,536 | 13.2 | 16.7 | 0 | 0.25 | 0.913 |
| research_publication | 1000 | net_economic | -142,102 | -144,880 | 8.51 | 12.8 | 0.026 | 0.423 | 0.972 |
| research_publication | 10000 | net_economic | -440,504 | -442,782 | 7.31 | 7.9 | 0.0026 | 0.181 | 0.745 |
| subscription | 0 | net_economic | -90,180 | -95,356 | 43.1 | 54.6 | 0 | 0.25 | 0.909 |
| subscription | 1000 | net_economic | -90,476 | -107,055 | 24.5 | 34.6 | 0.026 | 0.447 | 0.974 |
| subscription | 10000 | net_economic | -177,248 | -192,326 | 16.9 | 17.9 | 0.0026 | 0.26 | 0.862 |

## HY-ME-2026-002 — Does marginal audience cost fall?

Ratio = fully-loaded cost per newly captured audience member in month 36 / month 6. < 1 means it fell. 'Compounding off' sets audience referral, customer referral and evergreen yield to zero — showing the result is produced by those assumed mechanisms.

| type | cash/mo | ratio base | ratio base, compounding off | p10 | p50 | p90 | P(ratio<1) | P(ratio<1), compounding off |
|---|---|---|---|---|---|---|---|---|
| b2b_saas | 0 | 0.288 | 1 | 0.166 | 0.283 | 0.592 | 1 | 0 |
| b2b_saas | 1000 | 0.3 | 1 | 0.177 | 0.304 | 0.609 | 1 | 0 |
| b2b_saas | 10000 | 0.351 | 1 | 0.212 | 0.385 | 0.673 | 1 | 0 |
| consumer_app | 0 | 0.45 | 1 | 0.206 | 0.445 | 0.788 | 1 | 0 |
| consumer_app | 1000 | 0.597 | 1 | 0.342 | 0.624 | 0.855 | 1 | 0 |
| consumer_app | 10000 | 0.843 | 1 | 0.628 | 0.844 | 0.939 | 1 | 0 |
| consumer_dtc | 0 | 0.43 | 1 | 0.193 | 0.406 | 0.705 | 1 | 0 |
| consumer_dtc | 1000 | 0.562 | 1 | 0.314 | 0.556 | 0.769 | 1 | 0 |
| consumer_dtc | 10000 | 0.789 | 1 | 0.559 | 0.746 | 0.863 | 1 | 0 |
| open_core | 0 | 0.274 | 1 | 0.149 | 0.258 | 0.529 | 1 | 0 |
| open_core | 1000 | 0.282 | 1 | 0.155 | 0.269 | 0.537 | 1 | 0 |
| open_core | 10000 | 0.303 | 1 | 0.168 | 0.299 | 0.56 | 1 | 0 |
| open_source | 0 | 0.274 | 1 | 0.148 | 0.259 | 0.54 | 1 | 0 |
| open_source | 1000 | 0.28 | 1 | 0.153 | 0.27 | 0.546 | 1 | 0 |
| open_source | 10000 | 0.295 | 1 | 0.165 | 0.295 | 0.563 | 1 | 0 |
| professional_services | 0 | 0.295 | 1 | 0.17 | 0.289 | 0.614 | 1 | 0 |
| professional_services | 1000 | 0.314 | 1 | 0.183 | 0.314 | 0.633 | 1 | 0 |
| professional_services | 10000 | 0.351 | 1 | 0.207 | 0.369 | 0.677 | 1 | 0 |
| research_publication | 0 | 0.345 | 1 | 0.171 | 0.33 | 0.631 | 1 | 0 |
| research_publication | 1000 | 0.403 | 1 | 0.216 | 0.408 | 0.672 | 1 | 0 |
| research_publication | 10000 | 0.542 | 1 | 0.316 | 0.552 | 0.755 | 1 | 0 |
| subscription | 0 | 0.358 | 1 | 0.177 | 0.344 | 0.648 | 1 | 0 |
| subscription | 1000 | 0.481 | 1 | 0.267 | 0.491 | 0.725 | 1 | 0 |
| subscription | 10000 | 0.719 | 1 | 0.483 | 0.697 | 0.826 | 1 | 0 |

## HY-ME-2026-003 — Pre-launch audience building

Product sellable from month 7. Early = marketing (cash + labour) from month 1; late = marketing starts at launch. 36-month horizon for both.

| type | cash/mo | net (marketing from m1) | net (marketing from launch) | customers m36 early | customers m36 late | econ payback early | econ payback late | P(early better net) | P(early more customers) |
|---|---|---|---|---|---|---|---|---|---|
| b2b_saas | 0 | -5,938 | -18,119 | 21.5 | 17.8 | >36 | >36 | 0.624 | 0.929 |
| b2b_saas | 1000 | -15,012 | -16,719 | 24.2 | 21.6 | >36 | >36 | 0.436 | 0.848 |
| b2b_saas | 10000 | -332,715 | -255,012 | 24.7 | 24.6 | >36 | >36 | 0.0352 | 0.49 |
| consumer_app | 0 | -110,407 | -91,969 | 35.9 | 31.5 | >36 | >36 | 0.0148 | 1 |
| consumer_app | 1000 | -140,145 | -116,126 | 80.5 | 73.6 | >36 | >36 | 0.0197 | 1 |
| consumer_app | 10000 | -422,792 | -345,514 | 351 | 340 | >36 | >36 | 0.0051 | 1 |
| consumer_dtc | 0 | -93,318 | -78,166 | 92 | 78.8 | >36 | >36 | 0.109 | 1 |
| consumer_dtc | 1000 | -99,525 | -81,808 | 206 | 182 | >36 | >36 | 0.156 | 1 |
| consumer_dtc | 10000 | -230,299 | -173,253 | 892 | 829 | >36 | >36 | 0.0856 | 1 |
| open_core | 0 | -85,132 | -79,412 | 3.73 | 2.39 | >36 | >36 | 0.748 | 1 |
| open_core | 1000 | -93,462 | -94,102 | 7.17 | 4.62 | >36 | >36 | 0.824 | 1 |
| open_core | 10000 | -322,243 | -299,867 | 15.3 | 12.1 | >36 | >36 | 0.402 | 1 |
| open_source | 0 | -114,768 | -95,640 | 0 | 0 | >36 | >36 | 0 | 0 |
| open_source | 1000 | -150,768 | -125,640 | 0 | 0 | >36 | >36 | 0 | 0 |
| open_source | 10000 | -474,768 | -395,640 | 0 | 0 | >36 | >36 | 0 | 0 |
| professional_services | 0 | 225,688 | 223,070 | 5.43 | 5.49 | 13 | 12 | 0.392 | 0.445 |
| professional_services | 1000 | 200,206 | 217,044 | 5.89 | 5.81 | 13 | 11 | 0.123 | 0.342 |
| professional_services | 10000 | -123,794 | -44,666 | 5.89 | 5.89 | >36 | >36 | 0 | 0.0413 |
| research_publication | 0 | -110,899 | -93,098 | 32.2 | 23.8 | >36 | >36 | 0.0622 | 1 |
| research_publication | 1000 | -142,630 | -120,168 | 65.9 | 49.6 | >36 | >36 | 0.105 | 1 |
| research_publication | 10000 | -442,970 | -373,359 | 243 | 190 | >36 | >36 | 0.0911 | 1 |
| subscription | 0 | -92,450 | -79,515 | 172 | 134 | >36 | >36 | 0.211 | 1 |
| subscription | 1000 | -97,234 | -84,848 | 389 | 316 | >36 | >36 | 0.327 | 1 |
| subscription | 10000 | -217,982 | -186,591 | 1,722 | 1,478 | >36 | >36 | 0.393 | 1 |

## HY-ME-2026-008 — Experiment velocity by budget (time to evidence)

| type | cash/mo | visitors/mo (m6) | months to detect +20% (top) | new audience/mo (m6) | months to detect +20% (bottom) |
|---|---|---|---|---|---|
| consumer_app | 0 | 380 | 3.99 | 135 | 312 |
| consumer_app | 100 | 592 | 2.56 | 211 | 200 |
| consumer_app | 500 | 809 | 1.87 | 289 | 146 |
| consumer_app | 1000 | 1,097 | 1.38 | 391 | 108 |
| consumer_app | 5000 | 3,498 | 0.433 | 1,249 | 33.8 |
| consumer_app | 10000 | 6,442 | 0.235 | 2,300 | 18.4 |
| consumer_app | 50000 | 30,955 | 0.049 | 11,054 | 3.82 |
| consumer_dtc | 0 | 380 | 35.4 | 24 | 80.2 |
| consumer_dtc | 100 | 591 | 22.8 | 37.4 | 51.6 |
| consumer_dtc | 500 | 796 | 16.9 | 50.4 | 38.2 |
| consumer_dtc | 1000 | 1,068 | 12.6 | 67.7 | 28.4 |
| consumer_dtc | 5000 | 3,333 | 4.03 | 212 | 9.09 |
| consumer_dtc | 10000 | 6,113 | 2.2 | 389 | 4.96 |
| consumer_dtc | 50000 | 29,252 | 0.459 | 1,860 | 1.04 |
| b2b_saas | 0 | 760 | 79.9 | 10.7 | 2,604 |
| b2b_saas | 100 | 1,147 | 52.9 | 16.1 | 1,725 |
| b2b_saas | 500 | 1,221 | 49.7 | 17.2 | 1,621 |
| b2b_saas | 1000 | 1,318 | 46.1 | 18.5 | 1,501 |
| b2b_saas | 5000 | 2,130 | 28.5 | 30 | 929 |
| b2b_saas | 10000 | 3,126 | 19.4 | 44 | 633 |
| b2b_saas | 50000 | 11,418 | 5.32 | 161 | 173 |
| professional_services | 0 | 380 | 111 | 7.99 | 781 |
| professional_services | 100 | 576 | 73.2 | 12.1 | 515 |
| professional_services | 500 | 641 | 65.8 | 13.5 | 463 |
| professional_services | 1000 | 727 | 58.1 | 15.3 | 408 |
| professional_services | 5000 | 1,440 | 29.3 | 29.8 | 210 |
| professional_services | 10000 | 2,315 | 18.2 | 47.3 | 132 |
| professional_services | 50000 | 9,600 | 4.4 | 194 | 32.2 |
| subscription | 0 | 418 | 18.4 | 42.5 | 231 |
| subscription | 100 | 649 | 11.8 | 66 | 149 |
| subscription | 500 | 870 | 8.83 | 88.5 | 111 |
| subscription | 1000 | 1,161 | 6.61 | 118 | 83.2 |
| subscription | 5000 | 3,593 | 2.14 | 366 | 26.9 |
| subscription | 10000 | 6,576 | 1.17 | 671 | 14.7 |
| subscription | 50000 | 31,415 | 0.245 | 3,205 | 3.07 |
| research_publication | 0 | 532 | 4.7 | 136 | 3,175 |
| research_publication | 100 | 814 | 3.07 | 208 | 2,074 |
| research_publication | 500 | 979 | 2.56 | 250 | 1,725 |
| research_publication | 1000 | 1,196 | 2.09 | 305 | 1,411 |
| research_publication | 5000 | 3,007 | 0.832 | 768 | 560 |
| research_publication | 10000 | 5,229 | 0.478 | 1,337 | 322 |
| research_publication | 50000 | 23,728 | 0.105 | 6,068 | 71 |
| open_source | 0 | 988 | 16.5 | 51.2 | >36 |
| open_source | 100 | 1,501 | 10.9 | 77.8 | >36 |
| open_source | 500 | 1,689 | 9.66 | 87.5 | >36 |
| open_source | 1000 | 1,938 | 8.42 | 100 | >36 |
| open_source | 5000 | 4,014 | 4.06 | 208 | >36 |
| open_source | 10000 | 6,561 | 2.49 | 340 | >36 |
| open_source | 50000 | 27,764 | 0.588 | 1,441 | >36 |
| open_core | 0 | 988 | 16.5 | 51.2 | 1,668 |
| open_core | 100 | 1,500 | 10.9 | 77.8 | 1,098 |
| open_core | 500 | 1,685 | 9.68 | 87.3 | 978 |
| open_core | 1000 | 1,929 | 8.46 | 100 | 854 |
| open_core | 5000 | 3,964 | 4.12 | 206 | 415 |
| open_core | 10000 | 6,460 | 2.53 | 335 | 255 |
| open_core | 50000 | 27,243 | 0.599 | 1,414 | 60.4 |
