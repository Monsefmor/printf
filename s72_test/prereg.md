# S72 pre-registration (2026-12-04, before any S72 result is seen)
Source: Mou: stop loss must be 20-30 pips.
Engine: identical to S71 s71.py (same pairs, spreads, slippage 0.2, M15 school signals, entry 09:45-15:00 NY, exit at stop/target/16:00 NY close, data td/ 2020-2026), ONE change:
stop = structural S71 stop (16-bar extreme +/- 2 pips); if its distance incl. spread < 20 pips it is widened to exactly 20; if > 30 the candidate is skipped. Target = 2R. One trade per pair per day (first signal).
Variants (only these two):
 V1 Mou model: trade in D1 direction with H4 agreeing (s4 == +1), any H1.
 V2 R5: s4 == +1 and s1 == -1 (H1 correction).
Pass (each): period A (2020-22) and B (2023-26) mean pips > 0, day-block bootstrap LB(0.0025) > 0, n >= 300. Otherwise FAIL.
