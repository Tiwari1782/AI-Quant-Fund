## D-002 | 2026-12-19
- **Decision:** Windows + PowerShell dev environment; folder layout follows the handoff scaffold (backend/app, mcp_servers, frontend).
- **Status:** Accepted

## D-003 | 2026-12-19
- **Decision:** Stage 1 = collect and cache all raw data (point-in-time). Stage 2 = backtester and baselines first, then models in dependency order (volatility, regime, LightGBM, FinBERT, portfolio optimisation). Not "train everything first".
- **Why:** Models can't be judged without the backtester; keeps an end-to-end slice early.
- **Status:** Accepted

## D-004 | 2026-12-19
- **Decision:** Universe = 50 US large-cap stocks (NYSE + Nasdaq), daily bars from 2016-01-01, listed in configs/universe.yaml.
- **Why:** Liquid, well-covered by filings/news, enough history for walk-forward testing.
- **Known limitation:** Chosen with hindsight (survivorship/selection bias). Mitigations: sector diversity, include weak performers, robustness test on a second universe later; disclose in the paper.
- **Status:** Accepted

## D-005 | 2026-12-19
- **Decision:** Hybrid compute. Data, EDA, backtester and classical models run locally; GPU models (FinBERT, deep nets, optional RL) train on Colab. Code in GitHub, data/models/MLflow logs on Google Drive.
- **Why:** Free GPU for the heavy models; CPU models don't need it; keeps runs reproducible.
- **Risks:** Session timeouts (checkpoint to Drive), Drive latency (use large Parquet files).
- **Status:** Accepted

## D-006 | 2026-12-19
- **Decision:** Store raw daily OHLCV as a single long-format Parquet (data/raw/prices_daily.parquet) with both close and adj_close plus a downloaded_at timestamp. Returns are always computed from adj_close.
- **Why:** Avoids fake split crashes; keeps lineage for reproducibility.
- **Limitation:** yfinance is unofficial and may revise history; we keep timestamped snapshots.
- **Status:** Accepted

## D-007 | 2026-12-19
- **Decision:** Data quality audit (duplicates, nulls, impossible prices, zero volume, calendar alignment, extreme returns) is a mandatory gate before any feature or model uses a dataset. Script: backend/app/data/check_quality.py.
- **Status:** Accepted

## D-008 | 2026-12-19
- **Decision:** All modelling uses daily log returns computed from adj_close. EDA findings recorded in docs/EDA_NOTES.md; figures in docs/figures/.
- **Findings feed design:** fat tails -> no normal-distribution VaR; vol clustering -> dedicated volatility model; crisis correlation spikes -> regime model + concentration limits.
- **Status:** Accepted

## D-009 | 2026-12-19
- **Decision:** Timing convention: a row at date t holds only information known at the close of t. Decisions are made after the close of t and executed at the close of t+1 (one-day delay). Targets: fwd_ret_1d = log(P[t+2]/P[t+1]), fwd_ret_5d = log(P[t+6]/P[t+1]).
- **Why:** Prevents same-bar lookahead; conservative and realistic for daily bars.
- **Status:** Accepted

## D-010 | 2026-12-19
- **Decision:** Every feature function must pass the truncation test (tests/test_no_lookahead.py) before it is used in a model. New features are added to compute_features() only.
- **Status:** Accepted

## D-011 | 2026-12-19
- **Decision:** Single backtester (backend/app/backtest/engine.py) scores every strategy: 1-day execution delay, 10 bps default total cost (5 commission/spread + 5 slippage) on turnover, weight drift tracked, Sharpe with 0% risk-free rate. Cost sensitivity (0-50 bps) reported for every strategy.
- **Why:** Fair, identical judging for baselines, ML models and agents.
- **Limitations:** Constant cost assumption (no market-impact model); no short selling or leverage; SPY and 60/40 baselines pending ETF data.
- **Status:** Accepted

## D-012 | 2026-12-19
- **Decision:** Walk-forward = expanding window, min 3 years train, 6-month test blocks, 10-day embargo (label horizon 5d + 1d delay + margin). All ML models must use backend/app/backtest/splits.py.
- **Status:** Accepted

## Open questions
- Universe: top 50 vs 100; fixed-at-start-date to limit survivorship bias?
- News source; LLM provider; vector store; orchestrator (Prefect/Airflow/cron)