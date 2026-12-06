"""Self-checks for the EC economics model (run: python3 models/economics/test_model.py)."""
from __future__ import annotations

import math
import sys
import unittest
from pathlib import Path

import numpy as np
import yaml

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True  # keep the repository free of __pycache__
sys.path.insert(0, str(HERE))

from analyses import draws, run_metrics  # noqa: E402
from econ_model import Scenario, base_params, config_from_dict, simulate, with_overrides  # noqa: E402
from power import detectable_lift, months_to_evidence, n_per_arm, simulated_power  # noqa: E402

CFG = config_from_dict(yaml.safe_load((HERE / "parameters.yaml").read_text(encoding="utf-8")))


class PowerTests(unittest.TestCase):
    def test_closed_form_matches_simulation(self):
        rng = np.random.default_rng(7)
        for p1, mde in ((0.02, 0.2), (0.10, 0.1), (0.30, 0.15)):
            n = int(n_per_arm(p1, mde))
            self.assertAlmostEqual(simulated_power(p1, mde, n, rng), 0.80, delta=0.02)

    def test_months_and_inverse(self):
        self.assertTrue(math.isinf(months_to_evidence(0.02, 0, 0.2)))
        lift = detectable_lift(0.05, 1000, 6)
        self.assertLessEqual(n_per_arm(0.05, lift), 3000)


class ModelTests(unittest.TestCase):
    def test_deterministic_and_seeded(self):
        a, b = draws(CFG), draws(CFG)
        k = "b2b_saas"
        self.assertTrue(np.array_equal(run_metrics(CFG, a[k], 1000)["net_economic"],
                                       run_metrics(CFG, b[k], 1000)["net_economic"]))

    def test_inputs_not_mutated(self):
        p = base_params(CFG.types["consumer_app"])
        before = dict(p)
        simulate(p, 1000, 150, 36)
        self.assertEqual(before, dict(p))

    def test_zero_cash_tier_spends_no_cash(self):
        tr = simulate(base_params(CFG.types["research_publication"]), 0, 0, 36)
        self.assertEqual(float(tr.cash.sum()), 0.0)
        self.assertEqual(float(tr.ai_cost.sum()), 0.0)

    def test_open_source_has_no_revenue(self):
        m = run_metrics(CFG, base_params(CFG.types["open_source"]), 1000)
        self.assertEqual(float(m["cum_contribution"]), 0.0)

    def test_late_start_spends_nothing_before_launch(self):
        tr = simulate(base_params(CFG.types["subscription"]), 1000, 150, 36, Scenario(marketing_start=7, launch_month=7))
        self.assertEqual(float(tr.cash[:6].sum() + tr.labour[:6].sum()), 0.0)

    def test_more_conversion_never_hurts(self):
        base = base_params(CFG.types["b2b_saas"])
        lo = run_metrics(CFG, with_overrides(base, new_audience_conversion=0.02), 1000)["cum_contribution"]
        hi = run_metrics(CFG, with_overrides(base, new_audience_conversion=0.04), 1000)["cum_contribution"]
        self.assertGreater(float(hi), float(lo))


if __name__ == "__main__":
    unittest.main()
