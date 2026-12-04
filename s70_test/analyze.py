"""S70 verdicts from trades.csv, per prereg.md. usage: python -I analyze.py <out_dir>"""
import sys
import numpy as np, pandas as pd

df = pd.read_csv(f"{sys.argv[1]}/trades.csv")
df["t"] = pd.to_datetime(df.t, utc=True)
df["P"] = np.where(df.t.dt.year <= 2019, "P1", np.where(df.t.dt.year <= 2022, "P2", "P3"))
df["day"] = df.t.dt.floor("1D")
rng = np.random.default_rng(70)
for v in ["V0", "V1", "V2", "V3", "V4"]:
    x = df[df["var"] == v]
    per = x.groupby("P").pips.mean()
    daysum = x.groupby("day").pips.agg(["sum", "count"])
    s, n = daysum["sum"].to_numpy(), daysum["count"].to_numpy()
    idx = rng.integers(0, len(s), (5000, len(s)))
    boot = s[idx].sum(1) / n[idx].sum(1)
    lb = np.quantile(boot, 0.01)
    ok = v != "V0" and (per > 0).all() and lb > 0 and len(x) >= 300
    print(f"{v}: n={len(x)} pips/trade={x.pips.mean():+.2f} R={x.R.mean():+.3f} win={(x.how=='target').mean():.1%} "
          f"time-exit={(x.how=='time').mean():.1%} avg stop={x.risk.mean():.1f}p | "
          + " ".join(f"{p} {per.get(p, np.nan):+.2f}" for p in ["P1", "P2", "P3"])
          + f" | 99% LB {lb:+.2f} | {'PASS' if ok else ('REF' if v == 'V0' else 'FAIL')}")
s = df[(df["var"] == "V0") & (df.how == "stop")]
print(f"stop hunt (V0 stop-outs where price later reached the target before 16:30 NY): {s.hunt.mean():.1%} of {len(s)}")
