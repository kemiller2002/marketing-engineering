"""Small pure regression helpers: OLS with robust (HC1) errors, and random-effects pooling."""
import numpy as np
import pandas as pd

Z95 = 1.96


def design(frame, numeric, categorical):
    """Intercept, numeric columns, and dummies (missing is its own category; first level dropped)."""
    dummies = [pd.get_dummies(frame[c].fillna("(missing)").astype(str), prefix=c, drop_first=True, dtype=float) for c in categorical]
    return pd.concat([pd.Series(1.0, frame.index, name="const"), frame[list(numeric)].astype(float), *dummies], axis=1)


def ols(y, x):
    """Coefficient and HC1 standard error per column, as a data frame."""
    a, b = x.to_numpy(float), y.to_numpy(float)
    a, order = a[:, a.any(axis=0)], x.columns[a.any(axis=0)]
    bread = np.linalg.pinv(a.T @ a)
    beta = bread @ a.T @ b
    scores = a * (b - a @ beta)[:, None]
    n, k = a.shape
    cov = bread @ (scores.T @ scores) @ bread * n / (n - k)
    return pd.DataFrame({"b": beta, "se": np.sqrt(np.diag(cov)), "n": n}, index=order)


def pool(estimates):
    """DerSimonian-Laird random-effects mean of (b, se) pairs."""
    b, se = (np.array(v, float) for v in zip(*estimates))
    w = se ** -2
    fixed = (w * b).sum() / w.sum()
    q, df = (w * (b - fixed) ** 2).sum(), len(b) - 1
    tau2 = max(0.0, (q - df) / (w.sum() - (w ** 2).sum() / w.sum())) if df else 0.0
    wr = 1 / (se ** 2 + tau2)
    return (wr * b).sum() / wr.sum(), wr.sum() ** -0.5


def interval(b, se):
    return b, b - Z95 * se, b + Z95 * se


def percent(triple):
    """Log points to percent change."""
    return tuple(100 * (np.exp(v) - 1) for v in triple)


def points(triple):
    return tuple(100 * v for v in triple)
