# S79 pre-registration (2026-12-05) — written before any S79 code output or result
Source: Mou's spec (quant intraday engineer, 200$ account, 0.01 lot, no anticipation, confirmation close, R:R >= 1.5,
intraday only, ML only as a walk-forward signal-quality filter with purge/embargo). Mou's limit: max 4 hours per trade.
Data: Twelve Data M15 2020-02..2026-12 (td/), EURUSD GBPUSD USDJPY AUDUSD USDCAD, UTC. H1/H4 resampled; D1 = m15_schools.d1_from_h1.
Spreads (pips): EURUSD 0.8, GBPUSD 1.5, USDJPY 1.2, AUDUSD 1.2, USDCAD 1.5. Stop slippage 0.2 pip. No commission (Standard).

## Base rule (frozen)
1 Higher-frame structure: d = sign(last closed D1 close - D1 EMA50) and it must equal sign(last closed H4 close - H4 EMA50). Else no trade.
2 POI (pullback into value): in the last 16 closed M15 candles price traded against d to the last closed H1 EMA20
  (buy: min low of the 16 candles <= H1 EMA20; sell: max high >= H1 EMA20).
3 Confirmation (no anticipation): the current M15 candle CLOSES beyond the most recent confirmed M15 fractal (2 left / 2 right)
  formed inside those 16 candles, in direction d (buy: close > that fractal high; sell: close < that fractal low), and the
  previous candle had not closed beyond it (first break only).
4 Entry: open of the next M15 candle, d x spread paid. Window: signal candle closes 07:00-16:45 UTC (London + New York).
5 Stop: 1 pip beyond the extreme of the 16 candles (buy: min low - 1 pip). Risk incl. spread must be 8-20 pips, else no trade
  (20 pips x 0.01 lot ~ 1-2$ = <= 1% of 200$).
6 Target: net RR x risk (target distance = RR x risk + spread). Two variants frozen: RR 1.5 and RR 2.0.
7 Exit: stop, target, or market close at min(entry + 4h, 20:45 UTC) (time exit pays spread). Both stop and target in one M15 = stop.
8 Portfolio: one open trade at a time across ALL five pairs (all are USD pairs = one bet); after 2 losses in a UTC day no more trades
  that day (daily cap ~2% = 4$). When two pairs signal on the same candle, the one listed first above is taken.
Dollars: 0.01 lot; pip value 0.10$ (EURUSD GBPUSD AUDUSD), 10/price $ (USDJPY), 0.10/price $ (USDCAD). Account 200$.
Metrics per period: n, win %, avg win $, avg loss $, expectancy $ and R, profit factor, max drawdown $ and % of 200$.

## ML filter (frozen)
Candidates = every base signal that passes rules 1-6 (ignoring rule 8, which is applied after filtering).
Label y = 1 if target hit before stop and before the time exit, else 0 (per RR variant).
Features at the signal close only: M15 returns over 1/4/16 candles / ATR14(M15); RSI14 M15; MACD hist / ATR; distance of close to
  M15 EMA20 and EMA50 / ATR; ATR14(M15)/ATR14(H1); H1 EMA20 slope (5 bars) / ATR(H1); H4 EMA50 distance / ATR(H4);
  D1 EMA50 distance / ATR(D1); risk pips; risk / ATR(M15); body share and wick shares of the signal candle;
  distance to previous UTC-day high and low / ATR(H1); hour UTC; weekday; pair code; direction.
Model: sklearn HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200, min_samples_leaf=100, random_state=79).
Walk-forward: for test year Y in 2022..2026, train on all candidates with time < Jan 1 Y minus 30 days (embargo/purge), predict year Y.
Take a candidate when predicted p >= p_be + 0.03, p_be = 1.0 / (RR + 1.0)  (breakeven win rate for net R wins vs -1R losses).
Overfit check: in-sample AUC vs out-of-sample AUC per year (reported).

## Selection and PASS
RR variant chosen on 2022 walk-forward OOS (filtered, after rule 8) by mean net R. Judged on 2023-2026 OOS:
PASS only if: n >= 100; mean net R > 0; day-block bootstrap (5000, q=0.0025) lower bound > 0; mean R > 0 in 2023-24 AND 2025-26;
profit factor > 1; and filtered mean R > unfiltered base-rule mean R on 2023-2026. Otherwise FAIL.
Information only (not judged): base rule on A 2020-22 and B 2023-26; spread x1.5; London-only (07:00-11:45) vs NY-only (12:00-16:45).
Nothing changes in the skill from this test without a PASS and Mou's yes.
