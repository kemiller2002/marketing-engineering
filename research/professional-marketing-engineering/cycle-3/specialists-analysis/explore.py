"""Unplanned follow-ups on the Stack Overflow data (see PLAN-ADDENDUM.md). Usage: explore.py <data folder> <output folder>"""
import sys

import pandas as pd

import analyze as a
import coding as c
import regress as r
import survey as s

BACK, FRONT = s.ONE_SIDE


def with_industry(folder, year, tidied):
    raw = pd.read_csv(f"{folder}/survey_{year}.csv", usecols=["Industry"], dtype=str, encoding="utf-8-sig")
    return tidied.join(raw.Industry.rename("industry"))


def language_flags(d, minimum=200):
    ticks = d.languages.str.get_dummies(";").astype(float)
    kept = ticks.loc[:, ticks.sum() >= minimum]
    return kept.rename(columns=lambda name: f"uses {name}")


def label_rows(year, pay, labor):
    against = {"back-end": pay[pay.role.isin([s.FULL_STACK, BACK])], "front-end": pay[pay.role.isin([s.FULL_STACK, FRONT])]}
    flags = language_flags(pay)
    d = pay.join(flags).dropna(subset=["D4"])
    x = r.design(d, ["D4", *flags.columns], (*a.FULL, "industry"))
    return [
        *[row for name, part in against.items() for row in a.rows(a.PAY, "M1", f"against {name}", year, a.fit(part, ["D4"], a.FULL))],
        *a.rows(a.PAY, "M1 + industry", "all", year, a.fit(pay, ["D4"], (*a.FULL, "industry"))),
        *a.rows(a.PAY, "M1 + industry + each language", "all", year, r.ols(d.y, x).loc[["D4"]]),
        *a.rows(a.JOB, "M1", "all", year, a.fit(labor, ["D4"], a.LABOR))]


def control_rows(year, pay, labor):
    terms = ["D1", "wanted_only", *(["chat"] if pay.chat.notna().any() else [])]
    young = labor[labor.code_years < 5]
    return [
        *a.rows(a.PAY, "joint with controls", "all", year, a.fit(pay, terms, a.FULL)),
        *a.rows(a.JOB, "joint with controls", "all", year, a.fit(labor, ["D1", "wanted_only"], a.LABOR)),
        *a.rows(a.JOB, "M1", "under 5", year, a.fit(young, ["wanted_only"], a.LABOR))]


def explore_year(folder, year):
    tidied = s.tidy(s.read(folder, year))
    tidied = with_industry(folder, year, tidied) if year in a.SINGLE_ROLE else tidied
    pay, labor = s.pay_sample(tidied), s.labor_sample(tidied)
    return control_rows(year, pay, labor) + (label_rows(year, pay, labor) if year in a.SINGLE_ROLE else [])


def main(folder, out):
    table = pd.DataFrame([row for year in s.YEARS for row in explore_year(folder, year)])
    table.to_csv(f"{out}/explore-by-year.csv", index=False, float_format="%.4f")
    a.pooled(table).to_csv(f"{out}/explore-pooled.csv", index=False, float_format="%.4f")


if __name__ == "__main__":
    main(*sys.argv[1:3])
