"""S70: stop placement and a 60-minute trade on the v6.41 practice entry. See prereg.md (frozen first).
usage: python -I s70.py <raw_dir> <skill_scripts_dir> <out_dir>"""
import sys, os, glob, lzma, struct, json
import numpy as np, pandas as pd

RAW, SCR, OUT = sys.argv[1:4]
sys.path.insert(0, SCR)
import layers, m15_schools as ms  # noqa: E402

PAIRS = ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD", "USDCAD"]
SPREAD = dict(EURUSD=0.8, GBPUSD=1.5, USDJPY=1.2, AUDUSD=1.2, USDCAD=1.5)
SLIP = 0.2
AGG = ms.AGG


def load(pair):
    pt = 1e-3 if pair.endswith("JPY") else 1e-5
    frames, missing = [], 0
    for f in sorted(glob.glob(f"{RAW}/{pair}/*.bi5")):
        day = pd.Timestamp(os.path.basename(f)[:8], tz="UTC")
        b = open(f, "rb").read()
        if not b:
            missing += 1
            continue
        d = lzma.decompress(b)
        a = np.frombuffer(d, dtype=">i4").reshape(-1, 6)
        t = day + pd.to_timedelta(a[:, 0].astype(np.int64), unit="s")
        v = np.frombuffer(d, dtype=">f4").reshape(-1, 6)[:, 5]
        df = pd.DataFrame({"open": a[:, 1] * pt, "close": a[:, 2] * pt, "low": a[:, 3] * pt, "high": a[:, 4] * pt,
                           "vol": v}, index=t)
        frames.append(df[df.vol > 0])
    m1 = pd.concat(frames).sort_index()
    m1 = m1[~m1.index.duplicated()]
    return m1[["open", "high", "low", "close"]], missing


def load_td(pair):
    """Amendment A1: Twelve Data M15 (Sydney time) -> UTC via the skill's own twelvedata_csv.parse."""
    import twelvedata_csv as tdc
    fr = [tdc.parse(open(f).read()) for f in sorted(glob.glob(f"{RAW}/{pair}/*.txt"))]
    m = pd.concat(fr).sort_index()
    return m[~m.index.duplicated()][["open", "high", "low", "close"]], 0


def atr(df, n=14):
    h, l, c = df.high, df.low, df.close
    tr = pd.concat([h - l, (h - c.shift()).abs(), (l - c.shift()).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean()


def run_pair(pair):
    m1, missing = load_td(pair) if os.environ.get('S70_SRC') == 'td' else load(pair)  # A1: bars = M15
    pip = ms.pip_size_for(pair)
    sp = SPREAD[pair]
    m15 = m1 if os.environ.get("S70_SRC") == "td" else m1.resample("15min").agg(AGG).dropna()
    h1 = m1.resample("1h").agg(AGG).dropna()
    h4 = m1.resample("4h").agg(AGG).dropna()
    d1 = ms.d1_from_h1(h1)
    a1 = atr(h1)
    sig, (o, h, l, c) = ms.signals(m15)  # whole-history indicators (EMA/RSI converge; S69 style)
    close_t = m15.index + pd.Timedelta(minutes=15)
    mins = close_t.hour * 60 + close_t.minute
    ny = close_t.tz_convert("America/New_York")
    m1i = m1.index
    mh, ml, mc = m1.high.to_numpy(), m1.low.to_numpy(), m1.close.to_numpy()
    trades, done_day, st_cache = [], set(), {}
    for i in np.where((mins >= 720) & (mins <= 990))[0]:
        t = close_t[i]
        day = t.normalize()
        if day in done_day or i < 400:
            continue
        hk = t.floor("1h")
        if hk not in st_cache:
            sd = layers.state_of(layers.closed_only(d1, t, 1440).iloc[-120:])[0]
            s4 = layers.state_of(layers.closed_only(h4, t, 240).iloc[-120:])[0]
            s1 = layers.state_of(layers.closed_only(h1, t, 60).iloc[-200:])[0]
            st_cache = {hk: (sd, s4, s1)}
        sd, s4, s1 = st_cache[hk]
        if not (sd == s4 == s1 != 0):
            continue
        d = s4
        k = 0 if d == 1 else 1
        fired = [s for s in ms.SCHOOLS if s != "E7" and bool(sig[s][k][i])]
        if ms.fvg(i, d, h, l, c):
            fired.append("E7")
        if not fired:
            continue
        done_day.add(day)  # first signal per pair per day
        close = c[i]
        entry = close + d * sp * pip
        lastl, lasth = l[i - 3:i + 1].min(), h[i - 3:i + 1].max()
        av = a1[a1.index + pd.Timedelta(hours=1) <= t].iloc[-1]
        stops = {}
        s_struct = lastl - 2 * pip if d == 1 else lasth + 2 * pip
        r = d * (entry - s_struct) / pip
        if 5 <= r <= 30:
            stops["V0"] = stops["V1"] = s_struct
        for v, mult in (("V2", 1.0), ("V3", 3.0), ("V4", 3.0)):
            s = close - d * mult * av
            if d * (entry - s) / pip < 5:
                s = entry - d * 5 * pip
            stops[v] = s
        j0 = m1i.searchsorted(t)  # first M1 bar after entry
        ny_end = (ny[i].normalize() + pd.Timedelta(hours=16, minutes=30)).tz_convert("UTC")
        j_ny = m1i.searchsorted(ny_end)  # bars before 16:30 NY
        j_60 = m1i.searchsorted(t + pd.Timedelta(minutes=60))
        if j_ny >= len(m1i):  # bug fix: signal on the last data day, its exit lies beyond the data
            continue
        for v, s in stops.items():
            risk = d * (entry - s) / pip
            tgt = entry + d * 2 * risk * pip
            jend = j_60 if v in ("V1", "V2", "V3") else j_ny
            res, how = None, "time"
            for j in range(j0, max(jend, j0 + 1)):
                hs = ml[j] <= s if d == 1 else mh[j] >= s
                ht = mh[j] >= tgt if d == 1 else ml[j] <= tgt
                if hs:
                    res, how = -risk - SLIP, "stop"
                    break
                if ht:
                    res, how = 2 * risk, "target"
                    break
            if res is None:
                jx = max(jend, j0 + 1) - 1
                res = d * (mc[jx] - entry) / pip
            hunt = None
            if v == "V0" and how == "stop":
                hunt = bool(((mh[j + 1:j_ny] >= tgt) if d == 1 else (ml[j + 1:j_ny] <= tgt)).any())
            trades.append(dict(pair=pair, t=str(t), var=v, d=d, schools="+".join(fired), risk=risk,
                               pips=res, R=res / risk, how=how, hunt=hunt))
    return trades, missing


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    allt, miss = [], {}
    for p in PAIRS:
        tr, miss[p] = run_pair(p)
        allt += tr
        print(p, len(tr), "rows, empty files", miss[p], flush=True)
    pd.DataFrame(allt).to_csv(f"{OUT}/trades.csv", index=False)
    json.dump(miss, open(f"{OUT}/missing.json", "w"))
