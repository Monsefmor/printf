"""S74 per prereg.md. usage: python -I s74.py <td_dir> <skill_scripts_dir> <out_dir>"""
import sys, os, glob
import numpy as np, pandas as pd
RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import m15_schools as ms, twelvedata_csv as tdc  # noqa: E402
PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
SLIP, STOP = 0.2, 20.0

def run_pair(pair):
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m15 = pd.concat(fr).sort_index(); m15 = m15[~m15.index.duplicated()][["open", "high", "low", "close"]]
    pip, sp = ms.pip_size_for(pair), SPREAD[pair]
    o, h, l, c = (m15[k].to_numpy() for k in ("open", "high", "low", "close"))
    nyo = m15.index.tz_convert("America/New_York")            # bar open time NY
    nyc = (m15.index + pd.Timedelta(minutes=15)).tz_convert("America/New_York")
    omin = nyo.hour * 60 + nyo.minute; cmin = nyc.hour * 60 + nyc.minute
    date = np.array(nyo.date)
    days = pd.unique(date)
    first = {}; last = {}
    for k, dte in enumerate(date):
        first.setdefault(dte, k); last[dte] = k
    rows, prev = [], None
    for dte in days:
        a, b = first[dte], last[dte]
        seg = np.arange(a, b + 1)
        ie = seg[cmin[seg] == 9 * 60 + 45]
        i16p = None
        if prev is not None:
            pa, pb = first[prev], last[prev]; ps = np.arange(pa, pb + 1)
            k16 = ps[cmin[ps] == 16 * 60]
            i16p = k16[0] if len(k16) else None
            phi, plo = h[pa:pb + 1].max(), l[pa:pb + 1].min()
        if len(ie) == 0 or prev is None or i16p is None:
            prev = dte; continue
        i = ie[0]
        i03 = seg[omin[seg] == 3 * 60]; jend = seg[cmin[seg] == 16 * 60]
        prev = dte
        if len(i03) == 0 or len(jend) == 0 or i - a < 30:
            continue
        jend = jend[0]; e = c[i]
        rhi, rlo = h[a:i + 1].max(), l[a:i + 1].min()
        pos = (e - rlo) / (rhi - rlo) if rhi > rlo else 0.5
        src = dict(LON=np.sign(e - o[i03[0]]),
                   PDB=1 if e > phi else (-1 if e < plo else 0),
                   RNG=1 if pos >= 0.75 else (-1 if pos <= 0.25 else 0),
                   ON=np.sign(e - c[i16p]), OPN=np.sign(c[i] - o[i]))
        for sname, sg in src.items():
            if sg == 0: continue
            for mode, d in (("F", int(sg)), ("R", -int(sg))):
                stop = e - d * STOP * pip
                for tn, tp in (("T20", 20.0), ("T30", 30.0), ("TT", None)):
                    tgt = None if tp is None else e + d * tp * pip
                    g, how = None, "time"
                    for j in range(i + 1, jend + 1):
                        if (l[j] <= stop) if d == 1 else (h[j] >= stop): g, how = -STOP - SLIP, "stop"; break
                        if tgt is not None and ((h[j] >= tgt) if d == 1 else (l[j] <= tgt)): g, how = tp, "target"; break
                    if g is None: g = d * (c[jend] - e) / pip
                    rows.append(dict(pair=pair, day=str(dte), combo=f"{sname}-{mode}-{tn}", gross=g, net=g - sp, how=how))
    return rows

os.makedirs(OUT, exist_ok=True)
allr = []
for p in PAIRS:
    r = run_pair(p); print(p, len(r), flush=True); allr += r
pd.DataFrame(allr).to_csv(f"{OUT}/rows.csv", index=False)
