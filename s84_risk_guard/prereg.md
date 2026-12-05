# S84 pre-registration (2026-12-05, Saturday review) — risk guard on the USD 200 reference
Data: s83/cands.pkl (v6.44 candidates, same-day exit, net R after spread+0.2 slip, usd at 0.01 lot).
Base portfolio: one trade per pair per day (first signal), and one open trade at a time across all pairs (next entry only after the previous exit).
Guard D: no new entry that day once realized day P&L <= -4 USD (2% of 200).
Guard W: no new entry for the rest of the ISO week once realized week P&L <= -8 USD (4% of 200).
Guard DW: both.
Report per period A 2020-22, B 2023-26: n, mean R, total USD, max drawdown USD, removed trades n and mean R.
Decision (fixed now): guard DW becomes a WARNING line on tickets (never a block; standing rule) if in BOTH A and B
max drawdown falls and the removed trades' mean R is <= base mean R + 0.05. Otherwise it is reported only.
No signal, entry, stop or target change. One test, no variants after the result.
