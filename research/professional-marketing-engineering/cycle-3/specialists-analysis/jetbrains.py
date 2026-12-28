"""Independent sample: JetBrains 2023 to 2025. Usage: jetbrains.py <2023 csv> <2024 csv> <2025 csv> <output folder>"""
import sys

import numpy as np
import pandas as pd

import analyze as a
import coding as c

NOT_GENERAL = ("HTML / CSS", "SQL", "Shell scripting", "GraphQL", "Other", "I don't use", "Platform")
RENAME = {"HTML / CSS": "HTML/CSS", "Visual Basic": "Visual Basic (.Net)", "Clojure / ClojureScript": "Clojure", "CoffeeScript": "JavaScript"}
CONTROLS = ("country", "code_yrs", "age_range", "edu_level", "company_size", "position_level")
KEEP = frozenset({*CONTROLS, "employment_status", "salary_group", "job_layoffs_personal"})
TOP_PAID, LOST_JOB = "top-paid, points", "lost job when employer cut, points"


def is_general(language):
    return not language.startswith(NOT_GENERAL)


def read(path):
    raw = pd.read_csv(path, usecols=lambda k: k in KEEP or k.startswith(("proglang::", "job_role::")), dtype=str)
    ticks = lambda prefix: raw.loc[:, raw.columns.str.startswith(prefix)].notna().rename(columns=lambda k: k.split("::")[1])
    languages, roles = ticks("proglang::"), ticks("job_role::")
    general = languages.loc[:, [k for k in languages if is_general(k)]]
    names = np.array([RENAME.get(k, k) for k in languages])
    keep = [k for k in raw if k in KEEP]
    return raw[keep].assign(
        answered=languages.any(axis=1), country=c.pool_small(raw.country),
        D1=np.log1p(general.sum(axis=1)), D2=[c.effective_families(names[row]) for row in languages.to_numpy()],
        D3=np.log1p(roles.sum(axis=1)).where(roles.any(axis=1))).query("answered")


def employed(d):
    return d.employment_status.str.contains("^(?:Fully|Partially) employed|^Employed", na=False)


def out_of_work(d):
    """2025 has one mixed category that also holds people who retired or are on leave."""
    return d.employment_status.str.contains("^Currently unemployed|^Not currently employed", na=False)


def block(outcome, model, year, d, terms, controls):
    known = [k for k in controls if k in d]
    return [x for t in terms for x in a.rows(outcome, model, "all", year, a.fit(d, [t], known))]


def pay_rows(d):
    d = d[employed(d) & d.salary_group.notna()].assign(y=lambda x: (x.salary_group == "Top-paid").astype(float))
    return [*block(TOP_PAID, "without position level", 2023, d, ("D1", "D2", "D3"), CONTROLS[:-1]),
            *block(TOP_PAID, "with position level", 2023, d, ("D1", "D2", "D3"), CONTROLS)]


def layoff_rows(d):
    d = d[d.job_layoffs_personal.notna()].assign(y=lambda x: (x.job_layoffs_personal == "Yes, I lost my job").astype(float))
    return block(LOST_JOB, "M1", 2024, d, ("D1", "D2"), ("country", "code_yrs", "age_range"))


def unemployment_rows(year, d):
    d = d.assign(y=out_of_work(d).astype(float))[(employed(d) | out_of_work(d)) & ~d.age_range.str.startswith("60")]
    print(year, "unemployed", int(d.y.sum()), "of", len(d))
    return block(a.JOB, "M1", year, d, ("D1", "D2"), ("country", "code_yrs", "age_range"))


def main(path23, path24, path25, out):
    d23, d24, d25 = map(read, (path23, path24, path25))
    rows = pay_rows(d23) + layoff_rows(d24) + unemployment_rows(2024, d24) + unemployment_rows(2025, d25)
    pd.DataFrame(rows).to_csv(f"{out}/jetbrains.csv", index=False, float_format="%.4f")


if __name__ == "__main__":
    main(*sys.argv[1:5])
