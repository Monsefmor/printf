"""S76 dataset per prereg.md. usage: python -I build.py <td_dir> <skill_scripts_dir> <out_dir>"""
import sys, os, glob
import numpy as np, pandas as pd
RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import m15_schools as ms, twelvedata_csv as tdc  # noqa: E402
PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
BAR = 20.0
AGG = ms.AGG

def wild(x, n): return x.ewm(alpha=1 / n, adjust=False).mean()
def atr_of(f, n=14):
    tr = pd.concat([f.high - f.low, (f.high - f.close.shift()).abs(), (f.low - f.close.shift()).abs()], axis=1).max(axis=1)
    return wild(tr, n)
def rsi(c, n=14):
    d = c.diff(); up = wild(d.clip(lower=0), n); dn = wild((-d).clip(lower=0), n)
    return 100 - 100 / (1 + up / dn.replace(0, np.nan))
def adx(f, n=14):
    a = atr_of(f, n); up, dn = f.high.diff(), -f.low.diff()
    pdm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), f.index); ndm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), f.index)
    pdi, ndi = 100 * wild(pdm, n) / a, 100 * wild(ndm, n) / a
    return wild(100 * (pdi - ndi).abs() / (pdi + ndi).replace(0, np.nan), n)
def er(c, n=20): return (c - c.shift(n)) / c.diff().abs().rolling(n).sum()
def dpos(f, n=20):
    hi, lo = f.high.rolling(n).max(), f.low.rolling(n).min(); return (f.close - lo) / (hi - lo)

def htf(f, minutes, tag):
    a = atr_of(f)
    e20, e50 = f.close.ewm(span=20, adjust=False).mean(), f.close.ewm(span=50, adjust=False).mean()
    out = pd.DataFrame({f"{tag}_s20": (e20 - e20.shift(3)) / a, f"{tag}_s50": (e50 - e50.shift(5)) / a,
                        f"{tag}_er": er(f.close), f"{tag}_pos": dpos(f), f"{tag}_rsi": rsi(f.close), f"{tag}_adx": adx(f),
                        f"{tag}_dev": (f.close - e50) / a})
    out.index = f.index + pd.Timedelta(minutes=minutes)
    return out

