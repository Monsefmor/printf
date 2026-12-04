"""S71 verdicts per prereg.md. usage: python -I analyze.py <out_dir>"""
import sys
import numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
df = pd.read_csv(f"{sys.argv[1]}/candidates.csv")
df["t"] = pd.to_datetime(df.t, utc=True)
df = df.sort_values(["t", "pair"]).reset_index(drop=True)
S = [f"E{i}" for i in range(1, 9)]
rng = np.random.default_rng(71)


def first(x):
    return x.groupby(["pair", "day"], sort=False).head(1)


def boot(x):
    g = x.groupby("day").pips.agg(["sum", "count"])
    s, n = g["sum"].to_numpy(), g["count"].to_numpy()
    idx = rng.integers(0, len(s), (5000, len(s)))
    return np.quantile(s[idx].sum(1) / n[idx].sum(1), 0.0025)


def report(name, x, per, minn):
    lb = boot(x)
    ok = (per > 0).all() and lb > 0 and len(x) >= minn
    print(f"{name}: n={len(x)} trades/day={len(x) / x.day.nunique():.2f} pips/trade={x.pips.mean():+.2f} "
          f"R={x.R.mean():+.3f} win={(x.how == 'target').mean():.1%} | "
          + " ".join(f"{k} {v:+.2f}" for k, v in per.items()) + f" | LB {lb:+.2f} | {'PASS' if ok else 'FAIL'}")


yr = df.t.dt.year
P = np.where(yr <= 2022, "A", "B")
for name, m in [("R1 pullback+H1 back", (df.s4 == -1) & (df.s1 == 1)), ("R2 pullback", df.s4 == -1),
                ("R3 all aligned", (df.s4 == 1) & (df.s1 == 1))]:
    x = first(df[m].assign(P=P[m.to_numpy()]))
    report(name, x, x.groupby("P").pips.mean(), 300)

F = ["s4", "s1"] + [f"f{s}" for s in S] + [f"o{s}" for s in S] + ["nyh", "pcode", "atr", "risk", "ext"]
tr, te = df[df.t < "2024-01-01"], df[df.t >= "2024-01-01"].copy()
mdl = HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, max_depth=3, random_state=71)
mdl.fit(tr[F], tr.pips)
te["pred"] = mdl.predict(te[F])
x = first(te[te.pred > 0])
x = x.assign(P=np.where(x.t.dt.year == 2024, "2024", "2025-26"))
report("ML (test 2024-26)", x, x.groupby("P").pips.mean(), 200)
print("all candidates, test set, no filter: pips/trade", f"{first(te).pips.mean():+.2f}")
