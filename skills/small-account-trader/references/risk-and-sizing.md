# Risk and position sizing

## Core formulas

- **R** = the amount lost if the stop is hit (entry − stop, × size, + fees). Every result is measured in R.
- **Size** = (Equity × risk %) ÷ (stop distance × multiplier + round-trip fees per unit)
- **Expectancy (R)** = win rate × avg win − loss rate × avg loss − cost per trade
- **Profit factor** = gross profit ÷ gross loss (above 1.3 after costs is a reasonable first bar; above 2 on a small sample is usually luck)
- **Break-even win rate** = (1 + cost) ÷ (avg win + 1), all in R
- **Effective leverage** = position notional ÷ equity

Run `scripts/position_size.py` instead of computing by hand.

## Multipliers worth knowing (verify with the broker)

| Instrument | Value of a 1.0 point move per unit |
|---|---|
| Stocks, ETFs, spot crypto | 1 per share / coin |
| Micro E-mini S&P 500 (MES) | $5 per index point |
| Micro E-mini Nasdaq-100 (MNQ) | $2 per index point |
| Forex 1 standard lot (100,000 units) | about $10 per pip on USD-quoted pairs; 0.01 lot ≈ $0.10 |

## Simulation table (from `risk_sim.py --compare`)

Strategy: 45% win rate, 1.5R average win, 0.05R cost, 200 trades, 3,000 simulations. Values are multiples of starting equity.

| Risk/trade | Median end | 5th pct | 95th pct | P(DD ≥ 30%) | P(DD ≥ 50%) | Median max DD |
|---|---|---|---|---|---|---|
| 0.5% | 1.07x | 0.94x | 1.25x | 0% | 0% | 7% |
| 1% | 1.14x | 0.87x | 1.54x | 1% | 0% | 14% |
| 2% | 1.27x | 0.73x | 2.31x | 33% | 2% | 26% |
| 3% | 1.37x | 0.60x | 3.34x | 74% | 16% | 37% |
| 5% | 1.44x | 0.37x | 6.39x | 99% | 65% | 56% |
| 10% | 0.98x | 0.07x | 18.9x | 100% | 99.7% | 85% |
| 20% | 0.05x | 0.00x | 17.7x | 100% | 100% | 99.5% |

Read it like this: going from 1% to 10% risk does not make the typical outcome better (median 1.14x → 0.98x). It turns a calm system into a coin flip with a 99.7% chance of a 50% drawdown. The few huge winners at 10–20% are the screenshots people post; the rest are silent.

A strategy with 55% win rate, 1.0R wins and 0.1R costs has expectancy −0.05R: it loses at every risk level (median 0.99x at 1%, 0.36x at 10%). Costs decide.

## Kelly criterion, used carefully

Kelly fraction f* = p − (1 − p) ÷ b (p = win rate, b = avg win ÷ avg loss).

Example: p = 0.45, b = 1.5 → f* = 0.45 − 0.55/1.5 ≈ 8.3%.

Kelly assumes you know p and b exactly. A trader with 50–200 trades does not. Estimation error makes full Kelly a fast way to large drawdowns. Use at most a quarter of Kelly and never more than the 1–2% caps in SKILL.md.

## Drawdown recovery

| Drawdown | Gain needed to get back |
|---|---|
| 10% | 11.1% |
| 20% | 25% |
| 30% | 42.9% |
| 50% | 100% |
| 75% | 300% |
| 90% | 900% |

## Compounding myths

- "1% a day": 250 trading days at +1% compounds to about 12x. No consistent public track record shows this for retail traders, and one −20% day erases about 22 good days.
- "Double the account every month": that is 4,096x in a year. Treat it as a marketing claim.
- For a small account, the most reliable growth lever is **monthly contributions from income**. A $1,000 account that adds $300 a month reaches $4,600 in a year with zero return; reaching the same with returns alone needs +360%.

## Stops that make sense

- Structure-based: other side of the opening range, below/above VWAP, beyond the last swing, a multiple of ATR.
- The stop goes where the trade idea is proven wrong, not where the loss "feels OK". If the logical stop makes the size zero, skip the trade or use a smaller instrument.
- Gaps and fast markets can fill beyond the stop. Overnight and around news, assume slippage of 1–2× normal.
