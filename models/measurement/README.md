# Measurement helpers (workstream CM)

Pure-function planning tools for small-sample marketing experiments. Standard library
+ numpy; every stochastic routine takes an explicit seed. **All outputs are model
outputs** (AGENTS.md §1.5) — planning aids, never evidence of real-world effects.

| File | Purpose |
|---|---|
| `measurement.py` | Functions (below) |
| `scenarios.py` | Deterministic planning numbers used in `experiments/EX-ME-2026-0NN` (hypothetical inputs) |
| `scenarios_output.txt` | Output of `python3 models/measurement/scenarios.py` |
| `test_measurement.py` | Self-checks (`python3 models/measurement/test_measurement.py`) |

## Functions

| Function | What it does | Source |
|---|---|---|
| `n_per_arm_proportions`, `mde_proportions`, `power_proportions` | Two-proportion sample size / MDE / power (normal approx.) | textbook |
| `n_per_arm_means`, `mde_means` | Same for means | textbook |
| `one_sample_proportion_n` | n vs a fixed proportion (blinded preference, prediction accuracy) | textbook |
| `poisson_rate_ratio_detectable` | Detectable rate ratio for count time series | textbook |
| `design_effect` | Cluster inflation 1 + (m−1)·ICC | textbook |
| `obrien_fleming_spend`, `pocock_spend`, `spending_schedule`, `obf_boundaries_mc` | Lan-DeMets alpha spending and boundaries | SRC-CM-015 |
| `msprt_normal_lr`, `always_valid_pvalues`, `two_sample_msprt_inputs` | Normal-mixture mSPRT and always-valid p-values (closed form checked against quadrature) | SRC-CM-008 |
| `peeking_false_positive_rate` | Simulated Type I inflation from repeated looks | — |
| `beta_posterior`, `prob_b_beats_a`, `normal_update` | Bayesian updating and decision quantities (P(better), expected loss) | — |
| `empirical_bayes_shrink` | DerSimonian-Laird partial pooling across experiments | — |
| `type_s_m` | Gelman-Carlin retrodesign (power, Type S, exaggeration) | SRC-CM-017 |
| `test_and_roll_n` | Feit-Berman profit-maximizing per-arm n | SRC-CM-009 |
| `evpi_normal`, `evsi_normal` | Value of (perfect / sample) information for adopt-vs-reject | — |

## Key scenario outputs (hypothetical inputs)

- Peeking at 5 looks → false-positive rate ≈ 0.139; 20 looks ≈ 0.248 (EV-CM-009).
- OBF-type 4-look boundaries |Z| ≈ 3.92, 2.78, 2.30, 2.04 (EV-CM-027).
- 1pp true lift on 5% base, 1,000/arm: power ≈ 0.18, exaggeration ≈ 2.4× (EV-CM-010).
- 5,000-list holdout: 80/20 MDE ≈ +1.39pp; Test & Roll n ≈ 583/arm; EVPI ≈ $2.5k/yr (EV-CM-024).
- $150/creative: CTR MDE ≈ 0.37pp vs landing-conversion MDE ≈ 11.2pp (EV-CM-025).

## Limitations

Normal approximations are poor for very small counts (< 10 events per arm) — use exact
or Bayesian beta-binomial methods there. `obf_boundaries_mc` beyond the first look is
Monte Carlo (seeded). The mSPRT two-sample reduction uses a plug-in variance.
