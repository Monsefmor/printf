# Methodology gaps in a retail intraday FX backtesting program (M15, 5 majors, 2020-2026)

Research notes. Note on sourcing: in this session, direct page fetches to support.twelvedata.com, qoppac.blogspot.com (Carver's blog), mql5.com and wikipedia.org were blocked by the network allowlist. Several findings below therefore come from search-result abstracts and summaries of those pages, not full-text reads. Those findings are flagged "(abstract/snippet level)". The power calculations are my own arithmetic (normal approximation) and are labelled as inferences.

Setup being evaluated: Twelve Data M15 OHLC; train 2020-22 / test 2023-26; fixed spread 0.8-1.5 pips plus 0.2 pip stop slippage; stop checked first when a bar touches both levels; flat at 16:00 NY; day-block bootstrap lower bound at q=0.0025; pass needs both periods positive, LB>0 and n>=300; fixed 20-30 pip stops; best gross edges about +0.3 to +0.9 pips/trade.

## Data issues: aggregator M15 OHLC vs broker bid/ask, intrabar ordering, variable spreads, rollover/weekend gaps

### Takeaway
Twelve Data FX is a composite mid price, not a broker-executable quote, so a fixed spread charged on mid is the right structure. The biases it leaves (stop-first ordering, mid-triggered stops, spread variation by hour, feed deviations) are each probably well under 1 pip per trade for 20-30 pip stops on M15, and they run in both directions. They cannot turn a +0.3 to +0.9 pip gross edge into a profit against a 0.8-1.5 pip spread. The exception is entries clustered at session opens or news, where real spreads are wider than the fixed assumption, so the backtest is optimistic there.

### Cited Findings
- Twelve Data says it reports the mid price by default (the average of bid and ask), while brokers may show bid, ask or last. Its output is described as a "consensus price, not an exchange-specific or broker-executable quote" (abstract/snippet level). — [Twelve Data support: price deviations in commodities and forex](https://support.twelvedata.com/en/articles/11850499-understanding-price-deviations-in-commodities-and-forex-data)
- The composite feed computes a midpoint per source from that source's latest bid/ask, or reconstructs it from order-book or trade data. It then weights sources by reliability, liquidity and latency. Forex API v2 aggregates over 60 liquidity providers, prime brokers and central banks (snippet level). — [Twelve Data: how the composite currency feed works](https://support.twelvedata.com/en/articles/12528665-how-the-composite-currency-feed-works); [Twelve Data: Forex API v2](https://support.twelvedata.com/en/articles/12520817-forex-api-v2)
- OHLC cannot show which of stop or target came first inside a bar. A defensible bar-level simulator either assumes the stop first (pessimistic) or drops to tick data. Choosing the target first is an optimistic look-ahead (snippet level). — [MQL5 blog: look-ahead bug turned PF 1.2 into 3.9](https://www.mql5.com/en/blogs/post/780024)
- One comparison of real ticks against 1-minute OHLC found the bias is not always optimistic: one EA looked dead on OHLC but was profitable on real ticks. Bar-close trend followers came out "essentially the same" under both models. When stop and target sit inside the same bar, neither model is reliable and fills should be inspected (snippet level). — [MQL5 blog: real ticks vs 1-minute OHLC](https://www.mql5.com/en/blogs/post/772620)
- NinjaTrader's historical fills use OHLC only. Its conservative handling gives a trade the loss when both levels lie inside one bar. — [NinjaTrader forum: stop and profit on same bar](https://forum.ninjatrader.com/forum/ninjatrader-8/strategy-development/1087741-stop-and-profit-on-same-daily-bar-during-back-test); [NinjaTrader forum: SL/TP handling in backtesting](https://forum.ninjatrader.com/forum/ninjatrader-8/strategy-development/1262218-handling-of-stop-loss-and-take-profit-levels-in-backtesting)
- Timezone misalignment between bar data and broker server time is a real source of error. One practitioner had to derive a 7-hour offset empirically (snippet level). — [MQL5 blog](https://www.mql5.com/en/blogs/post/780024)
- Spreads widen sharply around the 17:00 NY rollover. A broker blog puts EURUSD at 2.5-5.0 pips between 17:00 and 17:05 EST against roughly 0.2 pips in the daytime. Trader reports describe spikes up to about 16 pips, and the widening can trigger stops without a real price move. Magnitudes vary by source and broker and are not independently verified. — [FXNX: spread widening at rollover](https://fxnx.com/en/blog/spread-widening-rollover-hourly-cost-pattern-measured); [BabyPips forum: spreads go crazy at 5pm](https://forums.babypips.com/t/spreads-go-crazy-at-5-pm-est/34447)
- Brokers publish historical spread and price data that can replace a fixed-spread assumption. — [FOREX.com trade prices transparency](https://www.forex.com/en/about-us/financial-transparency/trade-prices/)

### Inferences
- **Mid data plus a fixed spread is roughly right on average, but blind to timing.** With mid data, charging one full spread per round trip is correct: half at entry and half at exit. Check the code does not charge two spreads, which would be overly pessimistic, or only half, which would be optimistic. The residual issue is that real spreads vary by hour. Entries at the Asian open, at 17:00-18:00 NY, or within about 5 minutes of tier-1 news pay several times the average spread. If signals cluster at session breaks such as the London open or the NY 08:30 data release, the fixed spread understates cost. This bias runs against the strategies, so it cannot rescue them.
- **Stop triggering on mid is slightly optimistic.** A long stop really triggers on the bid (mid minus half the spread) and a short stop on the ask. A mid-triggered stop is hit about 0.4-0.75 pips later than reality. That understates stop-outs a little and does not change verdicts.
- **Stop-first ordering is a measurable bias, not just a theoretical one.** It only matters for bars whose range covers both the stop and the target. With 20-30 pip stops on M15, those bars are rare outside news. Recommended check: count ambiguous bars per strategy. If fewer than about 2-3% of trades are affected, the worst-case swing is about (fraction) x (stop + target), for example 2% x 50 pips = 1 pip/trade. Re-resolve those bars on M1 data, for example from the same vendor or Dukascopy. This is the one data bias that could plausibly move a marginal strategy by a pip, so it is worth quantifying.
- **Exiting at 16:00 NY already avoids the 17:00 rollover spread spike and swap.** That is a strength of the design. Weekend gaps do not apply to intraday flat-by-16:00 trades.
- **Composite vs broker feed.** Highs and lows of a consensus mid can differ from a specific broker's bid/ask wicks. Stops that are "barely touched" in one feed may not be in the other. This is noise of roughly ±0.5 pip and does not bias in a known direction.

### Gaps
- I could not open Twelve Data's documentation to confirm whether historical M15 bars (not just quotes) are mid, or how the vendor treats missing minutes and weekend opens. Verify with a sample comparison against a broker's bid/ask history.
- I found no published study quantifying the M15-vs-tick bias specifically for 20-30 pip stops on FX majors. The figures above are my estimates.

## Statistical power and multiple testing: is LB(q=0.0025) with n>=300 too strict? DSR, Harvey-Liu

### Takeaway
The pass rule has very low power for edges of about 1 pip net. At n=300 and a per-trade standard deviation near 20 pips, the probability of passing a true +1 pip/trade edge is about 3%. Even a +2 pip edge passes only about 14% of the time. So "failed" does not prove "no edge" for small edges. However, the observed gross edges (+0.3 to +0.9) are below cost, so the point estimates of the net edge are negative. Low power does not overturn those rejections; it only means the program could never have confirmed a 1-pip net edge with a few hundred trades. The strict quantile is a defensible, informal multiple-testing correction given how many families were tried.

### Cited Findings
- The Deflated Sharpe Ratio (Bailey and López de Prado, Journal of Portfolio Management 2014, 40(5)) corrects for selection bias under multiple testing and for non-normal returns, and accounts for sample length. It benchmarks against the expected maximum Sharpe ratio across N trials rather than zero (abstract level). — [SSRN 2460551](https://papers.ssrn.com/abstract=2460551); [Deflating the Sharpe Ratio](https://dx.doi.org/10.2139/ssrn.2465675)
- The DSR cannot correct biases that affect every configuration uniformly, such as look-ahead bias. — [arXiv 2507.07107 (search summary)](https://arxiv.org/pdf/2507.07107)
- Harvey and Liu ("Backtesting", 2015) convert the Sharpe ratio to a t-ratio and apply a multiple-testing haircut. A t of 3.0 is highly significant for one test but may not be after multiple testing. The haircut is nonlinear: high Sharpe ratios are penalized moderately and marginal ones heavily. They argue a flat 50% haircut is a mistake (snippet level). — [Harvey and Liu, Backtesting (Duke PDF)](https://people.duke.edu/~charvey/Research/Published_Papers/P120_Backtesting.PDF); [Man Institute summary](https://www.man.com/maninstitute/backtesting)
- A CFA Institute review notes Harvey and Liu's reported Sharpe ratios ignore transaction costs and are therefore overstated. — [CFA Institute digest](https://rpc.cfainstitute.org/research/cfa-digest/2016/03/backtesting-digest-summary)
- Bailey, Borwein, López de Prado and Zhu ("The Probability of Backtest Overfitting", Journal of Computational Finance 20(4), 2017) say standard hold-out methods "tend to be unreliable and inaccurate" for investment backtests. They propose CSCV to estimate the probability of backtest overfitting (PBO). — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253); [Risk.net](https://www.risk.net/journal-of-computational-finance/2471206/the-probability-of-backtest-overfitting)

### Inferences (own calculations, normal approximation, one-sided test, 80% power)
- **Trades needed:** n ≈ ((z_alpha + z_power) × sd / mu)².

  | True net edge mu (pips/trade) | sd (pips) | n at α=0.05 | n at α=0.025 | n at α=0.0025 (current rule) |
  |---|---|---|---|---|
  | 0.5 | 20 | ~9,900 | ~12,600 | ~21,300 |
  | 1.0 | 15 | ~1,400 | ~1,800 | ~3,000 |
  | 1.0 | 20 | ~2,500 | ~3,100 | ~5,300 |
  | 1.0 | 25 | ~3,900 | ~4,900 | ~8,300 |
  | 2.0 | 20 | ~620 | ~790 | ~1,330 |

- **Power of the current rule (sd 20, α=0.0025):**

  | n | +0.5 pip edge | +1 pip edge | +2 pip edge |
  |---|---|---|---|
  | 300 | 1% | 3% | 14% |
  | 1,000 | 2% | 11% | 64% |
  | 3,000 | 7% | 47% | >99% |

  At α=0.05 and n=300, the power for a +1 pip edge is still only about 22%. A day-block bootstrap widens the interval further when trades within a day are correlated, for example the same signal on 5 USD pairs. The effective n is then lower than the trade count.
- **Is q=0.0025 too strict?** For a single pre-registered hypothesis, yes: it is about z=2.8. For a program that has tried many families (indicators, SMC/ICT, D1/H4 trend, session direction, ML with about 80 features), a threshold near t≈3 is close to what Harvey-Liu-style corrections recommend, so it is not unreasonable. Better practice is to report the DSR or a Harvey-Liu haircut using the actual count of variants tried across all pre-registrations, instead of a fixed quantile. Also report the confidence interval of the net edge, not just pass/fail, so "inconclusive" is distinguished from "rejected".
- **What could change conclusions:**
  1. An edge of +1 to +2 pips net per trade on the *test* set would be missed at n of 300-1,000. Pooling 5 pairs and 6 years helps.
  2. Requiring "both periods positive" adds another hurdle on top of the bootstrap. For a true small edge, the chance that each 3-year sub-period is positive may only be about 60-80%. This compounds false negatives.
  3. In the other direction, without a running count of all variants tried (including informal peeks before pre-registration), a single pass would be likely to be a false positive. The sha256 pre-registration prevents rewriting a hypothesis but not the "garden of forking paths" across registrations.
- **Bottom line for this program:** Because gross edge is below spread, no plausible power fix converts these results into passes. Low power matters only for future candidates whose gross edge is at least about 2 pips above cost.

### Gaps
- I could not fetch the full DSR or Harvey-Liu texts to quote exact formulas. The method descriptions are from abstracts and summaries.
- The actual per-trade standard deviation should be measured from the program's trade logs. With a fixed 20-30 pip stop and a time exit, it is likely about 12-22 pips, which is my estimate.

## Walk-forward vs single split, regime change, CPCV for ML

### Takeaway
A single 2020-22 / 2023-26 split is one path through history and is fragile to regime change: 2020-22 spans COVID, zero rates and then the 2022 hikes, while 2023-26 is a higher-rate regime. Evidence from synthetic tests favors combinatorial purged cross-validation (CPCV) over walk-forward for controlling ML overfitting. Walk-forward remains the realistic deployment simulation. For the ~80-feature gradient-boosting model, purging and embargo matter more than the choice of split scheme.

### Cited Findings
- Arian et al. (Knowledge-Based Systems, 2024, DOI 10.1016/j.knosys.2024.112477) compared out-of-sample testing methods in a synthetic controlled environment. CPCV gave lower PBO and higher DSR test statistics than traditional methods. Walk-forward showed "weaker false-discovery prevention" with more temporal variability. The results were also checked on S&P 500 data (abstract level). — [Scribd copy of SSRN 4778909](https://www.scribd.com/document/725401650/SSRN-id4778909)
- A 2025 paper summarizes Arian et al. as favoring CPCV for overfitting control while noting walk-forward is the industry standard for realistic trading. That framing is the citing author's. — [arXiv 2512.12924](https://arxiv.org/pdf/2512.12924)
- Purging removes training observations whose labels overlap the test period. An embargo adds a buffer after the test set to limit leakage. Implementations exist in skfolio and fynance. — [Purged cross-validation (Wikipedia)](https://en.wikipedia.org/wiki/Purged_cross-validation); [fynance combinatorial_purged_cv](https://fynance.readthedocs.io/en/latest/generated/fynance.data.combinatorial_purged_cv.html); [arXiv 2407.17645](https://arxiv.org/pdf/2407.17645)
- Hold-out validation is described as unreliable for investment backtests, which motivates CSCV/PBO. — [SSRN 2326253](https://papers.ssrn.com/abstract=2326253)

### Inferences
- **For rule-based strategies with few parameters,** the single split plus pre-registration is acceptable. Adding a yearly breakdown (6 years × 5 pairs = 30 cells) and a sign-consistency count is cheap and more informative than "both halves positive".
- **For the GBM with about 80 features,** M15 labels that look ahead to 16:00 NY overlap heavily within a day. Without purging and embargo at day level, in-sample CV scores are inflated. Even if the final verdict comes from 2023-26, the hyperparameter search on 2020-22 can leak. CPCV gives a distribution of out-of-sample Sharpe ratios and a PBO instead of one number.
- **Regime risk works both ways.** An edge that existed only in the 2020-22 high-volatility or trending regime would be correctly rejected. One that appears only in a regime underrepresented in training (for example the 2023-26 rate-differential regime) would be missed by train-then-test, but could be found by anchored or rolling walk-forward.

### Gaps
- I found no FX-intraday-specific comparison of CPCV and walk-forward. The evidence is synthetic plus equities.

## Exit design: do fixed stop + fixed target + time exit systematically hurt? Trailing stops, partials, break-even

### Takeaway
Theory and the best empirical evidence say stop rules cannot add value to a random-walk return series. They help only when there is momentum or serial dependence after losses. Exits therefore cannot manufacture an edge where entries have none: they redistribute the same (near-zero) gross expectancy between win rate and payoff. With gross edges of +0.3 to +0.9 pips, re-engineering exits is unlikely to overcome a 0.8-1.5 pip spread. Exits that add trades, such as re-entries or partials, add costs.

### Cited Findings
- Kaminski and Lo (Journal of Financial Markets 2014, 18:234-254): under the random walk hypothesis, simple 0/1 stop-loss rules always decrease expected return. Under momentum, stop-loss rules can add value. With monthly data from 1950 to 2004, certain stop-loss rules added 50-100 bp per month during stop-out periods (abstract level). — [MIT DSpace](https://dspace.mit.edu/handle/1721.1/114876); [EconPapers](https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254)
- A practitioner test of 56 trailing stops on 105,708 trades found that the stop that wins most often makes the least money. Stops add value where there is momentum, as with trend-following entries. This is a non-peer-reviewed blog and the test used a 200-day exit backstop. — [SetupAlpha: trailing stop vs fixed stop tested](https://setup4alpha.substack.com/p/trailing-stop-vs-fixed-stop-tested)
- A Bitcoin trend study found stops can end positions before the trend signal develops, but cautioned this is not evidence that stops are inherently inferior. — [Research Square rs-11251524](https://www.researchsquare.com/article/rs-11251524)
- I found no published Van Tharp random-entry study with data. Only a newsletter page mentioning multiple exit rules appeared. — [Van Tharp newsletter](https://vantharp.com/Tharps-Thoughts/731_April_29_2015.html)

### Inferences
- **Fixed targets cap the right tail.** If any strategy family exploits momentum (D1/H4 trend, session direction), a fixed target plus a 16:00 cut-off removes the fat-tail winners that pay for trend systems. A diagnostic, not a new hypothesis: compute MFE/MAE distributions on existing trades. If MFE beyond the target is frequent and large, a trailing exit or no target could raise expectancy. Pre-register it as a new test with its own multiple-testing count.
- **Break-even moves and partial exits** usually raise win rate and lower average win. Under a near-random-walk they cannot raise expectancy (Kaminski-Lo logic). Partials double execution events and add spread cost per unit for some brokers.
- **Fixed 20-30 pip stops across pairs and volatility regimes are a mis-specification risk.** 20 pips is a very different fraction of daily ATR on USDJPY in 2022 than on EURUSD in 2023. ATR-scaled stops would make trades homogeneous in risk terms. That improves statistical power by lowering the per-trade standard deviation in risk units, but it does not create edge. The user's rule fixes stops, so this is a known limitation to state.
- **Entry vs exit evidence for trend systems:** the trend-following literature found says payoff comes from letting winners run. I could not find a rigorous random-entry study, so the claim that "exits matter more than entries" remains folklore here.

### Gaps
- No rigorous study of intraday FX trailing vs fixed exits was found. A randomized-entry Monte Carlo on their own data would be the direct test.

## Position sizing, volatility targeting and diversification: can they turn small edges profitable?

### Takeaway
No. Sizing and diversification scale or smooth an edge; they do not change its sign. A strategy whose net expectancy per trade is negative after spread stays negative at any size. For currencies specifically, the evidence on volatility targeting's Sharpe benefit is mixed: Moreira and Muir found gains for FX carry, while Harvey et al. found a negligible effect for currencies. Its robust benefit is fewer extreme returns. Diversifying across 5 USD-heavy majors gives limited independence. Costs dominate at intraday holding periods (Carver's speed limit).

### Cited Findings
- Moreira and Muir (Journal of Finance 2017): volatility-managed portfolios raise Sharpe ratios for equity factors and the currency carry trade because volatility changes are not offset by proportional changes in expected return. For the market, the Sharpe ratio rose about 25% (abstract level). — [NBER w22208](https://www.nber.org/papers/22208)
- Harvey et al., "The Impact of Volatility Targeting" (Journal of Portfolio Management 2018): for bonds, currencies and commodities, volatility scaling has a negligible effect on realized Sharpe ratios, but it consistently reduces the likelihood of extreme returns across more than 60 assets (snippet level). — [Duke PDF P135](https://people.duke.edu/~charvey/Research/Published_Papers/P135_The_impact_of.pdf)
- Carver's "speed limit": cap expected annual costs at about one third of a conservative pre-cost Sharpe ratio. Annual cost in Sharpe units equals cost per round trip times turnover. In a worked example, a gross SR below 0.4 gives an annual cost budget of about 0.13 SR. A strategy's Sharpe ratio scales with the square root of independent bets per year (secondary summaries of the book). — [the7circles: Systematic Trading 5 – Speed](https://the7circles.uk/?p=24243); [Carver blog: How fast should we trade?](https://qoppac.blogspot.com/2020/04/how-fast-should-we-trade.html)
- Man Group research: transaction costs hit faster trend-following speeds disproportionately, so after-cost risk-adjusted returns are lower for faster speeds. — [Man Institute: Need for speed in trend following](https://www.man.com/insights/need-for-speed-trend-following)
- Breedon and Ranaldo (Journal of Money, Credit and Banking 2013): a strong time-of-day pattern exists in FX returns. Currencies tend to depreciate during their own local trading hours, linked to order flow. For EUR/USD it can form a simple profitable strategy (abstract level; profit is gross of retail costs as far as the abstract shows). — [SNB working paper 2011-04](https://www.snb.ch/en/publications/research/working-papers/2011/working_paper_2011_04); [EconPapers JMCB](https://econpapers.repec.org/RePEc:wly:jmoncb:v:45:y:2013:i:5:p:953-965)

### Inferences
- **Diversification:** pooling 5 pairs raises the number of bets and so tightens the confidence interval (power). If the per-pair net edge is negative, the pooled edge is negative too. EURUSD, GBPUSD and AUDUSD are positively correlated with each other and negatively with USDCAD and USDJPY, so 5 pairs give perhaps 2-3 effective independent bets per signal time. This is my estimate.
- **Carver's framework applied:** an intraday strategy with roughly 250+ round trips per year per pair and a cost of about 1 pip against roughly 15-20 pip trade risk spends about 0.05-0.07 R per trade on costs. A gross edge of +0.3 to +0.9 pips is 0.02-0.06 R, so the strategy fails Carver's speed limit (costs at most a third of gross) by a factor of about 3-10. The most promising methodological lever is therefore *holding period / cost ratio*: test the same signals with longer holds (multi-day, swap-aware) or wider stops and targets, so spread becomes a smaller fraction of expected move. This is a new hypothesis and needs pre-registration.
- **Cost-level lever:** an ECN account at about 0.1-0.3 pip raw spread plus about 0.5-0.7 pip commission equivalent can land near 0.6-1.0 pip all-in on EURUSD. That is below the 0.8-1.5 assumed, but still above the best gross edges. A cost sensitivity table (break-even spread per strategy) is the simplest way to show this to the user.
- **Time-of-day documented effect:** Breedon-Ranaldo is a published, mechanism-backed intraday FX pattern. If the "session direction" family did not replicate it, that is consistent with cost or edge decay, but it is the most literature-supported candidate to re-examine with exact time windows.

### Gaps
- I could not access Carver's blog directly for exact FX-specific cost-per-trade figures. The speed-limit numbers come from a secondary summary.
- No evidence was found that retail-scale volatility targeting turns a negative-expectancy intraday FX strategy positive. Theory says it cannot.
