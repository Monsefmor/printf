import sys, numpy as np, pandas as pd
df = pd.read_csv(sys.argv[1], parse_dates=["time"]); df["y"] = df.time.dt.year
df["per"] = np.where(df.y <= 2022, "A", "B")
def boot(sub, q=0.0025, n=5000, seed=77):
    day = sub.time.dt.date; g = sub.groupby(day).r.agg(["sum", "count"]); s, c = g["sum"].to_numpy(), g["count"].to_numpy()
    rng = np.random.default_rng(seed); idx = rng.integers(0, len(s), (n, len(s)))
    return np.quantile(s[idx].sum(1) / c[idx].sum(1), q)
def stat(sub):
    w = (sub.out == "W").sum(); l = (sub.out == "S").sum()
    return dict(n=len(sub), win=round(100 * w / max(w + l, 1), 1), meanR=round(sub.r.mean(), 3))
lines = []
key = ["tf", "school", "filt"]
T = []
for (tf, s, f), g in df.groupby(key):
    row = dict(tf=tf, school=s, filt=f)
    for mode in ("gross", "net"):
        for per in ("A", "B"):
            st = stat(g[(g["mode"] == mode) & (g.per == per)])
            row[f"{mode}_{per}_n"], row[f"{mode}_{per}_win"], row[f"{mode}_{per}_R"] = st["n"], st["win"], st["meanR"]
    T.append(row)
T = pd.DataFrame(T); pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
lines.append(T.to_string(index=False))
cand = T[(T.school != "RND") & (T.net_A_n >= 150)].sort_values("net_A_R", ascending=False)
sel = cand.iloc[0]; lines.append(f"\nSELECTED on A: {sel.tf} {sel.school} {sel.filt}  A net R {sel.net_A_R}")
b = df[(df.tf == sel.tf) & (df.school == sel.school) & (df.filt == sel.filt) & (df["mode"] == "net") & (df.per == "B")]
m = b.r.mean(); lb = boot(b); m1 = b[b.y <= 2024].r.mean(); m2 = b[b.y >= 2025].r.mean()
ok = (m > 0) and (lb > 0) and (m1 > 0) and (m2 > 0) and (len(b) >= 150)
lines.append(f"B: n {len(b)} meanR {m:+.3f} LB {lb:+.3f} 2023-24 {m1:+.3f} 2025-26 {m2:+.3f} win {stat(b)['win']}%")
lines.append("by pair: " + ", ".join(f"{p} {x.r.mean():+.2f}({len(x)})" for p, x in b.groupby("pair")))
lines.append("by year: " + ", ".join(f"{y} {x.r.mean():+.2f}({len(x)})" for y, x in b.groupby("y")))
lines.append("VERDICT: " + ("PASS" if ok else "FAIL"))
print("\n".join(lines))
