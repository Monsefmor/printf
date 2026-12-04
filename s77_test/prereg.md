# S77 entry test on H1/H4, trade held until stop or target (pre-registered before any result)
Mou, 4 Dec 2026: stop testing in circles; fix the entry. S73-S76 judged entries inside one NY day (forced close 16:00).
This test removes only that: same stop 20 pips, target 2R, the trade stays open until stop or target (max 10 trading days).
Data: Twelve Data M15 2020-02..2026-12, EURUSD GBPUSD USDJPY AUDUSD USDCAD. H1 and H4 bars resampled from M15 (UTC).
Signals on the CLOSED H1 or H4 bar (m15_schools.signals code, unchanged): E1 Donchian-20 break, E2 EMA20 pullback,
  E3 RSI 40/60 cross, E4 MACD cross, E5 engulfing, E8 Bollinger re-entry. (E6 Asian range and E7 FVG are M15-only, not used.)
Filter variants: "all" = every signal; "d1" = only in the direction of the last closed D1 bar vs its EMA50 (close>EMA50 buy only).
Entry: open of the first M15 candle after the signal bar closes. One open trade at a time per (pair, TF, school, filter).
Exit on M15 path: stop and target on mid prices. Net: stop distance = 20 - spread (loss = -20 pips with spread = -1R, plus 0.2
  pip slippage on stops), target distance = 40 + spread (gain = +40 net = +2R). Both touched in one M15 candle = stop.
  Neither within 10 trading days (960 M15 candles) = close at market, R = (pips - spread)/20.
Gross (information, spread 0, no slippage): stop 20, target 40 on mid.
Spreads: EURUSD 0.8, GBPUSD 1.5, USDJPY 1.2, AUDUSD 1.2, USDCAD 1.5.
24 variants = 2 TF x 6 schools x 2 filters, all 5 pairs pooled per variant.
Selection on design A (2020-2022) only: the variant with the highest mean net R among those with >= 150 trades in A.
PASS = the selected variant on holdout B (2023-2026): mean net R > 0, day-block bootstrap (5000, quantile 0.0025) lower bound > 0,
  mean net R > 0 in 2023-24 AND in 2025-26, n >= 150.
Transparency (not judged): all 24 variants on A and B, gross and net win rate; random-entry baseline (coin direction at every H4 close).
