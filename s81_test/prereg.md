# S81 pre-registration (2026-12-05, written before any S81 code output or result)
Question (Mou, 5 Dec 2026, quant/ML brief): can a walk-forward ML filter remove the weak signals of the LIVE rule (v6.44 = S80)
and lift it above costs? One variable only: the ML filter. Everything else = S80 primary exactly.
Context already known: S79 (M15 fractal-break base + ML) FAIL: base -0.097R on 2023-26, ML in-sample AUC 0.89-0.99 vs out-of-sample
0.52-0.63 (overfit), 20 trades in 4 years. S80 base 2023-26: 1144 trades, +0.032R, LB -0.084, A 2020-22 -0.043R.

## Base (frozen = S80 primary)
D1 close vs EMA50 direction; H4 close beyond 20-candle high/low in that direction, closes 08/12/16 UTC; entry next M15 open;
stop 20 pips incl. spread; target net 2R; exit stop / target / 16:30 New York same day; S77 spreads, stop slip 0.2; both in one candle = stop;
one trade at a time per pair.

## Label (Mou's definition)
y = 1 if the target is hit before the stop and before the 16:30 NY exit, else 0. Every S80 signal is a candidate (labelled
independently of overlap); the per-pair one-at-a-time rule is applied after filtering.

## Features (known at the signal H4 close only; M15/H1/H4/D1 built from M15 up to that close)
H4: break size beyond the 20-candle level / ATR14(H4); H4 candle body share; H4 range / ATR14(H4); 20-candle channel width / ATR14(H4);
H4 close - H4 EMA50 / ATR(H4) (signed by d); D1 close - D1 EMA50 / ATR14(D1) (signed); D1 ATR14 in pips; H1 RSI14 signed (50+d*(rsi-50));
H1 ATR14 in pips; M15 return of the last 4 and 16 candles / ATR14(M15) (signed); distance to previous UTC-day high/low in the trade
direction / ATR(H1); hours left until 16:30 NY; close hour; weekday; pair code; direction.

## Model (frozen; stronger regularisation than S79 because S79 overfit)
sklearn HistGradientBoostingClassifier(max_depth=2, learning_rate=0.05, max_iter=100, min_samples_leaf=200,
l2_regularization=1.0, random_state=81).
Walk-forward: test year Y in 2022..2026; train on candidates with time < Jan 1 Y minus 30 days (purge/embargo); predict year Y.
Take a candidate when p >= median of the model's own predictions on its training set (threshold from training data only).
Overfit check reported per year: in-sample AUC vs out-of-sample AUC. If mean (in - out) AUC gap > 0.10, the model is called overfit.

## Judgement on 2023-2026 out-of-sample (filtered, after one-at-a-time per pair)
PASS only if ALL: n >= 150; mean net R > 0; day-block bootstrap (5000, q=0.0025) lower bound > 0; mean R > 0 in 2023-24 AND 2025-26;
PF > 1; filtered mean R > unfiltered S80 mean R on 2023-26; filtered mean R still > 0 at spread x1.5; AUC gap <= 0.10.
Reported (not judged): 2022 OOS; win %; avg win/loss $; expectancy $; max DD $ and % of 200$; break-even spread multiple.
Nothing changes in the skill without a PASS and Mou's yes. ~67 test families so far: a PASS would still be flagged as possible luck.
