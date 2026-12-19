## Key Observations & Research Limitations

### 1. Survivorship Bias and Inflated Absolute Returns (D-004)
- The reported annualised returns of approximately 20% are likely inflated due to survivorship bias and hindsight.
- The stock universe was constructed using today's prominent companies rather than historical index constituents.
- This introduces selection bias because companies that performed poorly or disappeared from the index are not adequately represented.
- Consequently, absolute performance figures should not be interpreted as realistic estimates of achievable market returns.
- **Research implication:** Comparisons between strategies under identical assumptions are more meaningful than the absolute return figures.

### 2. Rebalancing: Lower Returns but Higher Risk-Adjusted Performance
- Monthly rebalancing resulted in lower overall returns but improved the Sharpe ratio.
- Rebalancing periodically reduces exposure to stocks that have appreciated significantly, such as NVDA and TSLA, while increasing allocations to relatively underperforming holdings.
- This reduces portfolio concentration and helps control volatility.
- In contrast, the buy-and-hold strategy gradually became increasingly concentrated in a small number of high-performing stocks.
- **Research implication:** Higher returns do not necessarily indicate better portfolio efficiency. Risk-adjusted performance and diversification must also be considered.

### 3. Momentum Strategy: Higher Returns with Greater Risk
- The momentum strategy generated the highest CAGR and final NAV, reaching approximately **7.7x** the initial investment.
- However, it also recorded the lowest Sharpe ratio among the three evaluated strategies.
- Its portfolio is concentrated in approximately 10 stocks, creating additional concentration risk.
- The strategy also exhibits relatively high trading activity, with approximately six portfolio turnovers per year.
- **Research implication:** Momentum generates stronger absolute returns in this experiment but does not necessarily deliver superior risk-adjusted performance.

### 4. Statistical Significance of Sharpe Ratio Differences
- Sharpe ratio differences between the evaluated strategies should be interpreted cautiously.
- Over a 10-year evaluation period, the estimated standard error of the Sharpe ratio can be approximately ±0.4, depending on the return distribution and sampling assumptions.
- Observed differences of approximately 0.05–0.10 between strategies are therefore unlikely to establish statistically meaningful superiority on their own.
- Small numerical improvements should not automatically be interpreted as evidence that one strategy consistently outperforms another.
- **Research implication:** The paper should incorporate:
  - Ablation studies to measure the contribution of individual model components.
  - Bootstrapped confidence intervals to assess the uncertainty of performance estimates.
  - Statistical comparisons across strategies.
  - Conservative and evidence-based claims when interpreting results.

### 5. Transaction Costs and Their Impact on Strategy Performance
- Transaction costs have a measurable impact on portfolio performance, even for relatively slow-trading strategies.
- For the evaluated strategy, increasing transaction costs from 0 to 50 basis points reduced the Sharpe ratio from **0.975 to 0.854**.
- Although the reduction is relatively moderate, it demonstrates that transaction costs cannot be ignored.
- Momentum strategies experience greater trading activity, making them more sensitive to transaction costs.
- An ML model forecasting 5-day returns is expected to generate substantially more frequent trading signals, potentially increasing turnover and execution costs.
- **Research implication:** The existing transaction-cost results should serve as a baseline when evaluating the economic viability of higher-frequency ML-driven strategies.

---

### Overall Research Takeaways

- Absolute returns must be interpreted in the context of survivorship bias and historical stock-universe construction.
- Risk-adjusted performance is as important as CAGR and final portfolio value.
- Higher returns can come at the expense of diversification and increased portfolio risk.
- Small Sharpe ratio differences do not establish statistical superiority.
- Transaction costs and portfolio turnover must be incorporated into realistic model evaluation.
- Future experiments should prioritise robust validation, ablation studies, statistical confidence intervals, and out-of-sample performance.

**Research Principle:** The objective is not simply to demonstrate higher historical returns, but to establish whether AI-driven features provide statistically meaningful and economically valuable improvements over traditional quantitative investment strategies.