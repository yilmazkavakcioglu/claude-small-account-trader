<div align="center">

# 📈 Small Account Trader — Claude Skill for Day Trading & Scalping

**The honest trading skill for Claude.** Grow a small account with math, not hype: position sizing, risk-of-ruin simulation, a pre-trade gate, trading journal analytics, a backtest protocol and safe Claude + broker (MCP) workflows.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-SKILL.md-blue)](https://agentskills.io)
[![Claude Code Plugin](https://img.shields.io/badge/Claude%20Code-plugin-orange)](#install)
[![Python stdlib](https://img.shields.io/badge/scripts-Python%20stdlib-yellow)](#whats-inside)
[![GitHub stars](https://img.shields.io/github/stars/yilmazkavakcioglu/claude-small-account-trader?style=social)](https://github.com/yilmazkavakcioglu/claude-small-account-trader/stargazers)

**English** · [Türkçe](README.tr.md)

</div>

---

> 97% of Brazilian day traders who kept going for 300+ days lost money. In a public contest, 4 of 6 frontier LLMs lost money trading crypto, mostly to fees from over-trading.
> **This skill is built around those facts.** It turns Claude into the risk manager, coach and quant assistant that keeps a small account alive long enough to find a real edge.

## Why this skill

| Most trading prompts | Small Account Trader |
|---|---|
| "Here's a strategy that makes 10% a day" | Every strategy comes with evidence, costs and a kill switch |
| LLM guesses sizes and odds | Sizes, drawdowns and stats come from **runnable Python** |
| Lets the AI trade for you | **Paper first.** Claude proposes, you confirm every live order |
| Ignores fees | Break-even win rate after costs, built into every scalping answer |
| One market, one country | US stocks/ETFs, micro futures, crypto perps, forex, **plus Türkiye (BIST, VİOP, SPK rules)** |
| English only | Answers in the user's language |

## What you can ask

```text
I have $1,500. Build me a day trading system I can run 1 hour a day after work.
How many MES contracts if my stop is 6 points and I risk 1% of $3,000?
If I risk 10% per trade, how fast can I grow $500?
Gate this trade: NVDA long, entry 181.30, stop 180.80, target 182.80, ORB setup.
Here's my journal CSV. Where am I losing money?
Backtest a 5-minute opening range breakout on QQQ with real costs.
Is a $100k prop firm challenge worth the fee for me?
Connect Claude to Alpaca paper trading safely.
Küçük kasamı nasıl büyütürüm? 20.000 TL ile scalping mantıklı mı?
```

## Example: the "grow fast" question

> **You:** If I risk 10% per trade, can I double my small account quickly?
>
> **Claude (with this skill):** Ran the simulation for your stats (45% win rate, 1.5R winners, 200 trades):
>
> | Risk/trade | Median result | Chance of a −50% drawdown |
> |---|---|---|
> | 1% | 1.14x | ~0% |
> | 5% | 1.44x | 65% |
> | 10% | 0.98x | 99.7% |
>
> Raising risk to 10% does not make the typical outcome better; it makes losing half the account almost certain. Keep 0.5–1% until you have 100+ journaled trades with positive expectancy. For a small account, monthly deposits will move your balance more than leverage.

## What's inside

```
skills/small-account-trader/
├── SKILL.md                      # modes, risk rules, pre-trade gate, system card
├── references/
│   ├── reality-check.md          # studies: day trader outcomes, CFD loss rates, prop firm payouts, LLM contests
│   ├── risk-and-sizing.md        # formulas, Kelly, risk-of-ruin table, drawdown recovery
│   ├── strategies.md             # ORB, VWAP, gap-and-go, range scalping, crypto perps, forex
│   ├── small-account-paths.md    # what to trade with $300–$5,000, prop firm expected value
│   ├── backtesting.md            # protocol, red flags, Claude Code workflow
│   ├── claude-workflows.md       # daily prompts, journal loop, MCP setup, automation guardrails
│   └── markets-regulation.md     # US PDT change (2026), EU/UK, Türkiye — snapshot, verify before use
├── scripts/
│   ├── position_size.py          # size from stop, fees, multiplier, leverage cap
│   ├── risk_sim.py               # Monte Carlo drawdown / ruin odds; --compare table
│   └── journal_stats.py          # expectancy, profit factor, drawdown, per setup/hour/emotion
└── assets/
    ├── journal-template.csv
    └── trade-plan-template.md
```

Scripts use only the Python standard library. No API keys, no installs.

## Install

**Claude Code (plugin marketplace)**

```bash
/plugin marketplace add yilmazkavakcioglu/claude-small-account-trader
/plugin install small-account-trader@yilmaz-skills
```

**Any Agent Skills tool (Claude Code, Cursor, Codex, Gemini CLI, …)**

```bash
npx skills add yilmazkavakcioglu/claude-small-account-trader
```

**Manual**

```bash
git clone https://github.com/yilmazkavakcioglu/claude-small-account-trader.git
cp -r claude-small-account-trader/skills/small-account-trader ~/.claude/skills/
```

**Claude app (web / desktop):** download the repository as a ZIP, zip the `skills/small-account-trader` folder on its own, and upload it in Claude's Skills settings.

## Try the scripts directly

```bash
cd skills/small-account-trader/scripts
python3 position_size.py --account 2000 --risk-pct 1 --entry 25.40 --stop 24.90
python3 risk_sim.py --compare --win-rate 0.45 --avg-win 1.5
python3 journal_stats.py ../assets/journal-template.csv --account 2000
```

## Principles

1. Numbers from code, never from vibes.
2. Size follows the stop. Risk 0.5–1% while unproven.
3. Costs decide scalping. Check break-even win rate first.
4. Backtest with costs and out-of-sample data, then paper trade, then go small.
5. Claude never places a live order without your explicit yes.

## FAQ

**Will this make me profitable?** No tool can promise that. It makes losses smaller and decisions consistent, and shows with data whether your system has an edge.

**Does it trade automatically?** No. It can work with broker MCP servers (for example Alpaca's, which defaults to paper trading), but every live order needs your confirmation.

**Which markets?** US stocks/ETFs, micro futures, crypto spot and perpetuals, forex, and Türkiye's BIST/VİOP. Regulatory notes are a dated snapshot; the skill checks current rules before quoting them.

## Contributing

Ideas for setups with published evidence, broker CSV mappers, translations and tests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Disclaimer

Educational material, not investment advice. Trading with leverage can lose more than you deposit. Past results and backtests do not guarantee future results. Follow the laws and regulator rules where you live.

---

<div align="center">

Built by **[Yılmaz Kavakçıoğlu](https://github.com/yilmazkavakcioglu)** · If this saved you from one bad trade, ⭐ **star the repo** so other traders can find it.

</div>
