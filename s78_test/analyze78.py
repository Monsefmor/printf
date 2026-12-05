import sys, numpy as np, pandas as pd
df = pd.read_csv(sys.argv[1], parse_dates=["time"]); df["y"] = df.time.dt.year
df["per"] = np.where(df.y <= 2022, "A", "B")
def boot(sub, q=0.0025, n=5000, seed=78):
    g = sub.groupby(sub.time.dt.date).r.agg(["sum", "count"]); s, c = g["sum"].to_numpy(), g["count"].to_numpy()
    idx = np.random.default_rng(seed).integers(0, len(s), (n, len(s))); return np.quantile(s[idx].sum(1) / c[idx].sum(1), q)
T = (df.groupby(["tf", "school", "filt", "mode", "per"]).agg(n=("r", "size"), R=("r", "mean"),
     win=("out", lambda o: round(100 * (o == "W").mean(), 1)), cap=("out", lambda o: round(100 * (o == "T").mean(), 1)))
     .unstack("per"))
T.columns = [f"{a}_{b}" for a, b in T.columns]; T = T.reset_index()
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
print(T.round(3).to_string(index=False))
c = T[(T.school != "RND") & (T["mode"] != "gross") & (T.n_A >= 150)].sort_values("R_A", ascending=False)
sel = c.iloc[0]; print(f"\nSELECTED on A: {sel.tf} {sel.school} {sel.filt} {sel['mode']}  A R {sel.R_A:+.3f}")
b = df[(df.tf == sel.tf) & (df.school == sel.school) & (df.filt == sel.filt) & (df["mode"] == sel["mode"]) & (df.per == "B")]
m, lb, m1, m2 = b.r.mean(), boot(b), b[b.y <= 2024].r.mean(), b[b.y >= 2025].r.mean()
print(f"B: n {len(b)} R {m:+.3f} LB {lb:+.3f} 2023-24 {m1:+.3f} 2025-26 {m2:+.3f}")
print("VERDICT:", "PASS" if (m > 0 and lb > 0 and m1 > 0 and m2 > 0 and len(b) >= 150) else "FAIL")
n = df[(df["mode"] != "gross") & (df.school != "RND")].groupby(["tf", "school", "filt", "mode"]).r.mean()
print("best net over ALL years (not a test, info):"); print(n.sort_values().tail(5).round(3))
