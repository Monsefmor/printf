# S75 ML with market phase + direction sources + schools (pre-registered before any result)
Sample: one decision per pair per day at close of the M15 bar ending 09:45 NY (same engine as S73/S74:
5 pairs, same spreads, slip 0.2 on stops, fixed stop 20 pips, exit target or 16:00 NY).
Each pair-day gives two rows: d=+1 and d=-1. Label = net pips of that direction.
Features (direction-relative: signed features multiplied by d, range positions mirrored for d=-1):
 Market phase on D1, H4, H1 (closed bars only): ADX14, Kaufman efficiency ratio 20 (signed),
   position in 20-bar range, EMA50 slope over 5 bars in ATR (signed), Bollinger width / its 100-bar median
   (compression = accumulation), ATR5/ATR50, layers.state_of (signed),
   phase label: trend-with-d / trend-against-d / range-at-bottom (accumulation for d) /
   range-at-top (distribution for d) / range-middle  [range = ER<0.3 and ADX<20].
 Day context: prev-day return/ATR (signed), prev-day range/ATR, prev-day close location (mirrored),
   swept prev-day low before 09:45 / swept prev-day high (mirrored = liquidity grab against/for d),
   London move/ATR (signed), overnight move/ATR (signed), position in today 00:00-09:45 range (mirrored),
   today range so far/ATR, Asian range/ATR, London broke Asian high / low (mirrored), 09:30 bar body/ATR (signed).
 Schools: E1..E8 fired in d within last 4 M15 bars (each 0/1), same for opposite direction.
 Other: H1 ATR in pips, spread/ATR, weekday, pair one-hot.
Model: sklearn HistGradientBoostingRegressor(max_depth=3, learning_rate=0.03, max_iter=300,
   min_samples_leaf=200, l2_regularization=1.0, random_state=75). No tuning.
Exit choice (inside training data only): fit on 2020-2021, validate on 2022 for exits T20, T30, TT;
   pick the exit with best 2022 net/trade of the trade rule. Then refit on 2020-2022 with that exit.
Trade rule: per pair-day take the direction with the higher prediction, only if prediction > 0.
Test once on 2023-2026 (period B).
PASS = B net > 0 AND 2023-24 net > 0 AND 2025-26 net > 0 AND day-block bootstrap LB(0.0025) > 0 AND n_B >= 300.
