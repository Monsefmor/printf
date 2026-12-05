"""S79 candidates per prereg.md. usage: python -I s79.py <td_dir> <skill_scripts_dir> <out_dir>"""
import sys, glob
import numpy as np, pandas as pd
RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import m15_schools as ms, twelvedata_csv as tdc  # noqa: E402
PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
SLIP = 0.2; LB = 16; RRS = (1.5, 2.0)
M15 = pd.Timedelta(minutes=15)


def ema(s, n): return s.ewm(span=n, adjust=False).mean()


def atr(df, n=14):
    pc = df.close.shift(1)
    tr = pd.concat([df.high - df.low, (df.high - pc).abs(), (df.low - pc).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def asof(close_times, series):
    """value of the last bar whose close time <= t, for each t in close_times (tz-aware)."""
    s = series.dropna().sort_index()
    r = pd.merge_asof(pd.DataFrame({"t": close_times}), pd.DataFrame({"t": s.index, "v": s.to_numpy()}),
                      on="t", direction="backward")
    return r.v.to_numpy()


def pipval(pair, price):
    if pair.startswith("USD"):
        return (10.0 if pair == "USDJPY" else 0.10) / price
    return 0.10


def sim(O, H, L, C, k, j, d, e, sl, tg):
    hh, ll = H[k:j + 1], L[k:j + 1]
    if d > 0: s_hit, t_hit = ll <= sl, hh >= tg
    else: s_hit, t_hit = hh >= sl, ll <= tg
    si = np.argmax(s_hit) if s_hit.any() else 10**9; ti = np.argmax(t_hit) if t_hit.any() else 10**9
    if si == 10**9 and ti == 10**9: return "T", d * (C[j] - e), j
    if si <= ti: return "S", None, k + si
    return "W", None, k + ti


rows = []
for pc_, pair in enumerate(PAIRS):
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m = pd.concat(fr).sort_index(); m = m[~m.index.duplicated()][["open", "high", "low", "close"]]
    pip = ms.pip_size_for(pair); sp0 = SPREAD[pair]
    idx = m.index; ct = idx + M15                      # M15 close times
    O, H, L, C = (m[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    a15 = atr(m).to_numpy(); e20 = ema(m.close, 20).to_numpy(); e50 = ema(m.close, 50).to_numpy()
    macd = ema(m.close, 12) - ema(m.close, 26); mh = (macd - ema(macd, 9)).to_numpy()
    dlt = m.close.diff(); up = dlt.clip(lower=0).ewm(alpha=1 / 14, adjust=False).mean()
    dn = (-dlt.clip(upper=0)).ewm(alpha=1 / 14, adjust=False).mean(); rsi = (100 - 100 / (1 + up / dn)).to_numpy()
    h1 = m.resample("1h").agg(ms.AGG).dropna(); h1c = h1.index + pd.Timedelta(hours=1)
    h1e20 = ema(h1.close, 20); h1a = atr(h1)
    H1E20 = asof(ct, pd.Series(h1e20.to_numpy(), h1c)); H1A = asof(ct, pd.Series(h1a.to_numpy(), h1c))
    H1SL = asof(ct, pd.Series((h1e20 - h1e20.shift(5)).to_numpy(), h1c))
    h4 = m.resample("4h").agg(ms.AGG).dropna(); h4c = h4.index + pd.Timedelta(hours=4)
    H4D = asof(ct, pd.Series((h4.close - ema(h4.close, 50)).to_numpy(), h4c)); H4A = asof(ct, pd.Series(atr(h4).to_numpy(), h4c))
    d1 = ms.d1_from_h1(h1); d1c = d1.index + pd.Timedelta(days=1)
    D1D = asof(ct, pd.Series((d1.close - ema(d1.close, 50)).to_numpy(), d1c)); D1A = asof(ct, pd.Series(atr(d1).to_numpy(), d1c))
    day = m.groupby(idx.date).agg(hi=("high", "max"), lo=("low", "min"))
    prev = day.shift(1); dates = idx.date
    PH = prev.hi.reindex(dates).to_numpy(); PL = prev.lo.reindex(dates).to_numpy()
    # fractals confirmed 2 candles later
    fh = np.zeros(len(m), bool); fl = np.zeros(len(m), bool)
    fh[2:-2] = (H[2:-2] >= np.maximum.reduce([H[:-4], H[1:-3], H[3:-1], H[4:]]))
    fl[2:-2] = (L[2:-2] <= np.minimum.reduce([L[:-4], L[1:-3], L[3:-1], L[4:]]))
    hm = ct.hour * 60 + ct.minute
    win = (hm >= 7 * 60) & (hm <= 16 * 60 + 45)
    tvals = idx.asi8
    for i in np.nonzero(win)[0]:
        if i < 60 or i + 2 >= len(m): continue
        dd = np.sign(D1D[i]); dh = np.sign(H4D[i])
        if not np.isfinite(dd) or dd == 0 or dd != dh or not np.isfinite(H1E20[i]): continue
        d = int(dd); lo16 = L[i - LB + 1:i + 1].min(); hi16 = H[i - LB + 1:i + 1].max()
        if d > 0 and lo16 > H1E20[i]: continue
        if d < 0 and hi16 < H1E20[i]: continue
        js = np.arange(i - LB + 1, i - 2)                 # fractal j confirmed at j+2 <= i-1
        js = js[(fh if d > 0 else fl)[js]]
        if len(js) == 0: continue
        lvl = H[js[-1]] if d > 0 else L[js[-1]]
        if not (d * (C[i] - lvl) > 0 and d * (C[i - 1] - lvl) <= 0): continue
        k = i + 1
        if idx[k] - ct[i] > pd.Timedelta(minutes=30): continue    # gap / weekend
        e = O[k]; sl = lo16 - pip if d > 0 else hi16 + pip
        T0 = idx[k]; cap = min(T0 + pd.Timedelta(hours=4), T0.normalize() + pd.Timedelta(hours=20, minutes=45))
        j = int(idx.searchsorted(cap - M15, side="right")) - 1   # last candle closing <= cap
        if j < k: continue
        rec = dict(pair=pair, pc=pc_, time=ct[i], entry_time=T0, d=d, hour=ct[i].hour, wd=ct[i].dayofweek)
        ok_any = False
        for tag, sp in (("", sp0), ("_s15", sp0 * 1.5)):
            risk = d * (e - sl) / pip + sp
            if not (8 <= risk <= 20):
                for rr in RRS: rec[f"r{rr}{tag}"] = np.nan; rec[f"x{rr}{tag}"] = pd.NaT
                if tag == "": rec["risk"] = risk
                continue
            if tag == "": rec["risk"] = risk; ok_any = True
            for rr in RRS:
                tg = e + d * (rr * risk + sp) * pip
                out, mv, jj = sim(O, H, L, C, k, j, d, e, sl, tg)
                r = -(risk + SLIP) / risk if out == "S" else rr if out == "W" else (mv / pip - sp) / risk
                rec[f"r{rr}{tag}"] = r; rec[f"o{rr}{tag}"] = out; rec[f"x{rr}{tag}"] = idx[jj] + M15
        if not ok_any: continue
        rec["usd_per_pip"] = pipval(pair, e)
        A = a15[i]
        rec.update(f_r1=d * (C[i] - C[i - 1]) / A, f_r4=d * (C[i] - C[i - 4]) / A, f_r16=d * (C[i] - C[i - 16]) / A,
                   f_rsi=50 + d * (rsi[i] - 50), f_macd=d * mh[i] / A, f_e20=d * (C[i] - e20[i]) / A,
                   f_e50=d * (C[i] - e50[i]) / A, f_atrr=A / H1A[i], f_h1sl=d * H1SL[i] / H1A[i],
                   f_h4=d * H4D[i] / H4A[i], f_d1=d * D1D[i] / D1A[i], f_risk=rec["risk"], f_riskatr=rec["risk"] * pip / A,
                   f_body=d * (C[i] - O[i]) / max(H[i] - L[i], 1e-9),
                   f_uw=(H[i] - max(O[i], C[i])) / max(H[i] - L[i], 1e-9), f_lw=(min(O[i], C[i]) - L[i]) / max(H[i] - L[i], 1e-9),
                   f_ph=(PH[i] - C[i]) / H1A[i] * d, f_pl=(C[i] - PL[i]) / H1A[i] * d)
        rows.append(rec)
    print(pair, len(rows), flush=True)
df = pd.DataFrame(rows)
df.to_pickle(f"{OUT}/cands.pkl")
print(df.shape)
