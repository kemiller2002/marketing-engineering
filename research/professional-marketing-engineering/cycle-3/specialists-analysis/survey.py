"""Read one Stack Overflow survey year and return a tidy frame with the same columns for every year."""
import numpy as np
import pandas as pd

import coding as c

YEARS = (2021, 2022, 2023, 2024, 2025, 2026)
COMMON = dict(main="MainBranch", exp="YearsCodePro", code_years="YearsCode", education="EdLevel", role="DevType",
              languages="LanguageHaveWorkedWith", wanted="LanguageWantToWorkWith", frameworks="WebframeHaveWorkedWith",
              databases="DatabaseHaveWorkedWith", platforms="PlatformHaveWorkedWith", chat="OfficeStackSyncHaveWorkedWith",
              remote="RemoteWork", manager="ICorPM", functions=None, extra=None)
OVERRIDES = {
    2021: dict(chat=None, remote=None, manager=None),
    2025: dict(exp="WorkExp", chat="CommPlatformHaveWorkedWith", extra="EmploymentAddl"),
    2026: dict(main="CodeMain", exp="WorkExp", education="Education", role="Role", remote="WorkSetting",
               languages="LanguagesHaveWorkedWith", wanted="LanguagesWantToWorkWith", frameworks="WebFrameworkHaveWorkedWith",
               databases="DatabasesHaveWorkedWith", platforms="CloudPlatHaveWorkedWith", chat="CommPlatHaveWorkedWith",
               functions="RoleFunctions", extra="EmploymentAddl"),
}
SHARED = dict(country="Country", age="Age", employment="Employment", size="OrgSize", pay="ConvertedCompYearly")
EMPLOYED = frozenset({"Employed full-time", "Employed, full-time", "Employed"})
UNEMPLOYED = frozenset({"Not employed, but looking for work", "Not employed"})
PROFESSIONAL = frozenset({"I am a developer by profession", "I create code as a primary part of my job"})
USED_ONCE = ["wanted", "frameworks", "databases", "platforms", "chat", "extra", "functions"]
FULL_STACK, ONE_SIDE = "Developer, full-stack", ("Developer, back-end", "Developer, front-end")


def read(folder, year):
    names = {**COMMON, **OVERRIDES.get(year, {}), **SHARED}
    wanted = {column: name for name, column in names.items() if column}
    raw = pd.read_csv(f"{folder}/survey_{year}.csv", usecols=list(wanted), dtype=str, encoding="utf-8-sig")
    return raw.rename(columns=wanted).reindex(columns=list(names))


def breadth(raw):
    """Breadth measures and negative controls, before scaling. Missing languages mean missing breadth."""
    general = raw.languages.map(c.general_languages)
    count = general.map(len)
    stack = raw.languages.map(c.options) + raw.frameworks.map(c.options)
    wanted_only = raw.apply(lambda r: len(set(c.general_languages(r.wanted)) - set(c.general_languages(r.languages))), axis=1)
    volume = stack.map(len) + raw.databases.map(c.options).map(len) + raw.platforms.map(c.options).map(len)
    log_count = lambda s: np.log1p(s.map(c.options).map(len)).where(s.notna())
    return pd.DataFrame({
        "language_count": count,
        "D1": np.log1p(count),
        "D1_all": np.log1p(raw.languages.map(c.options).map(len)),
        "D2": stack.map(c.effective_families),
        "D3": log_count(raw.role),
        "D3_functions": log_count(raw.functions),
        "D4": np.where(raw.role == FULL_STACK, 1.0, np.where(raw.role.isin(ONE_SIDE), 0.0, np.nan)),
        "volume": np.log1p(volume),
        "wanted_only": np.log1p(wanted_only),
        "chat": log_count(raw.chat)}, index=raw.index)


def tidy(raw):
    """Professional developers who are employees or not employed, are not full-time students, and answered languages."""
    student = raw.extra.fillna("").str.contains("full-time", regex=False)
    status = np.where(raw.employment.isin(EMPLOYED), "employee", np.where(raw.employment.isin(UNEMPLOYED), "unemployed", None))
    keep = raw.main.isin(PROFESSIONAL) & pd.notna(status) & ~student & raw.languages.notna()
    return (raw.assign(status=status, exp=c.years(raw.exp), code_years=c.years(raw.code_years), pay=pd.to_numeric(raw.pay))
            .loc[keep].pipe(lambda d: d.drop(columns=USED_ONCE).join(breadth(d)))
            .assign(exp_bin=lambda d: c.year_bins(d.exp), code_bin=lambda d: c.year_bins(d.code_years)))


def pay_sample(tidied, floor=1000, ratio=10):
    d = tidied[(tidied.status == "employee") & (tidied.pay >= floor) & tidied.exp.notna()]
    middle = d.groupby("country").pay.transform("median")
    d = d[d.pay.between(middle / ratio, middle * ratio)]
    return d.assign(y=np.log(d.pay), country=c.pool_small(d.country))


def labor_sample(tidied):
    d = tidied[tidied.code_years.notna() & ~tidied.age.fillna("").str.startswith("65")]
    return d.assign(y=(d.status == "unemployed").astype(float), country=c.pool_small(d.country))
