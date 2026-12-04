# S71 pre-registration: Mou's pullback model + combining schools with machine learning (4 Dec 2026)

Mou, 4 Dec 2026: analysis D1 -> H4 -> H1, entry on M15; D1 up while H4 down is a correction; we must know when
to enter; trade the New York session (open to close), 4-5 winning trades are enough; test the schools combined;
«لذلك أضفنا التعلم الآلي». Frozen and hashed before any S71 result is seen. Nothing in the skill changes
without a PASS and Mou's yes.

## Data (same files as S70 amendment A1)
Twelve Data M15, EURUSD GBPUSD USDJPY AUDUSD USDCAD, 2020-01-30 .. 2026-12-03, converted to UTC.
H1/H4 resampled from M15; D1 from H1 with the 17:00 New York close (m15_schools.d1_from_h1).
Periods: A 2020-2022, B 2023-2026.

## Common trade rules
Direction d = D1 state (layers.state_of, last 120 closed D1). d = 0 -> no trade.
Entry window: M15 candle closing between 09:45 and 15:00 New York time (NY stock-exchange session).
Signal: any school E1-E8 fires in direction d on that candle (m15_schools.signals + fvg, as v6.41).
Entry price: candle close + d x spread. Spreads EURUSD 0.8, GBPUSD 1.5, USDJPY 1.2, AUDUSD 1.2, USDCAD 1.5 pips.
Stop: 2 pips beyond the lowest low (buy) / highest high (sell) of the last 16 M15 candles (the correction leg);
risk incl. spread 5-40 pips, otherwise no trade on that candle. Stop slippage 0.2 pip.
Target net 2R. Exit at stop, target, or the close of the candle ending 16:00 New York.
A candle touching both stop and target = stop. At most one trade per pair per day (max 5 per day in total).

## Rule variants (first qualifying candle per pair per day)
R1 pullback (Mou's model): H4 state = -d (correction) AND H1 state = d (H1 has turned back) AND signal.
R2 pullback, no H1 condition: H4 state = -d AND signal.
R3 all aligned (v6.41 trend filter in the NY window, control): H4 = H1 = d AND signal.

## ML variant (schools combined by machine learning)
Candidates: every candle meeting the common rules (d != 0, signal, risk in range), any H4/H1 state.
Features: s4*d, s1*d, the 8 school flags in direction d, the 8 flags in direction -d, NY hour, pair code,
ATR14(H1)/pip, risk pips, M15 close minus EMA20 in ATR units. Label: the trade's net pips.
Model: sklearn HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, max_depth=3, random_state=71),
trained ONCE on candidates 2020-01-30..2023-12-31; tested ONCE on 2024-01-01..2026-12-03.
ML rule: first candle per pair per day with predicted net pips > 0.

## Metric and pass line
Net pips per trade (fixed 0.01 lot: pips = money). Also R, win rate, trades per day.
Bonferroni over 4 (R1, R2, R3, ML); day-block bootstrap, 5,000 resamples, seed 71, one-sided 99% -> quantile 0.0025.
R1-R3 PASS: mean > 0 in A and in B AND bootstrap lower bound > 0 AND >= 300 trades.
ML PASS: mean > 0 in 2024 and in 2025-2026 AND bootstrap lower bound on the test set > 0 AND >= 200 trades.
Otherwise FAIL. The result is reported to Mou as it comes, pass or fail.
