"""S75 dataset builder per prereg.md. usage: python -I build.py <td_dir> <skill_scripts_dir> <out_dir>"""
import sys, os, glob
import numpy as np, pandas as pd
RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import layers, m15_schools as ms, twelvedata_csv as tdc  # noqa: E402
PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
SLIP, STOP, AGG = 0.2, 20.0, ms.AGG

def wild(x, n): return x.ewm(alpha=1 / n, adjust=False).mean()

def tf_feats(f, minutes):
    h, l, c = f.high, f.low, f.close
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    atr = wild(tr, 14)
    up, dn = h.diff(), -l.diff()
    pdm = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), f.index)
    ndm = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), f.index)
    pdi, ndi = 100 * wild(pdm, 14) / atr, 100 * wild(ndm, 14) / atr
    adx = wild(100 * (pdi - ndi).abs() / (pdi + ndi).replace(0, np.nan), 14)
    er = (c - c.shift(20)) / c.diff().abs().rolling(20).sum()
    hi, lo = h.rolling(20).max(), l.rolling(20).min()
    pos = (c - lo) / (hi - lo)
    e50 = c.ewm(span=50, adjust=False).mean()
    slope = (e50 - e50.shift(5)) / atr
    bw = 4 * c.rolling(20).std(ddof=0) / c.rolling(20).mean()
    bwr = bw / bw.rolling(100).median()
    a5 = tr.rolling(5).mean() / tr.rolling(50).mean()
    out = pd.DataFrame(dict(adx=adx, er=er, pos=pos, slope=slope, bwr=bwr, a5=a5))
    out.index = f.index + pd.Timedelta(minutes=minutes)  # close time
    return out

