import sys, numpy as np, pandas as pd
df = pd.read_csv(f"{sys.argv[1]}/rows.csv"); rng = np.random.default_rng(74)
df["P"] = np.where(pd.to_datetime(df.day).dt.year <= 2022, "A", "B")
def lb(x):
    g = x.groupby("day").net.agg(["sum", "count"]); s, n = g["sum"].to_numpy(), g["count"].to_numpy()
    idx = rng.integers(0, len(s), (5000, len(s))); return np.quantile(s[idx].sum(1) / n[idx].sum(1), 0.0025)
A = df[df.P == "A"].groupby("combo").agg(nA=("net", "size"), grossA=("gross", "mean"), netA=("net", "mean"))
B = df[df.P == "B"].groupby("combo").agg(nB=("net", "size"), grossB=("gross", "mean"), netB=("net", "mean"))
t = A.join(B).sort_values("netA", ascending=False)
print("All 30 (ranked on A; B shown for transparency only):"); print(t.round(2).to_string())
best = t[t.nA >= 300].index[0]; xb = df[(df.combo == best) & (df.P == "B")]
L = lb(xb); ok = xb.net.mean() > 0 and L > 0 and len(xb) >= 300
print(f"\nBEST on A: {best} | A net {t.loc[best,'netA']:+.2f} | B: n={len(xb)} gross={xb.gross.mean():+.2f} net={xb.net.mean():+.2f} "
      f"win={(xb.how=='target').mean():.0%} stop={(xb.how=='stop').mean():.0%} LB={L:+.2f} -> {'PASS' if ok else 'FAIL'}")
print("B by pair:", xb.groupby("pair").net.agg(["count", "mean"]).round(2).to_dict("index"))
