# Hypothesis scenarios

> Model output (scenario simulation) from `models/economics/`. Not an observation and not real-world validation. Inputs and sources: `models/economics/parameters.yaml`.

## HY-ME-2026-004 — AI-native vs traditional production

Same budget and founder hours; traditional = no AI time saving, no AI cost, no quality penalty. Break-even quality penalty = the organic-yield reduction at which AI-native and traditional outcomes are equal (`>36` printed as inf means AI-native stays ahead even at 99% penalty).

| type | cash/mo | metric | AI-native | traditional | AI cost/audience | trad. cost/audience | AI compute share of cash | break-even quality penalty | P(AI better) MC |
|---|---|---|---|---|---|---|---|---|---|
| b2b_saas | 0 | net_economic | -44,251 | -55,757 | 329 | 393 | 0 | 0.206 | 0.791 |
| b2b_saas | 1000 | net_economic | -40,776 | -77,465 | 282 | 425 | 0.026 | 0.389 | 0.93 |
| b2b_saas | 10000 | net_economic | -241,662 | -269,650 | 445 | 510 | 0.0026 | 0.22 | 0.776 |
| consumer_app | 0 | net_economic | -112,114 | -112,548 | 30 | 35.9 | 0 | 0.206 | 0.813 |
| consumer_app | 1000 | net_economic | -142,364 | -143,620 | 12.7 | 15 | 0.026 | 0.363 | 0.869 |
| consumer_app | 10000 | net_economic | -419,961 | -420,909 | 6.24 | 6.35 | 0.0026 | 0.227 | 0.724 |
| consumer_dtc | 0 | net_economic | -102,346 | -104,379 | 164 | 196 | 0 | 0.206 | 0.822 |
| consumer_dtc | 1000 | net_economic | -112,843 | -118,799 | 71.3 | 84.8 | 0.026 | 0.366 | 0.883 |
| consumer_dtc | 10000 | net_economic | -229,570 | -234,235 | 35 | 35.7 | 0.0026 | 0.228 | 0.736 |
| open_core | 0 | net_economic | -98,317 | -101,007 | 65.7 | 78.5 | 0 | 0.206 | 0.811 |
| open_core | 1000 | net_economic | -122,653 | -130,787 | 51.4 | 72.8 | 0.026 | 0.346 | 0.939 |
| open_core | 10000 | net_economic | -396,572 | -401,127 | 61.8 | 65.9 | 0.0026 | 0.128 | 0.575 |
| open_source | 0 | audience_end | 1,053 | 881 | 65.7 | 78.5 | 0 | 0.206 | 0.81 |
| open_source | 1000 | audience_end | 1,819 | 1,317 | 49.7 | 68.5 | 0.026 | 0.324 | 0.919 |
| open_source | 10000 | audience_end | 5,021 | 4,801 | 55.9 | 58.4 | 0.0026 | 0.0998 | 0.473 |
| professional_services | 0 | net_economic | 245,746 | 232,532 | 428 | 504 | 0 | 0.206 | 0.715 |
| professional_services | 1000 | net_economic | 247,461 | 231,962 | 338 | 462 | 0.026 | 0.344 | 0.746 |
| professional_services | 10000 | net_economic | -48,530 | -48,530 | 397 | 418 | 0.0026 | 0.758 | 0.104 |
| research_publication | 0 | net_economic | -112,599 | -112,952 | 27.4 | 32.7 | 0 | 0.206 | 0.813 |
| research_publication | 1000 | net_economic | -145,865 | -146,899 | 16.7 | 21.4 | 0.026 | 0.348 | 0.907 |
| research_publication | 10000 | net_economic | -451,916 | -452,486 | 12.4 | 12.7 | 0.0026 | 0.143 | 0.591 |
| subscription | 0 | net_economic | -101,822 | -103,941 | 87.9 | 105 | 0 | 0.206 | 0.813 |
| subscription | 1000 | net_economic | -111,266 | -117,414 | 40.1 | 48 | 0.026 | 0.359 | 0.875 |
| subscription | 10000 | net_economic | -220,358 | -224,854 | 20.5 | 20.9 | 0.0026 | 0.201 | 0.68 |