def run_pair(pi, pair):
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m15 = pd.concat(fr).sort_index(); m15 = m15[~m15.index.duplicated()][["open", "high", "low", "close"]]
    pip, sp = ms.pip_size_for(pair), SPREAD[pair]
    h1 = m15.resample("1h").agg(AGG).dropna(); h4 = m15.resample("4h").agg(AGG).dropna(); d1 = ms.d1_from_h1(h1)
    TF = {"D1": (d1, 1440, 120), "H4": (h4, 240, 120), "H1": (h1, 60, 200)}
    FE = {k: tf_feats(f, m) for k, (f, m, n) in TF.items()}
    h1c = h1.copy(); tr = pd.concat([h1c.high - h1c.low, (h1c.high - h1c.close.shift()).abs(), (h1c.low - h1c.close.shift()).abs()], axis=1).max(axis=1)
    atr1 = wild(tr, 14); atr1.index = h1.index + pd.Timedelta(hours=1)
    o, h, l, c = (m15[k].to_numpy() for k in ("open", "high", "low", "close"))
    sig, _ = ms.signals(m15)
    nyo = m15.index.tz_convert("America/New_York"); nyc = (m15.index + pd.Timedelta(minutes=15)).tz_convert("America/New_York")
    omin = nyo.hour * 60 + nyo.minute; cmin = nyc.hour * 60 + nyc.minute
    date = np.array(nyo.date); first, last = {}, {}
    for k, dte in enumerate(date): first.setdefault(dte, k); last[dte] = k
    rows, prev = [], None
    for dte in pd.unique(date):
        a, b = first[dte], last[dte]; seg = np.arange(a, b + 1)
        p_prev = prev; prev = dte
        ie = seg[cmin[seg] == 585]; i03 = seg[omin[seg] == 180]; je = seg[cmin[seg] == 960]
        if p_prev is None or not len(ie) or not len(i03) or not len(je): continue
        pa, pb = first[p_prev], last[p_prev]; ps = np.arange(pa, pb + 1); k16 = ps[cmin[ps] == 960]
        if not len(k16): continue
        i, i03, jend, i16p = ie[0], i03[0], je[0], k16[0]
        if i < 2000: continue
        t = m15.index[i] + pd.Timedelta(minutes=15)
        A = atr1[atr1.index <= t]
        if not len(A) or not np.isfinite(A.iloc[-1]): continue
        atr = A.iloc[-1]; e = c[i]
        phi, plo, popen, pclose = h[pa:pb + 1].max(), l[pa:pb + 1].min(), o[pa], c[pb]
        rhi, rlo = h[a:i + 1].max(), l[a:i + 1].min()
        ahi, alo = h[a:i03].max() if i03 > a else np.nan, l[a:i03].min() if i03 > a else np.nan
        lhi, llo = h[i03:i + 1].max(), l[i03:i + 1].min()
        base = dict(pair=pair, day=str(dte), wd=pd.Timestamp(dte).dayofweek, atr_p=atr / pip, spr=sp * pip / atr,
                    pdrng=(phi - plo) / atr, trng=(rhi - rlo) / atr, arng=(ahi - alo) / atr if np.isfinite(ahi) else np.nan)
        for k in PAIRS: base[f"p_{k}"] = int(pair == k)
        tfv = {}
        for k, (f, m, n) in TF.items():
            fe = FE[k]; j = fe.index.searchsorted(t, side="right") - 1
            tfv[k] = fe.iloc[j] if j >= 0 else None
            tfv[k + "st"] = layers.state_of(layers.closed_only(f, t, m).iloc[-n:])[0]
        for d in (1, -1):
            r = dict(base, d=d)
            for k in ("D1", "H4", "H1"):
                v = tfv[k]
                prel = v.pos if d == 1 else 1 - v.pos
                r.update({f"{k}_adx": v.adx, f"{k}_er": d * v.er, f"{k}_pos": prel, f"{k}_slope": d * v.slope,
                          f"{k}_bwr": v.bwr, f"{k}_a5": v.a5, f"{k}_st": d * tfv[k + "st"]})
                rng_ = (abs(v.er) < 0.3) and (v.adx < 20)
                ph = (4 if 0.33 < prel < 0.67 else (2 if prel <= 0.33 else 3)) if rng_ else (0 if d * v.er > 0 else 1)
                for q in range(5): r[f"{k}_ph{q}"] = int(ph == q)
            pdcl = (pclose - plo) / (phi - plo) if phi > plo else 0.5
            tpos = (e - rlo) / (rhi - rlo) if rhi > rlo else 0.5
            sw_lo, sw_hi = int(rlo < plo), int(rhi > phi)
            br_hi = int(np.isfinite(ahi) and lhi > ahi); br_lo = int(np.isfinite(alo) and llo < alo)
            r.update(pdret=d * (pclose - popen) / atr, pdcl=pdcl if d == 1 else 1 - pdcl,
                     sweep_for=sw_lo if d == 1 else sw_hi, sweep_against=sw_hi if d == 1 else sw_lo,
                     lon=d * (e - o[i03]) / atr, ovn=d * (e - c[i16p]) / atr, tpos=tpos if d == 1 else 1 - tpos,
                     brk_for=br_hi if d == 1 else br_lo, brk_against=br_lo if d == 1 else br_hi,
                     opn=d * (c[i] - o[i]) / atr)
            kk = 0 if d == 1 else 1
            for s in ms.SCHOOLS:
                if s == "E7":
                    r["fE7"] = int(any(ms.fvg(q, d, h, l, c) for q in range(i - 3, i + 1)))
                    r["oE7"] = int(any(ms.fvg(q, -d, h, l, c) for q in range(i - 3, i + 1)))
                else:
                    r[f"f{s}"] = int(sig[s][kk][i - 3:i + 1].any()); r[f"o{s}"] = int(sig[s][1 - kk][i - 3:i + 1].any())
            stop = e - d * STOP * pip
            for tn, tp in (("T20", 20.0), ("T30", 30.0), ("TT", None)):
                tgt = None if tp is None else e + d * tp * pip; g = None
                for j in range(i + 1, jend + 1):
                    if (l[j] <= stop) if d == 1 else (h[j] >= stop): g = -STOP - SLIP; break
                    if tgt is not None and ((h[j] >= tgt) if d == 1 else (l[j] <= tgt)): g = tp; break
                if g is None: g = d * (c[jend] - e) / pip
                r[f"y_{tn}"] = g - sp
            rows.append(r)
    return rows

os.makedirs(OUT, exist_ok=True); allr = []
for pi, p in enumerate(PAIRS):
    rr = run_pair(pi, p); print(p, len(rr), flush=True); allr += rr
pd.DataFrame(allr).to_csv(f"{OUT}/data.csv", index=False)
