# S74 direction-source screen (pre-registered before any result)
Goal: find a direction source that predicts the NY session (S73 showed D1/H4 does not).
Engine identical to S73: 5 pairs, same spreads, slip 0.2 on stops, one entry per pair per day at close
of the M15 bar ending 09:45 NY, fixed stop 20 pips, exit at target or 16:00 NY. Targets T20, T30, TT(time only).
Direction sources (all use only data closed by 09:45 NY; NY calendar days):
 LON  sign(close@09:45 - open of bar starting 03:00 NY)                (London move)
 PDB  +1 if close@09:45 > prev NY-day high, -1 if < prev NY-day low, else no trade
 RNG  pos of close@09:45 in today's 00:00-09:45 range: >=0.75 -> +1, <=0.25 -> -1, else no trade
 ON   sign(close@09:45 - close of prev day 16:00 NY bar)               (overnight move)
 OPN  sign(close - open) of the 09:30-09:45 bar                         (opening drive)
Each source in two modes: F = follow (d = sign), R = reverse (d = -sign). 5 x 2 x 3 = 30 combos.
Procedure: rank all 30 combos on A (2020-2022) by net pips/trade (n_A>=300 required).
Only the single best A combo is tested on B (2023-2026). No other combo is judged on B.
PASS = best combo has B net > 0 and B day-block bootstrap LB(0.0025) > 0 and n_B >= 300.
All 30 are printed for transparency only. If FAIL: conclusion = no direction edge found in NY session.
