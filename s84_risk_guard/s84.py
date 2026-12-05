import sys, numpy as np, pandas as pd
sys.path.insert(0, sys.argv[2]); import h4_breakout as hb
d = pd.read_pickle(sys.argv[1]).sort_values(["time","pc"]).reset_index(drop=True)
idx = {p: hb._load_m15(sys.argv[3], p).index for p in d.pair.unique()}
d["xt"] = [idx[p][x] + pd.Timedelta(minutes=15) for p, x in zip(d.pair, d.x)]
d["day"] = d.entry.dt.date
d = d.groupby(["pair","day"], sort=False).head(1).sort_values("entry")
def run(day_lim, wk_lim):
    keep, free, rem = [], pd.Timestamp("1900", tz="UTC"), []
    closed = []  # (exit time, usd)
    for i, r in d.iterrows():
        if r.entry < free: continue
        dp = sum(u for t, u, dd, w in closed if t <= r.entry and dd == r.day)
        wk = r.entry.isocalendar()[:2]
        wp = sum(u for t, u, dd, w in closed if t <= r.entry and w == wk)
        if (day_lim and dp <= -4) or (wk_lim and wp <= -8): rem.append(i); free = r.entry; continue
        keep.append(i); free = r.xt; closed.append((r.xt, r.usd, r.day, wk))
    return d.loc[keep], d.loc[rem]
def dd(u):
    eq = 200 + u.cumsum(); return (eq.cummax() - eq).max()
base, _ = run(False, False)
for nm, a, b in (("base", 0, 0), ("D", 1, 0), ("W", 0, 1), ("DW", 1, 1)):
    k, rm = run(a, b)
    for per, f in (("A", lambda t: t.entry.dt.year <= 2022), ("B", lambda t: t.entry.dt.year >= 2023)):
        kk, rr = k[f(k)], rm[f(rm)] if len(rm) else rm
        # removed = base trades not in kept
        bb = base[f(base)]; out = bb[~bb.index.isin(kk.index)]
        print(f"{nm:4s} {per} n {len(kk):4d} R {kk.R.mean():+.3f} tot {kk.usd.sum():+7.1f}$ DD {dd(kk.usd):5.1f}$ | base-trades dropped {len(out):3d} their R {out.R.mean() if len(out) else float('nan'):+.3f}")
for per, f in (("A", lambda t: t.entry.dt.year <= 2022), ("B", lambda t: t.entry.dt.year >= 2023)):
    bb = base[f(base)]; g = bb.groupby("day").usd.sum()
    print(per, "days with realized <= -4$:", (g <= -4).sum(), "of", len(g), "| worst day", round(g.min(),2), "| trades/day max", bb.groupby("day").size().max())
# descriptive add-on (not part of the decision): all per-pair trades = rule + learning trades
print("--- per-pair (rule + learning) ---")
for per, f in (("A", lambda t: t.entry.dt.year <= 2022), ("B", lambda t: t.entry.dt.year >= 2023)):
    bb = d[f(d)]; g = bb.groupby("day").usd.sum(); ex = bb[~bb.index.isin(base.index)]
    print(per, "n", len(bb), "R", round(bb.R.mean(),3), "| learning-type extra n", len(ex), "R", round(ex.R.mean(),3), "| days <= -4$:", (g <= -4).sum(), "of", len(g), "worst", round(g.min(),2), "DD", round(dd(bb.usd),1))
