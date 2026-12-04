import sys, numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
df = pd.read_csv(f"{sys.argv[1]}/data.csv.gz"); df["yr"] = pd.to_datetime(df.day).dt.year
df["t"] = pd.to_datetime(df.t, utc=True); df = df.sort_values(["t", "pair", "d"]).reset_index(drop=True)
df["y"] = (df.lab == "win").astype(int)
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
X = [c for c in df.columns if c not in ("pair", "t", "day", "d", "lab", "pips", "yr", "y")]
def wr(x): x = x[x.lab != "time"]; return (x.lab == "win").mean() if len(x) else np.nan
print(f"rows {len(df)}; base rate win/(win+loss) {wr(df):.3f}; time share {(df.lab=='time').mean():.1%}")
print("schools alone in the D1 direction (d1_s20>0), first per pair-day: ")
for s in ["E1","E2","E3","E4","E5","E6","E7","E8"]:
    x = df[(df[f"f{s}"] == 1) & (df.d1_s20 > 0)].groupby(["pair", "day"]).head(1)
    print(f"  {s}: n={len(x)} win={wr(x):.3f} gross={x.pips.mean():+.2f}")
def model(): return HistGradientBoostingClassifier(max_depth=4, learning_rate=0.05, max_iter=300, min_samples_leaf=300,
                                                   l2_regularization=1.0, random_state=76)
def select(test, p, t):
    x = test.assign(p=p); x = x[x.p >= t]; return x.groupby(["pair", "day"]).head(1)
tr, va = df[(df.yr <= 2021) & (df.lab != "time")], df[df.yr == 2022]
m = model().fit(tr[X], tr.y); pv = m.predict_proba(va[X])[:, 1]
best, bw = None, -1
for t in np.round(np.arange(0.52, 0.701, 0.02), 2):
    s = select(va, pv, t)
    print(f"  validate 2022 t={t:.2f}: n={len(s)} win={wr(s):.3f} gross={s.pips.mean() if len(s) else float('nan'):+.2f}")
    if len(s) >= 150 and wr(s) > bw: best, bw = t, wr(s)
print("chosen t:", best)
tr, te = df[(df.yr <= 2022) & (df.lab != "time")], df[df.yr >= 2023]
m = model().fit(tr[X], tr.y); s = select(te, m.predict_proba(te[X])[:, 1], best)
g = s.groupby("day").pips.agg(["sum", "count"]); a, n = g["sum"].to_numpy(), g["count"].to_numpy()
rng = np.random.default_rng(76); idx = rng.integers(0, len(a), (5000, len(a))); lb = np.quantile(a[idx].sum(1) / n[idx].sum(1), 0.0025)
w, w1, w2 = wr(s), wr(s[s.yr <= 2024]), wr(s[s.yr >= 2025])
ok = w >= 0.55 and lb > 0 and w1 >= 0.53 and w2 >= 0.53 and len(s) >= 300
print(f"TEST 2023-26: n={len(s)} win={w:.3f} (2023-24 {w1:.3f}, 2025-26 {w2:.3f}) gross={s.pips.mean():+.2f} LB={lb:+.2f} "
      f"time={(s.lab=='time').mean():.1%} -> {'PASS' if ok else 'FAIL'}")
print(f"  info: net after spread {(s.pips - s.pair.map(SPREAD)).mean():+.2f}; base rate in test {wr(te):.3f}")
print("  by pair:", {p: (len(x), round(wr(x), 3)) for p, x in s.groupby("pair")})
print("  by year:", {y: (len(x), round(wr(x), 3)) for y, x in s.groupby("yr")})
from sklearn.inspection import permutation_importance
sub = te[te.lab != "time"].sample(40000, random_state=76)
pi = permutation_importance(m, sub[X], sub.y, n_repeats=3, random_state=76, scoring="roc_auc")
print("  top features:", pd.Series(pi.importances_mean, X).sort_values(ascending=False).head(10).round(4).to_dict())
from sklearn.metrics import roc_auc_score
print(f"  AUC test {roc_auc_score(te[te.lab != "time"].y, m.predict_proba(te[te.lab != "time"][X])[:, 1]):.3f}")
