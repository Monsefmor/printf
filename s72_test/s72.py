"""S72 per prereg.md. usage: python -I s71.py <td_dir> <skill_scripts_dir> <out_dir>"""
import sys, os, glob
import numpy as np, pandas as pd
RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import layers, m15_schools as ms, twelvedata_csv as tdc  # noqa: E402

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
SLIP, AGG = 0.2, ms.AGG


def atr(df, n=14):
    h, l, c = df.high, df.low, df.close
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def run_pair(pi, pair):
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m15 = pd.concat(fr).sort_index()
    m15 = m15[~m15.index.duplicated()][["open", "high", "low", "close"]]
    pip, sp = ms.pip_size_for(pair), SPREAD[pair]
    h1 = m15.resample("1h").agg(AGG).dropna()
    h4 = m15.resample("4h").agg(AGG).dropna()
    d1 = ms.d1_from_h1(h1)
    a1 = atr(h1)
    a1c = a1.copy(); a1c.index = a1c.index + pd.Timedelta(hours=1)  # value known at bar close
    sig, (o, h, l, c) = ms.signals(m15)
    e20 = ms.ema(c, 20)
    close_t = m15.index + pd.Timedelta(minutes=15)
    ny = close_t.tz_convert("America/New_York")
    nym = ny.hour * 60 + ny.minute
    rows, cache = [], {}
    for i in np.where((nym >= 9 * 60 + 45) & (nym <= 15 * 60))[0]:
        if i < 400:
            continue
        t = close_t[i]
        hk = t.floor("1h")
        if hk not in cache:
            cache = {hk: tuple(layers.state_of(layers.closed_only(f, t, m).iloc[-n:])[0]
                               for f, m, n in ((d1, 1440, 120), (h4, 240, 120), (h1, 60, 200)))}
        sd, s4, s1 = cache[hk]
        if sd == 0:
            continue
        d = sd
        k = 0 if d == 1 else 1
        fl = {s: bool(sig[s][k][i]) for s in ms.SCHOOLS if s != "E7"}
        fl["E7"] = bool(ms.fvg(i, d, h, l, c))
        if not any(fl.values()):
            continue
        fo = {s: bool(sig[s][1 - k][i]) for s in ms.SCHOOLS if s != "E7"}
        fo["E7"] = bool(ms.fvg(i, -d, h, l, c))
        entry = c[i] + d * sp * pip
        stop = (l[i - 15:i + 1].min() - 2 * pip) if d == 1 else (h[i - 15:i + 1].max() + 2 * pip)
        risk = d * (entry - stop) / pip
        if risk > 30:
            continue
        if risk < 20:
            risk = 20.0
            stop = entry - d * 20 * pip
        tgt = entry + d * 2 * risk * pip
        end_ny = ny[i].normalize() + pd.Timedelta(hours=16)
        jend = i
        while jend + 1 < len(close_t) and ny[jend + 1] <= end_ny:
            jend += 1
        if ny[jend] != end_ny:  # data gap / last day: exit candle missing
            continue
        res, how = None, "time"
        for j in range(i + 1, jend + 1):
            if (l[j] <= stop) if d == 1 else (h[j] >= stop):
                res, how = -risk - SLIP, "stop"; break
            if (h[j] >= tgt) if d == 1 else (l[j] <= tgt):
                res, how = 2 * risk, "target"; break
        if res is None:
            res = d * (c[jend] - entry) / pip
        av = a1c[a1c.index <= t].iloc[-1] / pip
        r = dict(pair=pair, pcode=pi, t=str(t), day=str(ny[i].date()), d=d, s4=s4 * d, s1=s1 * d,
                 nyh=ny[i].hour, atr=av, risk=risk, ext=d * (c[i] - e20[i]) / pip / av, pips=res, R=res / risk, how=how)
        r.update({f"f{s}": int(v) for s, v in fl.items()})
        r.update({f"o{s}": int(v) for s, v in fo.items()})
        rows.append(r)
    return rows


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    allr = []
    for pi, p in enumerate(PAIRS):
        rr = run_pair(pi, p)
        print(p, len(rr), "candidates", flush=True)
        allr += rr
    pd.DataFrame(allr).to_csv(f"{OUT}/candidates.csv", index=False)
