# Documented FX trading edges vs. transaction costs for a small retail trader, by holding period

Research note, December 2026. Method caveat: WebFetch could not reach any primary source host in this session (acfr.aut.ac.nz, arxiv.org, bis.org, bankofcanada.ca, ecb.europa.eu, fraser.stlouisfed.org, www3.nd.edu all failed DNS under the session network policy). Every finding below comes from search-result abstracts and snippets of the named papers, not from reading their full tables. Treat exact numbers as "as reported in abstract/snippet" and check the PDFs before quoting them as final. Most academic results use **institutional** costs (interbank bid-ask, often only half of it); retail spreads of 0.8-1.5 pips plus slippage are wider, so retail results are worse than anything shown here unless stated.

## 1. Trend following / momentum, carry and intraday patterns: which survive costs, and in 2015-2026?

### Takeaway
The only FX edges with long academic support (cross-sectional momentum, time-series trend, carry) work at **monthly** holding periods, across many currencies, and were measured with institutional costs. Even so they weakened or disappeared in the major pairs: simple trend rules in majors from the mid-1990s, trend in general after about 2009, and G10 carry earned a Sharpe of about 0.07 over 2015-2025. No source found shows a simple daily or intraday rule on the five majors making money after retail costs in 2015-2026.

### Cited Findings
**Cross-sectional currency momentum (institutional costs, older sample)**
- Menkhoff, Sarno, Schmeling and Schrimpf, "Currency Momentum Strategies" (JFE 2012, vol. 106(3), 660-684): past-winner minus past-loser currencies earn **up to ~10% p.a.** gross. Costs explain part of it, because momentum tilts toward high-spread (often emerging or exotic) currencies. The authors point to "very effective limits to arbitrage which prevent momentum returns from being easily exploitable" — [EconPapers abstract](https://econpapers.repec.org/RePEc:eee:jfinec:v:106:y:2012:i:3:p:660-684); [BIS WP 366](https://www.bis.org/publ/work366.pdf); [City Research Online](https://openaccess.city.ac.uk/3296). The sample ends around 2010. This edge is cross-sectional across about 48 currencies, not a single-pair timing rule.

**Time-series momentum / trend**
- Moskowitz, Ooi and Pedersen, "Time Series Momentum" (JFE 2012): significant TSMOM in all 58 liquid futures, including currency futures. A diversified 12-month-lookback, 1-month-hold portfolio has a **gross Sharpe above 1** (sample 1985-2009). Snippets suggest single-currency gross Sharpe ratios are much lower, but which number belongs to currencies could not be confirmed. Reported returns are **gross of costs** — [Pedersen/NYU PDF](https://w4.stern.nyu.edu/facdir/lpederse/papers/TimeSeriesMomentum.pdf); [CBS PDF](https://research.cbs.dk/files/58851003/time_series_momentum_lasse_heje.pdf).
- Hurst, Ooi and Pedersen, "A Century of Evidence on Trend-Following Investing" (JPM 2017): 67 markets including currencies. Trend was positive in every decade for more than 100 years. Results are reported gross and net of *simulated institutional* costs and fees. I could not get the net Sharpe for currencies alone — [AQR](https://www.aqr.com/insights/research/journal-article/a-century-of-evidence-on-trend-following-investing).
- Pukthuanthong-Le, Levich and Thomas, "Weak-Form Efficiency in Currency Markets" (FAJ 2008; WP "Do Foreign Exchange Markets Still Trend?" 2006): profits from trend following in **major currencies and their crosses eroded around the mid-1990s**, and "since 2000, trend following in the major currencies has yielded poor results". Newly liquid currencies still trended after 2000. Conclusion: "the era of easy profits from simple trend following strategies in major foreign currencies is over" (older finding) — [CFA Institute](https://rpc.cfainstitute.org/en/research/financial-analysts-journal/2008/weak-form-efficiency-in-currency-markets); [NYU archive](https://archive.nyu.edu/handle/2451/26386).
- Neely, Weller and Ulrich (adaptive markets, JFQA, around 2009): returns to filter and moving-average rules on dollar rates "had disappeared by the early 1990s". Returns to less-studied rules declined but probably did not vanish entirely (older finding) — [St. Louis Fed WP 2006-046](https://files.stlouisfed.org/files/htdocs/wp/2006/2006-046.pdf); [NBER w14597](https://www.nber.org/papers/w14597.pdf).

**Carry**
- Deutsche Bank G10 carry index (long top-3, short bottom-3 yielders): 1980-2006 about **5% p.a. excess, Sharpe 0.6, max drawdown 31%**. A 2009 DB note shows a Sharpe of **0.29**, vol 9.6% and drawdown about 37% once the 2008 crash is included — [DB Guide to FX Indices](http://cbs.db.com/new/docs/DBGuideToFXIndices.pdf); [dbCurrencyReturns Mar 2009](http://globalmarkets.db.com/new/docs/dbCurrencyReturns_March2009.pdf).
- A recent rebuild of the G10 carry basket over about 19.5 years earned **0.74% p.a. on 9.8% vol (Sharpe about 0.07)**. It made 4.8% p.a. in the calmest fifth of the sample and lost 15.6% p.a. in the most stressed fifth — [Alpha in Academia, "Carry's Zero"](https://www.alphainacademia.com/p/carrys-zero). This is a non-peer-reviewed blog. An independent personal 2015-2025 backtest also reports a **Sharpe of 0.07, max drawdown -15%** — [GitHub backtest](https://github.com/BenyaminSuicmez/FX_Carry_Trade_Backtest). Both are low-quality sources, but they agree with each other.
- Krohn, Mueller and Whelan (2018 draft, "FX Premia Around the Clock"): carry and dollar-carry returns accrue **only intraday**. Dollar and momentum portfolios reverse between the intraday and overnight periods — [2018 draft](https://acfr.aut.ac.nz/__data/assets/pdf_file/0007/190753/Krohn_Mueller_Whelan_Jun2018_FXPremiaAroundTheClock.pdf).

**Daily-frequency vs monthly-frequency rules**
- Neely and Weller's intraday work (1999 WP): "strong evidence of predictability ... when transaction costs are set to zero. However, the excess returns ... are very sensitive to the level of transaction costs and to the liquidity of the markets" (older finding) — [Warwick WP 99-89](https://text.www2.warwick.ac.uk/fac/soc/wbs/subjects/finance/research/wpaperseries/1999/99-89.pdf).
- A Neely-Weller synthesis distinguishes the two frequencies. Strategies that exploit **daily** predictability are highly cost-sensitive, while those exploiting **monthly** predictability "remain attractive after realistic costs" — [Neely & Weller, St. Louis Fed WP 2011-001](https://fraser.stlouisfed.org/docs/publications/frbsl_wp/2011-001.pdf). Search snippet only; attribution to this exact paper is likely but not verified.

### Inferences
- Every surviving edge in the literature is (a) monthly-rebalanced, (b) diversified over 10-50+ currencies or many asset classes, and (c) costed at institutional rates. A 5-pair, same-day, M15-entry model meets none of these three conditions.
- The skill's own results (0.3-0.9 pips gross per trade, below 0.8-1.5 pip spreads) match the pattern the literature describes for daily and intraday rules on majors: predictability exists, but it is smaller than costs.
- Carry is not usable by this trader in practice. His trades are closed the same day, and intraday carry accrual is tiny. Retail swap markups also eat into the overnight carry, though I found no source on markup size; see Gaps.

### Gaps
- Net-of-cost Sharpe for currency-only TSMOM after 2012 could not be retrieved (AQR and Man publish this for multi-asset portfolios, not FX alone).
- Retail swap or financing markups on carry positions: no source found.

## 2. Intraday seasonality and time-of-day effects (London 4pm fix, NY open, macro releases): big enough to beat retail spreads?

### Takeaway
The best-documented intraday FX pattern is the dollar rising into the major fixes (Tokyo 9:55, ECB 14:15 CET, WM/R London 16:00 = **11:00 New York**) and reversing afterwards. It is about **2 bp per day either side of the fix** (1999-2014), which is roughly 2 pips on EURUSD. It is significant before costs, but the paper says it **turns negative after costs for a liquidity taker**. Macro news is priced almost instantly through jumps, and the documented drift happens **before** the release (informed trading), not after it. Neither effect clears retail spreads.

### Cited Findings
- Krohn, Mueller and Whelan, "Foreign Exchange Fixings and Returns Around the Clock" (J. Finance 2024, 79(1), 541-578): the USD "appreciates in the run-up to FX fixes and depreciates thereafter", across all G9 pairs over a 21-year sample. The result is a W-shaped intraday dollar path. Larger pre-fix dollar demand leads to bigger reversals, which the authors explain by dealer inventory and pre-hedging — [Wiley JF](https://onlinelibrary.wiley.com/doi/10.1111/jofi.13306); [Bank of Canada SWP 2021-48](https://www.bankofcanada.ca/wp-content/uploads/2021/10/swp2021-48.pdf); [BIS 2022 slides](https://www.bis.org/events/221213_bis_bdi_ecb_exchange_rates/mueller.pdf).
- Same paper, cost results (from working-paper snippets): the reversal averages **about 2 bp per day either side of the fix (1999-2014)**. Reversal returns are "consistently positive and large" before costs but "turn negative once transaction costs are taken into account" for a trader who demands liquidity, even with costs modelled at **50% of quoted bid-ask**. Traders who get better spreads, or who provide liquidity, "may earn Sharpe ratios ranging between 0.12 and 1.03". One version reports a Sharpe of 0.65 for EUR around the London fix under conservative costs — [INSEAD WP version](https://sites.insead.edu/facultyresearch/research/file.cfm?fid=66802); [Warwick WRAP version](https://wrap.warwick.ac.uk/id/eprint/177333/1/WRAP-foreign-exchange-fixings-returns-around-clock-Mueller-2023.pdf). Snippet-level evidence, so verify against the journal tables.
- Evans, "Forex Trading and the WMR Fix" (21 pairs, tick data): pre-fix moves sit in the extreme tails of the normal distribution of rate changes. Rates partly reverse around the fix, more at **month-end** than intra-month — [Evans PDF](https://pages.stern.nyu.edu/~jh4/SternMicroMtg/Old/SternMicroMtg2015/Papers/4ExEvans.pdf).
- FCA Occasional Paper 46 (Evans, O'Neill, Rime, Saakvitne, 2018; data 2012-2017): after the fix window was lengthened in 2015 (1 to 5 minutes), quoted spreads and price impact **increased** around the fix — [FCA OP46](https://www.fca.org.uk/publications/occasional-papers/occasional-paper-no-46-fixing-fix-assessing-effectiveness-4pm-fix). Ito and Yamada (NBER w23327, 2017) study behaviour before and after the 2015 reform — [NBER](https://www.nber.org/papers/w23327.pdf).
- Andersen, Bollerslev, Diebold and Vega (AER 2003; 6 years of USD vs DEM, GBP, JPY, CHF, EUR quotes): announcement surprises cause **immediate conditional-mean jumps**. Bad news has more impact than good news, and the most timely releases matter most — [NBER w8959](https://www.nber.org/papers/w8959); [SSRN](https://papers.ssrn.com/abstract=313660).
- Kurov, Sancetta, Strasser and Wolfe (JFQA 2019; E-mini S&P and 10y T-note futures, 2008-2014, 30 US releases): drift starts **about 30 minutes before** the release and makes up about **40% of the total price adjustment**. The authors attribute it to leakage and proprietary data processing. The evidence is for equity and bond futures, not spot FX — [Skidmore PDF](https://www.skidmore.edu/economics/documents/KSSW2017-PriceDriftBeforeUSMacroeconomicNews.pdf); [ECB WP 1901](https://ecb.europa.eu/pub/pdf/scpwps/ecbwp1901.lv.pdf). A later paper, "Drift Begone!" (Kurov, Sancetta, Wolfe, 2022), finds pre-release drift in **FX futures** around UK ONS releases, which disappeared after the release policy changed — per the same search results.
- Intraday momentum, last 30 minutes (Baltussen, Da, Lammers, Martens, JFE 2021; 60+ futures including currencies, 1974-2020): the rest-of-day return predicts the last-30-minute return, and the effect "reverts over the next days". The proposed driver is gamma hedging. Currency-specific magnitudes were not retrievable. This applies to futures with an exchange close, not 24-hour spot — [EUR pure](https://pure.eur.nl/en/publications/hedging-demand-and-market-intraday-momentum/); [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:142:y:2021:i:1:p:377-403). The FX case with a clear first-half-hour to last-half-hour link is RUB/USD on MICEX, 2005-2014, which has fixed trading hours (Elaut, Frömmel, Lampaert, J. Financial Markets 2018) — [EconPapers](https://econpapers.repec.org/RePEc:eee:finmar:v:37:y:2018:i:c:p:35-51).

### Inferences
- The 4pm London fix falls **inside his NY trading window (11:00 NY)**. That is exactly where pre-fix dollar strength and the post-fix reversal operate. It may explain why "fading the morning move" tested slightly better than following it (the dollar reverses after the fix). This is a hypothesis, not tested against his data.
- At about 2 pips per day gross, with institutional liquidity-takers already negative after half-spread costs, a retail trader paying a full 0.8-1.5 pip spread plus slippage would expect a negative result. The dollar move into a fix is also partly dealer pre-hedging, which a retail trader cannot front-run reliably.
- Announcement edges belong to fast or informed traders (pre-release) or are priced instantly (at release). Retail spreads typically widen around releases, which works against a retail trader.

### Gaps
- No primary source quantifies a specific "NY open" (8:00-9:30 NY) seasonal effect in majors net of costs.
- Post-2015 (post-reform) size of the fix reversal: not retrieved. The FCA paper suggests liquidity costs around the fix rose, not fell.
- No FX-specific post-announcement drift (continuation after US data) evidence was found for spot majors.

## 3. Intraday mean reversion vs continuation in major pairs

### Takeaway
The evidence is mixed and mostly old. At very short horizons, FX returns show negative autocorrelation, which is largely bid-ask bounce and microstructure. Daily-level dollar and momentum portfolios **reverse between intraday and overnight**. Fix-driven dollar moves reverse. Last-half-hour momentum exists in futures but reverts over the next days. Nothing found shows that either direction is large enough to pay retail costs in EURUSD or GBPUSD.

### Cited Findings
- Zhou (1996, as cited) reports "extremely high negative first-order autocorrelation" in high-frequency FX returns. The standard explanation is bid-ask bounce: with transaction prices alternating between bid and ask, lag-1 autocorrelation is negative even when the mid-price is a random walk — [Sewell stylized facts](https://finance.martinsewell.com/stylized-facts/dependence/). Secondary source.
- A study on 1-minute EURUSD reports "mean reversion is present in the intraday EURUSD". It is old, its method was not visible, and it is low quality — [ResearchGate](https://www.researchgate.net/publication/279276207_Eurusd_Intraday_Price_Reversal).
- Krohn, Mueller and Whelan (2018 draft): dollar and momentum portfolios **reverse** between intraday and overnight; the fix studies show a dollar reversal after each fix — [2018 draft](https://acfr.aut.ac.nz/__data/assets/pdf_file/0007/190753/Krohn_Mueller_Whelan_Jun2018_FXPremiaAroundTheClock.pdf); [JF 2024](https://onlinelibrary.wiley.com/doi/10.1111/jofi.13306).
- Baltussen et al. (2021): intraday momentum into the close, then reversion over the next days, across asset classes including currency futures — [EconPapers](https://econpapers.repec.org/RePEc:eee:jfinec:v:142:y:2021:i:1:p:377-403).

### Inferences
- The skill's result (fading the morning move slightly beats following it, before costs) agrees with the documented reversal structure: dollar reversal after the fix, and reversal between intraday and overnight. The gross size it found (under 1 pip) also agrees with the literature: about 2 bp per day for the strongest known intraday FX reversal.

### Gaps
- No recent (2015-2026), rigorous study of spot EURUSD, GBPUSD or USDJPY intraday autocorrelation using bid-to-bid or mid-quote returns and net of costs was found.

## 4. How the move-to-spread ratio changes with holding period; minimum holding period for retail costs

### Takeaway
Spread is a fixed cost per trade, while the typical price move grows roughly with the **square root of holding time**. The cost share of a trade's typical move therefore falls from about 15-25% at M15, to about 4-5% at a 5-hour NY-session hold, to about 1% at one week and about 0.4% at one month. Any predictive edge that is a fixed fraction of the move becomes about 5x larger in pips going from a session trade to a weekly trade. That is the main reason the literature's surviving FX edges are monthly. No academic source states a single "minimum holding period" for retail.

### Cited Findings
- Neely and Weller: daily-predictability strategies are highly cost-sensitive, monthly-predictability strategies remain attractive after realistic costs — [St. Louis Fed WP 2011-001](https://fraser.stlouisfed.org/docs/publications/frbsl_wp/2011-001.pdf) (snippet).
- Krohn-Mueller-Whelan: an intraday edge of about 2 bp per side is wiped out by costs of half the interbank bid-ask for a liquidity taker — [INSEAD WP](https://sites.insead.edu/facultyresearch/research/file.cfm?fid=66802).
- Retail outcomes for short holding periods: ESMA's 2018 CFD intervention cited national-regulator data showing **74-89% of retail CFD accounts lose money**, with average losses of €1,600-€29,000 per client — [ESMA](https://www.esma.europa.eu/node/84933). Chague, De-Losso and Giovannetti, "Day Trading for a Living?" (19,646 Brazilians first day-trading mini-Ibovespa futures in 2013-2015): of those who persisted 300+ days, **97% lost money**, only **0.4% earned more than a bank teller**, and there was **no evidence of learning** — [SSRN/RePEc](https://ideas.repec.org/p/fgv/eesptd/525.html); [Quantpedia summary](https://quantpedia.com/retail-day-trading-is-an-uphill-battle/). This is equity-index futures, not FX, but it is the cleanest evidence on whether retail intraday traders can survive costs.

### Inferences (own calculation, not sourced; approximate)
Assumptions: EURUSD daily volatility of about 0.5-0.6%, roughly 55-65 pips per day; random-walk scaling σ(T) ≈ σ_day·√(T/24h); 1 pip round-trip spread.

| Holding period | Typical 1σ move (pips) | 1-pip spread as % of 1σ | Gross pips needed per trade if edge = 3% of σ |
|---|---|---|---|
| M15 bar | ~6 | ~16% | ~0.2 |
| ~5 h (NY session, his model) | ~27 | ~4% | ~0.8 |
| 1 day | ~60 | ~1.7% | ~1.8 |
| 1 week (5 days) | ~135 | ~0.75% | ~4 |
| 1 month (~21 days) | ~275 | ~0.35% | ~8 |

- His measured gross edges (+0.3 to +0.9 pips on session holds) correspond to roughly **1-3% of a 5-hour σ**. That is a realistic predictive strength for a weak signal. At that strength, the same signal quality over a **multi-day to weekly hold** would yield about 2-8 pips gross, enough to clear a 1-1.5 pip spread. The reason is that the cost hurdle relative to σ is 5-10x lower, not that the signal is better.
- Multi-day holds add overnight swap costs, which are retail-marked-up and not quantified here, and larger absolute stops. With a $2/day target on a small account, position size would have to shrink to keep risk constant. Pip value falls, the dollar target becomes harder to hit, and the **dollars-per-day framing itself conflicts with the holding periods where edges exist**.
- Rule of thumb from the table: once round-trip cost exceeds about 2-3% of the typical move over the holding period, weak, realistic edges (correlation of a few percent) cannot pay for themselves. For a 1-pip spread on EURUSD, that points to holding periods of **about one day at minimum, and better a week or longer**. For GBPUSD, AUDUSD and USDCAD with wider retail spreads (1.2-2 pips), the minimum is proportionally longer.

### Gaps
- No academic paper found that gives an explicit retail-cost minimum holding period for FX. The table above is a back-of-envelope calculation that should be checked against his own data (ATR by timeframe and his broker's actual spreads and swaps).

## 5. Have FX trend-following returns decayed recently?

### Takeaway
Yes, for the major pairs. Simple trend rules in majors faded by the early or mid-1990s and were "poor since 2000" (Pukthuanthong-Le et al.; Neely et al.). Diversified trend had a weak 2009-2019 decade, which AQR attributes to smaller market moves rather than to the signal breaking. Fast (short-lookback) trend appears to have been hit hardest after 2008-2010. USD-centric FX trend had material drawdowns in H1 2025, and the broad trend index was -18.6% over the 12 months to April 2025.

### Cited Findings
- Pukthuanthong-Le, Levich and Thomas (FAJ 2008): trend profits in majors eroded around the mid-1990s; poor since 2000; newer currencies still trend — [CFA Institute](https://rpc.cfainstitute.org/en/research/financial-analysts-journal/2008/weak-form-efficiency-in-currency-markets).
- Neely, Weller and Ulrich: MA and filter-rule returns on USD rates gone by the early 1990s — [NBER w14597](https://www.nber.org/papers/w14597.pdf).
- AQR, "You Can't Always Trend When You Want" (Babu, Hoffman, Levine, Ooi, Schroeder, Stamelos; JPM 2020): sub-par trend returns in the 2010s were caused by **muted market moves**. Trend kept converting moves into profit and kept its diversification — [AQR](https://www.aqr.com/Insights/Research/Journal-Article/You-Cant-Always-Trend-When-You-Want); [Quantpedia summary](https://quantpedia.com/why-did-trend-following-underperform-in-the-last-decade/).
- A 2026 arXiv preprint, "Is Trend Still Your Friend? A Microstructural Account of the Demise of Short-Term Trend-Following", reports that the 5-year rolling Sharpe of trend portfolios fell from a historical **1-2.5 to statistically indistinguishable from zero after 2010**, with a break around 2008-2009 and **fast signals hit hardest** — [arXiv 2607.01550](https://arxiv.org/pdf/2607.01550). Unreviewed preprint; full text not readable here.
- Man Group: the rolling 12-month return of trend following (SG Trend index, multi-asset) was **-18.6% as of 30 April 2025**. Gold, not FX, was the standout market in 2025 — [Man Group](https://www.man.com/insights/deep-dive-trend-following). Fulcrum: USD-centric FX trend implementations had **material drawdowns in H1 2025**, linked to trade-policy-driven dollar reversals — [Fulcrum](https://fulcrumasset.com/insights/investment-insights/beyond-the-dollar-diversifying-fx-exposure-in-trend-following/).
- Industry commentary: FX hedge funds rethought strategies as carry and momentum returns fell; CTAs were "a four-letter word" with allocators after about 5 weak years to around 2013 — [Risk.net](https://www.risk.net/node/2245927); [Euromoney](https://www.euromoney.com/article/b12kkvszj428dm/currency-hedge-funds-continue-to-disappoint).

### Inferences
- Even the multi-asset, institutionally costed, monthly version of trend had a lost decade and a bad 2025. A 5-pair, D1/H4 direction filter on majors falls in the segment the literature says decayed first (majors, simple rules). That fits his finding that D1/H4 trend direction was no better than the opposite direction in 2020-2026.
- Where an edge still exists, it is a slow (weeks to months), many-market risk premium with long drawdowns. It does not fit a "$2 per day" target on a small account.

### Gaps
- No FX-only trend performance series for 2015-2026, net of costs, from AQR, Man or an index provider was retrieved.
- The cause of the decay (crowding, low volatility or policy regime) is not settled across sources.
