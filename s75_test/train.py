import sys, numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
df = pd.read_csv(f"{sys.argv[1]}/data.csv"); df["yr"] = pd.to_datetime(df.day).dt.year
print("pair-days per year:", (df.groupby("yr").size() // 2).to_dict())
Y = ["y_T20", "y_T30", "y_TT"]; X = [c for c in df.columns if c not in Y + ["pair", "day", "yr"]]
def model(): return HistGradientBoostingRegressor(max_depth=3, learning_rate=0.03, max_iter=300,
                                                  min_samples_leaf=200, l2_regularization=1.0, random_state=75)
def trades(test, pred, y):
    t = test.assign(pred=pred, net=test[y]).sort_values("pred", ascending=False)
    t = t.groupby(["pair", "day"]).head(1); return t[t.pred > 0]
best, bv = None, -1e9
for y in Y:
    tr, va = df[df.yr <= 2021], df[df.yr == 2022]
    m = model().fit(tr[X], tr[y]); t = trades(va, m.predict(va[X]), y)
    v = t.net.mean() if len(t) >= 100 else -1e9
    print(f"validate 2022 {y}: n={len(t)} net={t.net.mean():+.2f}")
    if v > bv: best, bv = y, v
print("chosen exit:", best)
tr, te = df[df.yr <= 2022], df[df.yr >= 2023]
m = model().fit(tr[X], tr[best]); t = trades(te, m.predict(te[X]), best)
g = t.groupby("day").net.agg(["sum", "count"]); s, n = g["sum"].to_numpy(), g["count"].to_numpy()
rng = np.random.default_rng(75); idx = rng.integers(0, len(s), (5000, len(s)))
lb = np.quantile(s[idx].sum(1) / n[idx].sum(1), 0.0025)
h1, h2 = t[t.yr <= 2024].net.mean(), t[t.yr >= 2025].net.mean()
ok = t.net.mean() > 0 and h1 > 0 and h2 > 0 and lb > 0 and len(t) >= 300
print(f"TEST 2023-26 {best}: n={len(t)} net={t.net.mean():+.2f} | 2023-24 {h1:+.2f} | 2025-26 {h2:+.2f} | LB {lb:+.2f} -> {'PASS' if ok else 'FAIL'}")
print("by year:", t.groupby("yr").net.agg(["count", "mean"]).round(2).to_dict("index"))
print("by pair:", t.groupby("pair").net.agg(["count", "mean"]).round(2).to_dict("index"))
allb = te.groupby(["pair", "day"]).head(2)
print(f"reference, every pair-day both directions in test: net {te[best].mean():+.2f}")
from sklearn.inspection import permutation_importance
pi = permutation_importance(m, te[X].iloc[::3], te[best].iloc[::3], n_repeats=3, random_state=75)
imp = pd.Series(pi.importances_mean, X).sort_values(ascending=False)
print("top features on test:", imp.head(10).round(3).to_dict())
