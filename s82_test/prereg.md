# S82 pre-registration (2026-12-05, written before any S82 code output or result; Mou's «نعم» to the S81 next step)
One variable changed from S81 (sha afdaa56a...): the LABEL only.
S81 label: target before stop before 16:30 NY. S81 result: the model predicted it (OOS AUC 0.66-0.75, gap 0.08) but picked
high-volatility trades: filtered +0.014R vs base +0.032R on 2023-26, FAIL.
S82 label: y = 1 if the trade's NET R at its exit (stop / target / 16:30 New York) is > 0 after spread and slippage, else 0.
Everything else identical to S81: S80 base rule, candidates, features, model
HistGradientBoostingClassifier(max_depth=2, learning_rate=0.05, max_iter=100, min_samples_leaf=200, l2_regularization=1.0, random_state=81),
walk-forward 2022..2026 with 30-day embargo, threshold = median of the model's predictions on its own training set,
one trade at a time per pair after filtering.
PASS only if ALL on 2023-2026 out-of-sample: n >= 150; mean net R > 0; day-block bootstrap (5000, q=0.0025) lower bound > 0;
mean R > 0 in 2023-24 AND 2025-26; PF > 1; filtered mean R > unfiltered base mean R (+0.032); filtered mean R > 0 at spread x1.5;
mean AUC gap (in - out) <= 0.10. Reported, not judged: 2022, the rejected trades, win %, avg win/loss $, expectancy $, max DD.
About 68 test families: even a PASS is flagged as possible luck; nothing changes in the skill without a PASS and Mou's yes.