## HY-ME-2026-002 — Does marginal audience cost fall?

Ratio = fully-loaded cost per newly captured audience member in month 36 / month 6. < 1 means it fell. 'Compounding off' sets audience referral, customer referral and evergreen yield to zero — showing the result is produced by those assumed mechanisms.

| type | cash/mo | ratio base | ratio base, compounding off | p10 | p50 | p90 | P(ratio<1) | P(ratio<1), compounding off |
|---|---|---|---|---|---|---|---|---|
| b2b_saas | 0 | 0.444 | 1.01 | 0.265 | 0.471 | 0.787 | 0.992 | 0 |
| b2b_saas | 1000 | 0.466 | 1.01 | 0.293 | 0.515 | 0.814 | 0.986 | 0 |
| b2b_saas | 10000 | 0.572 | 1.03 | 0.398 | 0.669 | 0.906 | 0.958 | 0 |
| consumer_app | 0 | 0.63 | 1 | 0.338 | 0.654 | 0.904 | 0.993 | 0 |
| consumer_app | 1000 | 0.809 | 1.01 | 0.587 | 0.85 | 0.962 | 0.971 | 0 |
| consumer_app | 10000 | 1.01 | 1.06 | 0.901 | 1.01 | 1.26 | 0.453 | 0 |
| consumer_dtc | 0 | 0.597 | 1 | 0.302 | 0.585 | 0.818 | 1 | 0 |
| consumer_dtc | 1000 | 0.754 | 1 | 0.515 | 0.743 | 0.874 | 0.999 | 0 |
| consumer_dtc | 10000 | 0.909 | 1.02 | 0.743 | 0.874 | 0.977 | 0.931 | 0 |
| open_core | 0 | 0.416 | 1 | 0.235 | 0.417 | 0.7 | 0.997 | 0 |
| open_core | 1000 | 0.436 | 1.01 | 0.258 | 0.453 | 0.727 | 0.993 | 0 |
| open_core | 10000 | 0.51 | 1.02 | 0.332 | 0.56 | 0.826 | 0.968 | 0 |
| open_source | 0 | 0.416 | 1 | 0.234 | 0.422 | 0.7 | 0.996 | 0 |
| open_source | 1000 | 0.432 | 1.01 | 0.256 | 0.452 | 0.726 | 0.991 | 0 |
| open_source | 10000 | 0.485 | 1.02 | 0.317 | 0.546 | 0.831 | 0.963 | 0 |
| professional_services | 0 | 0.445 | 1.01 | 0.269 | 0.46 | 0.806 | 0.978 | 0 |
| professional_services | 1000 | 0.498 | 1.02 | 0.324 | 0.545 | 0.871 | 0.959 | 0 |
| professional_services | 10000 | 0.65 | 1.07 | 0.467 | 0.771 | 1.15 | 0.826 | 0 |
| research_publication | 0 | 0.513 | 1.01 | 0.285 | 0.529 | 0.816 | 0.984 | 0 |
| research_publication | 1000 | 0.623 | 1.03 | 0.41 | 0.67 | 0.897 | 0.957 | 0 |
| research_publication | 10000 | 0.917 | 1.16 | 0.688 | 0.941 | 1.76 | 0.593 | 0 |
| subscription | 0 | 0.521 | 1 | 0.278 | 0.53 | 0.776 | 1 | 0 |
| subscription | 1000 | 0.693 | 1 | 0.461 | 0.707 | 0.848 | 0.999 | 0 |
| subscription | 10000 | 0.89 | 1.04 | 0.732 | 0.866 | 1 | 0.897 | 0 |

## HY-ME-2026-003 — Pre-launch audience building

Product sellable from month 7. Early = marketing (cash + labour) from month 1; late = marketing starts at launch. 36-month horizon for both.

