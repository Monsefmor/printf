"""S73 per prereg.md. usage: python -I s73.py <td_dir> <skill_scripts_dir> <out_dir>"""
import sys, os, glob
import numpy as np, pandas as pd
RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import layers, m15_schools as ms, twelvedata_csv as tdc  # noqa: E402
PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
SLIP, AGG, STOP = 0.2, ms.AGG, 20.0

def run_pair(pair):
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m15 = pd.concat(fr).sort_index(); m15 = m15[~m15.index.duplicated()][["open", "high", "low", "close"]]
    pip, sp = ms.pip_size_for(pair), SPREAD[pair]
    h1 = m15.resample("1h").agg(AGG).dropna(); h4 = m15.resample("4h").agg(AGG).dropna(); d1 = ms.d1_from_h1(h1)
    h, l, c = (m15[k].to_numpy() for k in ("high", "low", "close"))
    close_t = m15.index + pd.Timedelta(minutes=15); ny = close_t.tz_convert("America/New_York")
    nym = ny.hour * 60 + ny.minute
    rows = []
    for i in np.where(nym == 9 * 60 + 45)[0]:
        if i < 400: continue
        t = close_t[i]
        sd, s4 = (layers.state_of(layers.closed_only(f, t, m).iloc[-n:])[0]
                  for f, m, n in ((d1, 1440, 120), (h4, 240, 120)))
        if sd == 0: continue
        end_ny = ny[i].normalize() + pd.Timedelta(hours=16)
        jend = i
        while jend + 1 < len(close_t) and ny[jend + 1] <= end_ny: jend += 1
        if ny[jend] != end_ny: continue
        for rule, d in (("B0", sd), ("C0", -sd)):
            for tn, tp in (("T20", 20.0), ("T30", 30.0), ("TT", None)):
                e = c[i]; stop = e - d * STOP * pip; tgt = None if tp is None else e + d * tp * pip
                g, how = None, "time"
                for j in range(i + 1, jend + 1):
                    if (l[j] <= stop) if d == 1 else (h[j] >= stop - 0): g, how = -STOP - SLIP, "stop"; break
                    if tgt is not None and ((h[j] >= tgt) if d == 1 else (l[j] <= tgt)): g, how = tp, "target"; break
                if g is None: g = d * (c[jend] - e) / pip
                rows.append(dict(pair=pair, day=str(ny[i].date()), rule=rule, h4=int(s4 * d == 1),
                                 tgt=tn, gross=g, net=g - sp, how=how))
    return rows

os.makedirs(OUT, exist_ok=True)
allr = []
for p in PAIRS:
    r = run_pair(p); print(p, len(r), flush=True); allr += r
pd.DataFrame(allr).to_csv(f"{OUT}/rows.csv", index=False)
