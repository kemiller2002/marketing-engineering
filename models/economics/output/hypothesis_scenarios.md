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

| type | cash/mo | visitors/mo (m6) | months to detect +20% (top) | new audience/mo (m6) | months to detect +20% (bottom) |
|---|---|---|---|---|---|
| consumer_app | 0 | 237 | 6.4 | 84.5 | 500 |
| consumer_app | 100 | 349 | 4.35 | 124 | 340 |
| consumer_app | 500 | 559 | 2.71 | 199 | 212 |
| consumer_app | 1000 | 837 | 1.81 | 298 | 141 |
| consumer_app | 5000 | 3,155 | 0.48 | 1,120 | 37.7 |
| consumer_app | 10000 | 5,995 | 0.253 | 2,118 | 19.9 |
| consumer_app | 50000 | 29,558 | 0.0513 | 10,013 | 4.22 |
| consumer_dtc | 0 | 237 | 56.7 | 15 | 128 |
| consumer_dtc | 100 | 347 | 38.7 | 22 | 87.5 |
| consumer_dtc | 500 | 546 | 24.6 | 34.6 | 55.6 |
| consumer_dtc | 1000 | 808 | 16.6 | 51.3 | 37.6 |
| consumer_dtc | 5000 | 2,991 | 4.49 | 190 | 10.1 |
| consumer_dtc | 10000 | 5,666 | 2.37 | 359 | 5.36 |
| consumer_dtc | 50000 | 27,855 | 0.482 | 1,741 | 1.11 |
| b2b_saas | 0 | 446 | 136 | 6.27 | 4,439 |
| b2b_saas | 100 | 621 | 97.8 | 8.72 | 3,192 |
| b2b_saas | 500 | 658 | 92.3 | 9.24 | 3,013 |
| b2b_saas | 1000 | 707 | 85.9 | 9.92 | 2,805 |
| b2b_saas | 5000 | 1,108 | 54.8 | 15.5 | 1,791 |
| b2b_saas | 10000 | 1,590 | 38.2 | 22.3 | 1,250 |
| b2b_saas | 50000 | 5,380 | 11.3 | 74.4 | 374 |
| professional_services | 0 | 223 | 189 | 4.7 | 1,327 |
| professional_services | 100 | 313 | 135 | 6.58 | 948 |
| professional_services | 500 | 352 | 120 | 7.41 | 843 |
| professional_services | 1000 | 403 | 105 | 8.49 | 735 |
| professional_services | 5000 | 816 | 51.7 | 17.1 | 365 |
| professional_services | 10000 | 1,302 | 32.4 | 26.7 | 234 |
| professional_services | 50000 | 5,018 | 8.41 | 97 | 64.4 |
| subscription | 0 | 255 | 30.1 | 26 | 379 |
| subscription | 100 | 374 | 20.6 | 38.1 | 259 |
| subscription | 500 | 583 | 13.2 | 59.4 | 166 |
| subscription | 1000 | 861 | 8.93 | 87.7 | 112 |
| subscription | 5000 | 3,169 | 2.42 | 322 | 30.5 |
| subscription | 10000 | 5,994 | 1.28 | 608 | 16.2 |
| subscription | 50000 | 29,390 | 0.261 | 2,911 | 3.38 |
| research_publication | 0 | 323 | 7.74 | 82.4 | 5,226 |
| research_publication | 100 | 461 | 5.43 | 117 | 3,669 |
| research_publication | 500 | 597 | 4.19 | 152 | 2,833 |
| research_publication | 1000 | 777 | 3.22 | 198 | 2,178 |
| research_publication | 5000 | 2,264 | 1.11 | 571 | 754 |
| research_publication | 10000 | 4,065 | 0.615 | 1,014 | 425 |
| research_publication | 50000 | 18,690 | 0.134 | 4,250 | 101 |
| open_source | 0 | 583 | 28 | 30.3 | >36 |
| open_source | 100 | 816 | 20 | 42.4 | >36 |
| open_source | 500 | 911 | 17.9 | 47.3 | >36 |
| open_source | 1000 | 1,035 | 15.8 | 53.7 | >36 |
| open_source | 5000 | 2,004 | 8.14 | 104 | >36 |
| open_source | 10000 | 3,103 | 5.26 | 161 | >36 |
| open_source | 50000 | 11,032 | 1.48 | 567 | >36 |
| open_core | 0 | 583 | 28 | 30.3 | 2,821 |
| open_core | 100 | 815 | 20 | 42.3 | 2,019 |
| open_core | 500 | 898 | 18.2 | 46.6 | 1,832 |
| open_core | 1000 | 1,007 | 16.2 | 52.3 | 1,633 |
| open_core | 5000 | 1,879 | 8.68 | 97.6 | 875 |
| open_core | 10000 | 2,892 | 5.64 | 150 | 569 |
| open_core | 50000 | 10,470 | 1.56 | 539 | 158 |
