import sys, numpy as np, pandas as pd
df = pd.read_pickle(sys.argv[1]); df["y"] = df.time.dt.year
df["G"] = df.R + df.sp / 20.0 * (df.out != "target") + 0 * df.R   # gross R: add back the spread
df.loc[df.out == "stop", "G"] = -1.0 - 0.0   # gross stop = -1R on mid distance+spread; keep simple: stop -1R gross
df.loc[df.out == "target", "G"] = 2.0 + df.sp / 20.0
df["room"] = np.where(df.d > 0, 1, 1) * df.f_pdx * 0  # placeholder
A, B = df[df.y <= 2022], df[df.y >= 2023]
def line(t, nm):
    return f"{nm:34s} n {len(t):4d} gross {t.G.mean():+.3f}R net {t.R.mean():+.3f}R win(net) {100*(t.R>0).mean():4.1f}% stop {100*(t.out=='stop').mean():4.1f}% target {100*(t.out=='target').mean():4.1f}%"
print(line(A, "ALL A 2020-22")); print(line(B, "ALL B 2023-26"))
feats = {"f_brk": "break size beyond 20-candle level /ATR4", "f_rng": "signal H4 candle range /ATR4",
         "e20": "distance from H4 EMA20 /ATR4", "f_pdx": "room to prev-day high/low /ATR1 (in trade dir)",
         "f_r16": "M15 run last 4h /ATR15 (in dir)", "f_left": "hours left to 16:30 NY"}
for f, nm in feats.items():
    q = A[f].quantile([1/3, 2/3]).to_numpy()
    print(f"\n-- {nm}  (cuts from A: {q[0]:.2f}, {q[1]:.2f})")
    for lo, hi, lab in ((-np.inf, q[0], "low"), (q[0], q[1], "mid"), (q[1], np.inf, "high")):
        print("  A " + line(A[(A[f] > lo) & (A[f] <= hi)], lab)); print("  B " + line(B[(B[f] > lo) & (B[f] <= hi)], lab))
st = df[df.out == "stop"]
print(f"\nstopped trades: {len(st)}; price later reached the ORIGINAL target the same day: {100*st.tgt_after_stop.mean():.1f}%")
print(f"losers (stop) median MFE before stop: {st.mfe.median():.1f} pips; share that were +10 pips first: {100*(st.mfe>=10).mean():.1f}%; +20 first: {100*(st.mfe>=20).mean():.1f}%")
w = df[df.out == "time"]; print(f"time exits: {len(w)}, median MFE {w.mfe.median():.1f} pips, median MAE {w.mae.median():.1f}")
print("gross at 16:30 NY if held from entry regardless of stop/target (pips): A", round(A.gross_eod.mean(),2), "B", round(B.gross_eod.mean(),2))
# room in pips to previous-day extreme vs target 40
df["room_p"] = df.f_pdx * df.f_h1atr
for nm, t in (("A", df[df.y <= 2022]), ("B", df[df.y >= 2023])):
    print(nm, "room <0 (already beyond prev-day extreme):", line(t[t.room_p < 0], ""))
    print(nm, "room 0-40 pips (obstacle before target)   :", line(t[(t.room_p >= 0) & (t.room_p < 40)], ""))
    print(nm, "room >=40 pips (clear path)               :", line(t[t.room_p >= 40], ""))
print("\nexamples: 8 latest stopped trades")
cols = ["pair", "time", "d", "e", "f_brk", "f_rng", "room_p", "mfe", "tgt_after_stop"]
print(df[df.out == "stop"].sort_values("time").tail(8)[cols].round(2).to_string(index=False))
