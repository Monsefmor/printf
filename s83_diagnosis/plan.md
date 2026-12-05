# S83 entry-location diagnosis (2026-12-05, written before running; DIAGNOSIS ONLY, no rule, no skill change)
Trades: the S80 live rule (all candidates as in S81, independent of overlap), same-day exit.
Measured per trade, GROSS (before spread) and NET:
1 lateness: break size beyond the 20-candle level / ATR(H4); H4 signal candle range / ATR(H4); distance from H4 EMA20 / ATR(H4).
2 room: distance from entry to the previous UTC day's high (buy) / low (sell) in pips, compared with the 40-pip target.
3 stop placement: of trades stopped out, the share where price later reached the original target the same day (stop hunted, idea right).
  MFE before exit (pips) of losers: did they go in profit first?
Buckets: terciles fixed on 2020-22 (design), the same cut points applied to 2023-26 (check). A pattern counts only if it holds
in BOTH periods in gross R. Any rule from it waits for the 30 Jan 2027 review as a pre-registered test.
