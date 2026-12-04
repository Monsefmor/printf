# S76 entry-timing study (pre-registered before any result)
Mou, 4 Dec 2026: find the right entry signals; judge the entry itself, not the spread.
Question: which entry moment makes price go +20 pips in our direction BEFORE -20 pips against us?
Universe: every M15 candle closing 09:45-15:00 New York, 5 pairs (EURUSD GBPUSD USDJPY AUDUSD USDCAD),
Twelve Data M15 2020-02..2026-12, both directions (d=+1 buy, d=-1 sell).
Label: from the close of the candle, scan later M15 candles of the same NY day up to 16:00 NY:
  WIN = high (buy) reaches close+20 pips before low reaches close-20 pips; LOSS = the opposite;
  a candle touching both = LOSS (conservative); neither by 16:00 = TIME (pips at 16:00, capped +-20).
  Base rate expected near 50%. Gross pips = +20 / -20 / time pips. Spread is NOT used to judge entries
  (reported once, as information).
Features (only data closed at the candle close; direction-relative):
  M15: returns over 1/4/16 candles in ATR, RSI14, MACD histogram/ATR, distance to EMA20 and EMA50 in ATR,
  Bollinger %b, Donchian-20 position, body/range, upper and lower wick share, efficiency ratio 20, ATR(M15)/ATR(H1),
  the eight schools E1-E8 (with d and against d), sweep of the previous NY-day low/high today then close back inside,
  distance to previous-day high and low in ATR, distance to the nearest 00/50 round level in pips, minutes since 09:30 NY,
  weekday, pair. H1, H4, D1 (closed bars, merged as of the candle close): EMA20/EMA50 slope in ATR, efficiency ratio 20,
  Donchian-20 position, RSI14, ADX14.
Model: sklearn HistGradientBoostingClassifier(max_depth=4, learning_rate=0.05, max_iter=300, min_samples_leaf=300,
  l2_regularization=1.0, random_state=76). Rule: per pair per NY day take the FIRST candle (either direction) whose
  predicted WIN probability >= threshold t. Choosing t (training data only): fit on 2020-2021, score 2022; t = the
  highest of {0.52,0.54,...,0.70} whose 2022 selection has >= 150 trades, choosing the t with the best 2022 win rate.
  Then refit on 2020-2022, apply t once to 2023-2026.
PASS = on 2023-2026: win rate (WIN / (WIN+LOSS)) >= 55%, day-block bootstrap (5000, quantile 0.0025) lower bound of
  gross pips per trade > 0, win rate >= 53% in 2023-24 AND in 2025-26, n >= 300.
Transparency (not judged): win rate of each school E1-E8 alone in the D1 direction, and of every candle (base rate).
