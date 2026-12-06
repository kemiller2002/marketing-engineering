# Distribution valuation model

Pure-Python (stdlib only), deterministic, functional implementation of the framework in
[`research/distribution-engineering/valuation-framework.md`](../../research/distribution-engineering/valuation-framework.md).

**Everything this module produces is model output, not evidence of real-world value.**
Example parameters are hypothetical and chosen to illustrate mechanisms.

## Run

```
python3 models/distribution/valuation.py            # prints the example report
python3 models/distribution/valuation.py > models/distribution/example_output.md
```

No randomness, no I/O besides printing; repeated runs produce identical output.

## API

| Function | Purpose |
|---|---|
| `Asset(...)` | Frozen dataclass of parameters (see module docstring for symbols) |
| `value(asset, intensity, horizon=36, rate=0.01)` | Risk-adjusted PV with terminal replacement-cost credit; per-period breakdown |
| `best_intensity(asset, grid, ...)` | Grid search for PV-maximizing commercial intensity |
| `intensity_curve`, `hazard_sweep` | Sensitivity helpers |
| `transfer_values(asset, valuation)` | Upper-bound PV if pointed at other products (relevance x consent scope) |
| `score(scores, weights)` | 11-dimension scorecard, 1-5 per dimension, 5 = better for owner |

## Known limitations

- Single-asset model; no interaction between assets (e.g. a social account feeding an email
  list). Model that as additions `A` funded by another asset's reach.
- Hazard is constant per period; real platform risk is clustered and correlated across assets
  on the same platform.
- Fatigue form `u0 + phi*c^2` is assumed; estimate `phi` with long-horizon randomized tests
  (short tests understate it; see EV-DE-010).
- Transfer values ignore cross-product fatigue and brand dilution, so they are ceilings.

## Evidence link

The mechanism-level outputs are recorded as EV-DE-020 (kind `model-output`, confidence low).
