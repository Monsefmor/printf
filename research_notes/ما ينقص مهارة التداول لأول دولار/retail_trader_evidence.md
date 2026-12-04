# Evidence on Profitable vs Losing Retail FX/CFD Traders, and the Levers That Matter

Method note: this was researched mainly through web search, because direct fetches of two primary-paper hosts (openaccess.city.ac.uk, files.fisher.osu.edu) were blocked by the session's network allowlist. As a result, many figures below come from search-result excerpts of primary sources (paper abstracts and regulator releases) and were not checked against the full text. Where a figure comes only from a secondary or aggregator site, it is flagged.

## Q1. What share of retail CFD/FX accounts lose money (ESMA/FCA/ASIC/CFTC/broker disclosures)?

### Takeaway
Regulator data from 2014 to 2026 consistently shows that about 68-89% of retail CFD/FX accounts lose money in a given period. Current EU/UK broker disclosures cluster around 70-80%, with a median near 74%. Leverage caps reduced the size of losses much more than they reduced the share of accounts losing.

### Cited Findings
- When ESMA introduced its product intervention in 2018, national regulators' analyses showed that 74-89% of retail CFD accounts typically lose money, with average losses per client of €1,600 to €29,000. Under the mandated disclosure, a "loss" is the sum of realized and unrealized net P&L on the account over 12 months. The measure ignores the size of each loss or gain. — [ESMA decision via CONSOB](https://www.consob.it/documents/1912911/1970971/esma35_43_1000.pdf/6dc9bc30-c528-09dc-9430-398c8df4c3af); [CMS summary](https://cms.law/en/gbr/regulatory-news/esma-fca-measures-on-the-provision-of-contracts-for-differences-and-binary-options-to-retail-investors-in-the-eu)
- France's AMF studied 14,799 retail forex/CFD clients over about four years (roughly 2009-2012, published Oct 2014; data older than 2015). 89.4% lost money (13,224 lost, 1,575 gained). The average loss was about €10,887 and the median about €1,843. Clients active in all four years did worse than the population as a whole, and there was no sign that experience improved results. — [FCA CP16/40 citing AMF](https://www.fca.org.uk/publication/consultation/cp16-40.pdf); [Tradazen summary (secondary)](https://tradazen.com/en/guides/why-most-traders-lose-money). Secondary sites disagree on the study period, with some giving 2010-2014.
- UK FCA (pre-2019 rules): an estimated 78% of active retail CFD accounts were loss-making, with total losses of about £1.07bn. In PS19/18 the FCA said ESMA's leverage limits **did not reduce the percentage of loss-making accounts**, but its analysis estimated they would save consumers £259m-£443m per year. — [FCA PS19/18](https://www.fca.org.uk/publication/policy/ps19-18.pdf)
- ESMA's 2019 call for evidence reports that retail clients' average CFD trading costs were significantly lower after the measures, and that automatic margin close-outs fell in a sustained way. — [ESMA call for evidence, Sept 2019](https://www.esma.europa.eu/sites/default/files/library/esma-35-43-2090_call_for_evidence_on_mifid_ii_product_intervention_powers.pdf)
- Australia (ASIC), after its 2021 CFD product intervention order (leverage caps and similar measures):
  - aggregate retail net losses fell **91%**, from A$372m to A$33m per quarter on average;
  - loss-making accounts fell 51% per quarter on average.
  — [ASIC 22-082MR](https://www.asic.gov.au/about-asic/news-centre/find-a-media-release/2022-releases/22-082mr-asic-s-cfd-product-intervention-order-extended-for-five-years)
- ASIC's 2026 consultation (CS 64) reports that in FY2023-24, **68%** of retail CFD clients made a net loss. Aggregate net retail losses exceeded A$458m, including A$73m in fees. — [The Industry Spread on CS 64](https://theindustryspread.com/asic-cs64-cfd-product-intervention-order-extension/) (secondary report of the ASIC consultation)
- Current broker disclosures in 2026, all from secondary aggregators:
  - A dated Edgoro table (12 Nov 2026) puts the **median UK/EU CFD broker at 74%** of retail accounts losing. It lists Plus500CY (CySEC) at 80% and Plus500UK (FCA) at 76%. — [Edgoro](https://edgoro.com/research/cfd-retail-loss-rates)
  - BrokerRank surveyed 49 brokers and found an average of about 71% losing, ranging from 51% (eToro) to 81-82% (FXTM/Plus500). — [BrokerRank](https://brokerrank.net/research/retail-loss-rates)
  - IG is cited at about 68-71% and CMC UK at 68%. — [Substack](https://spheresofpossibility.substack.com/p/show-me-the-money-disclosures); [BrokerChooser](https://brokerchooser.com/broker-reviews/cmc-markets-review/cfd-risk-warning)
- United States: CFTC Reg. 5.18(i) requires each retail forex dealer/FCM to compute, every quarter, the percentage of non-discretionary retail forex accounts that were profitable and unprofitable. Break-even accounts count as "not profitable". The dealer must show the last four quarters in its risk disclosure, and NFA receives the quarterly reports. — [CFTC final rule 2010](https://www.cftc.gov/LawRegulation/FederalRegister/FinalRules/2010-21729.html); [NFA RFED reporting](https://www.nfa.futures.org/members/member-resources/files/rfed-reporting.html)
- Equity-futures day traders, as a comparison point:
  - Brazil (Chague, De-Losso, Giovannetti): of 19,646 people who started day trading mini-index futures in 2013-2015, 1,551 persisted more than 300 days. **97% of those lost money**, only about 0.4% earned more than a bank teller's wage, and the top trader made about US$310/day. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101); [summary](https://www.tradicted.com/research/chagu-day-2020/)
  - Taiwan (Barber, Lee, Liu, Odean): about 13-15% of day traders were profitable after fees in a typical year, and fewer than 1% were predictably profitable year after year. — [summary](https://www.tradicted.com/research/barber-learning-2020/) (secondary)

### Inferences
- For any new retail CFD/FX trader, the base rate of losing over a year is roughly 70-80%. The rate is higher for people who persist in intraday trading (Brazil: 97%).
- Lower leverage mostly shrinks the *size* of losses, not the *share* of losers (FCA, ASIC). Leverage is therefore a damage limiter, not a source of edge.
- eToro's lower loss rate (about 51%) likely reflects a client mix that includes unleveraged or longer-horizon positions. This is consistent with holding period and leverage mattering, but it is not proof.

### Gaps
- No Exness loss or profit disclosure was found. Exness's offshore entities are not subject to the ESMA disclosure requirement. The only broker numbers found are for EU/UK/AU-regulated entities.
- No aggregated, public CFTC/NFA table of US dealers' quarterly profitable-account percentages was found. The figures sit in each dealer's own risk disclosure.
- The ESMA 2025-2026 TRV statistical annexes were found but did not give a loss-rate figure in the excerpts.

## Q2. Which behaviours correlate with profit or loss in academic retail FX studies?

### Takeaway
The best retail-FX datasets show four things:
- Most traders lose and do not learn to trade better with experience.
- High leverage strongly predicts worse returns.
- The disposition effect (cutting winners and holding losers) is pervasive. It gets worse with social-network exposure and lower leverage reduces it.
- A typical trader wins more often than not but loses much more per losing trade.

A minority (about 25-39% over a lifetime in some samples) does make money, and a small top tail shows persistent skill.

### Cited Findings
- **Hayley & Marsh (2016)**, *Journal of International Money & Finance*, "What do retail FX traders learn?":
  - Sample: almost 100,000 retail FX traders over about 2.5 years on a leading platform.
  - Traders **do not learn to trade better** with experience, and even long-lived traders consistently lose money.
  - Performance declines slightly with experience once the decision to quit is accounted for.
  - After a losing day, traders are more likely to quit, trade smaller, and trade less often. The authors read this as "learning about innate ability" rather than learning the craft.
  - About **39% make money over their lifetime**, but most lose on average.
  — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2659293); [Bayes/City PDF](https://www.bayes.citystgeorges.ac.uk/__data/assets/pdf_file/0007/381355/fx-traders-learning-hayley-marsh.pdf); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S026156061600019X)
- **Heimer & Simsek, "Should retail investors' leverage be limited?"** (*Journal of Financial Economics*; NBER w24176). The study uses Dodd-Frank's 2010 cut in US retail FX leverage from 100:1 to 50:1, with EU traders on the same brokers as controls.
  - The cap improved high-leverage traders' returns by **18 percentage points per month**, cutting their losses by about 40%.
  - Trading volume fell 23%.
  - Before the cap, the top leverage quintile had net monthly returns **30-40 percentage points worse** than the bottom quintile.
  — [NBER](https://www.nber.org/system/files/working_papers/w24176/w24176.pdf); [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S0304405X18303076); [Heimer, Leverage Constraints paper](https://people.brandeis.edu/~rheimer/files/leverage_constraints_profit_risk-shifting%20--%20R%20Heimer.pdf); [Cleveland Fed WP 14-33](https://www.clevelandfed.org/-/media/project/clevelandfedtenant/clevelandfedsite/publications/working-papers/2014/wp-1433-can-leverage-constraints-help-investors-pdf.pdf)
- **Heimer & Imas, "Doing Less with More"** (AEA 2019 preliminary paper; same leverage natural experiment):
  - Reduced leverage **cut traders' disposition effect by about 13%**.
  - The authors attribute part of the traders' improved performance to that reduction.
  — [AEA](https://aeaweb.org/conference/2019/preliminary/paper/st39SEQz)
- **Heimer (2016), "Peer Pressure: Social Interaction and the Disposition Effect"** (Cleveland Fed WP 16-18, myForexBook data): access to a trader social network **nearly doubles** a trader's disposition effect. — [Cleveland Fed WP 16-18](https://www.clevelandfed.org/-/media/project/clevelandfedtenant/clevelandfedsite/publications/working-papers/2016/wp-1618-peer-pressure-social-interaction-and-the-disposition-effect.pdf)
- **Heimer & Simon (2015), "Facebook Finance"** (Cleveland Fed WP 15-22; about 3,100 retail FX traders):
  - Peer communication increases trading activity. When peers did well, connected traders traded about 20% more per week.
  - Peers' losses did not reduce trading.
  - Social interaction therefore spreads *active trading*, which is the behaviour linked to losses.
  — [Cleveland Fed WP 15-22](https://www.clevelandfed.org/publications/working-paper/wp-1522-facebook-finance-social-interaction-investing); [Quartz](https://qz.com/530160/research-traders-love-a-winners-tale-and-ignore-the-cautionary-ones)
- **Han & Preda (2025)**, *Finance Research Letters*: over 1 million retail FX trades by 4,226 investors in 126 countries. Familiarity with the home currency amplifies the disposition effect. — [Lingnan](https://scholars.ln.edu.hk/en/publications/does-home-bias-amplify-the-disposition-effect-evidence-from-retai/)
- **Abbey & Doukas (2015)**, *Journal of International Money & Finance*, "Do individual currency traders make money?" (428 accounts, 2004-2009; data older than 2015; small sample):
  - About **25%** of individual currency traders earn abnormal returns net of costs.
  - Top traders earn a significant alpha of about 0.59%/day.
  - Day traders outperform non-day traders *gross*, but the **net difference is insignificant**.
  - A related essay finds that individual currency traders' **use of technical analysis is negatively associated with performance**.
  — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2514514); [EFMA PDF](https://efmaefm.org/0doukas/publications/pdf/JIFM%20DoCurrencyTradersMakeMoney.pdf); [TA paper](https://efmaefm.org/0doukas/publications/pdf/IsTechnicalAnalysisProfitable_12-14-2011.pdf); [ODU dissertation](https://digitalcommons.odu.edu/businessadministration_etds/6/)
- **FXCM/DailyFX "Traits of Successful Traders"** (broker research, not peer-reviewed; data from 2011-2015, so older):
  - Sample: about 43 million trades, rechecked on about 30 million more.
  - Retail FX traders were **right more than 50% of the time** but lost money overall.
  - On EUR/USD, the average losing trade was about **80% larger** than the average winning trade.
  - Among traders who kept a reward:risk of 1:1 or better, **53% were profitable**, a much higher share than among the rest.
  — [DailyFX 2015](https://www.dailyfx.com/forex/fundamental/article/special_report/2015/10/02/forex-trading-traits-of-successful-traders-series.html); [FXCM guide PDF](https://docs.fxcorporate.com/fxcm-traits-of-successful-traders-guide.pdf)
- **Coval & Shumway (2005)**, *Journal of Finance* (CBOT proprietary traders; older than 2015): traders with **morning losses were about 16% more likely to take above-average risk in the afternoon** than traders with morning gains. — [BYU ScholarsArchive](https://scholarsarchive.byu.edu/facpub/9284/)

### Inferences
- The behaviours that separate the profitable minority, as far as the data can show, are:
  - low effective leverage;
  - not cutting winners short while letting losers run (no disposition effect);
  - avoiding loss-chasing risk escalation;
  - not being pulled into extra trading by social feeds.
- Analytical method (technical analysis or "price action") is *not* shown to be the differentiator. One study links technical analysis use with worse performance.
- "Learning" in the data mostly means losers discover they lack an edge and quit. Experience alone does not create an edge.

### Gaps
- No retail-FX study found here reports the full distribution of holding periods for profitable vs unprofitable *traders* (as opposed to trades).
- The Hayley & Marsh full-text details (for example, how trade size or stop usage relates to returns) could not be checked because the PDF host was blocked.

## Q3. Do longer holding periods or fewer trades do better?

### Takeaway
The evidence leans toward *fewer trades, lower leverage and less frequent intraday trading* doing better, but it is mostly indirect. The strongest direct evidence comes from regulator data and day-trading studies, not from retail-FX holding-period studies.

### Cited Findings
- Dutch AFM turbo-product study (via secondary summary): **88% of clients with more than 500 transactions lost money vs 64% of those with fewer than 10**. — Reported in [Tradazen](https://tradazen.com/en/guides/why-most-traders-lose-money) / [EnlightenedStockTrading roundup](https://enlightenedstocktrading.com/what-percentage-of-traders-lose-money/). The primary AFM report was not checked, and the exact attribution between these two pages is unverified.
- The Dodd-Frank leverage cut reduced volume by 23% and improved high-leverage traders' monthly returns by 18 percentage points. Less trading and lower leverage went together with better outcomes. — [NBER w24176](https://www.nber.org/system/files/working_papers/w24176/w24176.pdf)
- Brazil: 97% of persistent (300+ day) futures day traders lost money. Taiwan: fewer than 1% of day traders were predictably profitable. — [SSRN Chague et al.](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101); [summary of Barber et al.](https://www.tradicted.com/research/barber-learning-2020/)
- Counter-evidence: Abbey & Doukas found day traders outperform *gross*, and that turnover is positively associated with performance. The *net* advantage is insignificant, because costs absorb it. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2514514)
- Lower trading costs after the ESMA measures, together with fewer stop-outs, point the same way: cost drag is a first-order driver of retail outcomes. — [ESMA 2019](https://www.esma.europa.eu/sites/default/files/library/esma-35-43-2090_call_for_evidence_on_mifid_ii_product_intervention_powers.pdf)

### Inferences
- For a trader with 20-30 pip stops, spread plus commission is a large fraction of each trade's risk. Each extra trade raises cost drag in proportion. Fewer, higher-quality setups, or longer holds with wider stops and smaller size, reduce cost as a share of risk. This arithmetic matches the user's prior backtests, where no intraday rule beat costs.
- The overlooked lever is probably **trade frequency and cost-per-R**, not entry technique.

### Gaps
- No peer-reviewed retail-FX paper was found that directly compares swing/position traders with intraday traders on net returns.

## Q4. Is a fixed daily dollar target (e.g., $2/day) a sound goal?

### Takeaway
No direct study of retail FX traders with daily profit targets was found. Related evidence suggests that daily reference points distort risk-taking: losses before a session's end lead to more risk-taking, and loss-chasing is common. A process goal (rules followed, risk per trade, number of A-grade setups) is better supported than a P&L-per-day goal.

### Cited Findings
- CBOT traders took more afternoon risk after morning losses, about 16% more likely than those with morning gains. A daily P&L reference point pushes traders toward break-even-seeking risk. — [Coval & Shumway, JF 2005](https://scholarsarchive.byu.edu/facpub/9284/)
- Evidence on direction is mixed. Some studies find break-even seeking after losses; others (e.g., Imas 2016) find *less* risk-taking after *realized* losses but more after paper losses. — [traderssecondbrain summary (secondary)](https://traderssecondbrain.com/guides/when-to-stop-trading-after-losses)
- Hayley & Marsh: after losing days, retail FX traders trade smaller or quit. Daily outcomes shape behaviour, and the reaction is often to exit rather than improve. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2659293)
- Goal-monitoring research outside trading: progress monitoring aids goal attainment (meta-analysis d+=0.40, Harkin et al. 2016), especially when progress is recorded. This supports *process* tracking, but the study is not about trading. — [Tradoshi citing Harkin et al. (secondary)](https://tradoshi.com/en/blog/realistic-trading-goals)

### Inferences
- $2/day is about $40-44/month (about 21 trading days). On a $100 account that is about 40%/month; on $500 about 8-9%/month; on $1,000 about 4%/month. These are arithmetic illustrations. Even top retail traders' documented edges are small and inconsistent, and Brazil's best persistent day trader made about $310/day *at scale*. A fixed daily dollar target on a small account implies a return rate far beyond what the evidence supports. It also pushes toward over-sizing or forcing trades on no-setup days.
- Daily P&L is mostly noise at the scale of one or two trades. A weekly or monthly evaluation window plus a hard *loss* limit (rather than a profit target) fits the evidence on loss-chasing better.
- "First profit" is better defined as a positive expectancy over 50-100 logged demo trades following fixed rules, or simply as a profitable month, than as a daily amount.

### Gaps
- No peer-reviewed study tests retail FX traders who use daily profit targets or quit after hitting them. The income-targeting literature (e.g., on taxi drivers) was not retrieved in this session.

## Q5. Is there rigorous evidence on SMC/ICT or retail "price action" methods?

### Takeaway
No peer-reviewed validation of SMC/ICT exists. The one systematic test found (a 2026 SSRN preprint on G10 FX) finds no evidence the rules work as taught, and its one signal runs opposite to the taught direction. The broader technical-analysis literature finds historical FX rule profits that are fragile, prone to data-snooping, and often eroded by costs.

### Cited Findings
- Mahadzva (2026, SSRN preprint), "Smart Money or Costly Folklore? A Systematic Evaluation of ICT/SMC Trading Rules in G10 FX":
  - It finds **no evidence that ICT/SMC concepts work as literally taught**.
  - A Change of Character confirmed by an FVG retracement points the *opposite* way: fading it beats trading it.
  - The edge found can be smaller than fixed commissions.
  - Only the abstract was seen, and the paper is not peer-reviewed.
  — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7430998)
- StatOasis independent backtest (non-peer-reviewed, daily bars): of the ICT families tested, only the FVG rules held up in a majority of tests (two of four). The authors flagged the order-block result, where 100% of variants were profitable, as a sign of overfitting. — [StatOasis](https://statoasis.com/overfit/research/ict-backtest-what-survives)
- Vendor and broker SMC backtests claim edge only for narrowly coded variants, such as order blocks with displacement and FVGs. These come from parties that sell SMC tools or courses, so there is a conflict of interest. — [FXNX](https://fxnx.com/en/blog/smart-money-concepts-work-backtest-evidence); [Quantzee](https://quantzee.com/smart-money-concepts-ict-trading-guide/)
- Park & Irwin (2007, *Journal of Economic Surveys*; older than 2015): of 95 modern studies of technical analysis, 56 were positive, 20 negative and 19 mixed. Most had data-snooping, ex-post rule selection and cost-estimation problems. — [Wiley](https://onlinelibrary.wiley.com/doi/10.1111/j.1467-6419.2007.00519.x)
- Neely & Weller (2003) and Neely, Weller & Ulrich (2009) on FX technical rules: profits were periodic, clustered around interventions and volatility spikes, and break-even costs were small under realistic trading hours. Only secondary or fragmentary descriptions were seen. — [St. Louis Fed WP 2011-001](https://ideas.repec.org/p/fip/fedlwp/2011-001.html)
- Abbey & Doukas: individual currency traders' use of technical analysis was negatively associated with performance. — [EFMA PDF](https://efmaefm.org/0doukas/publications/pdf/IsTechnicalAnalysisProfitable_12-14-2011.pdf)

### Inferences
- The user's own finding that no intraday SMC/price-action rule beat costs is consistent with the limited outside evidence. Searching for a better entry pattern is unlikely to be the missing piece.

### Gaps
- No peer-reviewed SMC/ICT study exists. The SSRN preprint's methodology was not verified.

## Q6. What return expectations does the evidence support for a small retail account?

### Takeaway
The evidence supports expecting a net loss, or at best breakeven, for a beginner trading intraday FX/CFDs. The profitable minority is about 25-39% over a lifetime in FX samples, 13-15% per year in Taiwan, and under 1% persistently. Their margins are thin and inconsistent. No source supports a reliable fixed income stream from a small account.

### Cited Findings
- 70-80% of accounts lose per year (ESMA/FCA/ASIC/broker disclosures, cited in Q1).
- 39% of retail FX traders profitable over their lifetime (Hayley & Marsh); about 25% earn abnormal returns net of costs (Abbey & Doukas). — [SSRN H&M](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2659293); [SSRN A&D](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2514514)
- Brazil: only about 0.4% of persistent day traders earned more than the minimum wage, and the top trader earned about US$310/day. — [SSRN Chague et al.](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3423101)
- Taiwan: fewer than 1% of day traders were predictably profitable. — [summary](https://www.tradicted.com/research/barber-learning-2020/)

### Inferences
- The levers the evidence ranks highest:
  1. leverage and risk per trade (strongest causal evidence: Heimer & Simsek, ASIC);
  2. costs and trade frequency;
  3. not letting losers run or cutting winners early, and keeping average loss no larger than average win;
  4. avoiding post-loss risk escalation;
  5. not learning from social feeds.
- Entry method ranks low in the evidence.
- Account size: on tiny balances, fixed costs and minimum lot sizes make risk-per-trade control hard. Micro-lots and risk of 0.5-1% per trade are the conventional implication. This is an inference; no study was found that isolates account size.
- A demo-phase goal of "follow the rules, positive expectancy over N trades, max loss limit" is consistent with the evidence. "$2/day" is not.

### Gaps
- No study was found that isolates small-account retail FX outcomes or gives realistic percentage returns for the profitable minority's typical year.
