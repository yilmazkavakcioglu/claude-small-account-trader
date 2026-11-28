# Intraday setups for small accounts

Each setup below is a starting template, not a proven money machine. Before live use: backtest with costs (`backtesting.md`), paper trade 30–50 trades, then go live at 0.25–0.5% risk.

Pick **one** setup in **one** market. Fit it to the hours the user can actually watch.

---

## 1. Opening Range Breakout (ORB)

**Idea:** the first minutes after the open carry information about the day's direction, most on days with unusual volume ("stocks in play").

**Rules (5-minute version, US stocks/ETFs or index futures):**
- Filter: relative volume in the first 5 minutes ≥ 2× the 14-day average for that minute, or a news catalyst; skip if the first candle is a doji (open ≈ close).
- Direction: first 5-minute candle up → only longs; down → only shorts.
- Entry: break of the first candle's high (long) or low (short), or the open of the second candle in the simple version.
- Stop: other side of the first candle (or 10% of 14-day ATR, whichever the test supports).
- Exit: fixed target (e.g. 2R–10R in research) or end of session; optional trail to breakeven after 1R.
- Max 1 trade per symbol per day.

**Evidence:** Zarattini & Aziz (QQQ, 2016–2023) and Zarattini, Barbon & Aziz (stocks in play, 2016–2023) reported strong results; zero or low costs were assumed. Independent tests on index CFDs found the gross edge ≈ the round-trip cost. With large targets, expect a win rate well below 50% and long losing streaks; measure yours in the backtest.

**Fails when:** choppy, low-volume days; first candle is huge (stop too wide for a small account); news reverses the open.

**Small-account fit:** good with fractional shares, liquid ETFs (QQQ, SPY) or micro futures (MES, MNQ). Watch only the first 30–90 minutes — fits people with a day job only if the open is outside work hours (US open is 16:30–17:30 Türkiye time, depending on DST).

---

## 2. VWAP pullback / rejection

**Idea:** VWAP is the average price weighted by volume for the session; trend days often respect it.

**Rules:**
- Filter: price has stayed on one side of VWAP for the first 30–60 minutes with higher highs (long) or lower lows (short); index in the same direction.
- Entry: first pullback to VWAP (or the 9/20 EMA) that holds, on a reversal candle with volume.
- Stop: beyond VWAP by a buffer (e.g. 0.1–0.2× ATR) or below the pullback low.
- Target: prior high of day / 2R; time stop if no move within 30 minutes.
- Do not trade VWAP setups at midday on low volume.

**Fails when:** range days where price crosses VWAP repeatedly. If price crosses VWAP 3+ times before 11:00, the day is a range: switch off or use setup 4.

---

## 3. Momentum / gap-and-go (small caps, high risk)

**Idea:** stocks gapping up on fresh news with very high relative volume can continue after the open.

**Typical filters:** gap ≥ 4–10%, news today, relative volume ≥ 5×, float small, price above premarket high.

**Entry:** break of premarket high or first 1-minute pullback that holds; stop under the pullback low.

**Specific risks — say them every time:**
- Trading halts, wide spreads and slippage can turn a 1R loss into 3–5R.
- Dilution: secondary offerings often hit small caps after a spike.
- Short side needs borrow that is often unavailable or expensive.
- Studies of retail traders show this is where many accounts blow up. Use the smallest size and hard daily stops.

---

## 4. Range / mean-reversion scalping

**Idea:** in balanced markets price oscillates between levels (prior day high/low, VWAP bands, opening range edges).

**Rules:** fade the edge only after a rejection candle; stop just outside the range; target the middle or the other side; no trades when a breakout has volume.

**Cost reality:** small targets make costs a large share of R. Use the break-even table in SKILL.md. Most scalping fails here.

---

## 5. Crypto perpetual futures

**Specifics:**
- 24/7 market; the highest-volume windows are around the US and European sessions.
- **Funding rate** is paid between longs and shorts every few hours; include it in costs for positions held across funding times.
- **Liquidation:** with leverage, the exchange closes the position before the stop if margin runs out. Size from the stop first; then check the liquidation price is far beyond the stop (use isolated margin, low leverage).
- Setups 1, 2 and 4 can be adapted using session opens (e.g. the US cash open) as the "open".

**Türkiye:** SPK-licensed domestic crypto platforms may not offer leverage, short selling or derivatives on crypto. Offshore derivatives platforms raise legal and counterparty questions; check current rules (`markets-regulation.md`).

---

## 6. Forex intraday

- London open and London–New York overlap give the most movement on majors.
- Same templates: London-open range breakout, trend pullback to session VWAP/EMA.
- Spread widens around news and rollover; avoid entries in those windows.
- Türkiye: max leverage 1:10, 50,000 TL minimum, SPK-authorized firms only.

---

## Choosing between them

| User situation | Start with |
|---|---|
| Day job in Türkiye, evenings free | ORB or VWAP on US open (16:30/17:30 TR) with micro futures or ETFs |
| Only weekends | No day trading. Swing setups or paper trading/backtesting |
| Very small account (<$1,000) | ORB/VWAP on a liquid ETF with fractional shares, or spot crypto with tiny size; no small-cap momentum |
| Wants scalping | Prove costs first with the break-even table; most should pick a 1.5R+ setup instead |

## What every setup needs written down

Market filter, entry trigger, stop, target, time stop, max trades/day, cost assumption, minimum sample before trust (≥100 trades for live confidence, ≥30 for a first read), and a kill switch.
