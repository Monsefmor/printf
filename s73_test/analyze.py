import sys, numpy as np, pandas as pd
df = pd.read_csv(f"{sys.argv[1]}/rows.csv"); rng = np.random.default_rng(73)
df["P"] = np.where(pd.to_datetime(df.day).dt.year <= 2022, "A", "B")
sets = [("B0 D1", (df.rule == "B0")), ("B1 D1+H4", (df.rule == "B0") & (df.h4 == 1)), ("C0 opposite", df.rule == "C0")]
for name, m in sets:
    for tn in ("T20", "T30", "TT"):
        x = df[m & (df.tgt == tn)]
        g = x.groupby("day").net.agg(["sum", "count"]); s, n = g["sum"].to_numpy(), g["count"].to_numpy()
        idx = rng.integers(0, len(s), (5000, len(s))); lb = np.quantile(s[idx].sum(1) / n[idx].sum(1), 0.0025)
        per = x.groupby("P").net.mean(); ok = (per > 0).all() and lb > 0 and len(x) >= 300
        print(f"{name:12s} {tn}: n={len(x)} gross={x.gross.mean():+.2f} net={x.net.mean():+.2f} "
              f"win={(x.how=='target').mean():.0%} stop={(x.how=='stop').mean():.0%} | A {per['A']:+.2f} B {per['B']:+.2f} | LB {lb:+.2f} | {'PASS' if ok else 'FAIL'}")
