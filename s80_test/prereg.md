# S80 pre-registration (2026-12-05, written before any S80 result)
Question (Mou, 5 Dec 2026): v6.43 holds H4-break trades up to 14 days; Mou is a day trader: «لا اريد صفقات تبقى اليوم بأكمله أو أكثر», 4h not mandatory.
Rule tested = v6.43 h4_breakout exactly (D1 EMA50 direction, H4 close beyond 20-candle high/low, stop 20 pips incl. spread, target net 2R, S77 spreads, slip 0.2, both hit in one candle = stop, one trade at a time per pair) with ONE change:
- exit at the stop, the target, or 16:30 New York of the entry day (DST-aware, America/New_York), at that M15 close.
- entries only at the 08:00, 12:00, 16:00 UTC H4 closes; 20:00 dropped a priori (0.5-1.5 h left before 16:30 NY).
Reported alongside (not selectable): 20:00 kept; the v6.43 14-day hold.
Data: Twelve Data M15 2020-2026, five pairs. Periods A 2020-22, B 2023-26.
Metrics: n, win%, avg win/loss $ at 0.01 lot, expectancy $, R, PF, total $, max DD $ and % of 200, bootstrap 0.25% LB by day.
Decision: the same-day exit is Mou's constraint and goes into the live rule whatever the result; the result decides only the wording (edge or no edge). "Edge" requires B mean>0, LB>0, both B halves>0, PF>1.
