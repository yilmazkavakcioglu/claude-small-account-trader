# Trading with Claude: routines, tools and guardrails

## What Claude is good and bad at here

| Good | Weak — use code or skip |
|---|---|
| Turning ideas into exact rules | Reading exact numbers off a chart image |
| Pre-trade checklists, discipline prompts | Predicting the next candle |
| Summarizing news and scheduled events | Calculating P&L, sizes, probabilities in its head |
| Writing and reviewing backtest code | Making autonomous live trading decisions |
| Journal analysis and pattern finding | Knowing today's rules or prices without a search or data tool |

## Daily routine (copy-paste prompts)

**Pre-market (15 min before the session):**
```
Pre-market plan. Market: {market}. Account {equity}, risk {x}% = {amount}. Daily loss limit {3R}.
Scheduled events today? Check the economic calendar and earnings for my watchlist {tickers}.
For each ticker: overnight range, key levels (prior day high/low/close, premarket high/low), relative volume if available.
Which of my setups {ORB5, VWAP pullback} could apply, and what would invalidate them? Keep it to one screen.
```

**Before each trade:** "Gate this trade: {symbol} {long/short} entry {x} stop {y} target {z}, setup {name}." → the skill runs the checklist and sizing.

**After the session:**
```
Log today's trades into my journal format (assets/journal-template.csv). For each: setup, followed plan yes/no, emotion.
Then: what was the single most expensive mistake, and the one rule to add or enforce tomorrow?
```

**Weekly review:** upload the journal CSV → `scripts/journal_stats.py` → find the leak by setup/hour/weekday/emotion → one change for next week. Never change more than one rule per week.

## Connecting Claude to markets (MCP)

- **Alpaca's official MCP server** (`alpacahq/alpaca-mcp-server`): US stocks, ETFs, crypto and options; account, market data and orders. It defaults to **paper trading**; switching to live is an explicit config change. Use it locally (stdio) with Claude Desktop or Claude Code. Alpaca does not host a remote server; do not expose a self-hosted one to the internet with API keys.
- **Market data / analysis MCPs** (price history, indicators, news, calculators) can replace manual chart reading. Prefer tools that compute numbers deterministically.
- **Broker exports**: most brokers export trade history as CSV; map it to the journal columns.

### Guardrails for any automation

1. Paper account first, for at least 30–50 trades.
2. Keys only in the MCP client config or an OS secret store; never paste keys in chat; separate keys for paper and live; trading-only permissions, no withdrawals.
3. Claude proposes, the human confirms every live order. Hard caps in code: max position size, max daily loss, max orders per day, allowed symbols, session hours.
4. A daily loss limit that disables order tools until the next day.
5. Log every proposed and executed order with the reason.
6. LLM agents in public contests over-traded and lost to fees. Limit trades per day and require the setup name in every order reason.

## Claude Code project layout for a personal trading system

```
trading-system/
├── CLAUDE.md            # your rules: risk %, limits, setups, "never trade live without confirmation"
├── rules/               # one rule card per setup
├── data/                # CSV exports
├── journal/journal.csv
├── src/ (strategy, backtest, risk, report)
└── reports/weekly/
```

Put the risk rules in `CLAUDE.md` so every session starts with them.