| type | cash/mo | net (marketing from m1) | net (marketing from launch) | customers m36 early | customers m36 late | econ payback early | econ payback late | P(early better net) | P(early more customers) |
|---|---|---|---|---|---|---|---|---|---|
| b2b_saas | 0 | -54,989 | -53,162 | 12.9 | 9.8 | >36 | >36 | 0.499 | 0.969 |
| b2b_saas | 1000 | -58,020 | -59,048 | 19.8 | 15.2 | >36 | >36 | 0.475 | 0.95 |
| b2b_saas | 10000 | -282,567 | -251,643 | 39.9 | 31.7 | >36 | >36 | 0.355 | 0.974 |
| consumer_app | 0 | -112,513 | -93,609 | 16.7 | 15.5 | >36 | >36 | 0.0015 | 0.986 |
| consumer_app | 1000 | -143,836 | -119,033 | 47.4 | 45.7 | >36 | >36 | 0.0018 | 0.941 |
| consumer_app | 10000 | -430,703 | -351,583 | 278 | 280 | >36 | >36 | 0.0001 | 0.288 |
| consumer_dtc | 0 | -103,670 | -86,071 | 43.6 | 39.1 | >36 | >36 | 0.0149 | 1 |
| consumer_dtc | 1000 | -117,555 | -95,723 | 122 | 113 | >36 | >36 | 0.02 | 1 |
| consumer_dtc | 10000 | -263,332 | -198,655 | 738 | 702 | >36 | >36 | 0.0076 | 0.987 |
| open_core | 0 | -99,238 | -86,679 | 1.84 | 1.25 | >36 | >36 | 0.48 | 1 |
| open_core | 1000 | -124,278 | -110,243 | 3.11 | 2.12 | >36 | >36 | 0.552 | 1 |
| open_core | 10000 | -401,520 | -352,122 | 8.41 | 5.86 | >36 | >36 | 0.487 | 1 |
| open_source | 0 | -114,768 | -95,640 | 0 | 0 | >36 | >36 | 0 | 0 |
| open_source | 1000 | -150,768 | -125,640 | 0 | 0 | >36 | >36 | 0 | 0 |
| open_source | 10000 | -474,768 | -395,640 | 0 | 0 | >36 | >36 | 0 | 0 |
| professional_services | 0 | 197,205 | 190,008 | 5.89 | 5.14 | 15 | 15 | 0.485 | 0.51 |
| professional_services | 1000 | 188,060 | 197,829 | 5.48 | 5.12 | 14 | 13 | 0.2 | 0.425 |
| professional_services | 10000 | -123,794 | -44,666 | 5.89 | 5.89 | >36 | >36 | 0 | 0.0996 |
| research_publication | 0 | -112,743 | -94,242 | 15.7 | 12.2 | >36 | >36 | 0.0129 | 1 |
| research_publication | 1000 | -146,227 | -122,421 | 33.9 | 27 | >36 | >36 | 0.0175 | 0.999 |
| research_publication | 10000 | -453,894 | -380,166 | 146 | 122 | >36 | >36 | 0.0077 | 0.985 |
| subscription | 0 | -103,273 | -86,830 | 82.1 | 67.5 | >36 | >36 | 0.0475 | 1 |
| subscription | 1000 | -116,485 | -98,005 | 231 | 198 | >36 | >36 | 0.0878 | 1 |
| subscription | 10000 | -257,924 | -213,802 | 1,394 | 1,232 | >36 | >36 | 0.162 | 0.998 |

## HY-ME-2026-008 — Experiment velocity by budget (time to evidence)

