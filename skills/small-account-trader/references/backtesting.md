# Backtesting protocol (with Claude Code or any Python environment)

## Minimum standard before a strategy goes live

1. **Rules written before testing.** Entry, stop, exit, filters, session times, position sizing. No discretion.
2. **Data:** intraday bars for the exact instrument, adjusted for splits; at least 2–3 years covering different regimes (trend, range, high volatility). Know the data source and its gaps.
3. **Costs included:** commission, spread, slippage (start with 1 tick per side on liquid futures, more on small caps), funding for perps, borrow for shorts.
4. **No look-ahead:** decisions use only bars that were closed at decision time. Enter at the next bar's open or a realistic stop price, never at the signal bar's close if the signal needs that close.
5. **Out-of-sample:** split data (e.g. 70% build / 30% untouched test) or use walk-forward (optimize on a window, test on the next, roll forward).
6. **Sample size:** at least 100 trades in the test set for a first opinion; 300+ for confidence.
7. **Few parameters:** each extra knob raises the chance the result is a fit to noise. Prefer round numbers (5-minute range, 2R target) to "optimized" ones (7.3-minute range).
8. **Robustness:** small parameter changes should not flip the result. Test neighbors (4/5/6 minutes, 1.5/2/2.5R).
9. **Report:** trades, win rate, average win/loss in R, expectancy after costs, profit factor, max drawdown, longest losing streak, results by year and by month, best single day's share of total profit.
10. **Kill switch:** define the live result that says "stop" (e.g. 30-trade rolling expectancy below 0, or drawdown 1.5× the backtest maximum).

## Red flags

- Smooth equity curve with Sharpe above 3 on intraday data → check for look-ahead or missing costs.
- One day or one month produces most of the profit.
- Works only on one symbol or one year.
- Many variants tried, the best one reported (multiple-testing bias; consider a deflated Sharpe ratio).
- Survivorship bias: testing only stocks that still exist today.

## Claude Code workflow

Ask Claude Code to:

1. Create a project: `data/`, `src/strategy.py`, `src/backtest.py`, `tests/`, `reports/`.
2. Load data from a CSV the user provides, or from a market data API/MCP the user has (Alpaca historical data, broker export). Never invent data.
3. Write the strategy as a pure function of past bars → signals; write a separate, simple event-driven backtester (or use a known library such as vectorbt, backtrader or backtesting.py if installed).
4. Write unit tests for the no-look-ahead rule (e.g. shift the last bar and check earlier signals do not change).
5. Run in-sample, then out-of-sample; save a markdown report with the table from point 9 and an equity curve PNG.
6. Run `scripts/risk_sim.py` with the test-set win rate and payoff to see drawdown odds at the chosen risk.

Prompt template:

```
Backtest this rule card on {SYMBOL} {TIMEFRAME} bars from {data source}, {start}–{end}.
Costs: {commission}/side, {slippage} ticks/side. Risk 1% per trade, fixed fractional.
Split: build on {period A}, test once on {period B}. No look-ahead: enter on next bar.
Report: trades, win rate, avg win/loss (R), expectancy after costs, PF, max DD, longest losing streak,
per-year results, top-day contribution. Then list three ways this result could be wrong.
```

## After the backtest

Paper trade the same rules for 30–50 trades and compare to the backtest: win rate, average R, slippage. A big gap means execution or data issues, not "bad luck".
