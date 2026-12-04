# S73 root test (pre-registered before any result)
Question: does the base itself (D1 direction, D1+H4 direction) have an edge in the NY session,
with NO entry school at all? If the base has no gross edge, no school/filter can fix it.
Data/engine/costs identical to S72 (same pairs, spreads, slippage 0.2, same layers.state_of).
Entry: one per pair per day, at the close of the M15 bar ending 09:45 NY, in direction d.
Stop: fixed 20 pips. Exit: target or 16:00 NY close.
Rules: B0 d=D1 ; B1 d=D1 and H4 agrees ; C0 control d=-D1.
Targets tested: T20 (20 pips), T30 (30 pips), TT (no target, time exit only).
Report gross (before spread) and net. Pass = A>0 and B>0 net, LB(0.0025 day-block)>0, n>=300.
Periods A 2020-22, B 2023-26.
