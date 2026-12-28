"""Checks for the pure helpers. Usage: python3 test_helpers.py"""
import math

import numpy as np
import pandas as pd

import coding as c
import regress as r


def test_general_languages_drop_markup_and_shells():
    assert c.general_languages("Python;SQL;HTML/CSS;Go") == ("Python", "Go")
    assert c.general_languages(float("nan")) == ()


def test_effective_families():
    assert c.effective_families(("C#", "ASP.NET")) == 1
    assert c.effective_families(("C#", "Go")) == 2
    assert math.isnan(c.effective_families(("SQL",)))


def test_ols_recovers_a_known_slope_and_its_error():
    rng = np.random.default_rng(7)
    x = pd.DataFrame({"const": 1.0, "x": rng.normal(size=20000)})
    fit = r.ols(2 + 0.5 * x.x + rng.normal(size=20000), x).loc["x"]
    assert abs(fit.b - 0.5) < 0.03 and abs(fit.se - 20000 ** -0.5) < 0.0005


def test_pool_of_equal_estimates_is_that_estimate():
    b, se = r.pool([(0.1, 0.02), (0.1, 0.02)])
    assert math.isclose(b, 0.1) and math.isclose(se, 0.02 / 2 ** 0.5)


if __name__ == "__main__":
    for name, check in list(globals().items()):
        if name.startswith("test_"):
            check()
            print("ok", name)