| type | cash/mo | top baseline rate | visitors/mo (m6) | months to detect +20% (top) | relative lift detectable in 3 mo (top) | bottom baseline rate | new audience/mo (m6) | months to detect +20% (bottom) | relative lift detectable in 3 mo (bottom) |
|---|---|---|---|---|---|---|---|---|---|
| consumer_app | 0 | 0.35 | 237 | 6.4 | 0.294 | 0.02 | 84.5 | 500 | 4.25 |
| consumer_app | 100 | 0.35 | 349 | 4.35 | 0.241 | 0.02 | 124 | 340 | 3.22 |
| consumer_app | 500 | 0.35 | 559 | 2.71 | 0.19 | 0.02 | 199 | 212 | 2.33 |
| consumer_app | 1000 | 0.35 | 837 | 1.81 | 0.155 | 0.02 | 298 | 141 | 1.79 |
| consumer_app | 5000 | 0.35 | 3,155 | 0.48 | 0.0792 | 0.02 | 1,120 | 37.7 | 0.797 |
| consumer_app | 10000 | 0.35 | 5,995 | 0.253 | 0.0573 | 0.02 | 2,118 | 19.9 | 0.554 |
| consumer_app | 50000 | 0.35 | 29,558 | 0.0513 | 0.0257 | 0.02 | 10,013 | 4.22 | 0.239 |
| consumer_dtc | 0 | 0.06 | 237 | 56.7 | 1 | 0.3 | 15 | 128 | 1.37 |
| consumer_dtc | 100 | 0.06 | 347 | 38.7 | 0.802 | 0.3 | 22 | 87.5 | 1.13 |
| consumer_dtc | 500 | 0.06 | 546 | 24.6 | 0.621 | 0.3 | 34.6 | 55.6 | 0.906 |
| consumer_dtc | 1000 | 0.06 | 808 | 16.6 | 0.5 | 0.3 | 51.3 | 37.6 | 0.74 |
| consumer_dtc | 5000 | 0.06 | 2,991 | 4.49 | 0.247 | 0.3 | 190 | 10.1 | 0.375 |
| consumer_dtc | 10000 | 0.06 | 5,666 | 2.37 | 0.177 | 0.3 | 359 | 5.36 | 0.27 |
| consumer_dtc | 50000 | 0.06 | 27,855 | 0.482 | 0.0781 | 0.3 | 1,741 | 1.11 | 0.12 |
| b2b_saas | 0 | 0.014 | 446 | 136 | 1.75 | 0.03 | 6.27 | 4,439 | 19.2 |
| b2b_saas | 100 | 0.014 | 621 | 97.8 | 1.42 | 0.03 | 8.72 | 3,192 | 15.4 |
| b2b_saas | 500 | 0.014 | 658 | 92.3 | 1.37 | 0.03 | 9.24 | 3,013 | 15.4 |
| b2b_saas | 1000 | 0.014 | 707 | 85.9 | 1.31 | 0.03 | 9.92 | 2,805 | 14.6 |
| b2b_saas | 5000 | 0.014 | 1,108 | 54.8 | 0.994 | 0.03 | 15.5 | 1,791 | 10.5 |
| b2b_saas | 10000 | 0.014 | 1,590 | 38.2 | 0.804 | 0.03 | 22.3 | 1,250 | 8.09 |
| b2b_saas | 50000 | 0.014 | 5,380 | 11.3 | 0.405 | 0.03 | 74.4 | 374 | 3.4 |
| professional_services | 0 | 0.02 | 223 | 189 | 2.16 | 0.12 | 4.7 | 1,327 | 5.71 |
| professional_services | 100 | 0.02 | 313 | 135 | 1.73 | 0.12 | 6.58 | 948 | 5.09 |
| professional_services | 500 | 0.02 | 352 | 120 | 1.61 | 0.12 | 7.41 | 843 | 4.61 |
| professional_services | 1000 | 0.02 | 403 | 105 | 1.47 | 0.12 | 8.49 | 735 | 4.41 |
| professional_services | 5000 | 0.02 | 816 | 51.7 | 0.959 | 0.12 | 17.1 | 365 | 2.95 |
| professional_services | 10000 | 0.02 | 1,302 | 32.4 | 0.73 | 0.12 | 26.7 | 234 | 2.24 |
| professional_services | 50000 | 0.02 | 5,018 | 8.41 | 0.346 | 0.12 | 97 | 64.4 | 1.06 |
| subscription | 0 | 0.1 | 255 | 30.1 | 0.691 | 0.08 | 26 | 379 | 3.21 |
| subscription | 100 | 0.1 | 374 | 20.6 | 0.559 | 0.08 | 38.1 | 259 | 2.49 |
| subscription | 500 | 0.1 | 583 | 13.2 | 0.438 | 0.08 | 59.4 | 166 | 1.89 |
| subscription | 1000 | 0.1 | 861 | 8.93 | 0.355 | 0.08 | 87.7 | 112 | 1.49 |
| subscription | 5000 | 0.1 | 3,169 | 2.42 | 0.179 | 0.08 | 322 | 30.5 | 0.698 |
| subscription | 10000 | 0.1 | 5,994 | 1.28 | 0.129 | 0.08 | 608 | 16.2 | 0.491 |
| subscription | 50000 | 0.1 | 29,390 | 0.261 | 0.0573 | 0.08 | 2,911 | 3.38 | 0.213 |
| research_publication | 0 | 0.25 | 323 | 7.74 | 0.326 | 0.002 | 82.4 | 5,226 | 32.4 |
| research_publication | 100 | 0.25 | 461 | 5.43 | 0.272 | 0.002 | 117 | 3,669 | 23.4 |
| research_publication | 500 | 0.25 | 597 | 4.19 | 0.238 | 0.002 | 152 | 2,833 | 18.6 |
| research_publication | 1000 | 0.25 | 777 | 3.22 | 0.207 | 0.002 | 198 | 2,178 | 14.7 |
| research_publication | 5000 | 0.25 | 2,264 | 1.11 | 0.12 | 0.002 | 571 | 754 | 6.04 |
| research_publication | 10000 | 0.25 | 4,065 | 0.615 | 0.0891 | 0.002 | 1,014 | 425 | 3.88 |
| research_publication | 50000 | 0.25 | 18,690 | 0.134 | 0.0413 | 0.002 | 4,250 | 101 | 1.46 |
| open_source | 0 | 0.05 | 583 | 28 | 0.668 | 0 | 30.3 | >36 | >36 |
| open_source | 100 | 0.05 | 816 | 20 | 0.554 | 0 | 42.4 | >36 | >36 |
| open_source | 500 | 0.05 | 911 | 17.9 | 0.521 | 0 | 47.3 | >36 | >36 |
| open_source | 1000 | 0.05 | 1,035 | 15.8 | 0.486 | 0 | 53.7 | >36 | >36 |
| open_source | 5000 | 0.05 | 2,004 | 8.14 | 0.339 | 0 | 104 | >36 | >36 |
| open_source | 10000 | 0.05 | 3,103 | 5.26 | 0.269 | 0 | 161 | >36 | >36 |
| open_source | 50000 | 0.05 | 11,032 | 1.48 | 0.139 | 0 | 567 | >36 | >36 |
| open_core | 0 | 0.05 | 583 | 28 | 0.668 | 0.01 | 30.3 | 2,821 | 17.2 |
| open_core | 100 | 0.05 | 815 | 20 | 0.554 | 0.01 | 42.3 | 2,019 | 13 |
| open_core | 500 | 0.05 | 898 | 18.2 | 0.525 | 0.01 | 46.6 | 1,832 | 12.1 |
| open_core | 1000 | 0.05 | 1,007 | 16.2 | 0.493 | 0.01 | 52.3 | 1,633 | 11 |
| open_core | 5000 | 0.05 | 1,879 | 8.68 | 0.351 | 0.01 | 97.6 | 875 | 6.64 |
| open_core | 10000 | 0.05 | 2,892 | 5.64 | 0.279 | 0.01 | 150 | 569 | 4.76 |
| open_core | 50000 | 0.05 | 10,470 | 1.56 | 0.142 | 0.01 | 539 | 158 | 1.93 |
