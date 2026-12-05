"""S81 per prereg.md. usage: python -I s81.py <td_dir> <scripts_dir>"""
import sys, numpy as np, pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
RAW, SCR = sys.argv[1:3]; sys.path.insert(0, SCR)
import h4_breakout as hb, m15_schools as ms
from smc_core import pip_size_for
STOP, SLIP, ACC = 20.0, 0.2, 200.0
M15 = pd.Timedelta(minutes=15)

def pipval(pair, price): return (10.0 if pair == "USDJPY" else 0.10) / price if pair.startswith("USD") else 0.10
def ema(s, n): return s.ewm(span=n, adjust=False).mean()
def atr(df, n=14):
    pc = df.close.shift(1)
    tr = pd.concat([df.high - df.low, (df.high - pc).abs(), (df.low - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()
def asof(t, s):
    s = s.dropna().sort_index()
    return pd.merge_asof(pd.DataFrame({"t": t}), pd.DataFrame({"t": s.index, "v": s.to_numpy()}), on="t", direction="backward").v.to_numpy()

def sim_one(idx, O, H, L, C, k, d, pip, sp):
    T0 = idx[k]; ny = T0.tz_convert("America/New_York"); cap = ny.normalize() + pd.Timedelta(hours=16, minutes=30)
    if ny >= cap: return None
    j = int(idx.searchsorted(cap.tz_convert("UTC") - M15, side="right")) - 1
    if j < k: return None
    sd, td = (STOP - sp) * pip, (2 * STOP + sp) * pip; e = O[k]; hh, ll = H[k:j + 1], L[k:j + 1]
    s_hit, t_hit = (ll <= e - sd, hh >= e + td) if d > 0 else (hh >= e + sd, ll <= e - td)
    si = int(np.argmax(s_hit)) if s_hit.any() else 10**9; ti = int(np.argmax(t_hit)) if t_hit.any() else 10**9
    if si == ti == 10**9: return "time", (d * (C[j] - e) / pip - sp) / STOP, j, (cap.tz_convert("UTC") - T0).total_seconds() / 3600
    if si <= ti: return "stop", -(STOP + SLIP) / STOP, k + si, (cap.tz_convert("UTC") - T0).total_seconds() / 3600
    return "target", 2.0, k + ti, (cap.tz_convert("UTC") - T0).total_seconds() / 3600

rows = []
for pc_, pair in enumerate(hb.SPREADS):
    m = hb._load_m15(RAW, pair); pip = pip_size_for(pair); sp0 = hb.SPREADS[pair]
    idx = m.index; O, H, L, C = (m[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    tab = hb.signals_table(m, pair, (8, 12, 16))
    h1 = m.resample("1h").agg(ms.AGG).dropna(); h1c = h1.index + pd.Timedelta(hours=1)
    h4 = hb.h4_utc(m); h4c = h4.index + pd.Timedelta(hours=4); a4 = atr(h4)
    d1 = ms.d1_from_h1(h1); d1c = d1.index + pd.Timedelta(days=1); ad = atr(d1)
    hi20 = h4.high.shift(1).rolling(20).max(); lo20 = h4.low.shift(1).rolling(20).min()
    dlt = h1.close.diff(); up = dlt.clip(lower=0).ewm(alpha=1/14, adjust=False).mean(); dn = (-dlt.clip(upper=0)).ewm(alpha=1/14, adjust=False).mean()
    S4 = lambda s: asof(tab.close_time, pd.Series(s.to_numpy(), h4c))
    H4C, H4O, H4H, H4L, A4 = S4(h4.close), S4(h4.open), S4(h4.high), S4(h4.low), S4(a4)
    HI20, LO20, E4 = S4(hi20), S4(lo20), S4(h4.close - ema(h4.close, 50))
    D1D = asof(tab.close_time, pd.Series((d1.close - ema(d1.close, 50)).to_numpy(), d1c)); AD = asof(tab.close_time, pd.Series(ad.to_numpy(), d1c))
    RSI = asof(tab.close_time, pd.Series((100 - 100 / (1 + up / dn)).to_numpy(), h1c)); A1 = asof(tab.close_time, pd.Series(atr(h1).to_numpy(), h1c))
    a15 = atr(m).to_numpy(); ct15 = idx + M15
    day = m.groupby(idx.date).agg(hi=("high", "max"), lo=("low", "min")); prev = day.shift(1)
    kk = np.searchsorted(idx.to_numpy(), tab.close_time.to_numpy())
    for n_, (k, d, t) in enumerate(zip(kk, tab.d.to_numpy(), tab.close_time)):
        if k >= len(C) - 2 or k < 20 or not np.isfinite(A4[n_]) or not np.isfinite(AD[n_]): continue
        i = k - 1  # last closed M15 (closes at t)
        if ct15[i] != t: continue
        r1 = sim_one(idx, O, H, L, C, k, d, pip, sp0)
        if r1 is None: continue
        r15 = sim_one(idx, O, H, L, C, k, d, pip, sp0 * 1.5)
        pdt = (t - pd.Timedelta(days=1)).date()
        ph = prev.hi.get(t.date(), np.nan); pl = prev.lo.get(t.date(), np.nan)
        rng = max(H4H[n_] - H4L[n_], 1e-9); lvl = HI20[n_] if d > 0 else LO20[n_]
        rows.append(dict(pair=pair, pc=pc_, time=t, entry=idx[k], d=int(d), out=r1[0], R=r1[1], x=r1[2], pk=pc_ * 10**8 + r1[2],
                         R15=r15[1], usd=r1[1] * STOP * pipval(pair, O[k]),
                         f_brk=d * (H4C[n_] - lvl) / A4[n_], f_body=d * (H4C[n_] - H4O[n_]) / rng, f_rng=rng / A4[n_],
                         f_chan=(HI20[n_] - LO20[n_]) / A4[n_], f_e4=d * E4[n_] / A4[n_], f_d1=d * D1D[n_] / AD[n_],
                         f_d1atr=AD[n_] / pip, f_rsi=50 + d * (RSI[n_] - 50), f_h1atr=A1[n_] / pip,
                         f_r4=d * (C[i] - C[i - 4]) / a15[i], f_r16=d * (C[i] - C[i - 16]) / a15[i],
                         f_pdx=((ph - C[i]) if d > 0 else (C[i] - pl)) / A1[n_], f_left=r1[3], hour=t.hour, wd=t.dayofweek))
    print(pair, len(rows), flush=True)
df = pd.DataFrame(rows).sort_values(["time", "pc"]).reset_index(drop=True)
df["y"] = df.time.dt.year; df["lab"] = (df.out == "target").astype(int)
FEAT = [c for c in df.columns if c.startswith("f_")] + ["hour", "wd", "pc", "d"]

def take(sub, col="R"):
    keep, free = [], {}
    for i, r in sub.sort_values(["time", "pc"]).iterrows():
        if r.entry < free.get(r.pair, pd.Timestamp("1900", tz="UTC")): continue
        keep.append(i); free[r.pair] = r.entry + pd.Timedelta(minutes=15) * (r.x - r.pk % 10**8 + 0) if False else df_idx_time[r.pair][r.x] + M15
    t = sub.loc[keep].copy(); t["Rc"] = t[col]; return t
df_idx_time = {p: hb._load_m15(RAW, p).index for p in hb.SPREADS}

def boot(t, q=0.0025, n=5000):
    g = t.groupby(t.time.dt.date).Rc.agg(["sum", "count"]); s, c = g["sum"].to_numpy(), g["count"].to_numpy()
    if len(s) < 5: return np.nan
    ii = np.random.default_rng(81).integers(0, len(s), (n, len(s))); return np.quantile(s[ii].sum(1) / c[ii].sum(1), q)

def met(t, label):
    t = t.sort_values("time"); u = t.Rc * t.usd / t.R.replace(0, np.nan)
    u = u.fillna(0) if (t.R == 0).any() else u
    w, l = u[u > 0], u[u <= 0]; p = len(w) / len(t); eq = ACC + u.cumsum(); dd = (eq.cummax() - eq).max()
    pf = w.sum() / -l.sum(); E = u.mean()
    print(f"{label:28s} n {len(t):4d} win {100*p:4.1f}% avgW {w.mean():4.2f}$ avgL {l.mean():5.2f}$ E {E:+.3f}$ {t.Rc.mean():+.3f}R "
          f"PF {pf:4.2f} tot {u.sum():+7.1f}$ DD {dd:5.1f}$ ({100*dd/ACC:3.0f}%) LB {boot(t):+.3f} TP-hit {100*t.lab.mean():.0f}%")
    return t.Rc.mean(), boot(t), pf

print("candidates", len(df), "target-hit rate", round(df.lab.mean(), 3))
print("== BASE (S80 rule, no ML)")
for nm, m_ in (("A 2020-22", df.y <= 2022), ("B 2023-26", df.y >= 2023), ("B 2023-24", df.y.between(2023, 2024)), ("B 2025-26", df.y >= 2025)):
    met(take(df[m_]), f"base {nm}")
met(take(df[df.y >= 2023], "R15"), "base B spread x1.5")
df["p"] = np.nan; df["thr"] = np.nan; gaps = []
print("== ML walk-forward (30-day embargo)")
for Y in range(2022, 2027):
    cut = pd.Timestamp(f"{Y}-01-01", tz="UTC")
    tr = df[df.time < cut - pd.Timedelta(days=30)]; te = df[(df.time >= cut) & (df.time < cut + pd.DateOffset(years=1))]
    mdl = HistGradientBoostingClassifier(max_depth=2, learning_rate=0.05, max_iter=100, min_samples_leaf=200,
                                         l2_regularization=1.0, random_state=81).fit(tr[FEAT], tr.lab)
    ptr = mdl.predict_proba(tr[FEAT])[:, 1]; thr = float(np.median(ptr)); pt = mdl.predict_proba(te[FEAT])[:, 1]
    df.loc[te.index, "p"] = pt; df.loc[te.index, "thr"] = thr
    ais, aos = roc_auc_score(tr.lab, ptr), roc_auc_score(te.lab, pt); gaps.append(ais - aos)
    print(f"{Y}: train {len(tr)} AUC in {ais:.3f} | test {len(te)} AUC out {aos:.3f} | thr {thr:.3f} taken {(pt >= thr).sum()} "
          f"| TP-hit taken {te.lab[pt >= thr].mean():.3f} vs skipped {te.lab[pt < thr].mean():.3f}")
f = df[df.p >= df.thr]
met(take(f[f.y == 2022]), "ML 2022")
mB, lbB, pfB = met(take(f[f.y >= 2023]), "ML B 2023-26")
m1, _, _ = met(take(f[f.y.between(2023, 2024)]), "ML B 2023-24")
m2, _, _ = met(take(f[f.y >= 2025]), "ML B 2025-26")
m15_, _, _ = met(take(f[f.y >= 2023], "R15"), "ML B spread x1.5")
rej = df[(df.p < df.thr) & (df.y >= 2023)]; met(take(rej), "ML-rejected B (info)")
base = take(df[df.y >= 2023]).Rc.mean(); gap = float(np.mean(gaps))
nB = len(take(f[f.y >= 2023]))
print(f"AUC gap mean {gap:+.3f}; base B {base:+.3f}")
ok = nB >= 150 and mB > 0 and lbB > 0 and m1 > 0 and m2 > 0 and pfB > 1 and mB > base and m15_ > 0 and gap <= 0.10
print("VERDICT:", "PASS" if ok else "FAIL")
