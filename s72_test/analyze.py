import sys
import numpy as np, pandas as pd
df = pd.read_csv(f"{sys.argv[1]}/candidates.csv"); df["t"] = pd.to_datetime(df.t, utc=True)
df = df.sort_values(["t", "pair"]).reset_index(drop=True)
rng = np.random.default_rng(72)
P = np.where(df.t.dt.year <= 2022, "A", "B")
for name, m in [("V1 D1+H4", df.s4 == 1), ("V2 R5", (df.s4 == 1) & (df.s1 == -1))]:
    x = df[m].assign(P=P[m.to_numpy()]).groupby(["pair", "day"], sort=False).head(1)
    g = x.groupby("day").pips.agg(["sum", "count"]); s, n = g["sum"].to_numpy(), g["count"].to_numpy()
    idx = rng.integers(0, len(s), (5000, len(s))); lb = np.quantile(s[idx].sum(1) / n[idx].sum(1), 0.0025)
    per = x.groupby("P").pips.mean(); ok = (per > 0).all() and lb > 0 and len(x) >= 300
    print(f"{name}: n={len(x)} pips/trade={x.pips.mean():+.2f} R={x.R.mean():+.3f} win={(x.how=='target').mean():.1%} "
          f"stop={(x.how=='stop').mean():.1%} | A {per.get('A',0):+.2f} B {per.get('B',0):+.2f} | LB {lb:+.2f} | {'PASS' if ok else 'FAIL'}")
    print("   by pair:", x.groupby("pair").pips.agg(["count","mean"]).round(2).to_dict("index"))
