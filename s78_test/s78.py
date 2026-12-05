"""S77 per prereg.md. usage: python -I s77.py <td_dir> <skill_scripts_dir> <out_dir>"""
import sys, glob
import numpy as np, pandas as pd
RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import m15_schools as ms, twelvedata_csv as tdc  # noqa: E402
PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
SCH = ["E1", "E2", "E3", "E4", "E5", "E8"]; MAXB = 16; SLIP = 0.2

def sim(O, H, L, C, k, d, sd, td):
    e = O[k]; hh, ll = H[k:k + MAXB], L[k:k + MAXB]
    if d > 0: s_hit, t_hit = ll <= e - sd, hh >= e + td
    else: s_hit, t_hit = hh >= e + sd, ll <= e - td
    si = np.argmax(s_hit) if s_hit.any() else 10**9; ti = np.argmax(t_hit) if t_hit.any() else 10**9
    if si == 10**9 and ti == 10**9:
        j = min(k + MAXB, len(C)) - 1; return "T", d * (C[j] - e), j
    if si <= ti: return "S", None, k + si
    return "W", None, k + ti

rows = []
for pair in PAIRS:
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m = pd.concat(fr).sort_index(); m = m[~m.index.duplicated()][["open", "high", "low", "close"]]
    pip = ms.pip_size_for(pair); sp = SPREAD[pair]
    O, H, L, C = (m[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    h1 = m.resample("1h").agg(ms.AGG).dropna(); d1 = ms.d1_from_h1(h1)
    e50 = d1.close.ewm(span=50, adjust=False).mean()
    d1dir = pd.Series(np.sign(d1.close - e50).to_numpy(), index=d1.index + pd.Timedelta(days=1)).sort_index()
    rng = np.random.default_rng(77)
    for tf, rule, mins in (("H1", "1h", 60), ("H4", "4h", 240)):
        g = m.resample(rule).agg(ms.AGG).dropna()
        sig, _ = ms.signals(g)
        closes = g.index + pd.Timedelta(minutes=mins)
        kk = np.searchsorted(m.index.to_numpy(), closes.to_numpy())   # first M15 candle at/after bar close
        dd = pd.merge_asof(pd.DataFrame(index=closes), d1dir.rename("dd").to_frame(), left_index=True, right_index=True,
                           direction="backward").dd.to_numpy()
        variants = [(s, f) for s in SCH for f in ("all", "d1")]
        if tf == "H4": variants.append(("RND", "all"))
        for s, f in variants:
            if s == "RND":
                dirs = np.where(rng.random(len(g)) < 0.5, 1, -1)
            else:
                b, se = sig[s]; dirs = np.where(b, 1, np.where(se, -1, 0))
                if f == "d1": dirs = np.where(dirs == np.nan_to_num(dd), dirs, 0)
            for mode in ("net", "gross", "net1"):
                sd = (20 - sp) * pip if mode != "gross" else 20 * pip
                td = (40 + sp) * pip if mode == "net" else (20 + sp) * pip if mode == "net1" else 40 * pip
                free = 0
                for i in np.nonzero(dirs)[0]:
                    k = kk[i]
                    if k >= len(C) - 2 or k < free: continue
                    out, mv, j = sim(O, H, L, C, k, int(dirs[i]), sd, td)
                    if mode != "gross":
                        r = -(20 + SLIP) / 20 if out == "S" else (2.0 if mode == "net" else 1.0) if out == "W" else (mv / pip - sp) / 20
                    else:
                        r = -1.0 if out == "S" else 2.0 if out == "W" else (mv / pip) / 20
                    rows.append((pair, tf, s, f, mode, m.index[k], int(dirs[i]), out, r))
                    free = j + 1
    print(pair, len(rows), flush=True)
df = pd.DataFrame(rows, columns=["pair", "tf", "school", "filt", "mode", "time", "d", "out", "r"])
df.to_csv(f"{OUT}/trades.csv.gz", index=False)
