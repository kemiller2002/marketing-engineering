# Distribution valuation model: example output (MODEL OUTPUT, hypothetical parameters)

Horizon 36 periods (months), discount rate 1.00%/period.

## At moderate commercial intensity (c = 0.5)

| Asset | Commercial intensity c | PV (risk-adjusted) | PV ignoring platform risk | Audience at T |
|---|---|---|---|---|
| owned email list (hypothetical) | 0.50 | 42,304 | 42,497 | 8,243 |
| platform follower account (hypothetical) | 0.50 | -12,293 | -5,416 | 48,015 |
| search content library (hypothetical) | 0.50 | -7,211 | -6,051 | 2,435 |

## At PV-maximizing commercial intensity (grid 0..1 step 0.05)

| Asset | Commercial intensity c | PV (risk-adjusted) | PV ignoring platform risk | Audience at T |
|---|---|---|---|---|
| owned email list (hypothetical) | 0.75 | 49,259 | 49,442 | 5,179 |
| platform follower account (hypothetical) | 0.80 | -10,193 | -3,866 | 33,950 |
| search content library (hypothetical) | 1.00 | 13,049 | 14,783 | 1,840 |

## At maximum commercial intensity (c = 1.0)

| Asset | Commercial intensity c | PV (risk-adjusted) | PV ignoring platform risk | Audience at T |
|---|---|---|---|---|
| owned email list (hypothetical) | 1.00 | 45,389 | 45,544 | 3,194 |
| platform follower account (hypothetical) | 1.00 | -10,674 | -5,026 | 25,552 |
| search content library (hypothetical) | 1.00 | 13,049 | 14,783 | 1,840 |

## Commercialization curve: first asset

| c | PV | Audience at T |
|---|---|---|
| 0.00 | -24,211 | 12,887 |
| 0.25 | 17,480 | 11,457 |
| 0.50 | 42,304 | 8,243 |
| 0.75 | 49,259 | 5,179 |
| 1.00 | 45,389 | 3,194 |

PV-maximizing c for the first asset over a 120-period horizon: 0.65 (vs 0.75 over 36).

## Platform-hazard sweep: second asset (c = 0.5)

| platform hazard h (regulatory hazard held at 0.003) | survival at T | PV |
|---|---|---|
| 0.000 | 0.90 | -7,252 |
| 0.005 | 0.75 | -9,963 |
| 0.010 | 0.62 | -12,293 |
| 0.020 | 0.43 | -16,028 |
| 0.040 | 0.21 | -20,892 |

## Transfer ceilings (max(PV, 0) at best intensity x transfer fit)

- owned email list (hypothetical): adjacent product, same consent <= 29,556, unrelated product <= 4,926
- platform follower account (hypothetical): adjacent product, same consent <= 0, unrelated product <= 0
- search content library (hypothetical): adjacent product, same consent <= 3,915, unrelated product <= 261

