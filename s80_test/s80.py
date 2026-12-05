"""S80 per prereg.md. usage: python -I s80.py <td_dir> <scripts_dir>"""
import sys, numpy as np, pandas as pd
RAW, SCR = sys.argv[1:3]; sys.path.insert(0, SCR)
import h4_breakout as hb
from smc_core import pip_size_for
STOP, SLIP, ACC = 20.0, 0.2, 200.0

def pipval(pair, price):
    return (10.0 if pair == "USDJPY" else 0.10) / price if pair.startswith("USD") else 0.10

def sim(m, pair, tab, mode):
    pip = pip_size_for(pair); sp = hb.SPREADS[pair]
    idx = m.index; O, H, L, C = (m[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    kk = np.searchsorted(idx.to_numpy(), tab.close_time.to_numpy())
    sd, td = (STOP - sp) * pip, (2 * STOP + sp) * pip
    rows, free = [], 0
    for k, d in zip(kk, tab.d.to_numpy()):
        if k >= len(C) - 2 or k < free: continue
        T0 = idx[k]
        if mode == "hold":
            j = min(k + 960, len(C)) - 1
        else:
            ny = T0.tz_convert("America/New_York")
            cap = ny.normalize() + pd.Timedelta(hours=16, minutes=30)
            if ny >= cap: continue
            cap = cap.tz_convert("UTC")
            j = int(idx.searchsorted(cap - pd.Timedelta(minutes=15), side="right")) - 1
            if j < k: continue
        e = O[k]; hh, ll = H[k:j + 1], L[k:j + 1]
        s_hit, t_hit = (ll <= e - sd, hh >= e + td) if d > 0 else (hh >= e + sd, ll <= e - td)
        si = int(np.argmax(s_hit)) if s_hit.any() else 10**9; ti = int(np.argmax(t_hit)) if t_hit.any() else 10**9
        if si == ti == 10**9: jj, out, r = j, "time", (d * (C[j] - e) / pip - sp) / STOP
        elif si <= ti: jj, out, r = k + si, "stop", -(STOP + SLIP) / STOP
        else: jj, out, r = k + ti, "target", 2.0
        hrs = (idx[jj] + pd.Timedelta(minutes=15) - T0).total_seconds() / 3600
        rows.append((pair, T0, int(d), out, r, r * STOP * pipval(pair, e), hrs, T0.hour))
        free = jj + 1
    return pd.DataFrame(rows, columns=["pair", "time", "d", "out", "R", "usd", "hrs", "h"])

def boot(t, q=0.0025, n=5000):
    g = t.groupby(t.time.dt.date).R.agg(["sum", "count"]); s, c = g["sum"].to_numpy(), g["count"].to_numpy()
    if len(s) < 5: return np.nan
    i = np.random.default_rng(80).integers(0, len(s), (n, len(s))); return np.quantile(s[i].sum(1) / c[i].sum(1), q)

def metrics(t, label):
    t = t.sort_values("time"); w, l = t[t.usd > 0], t[t.usd <= 0]; p = len(w) / len(t)
    eq = ACC + t.usd.cumsum(); dd = (eq.cummax() - eq).max(); pf = w.usd.sum() / -l.usd.sum()
    E = p * w.usd.mean() - (1 - p) * -l.usd.mean()
    mix = t.out.value_counts(normalize=True)
    print(f"{label:30s} n {len(t):4d} win {100*p:4.1f}% avgW {w.usd.mean():4.2f}$ avgL {l.usd.mean():5.2f}$ E {E:+.3f}$ "
          f"{t.R.mean():+.3f}R PF {pf:4.2f} tot {t.usd.sum():+7.1f}$ DD {dd:5.1f}$ ({100*dd/ACC:3.0f}%) LB {boot(t):+.3f} "
          f"| T {100*mix.get('target',0):.0f}% S {100*mix.get('stop',0):.0f}% time {100*mix.get('time',0):.0f}% hold med {t.hrs.median():.1f}h max {t.hrs.max():.0f}h")

res = {}
for pair in hb.SPREADS:
    m = hb._load_m15(RAW, pair)
    tab = hb.signals_table(m, pair, (8, 12, 16, 20))
    for mode in ("day", "hold"):
        res.setdefault(mode, []).append(sim(m, pair, tab, mode))
for mode in res:
    df = pd.concat(res[mode]); df["y"] = df.time.dt.year; res[mode] = df
D = res["day"]; D3 = D[D.h != 20]
print("== S80 primary: same-day exit 16:30 NY, closes 08/12/16 UTC")
for nm, m_ in (("A 2020-22", D3.y <= 2022), ("B 2023-26", D3.y >= 2023), ("B 2023-24", D3.y.between(2023, 2024)), ("B 2025-26", D3.y >= 2025)):
    metrics(D3[m_], nm)
for h in (8, 12, 16): metrics(D3[(D3.y >= 2023) & (D3.h == h)], f"B close {h:02d}:00 only")
print("== reference (not selectable)")
metrics(D[D.y >= 2023], "B day-exit incl 20:00")
Hd = res["hold"]; metrics(Hd[Hd.y >= 2023], "B v6.43 hold <=10 days")
B = D3[D3.y >= 2023]; b1, b2 = B[B.y <= 2024].R.mean(), B[B.y >= 2025].R.mean()
pf = B[B.usd > 0].usd.sum() / -B[B.usd <= 0].usd.sum()
edge = B.R.mean() > 0 and boot(B) > 0 and b1 > 0 and b2 > 0 and pf > 1
print("EDGE:", "YES" if edge else "NO")
