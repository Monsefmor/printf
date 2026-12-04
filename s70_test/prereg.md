# S70 pre-registration: stop placement and a 60-minute trade (Mou, 4 Dec 2026)

Mou, 4 Dec 2026: «اختبرها»; the trade must not last more than one hour; «وقف الخسارة دائما يكون بعيد 3atr»;
«في جميع الصفقات السعر ينزل ياكل مراكز ستوب لوز ويكمل السعر».
Frozen before any result is seen. Nothing in the skill changes from this test without a PASS and Mou's yes.

## Data
Dukascopy BID M1 candles (UTC), EURUSD GBPUSD USDJPY AUDUSD USDCAD, 2016-01-01 .. 2026-12-03.
M15, H1, H4 resampled in UTC; D1 rebuilt from H1 with the New York 17:00 close (m15_schools.d1_from_h1).
Periods: P1 2016-2019, P2 2020-2022, P3 2023-2026.
Days with missing files are skipped (reported).

## Entry (identical in every variant) = v6.41 practice entry, scripts/m15_schools.py as installed
Trend: layers.state_of on D1 (last 120 closed), H4 (last 120 closed), H1 (last 200 closed); all equal and non-zero.
Signal: an M15 candle closing at time t gives any school E1-E8 in the trend direction (m15_schools.signals + fvg on
the last 400 closed M15 candles). Entry window: t from 12:00 to 16:30 UTC (13:00-17:30 Morocco). First signal per
pair per day only (whether or not its stop range passes; a signal whose stop is out of range is no trade that day).
Entry price: M15 close + d x spread (bid-frame convention of the skill: the spread is paid at entry, all levels
trigger on bid). Spreads (pips): EURUSD 0.8, GBPUSD 1.5, USDJPY 1.2, AUDUSD 1.2, USDCAD 1.5. Stop slippage 0.2 pip.
Simulation on M1 bid; a minute touching both stop and target counts as the stop.

## Variants
V0 reference (S69 replica): stop 2 pips beyond the last 4 M15 candles, 5-30 pips incl. spread; target net 2R;
   exit at stop, target or 16:30 New York.
V1 = V0 stop and target, plus time exit 60 minutes after entry (M1 bid close).
V2 stop 1.0 x ATR14(H1, closed) from the M15 close (min 5 pips, no max); target net 2R; time exit 60 min.
V3 stop 3.0 x ATR14(H1, closed); target net 2R; time exit 60 min.
V4 stop 3.0 x ATR14(H1, closed); target net 2R; exit at stop, target or 16:30 New York.

## Metric and pass line
Primary: net pips per trade (Mou trades a fixed 0.01 lot, so pips = money). Also reported: R per trade, win rate,
share of trades closed by time, trades.
PASS for a variant V1-V4: mean net pips per trade > 0 in each of P1, P2, P3 AND the pooled 99% lower bound
(one-sided, Bonferroni over 4) of a day-block bootstrap (5,000 resamples, seed 70) > 0 AND >= 300 trades.
Otherwise FAIL. V0 is only the check that this data reproduces S69 (about -0.116R, 36% winners).
Stop-hunt measure (Mou's question), on V0 trades that hit the stop: share where price then reached the original
target before 16:30 New York the same day.

## Amendment A1 (4 Dec 2026, before any data was downloaded or any result seen)
Dukascopy refused this environment (HTTP 503, rate limit: 1 file of ~17,000). Data source changed to Twelve Data
(Mou's connector) M15 candles, 2020-01-30 .. 2026-12-03 (its earliest M15 date; M5 starts only 2020-03-18 and
would need ~3x the calls). Consequences, fixed now:
- Periods: P2 2020-2022 and P3 2023-2026 only; PASS needs both periods > 0 (P1 does not exist).
- Simulation on M15 candles instead of M1: a candle touching both stop and target counts as the stop; the
  60-minute exit is the close of the 4th M15 candle after entry; the 16:30 New York exit is the close of the
  candle ending at 16:30 New York. The stop-hunt measure uses the same M15 candles.
- Twelve Data quotes are mid/bid-like; the same fixed spreads are charged. Data timestamps converted to UTC.
Rules, variants, metric, bootstrap and pass line otherwise unchanged. s70.py gets a loader for the CSVs only.
