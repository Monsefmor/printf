# S78 pre-registration (2026-12-05) — written before any S78 result
Why: Mou cannot hold a trade more than 4 hours. S77/v6.43 held up to 14 days. Re-test every S77 entry with a 4-hour cap.
Same as S77 (data, pairs, spreads, schools E1-E5,E8 on H1 and H4, all / d1 filter, RND on H4, entry next M15 open,
stop 20 pips incl. spread, slippage 0.2, both-hit = stop, one trade at a time per pair), EXCEPT:
- max hold = 16 M15 candles (4 hours); at the cap the trade closes at the M15 close (net of spread).
- two targets: RR2 (40 net, as S77) and RR1 (20 net).
Selection: best net mean R on A (2020-22) with n>=150, excluding RND. Check on B (2023-26).
PASS only if B mean>0, day-bootstrap LB(q=0.0025)>0, 2023-24>0, 2025-26>0, n>=150. Otherwise FAIL: no entry rule
with a 20-pip stop and <=4h hold is added; the skill says so.
