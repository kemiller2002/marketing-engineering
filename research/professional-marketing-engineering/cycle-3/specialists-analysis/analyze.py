"""Run the planned models. Usage: python3 analyze.py <folder with survey_YYYY.csv> <output folder>"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

import coding as c
import regress as r
import survey as s

BASE = ("country", "exp_bin")
FULL = (*BASE, "age", "education", "size", "remote", "manager")
LABOR = ("country", "code_bin", "age", "education")
CORE = ("D1", "D2")
SINGLE_ROLE = (2023, 2024, 2025, 2026)
PAY, JOB = "pay, %", "unemployed, points"


def fit(frame, terms, controls, scale=True):
    """Estimates for the named terms, scaled to SD 1 unless they are 0/1 labels."""
    d = frame.dropna(subset=list(terms))
    d = d.assign(**{t: c.zscore(d[t]) for t in terms if scale and d[t].nunique() > 2})
    used = [k for k in controls if d[k].notna().any() and d[k].nunique() > 1]
    return r.ols(d.y, r.design(d, terms, used)).loc[list(terms)]


def row(outcome, model, group, year, term, b, se, n):
    lo_hi = (r.percent if outcome == PAY else r.points)(r.interval(b, se))
    return dict(outcome=outcome, model=model, group=group, year=year, term=term, n=n, b=b, se=se,
                effect=lo_hi[0], low=lo_hi[1], high=lo_hi[2])


def rows(outcome, model, group, year, estimates):
    return [row(outcome, model, group, year, term, e.b, e.se, int(e.n)) for term, e in estimates.iterrows()]


def shape(frame, controls):
    """Language-count groups against people with exactly one language."""
    d = frame[frame.language_count > 0]
    groups = [g for g in c.language_group(d.language_count).unique() if g not in ("1", "nan")]
    flags = d.assign(**{f"{g} languages": (c.language_group(d.language_count) == g).astype(float) for g in groups})
    return fit(flags, [f"{g} languages" for g in sorted(groups)], controls, scale=False)


def pay_rows(year, d):
    one = [t for t in ("D1", "D2", "D1_all", "chat", "wanted_only", "D4") if d[t].notna().any()
           and (t != "D4" or year in SINGLE_ROLE)]
    roles = {2021: ["D3"], 2022: ["D3"], 2026: ["D3_functions"]}.get(year, [])
    bands = {name: d[(d.exp >= lo) & (d.exp < hi)] for name, (lo, hi) in c.BANDS.items()}
    places = {"United States": d[d.country.str.startswith("United States")], "elsewhere": d[~d.country.str.startswith("United States")]}
    return [
        *[x for t in one + roles for x in rows(PAY, "M1", "all", year, fit(d, [t], FULL))],
        *[x for t in CORE for x in rows(PAY, "M0", "all", year, fit(d, [t], BASE))],
        *[x for t in CORE if year in SINGLE_ROLE for x in rows(PAY, "M2", "all", year, fit(d, [t], (*FULL, "role")))],
        *rows(PAY, "D5: joint", "all", year, fit(d, ["D2", "D1", "volume"], FULL)),
        *[x for t in one if t in (*CORE, "D4") for name, part in {**bands, **places}.items()
          for x in rows(PAY, "M1", name, year, fit(part, [t], FULL))],
        *rows(PAY, "shape", "all", year, shape(d, FULL))]


def labor_rows(year, d):
    bands = {name: d[(d.code_years >= lo) & (d.code_years < hi)] for name, (lo, hi) in c.BANDS.items()}
    terms = [t for t in (*CORE, "wanted_only")]
    return [
        *[x for t in terms for x in rows(JOB, "M1", "all", year, fit(d, [t], LABOR))],
        *rows(JOB, "D5: joint", "all", year, fit(d, ["D2", "D1", "volume"], LABOR)),
        *[x for t in CORE for name, part in bands.items() for x in rows(JOB, "M1", name, year, fit(part, [t], LABOR))],
        *rows(JOB, "shape", "all", year, shape(d, LABOR))]


def disclosure_rows(year, tidied):
    d = tidied[(tidied.status == "employee") & tidied.exp.notna()]
    d = d.assign(y=d.pay.notna().astype(float), country=c.pool_small(d.country))
    return [x for t in CORE for x in rows("reports pay, points", "M1", "all", year, fit(d, [t], FULL))]


def pooled(table):
    keys = ["outcome", "model", "group", "term"]
    def one(key, part):
        b, se = r.pool(list(zip(part.b, part.se)))
        same = np.sign(part.b) == np.sign(b)
        clear = same & (part.low * part.high > 0)
        return {**row(*key[:3], "pooled", key[3], b, se, int(part.n.sum())),
                "years": len(part), "same_sign": int(same.sum()), "clear": int(clear.sum())}
    return pd.DataFrame([one(key, part) for key, part in table.groupby(keys)])


def describe(year, tidied, pay, labor):
    return dict(year=year, tidy=len(tidied), pay_n=len(pay), labor_n=len(labor), unemployed=int(labor.y.sum()),
                unemployed_pct=100 * labor.y.mean(), languages=pay.language_count.mean(),
                languages_median=pay.language_count.median(), families=pay.D2.mean(), corr_D1_D2=pay[list(CORE)].corr().iloc[0, 1],
                corr_D1_chat=pay[["D1", "chat"]].corr().iloc[0, 1], sd_languages=pay.language_count.std())


def analyze_year(folder, year):
    tidied = s.tidy(s.read(folder, year))
    pay, labor = s.pay_sample(tidied), s.labor_sample(tidied)
    return describe(year, tidied, pay, labor), pay_rows(year, pay) + labor_rows(year, labor) + disclosure_rows(year, tidied)


def main(folder, out):
    results = [analyze_year(folder, year) for year in s.YEARS]
    table = pd.DataFrame([x for _, part in results for x in part])
    Path(out).mkdir(exist_ok=True)
    pd.DataFrame([d for d, _ in results]).to_csv(f"{out}/samples.csv", index=False, float_format="%.3f")
    table.to_csv(f"{out}/by-year.csv", index=False, float_format="%.4f")
    pooled(table).to_csv(f"{out}/pooled.csv", index=False, float_format="%.4f")


if __name__ == "__main__":
    main(*sys.argv[1:3])