SIGNED = []   # filled below: feature names multiplied by d
POS = []      # positions mirrored (1-x) for d=-1
def run_pair(pair):
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m = pd.concat(fr).sort_index(); m = m[~m.index.duplicated()][["open", "high", "low", "close"]]
    pip = ms.pip_size_for(pair)
    h1 = m.resample("1h").agg(AGG).dropna(); h4 = m.resample("4h").agg(AGG).dropna(); d1 = ms.d1_from_h1(h1)
    ct = m.index + pd.Timedelta(minutes=15)
    F = pd.DataFrame(index=m.index); c, h, l, o = m.close, m.high, m.low, m.open
    a15 = atr_of(m); F["atr15"] = a15 / pip
    for k in (1, 4, 16): F[f"ret{k}"] = (c - c.shift(k)) / a15
    F["rsi"] = rsi(c)
    mac = c.ewm(span=12, adjust=False).mean() - c.ewm(span=26, adjust=False).mean()
    F["macdh"] = (mac - mac.ewm(span=9, adjust=False).mean()) / a15
    F["d20"] = (c - c.ewm(span=20, adjust=False).mean()) / a15; F["d50"] = (c - c.ewm(span=50, adjust=False).mean()) / a15
    mid, sd = c.rolling(20).mean(), c.rolling(20).std(ddof=0); F["bb"] = (c - (mid - 2 * sd)) / (4 * sd)
    F["dpos"] = dpos(m); rng = (h - l).replace(0, np.nan)
    F["body"] = (c - o) / rng; F["uw"] = (h - np.maximum(o, c)) / rng; F["lw"] = (np.minimum(o, c) - l) / rng
    F["er"] = er(c)
    ny = ct.tz_convert("America/New_York"); nyo = m.index.tz_convert("America/New_York")
    F["mins"] = ny.hour * 60 + ny.minute - 570; F["wd"] = ny.dayofweek
    date = pd.Series(nyo.date, index=m.index)
    dh, dl = h.groupby(date).max(), l.groupby(date).min()
    pdh, pdl = dh.shift(1), dl.shift(1)
    F["pdh"], F["pdl"] = date.map(pdh).astype(float).values, date.map(pdl).astype(float).values
    tmax, tmin = h.groupby(date).cummax(), l.groupby(date).cummin()
    F["sw_lo"] = ((tmin < F.pdl) & (c > F.pdl)).astype(int); F["sw_hi"] = ((tmax > F.pdh) & (c < F.pdh)).astype(int)
    F["dist_pdh"] = (F.pdh - c) / a15; F["dist_pdl"] = (c - F.pdl) / a15
    step = 0.5 if pip == 0.01 else 0.005
    F["round"] = (np.abs(c / step - np.round(c / step)) * step) / pip
    a1 = atr_of(h1); a1.index = h1.index + pd.Timedelta(hours=1)
    F = F.join(pd.DataFrame(index=ct))  # noop
    feats = F.copy(); feats.index = ct
    for f_, mm, tag in ((h1, 60, "h1"), (h4, 240, "h4"), (d1, 1440, "d1")):
        feats = pd.merge_asof(feats.sort_index(), htf(f_, mm, tag).sort_index(), left_index=True, right_index=True, direction="backward")
    feats = pd.merge_asof(feats, (a1 / pip).rename("atr1").to_frame(), left_index=True, right_index=True, direction="backward")
    feats["atr_ratio"] = feats.atr15 / feats.atr1
    sig, _ = ms.signals(m)
    H, L, C = h.to_numpy(), l.to_numpy(), c.to_numpy()
    nym = (ny.hour * 60 + ny.minute).to_numpy()
    uni = np.where((nym >= 585) & (nym <= 900))[0]
    end_idx = {}
    nyc_date = np.array(ny.date)
    rows = []
    fv = feats.reset_index(drop=True)
    for i in uni:
        if i < 300: continue
        dte = nyc_date[i]
        # last candle of this NY day closing <= 16:00
        j = i
        while j + 1 < len(C) and nyc_date[j + 1] == dte and nym[j + 1] <= 960: j += 1
        if nym[j] != 960: continue
        base = fv.iloc[i]
        for d in (1, -1):
            up, dn = C[i] + d * BAR * pip, C[i] - d * BAR * pip
            res, lab = None, "time"
            for k in range(i + 1, j + 1):
                hit_dn = (L[k] <= dn) if d == 1 else (H[k] >= dn)
                hit_up = (H[k] >= up) if d == 1 else (L[k] <= up)
                if hit_dn: res, lab = -BAR, "loss"; break
                if hit_up: res, lab = BAR, "win"; break
            if res is None: res = float(np.clip(d * (C[j] - C[i]) / pip, -BAR, BAR))
            kk = 0 if d == 1 else 1
            r = dict(pair=pair, t=str(ct[i]), day=str(dte), d=d, lab=lab, pips=res,
                     atr15=base.atr15, rsi=base.rsi if d == 1 else 100 - base.rsi, bb=base.bb if d == 1 else 1 - base.bb,
                     dpos=base.dpos if d == 1 else 1 - base.dpos, body=d * base.body,
                     wick_for=base.lw if d == 1 else base.uw, wick_against=base.uw if d == 1 else base.lw,
                     mins=base.mins, wd=base.wd, round=base["round"], atr_ratio=base.atr_ratio,
                     sweep_for=base.sw_lo if d == 1 else base.sw_hi, sweep_against=base.sw_hi if d == 1 else base.sw_lo,
                     room=base.dist_pdh if d == 1 else base.dist_pdl, behind=base.dist_pdl if d == 1 else base.dist_pdh)
            for k_ in ("ret1", "ret4", "ret16", "macdh", "d20", "d50", "er"): r[k_] = d * base[k_]
            for tag in ("h1", "h4", "d1"):
                for k_ in ("s20", "s50", "er", "dev"): r[f"{tag}_{k_}"] = d * base[f"{tag}_{k_}"]
                r[f"{tag}_pos"] = base[f"{tag}_pos"] if d == 1 else 1 - base[f"{tag}_pos"]
                r[f"{tag}_rsi"] = base[f"{tag}_rsi"] if d == 1 else 100 - base[f"{tag}_rsi"]
                r[f"{tag}_adx"] = base[f"{tag}_adx"]
            for s in ms.SCHOOLS:
                if s == "E7":
                    r["fE7"], r["oE7"] = int(bool(ms.fvg(i, d, H, L, C))), int(bool(ms.fvg(i, -d, H, L, C)))
                else:
                    r[f"f{s}"], r[f"o{s}"] = int(bool(sig[s][kk][i])), int(bool(sig[s][1 - kk][i]))
            for p_ in PAIRS: r[f"p_{p_}"] = int(p_ == pair)
            rows.append(r)
    return rows

os.makedirs(OUT, exist_ok=True); allr = []
for p in PAIRS:
    rr = run_pair(p); print(p, len(rr), flush=True); allr += rr
pd.DataFrame(allr).to_csv(f"{OUT}/data.csv.gz", index=False)
