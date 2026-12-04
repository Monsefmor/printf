# S71-R5 pre-registration (2026-12-04, before any R5 result is seen)
Source: Mou's EURUSD example 2026-12-04 (D1 down, H4 down, H1 corrected up after 08:30 NY spike, M15 turned back down).
Data/trade rules: identical to S71 prereg.md (candidates.csv unchanged, sha of prereg dfe46c4c...).
R5 filter: s4 == +1 (H4 with D1) AND s1 == -1 (H1 against D1 = correction); entry = first M15 school signal in D1 direction, 09:45-15:00 NY, one per pair per day.
Pass: both periods (A 2020-22, B 2023-26) mean pips > 0, bootstrap LB(0.0025) > 0, n >= 300. Otherwise FAIL. No other variant run.
