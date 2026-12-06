# Reality check: what the data says

Use 2–3 of these when a user expects fast growth. State the number, the source and the date. Do not pile on.

## Retail day traders

| Study | Sample | Finding |
|---|---|---|
| Chague, De-Losso & Giovannetti, "Day Trading for a Living?" (FGV/USP, 2019–2020) | Every individual who started day trading Brazilian mini-index futures 2013–2015 | 97% of those who persisted more than 300 days lost money. Only 1.1% earned more than the Brazilian minimum wage, 0.5% more than a bank teller's starting salary. No evidence of learning by day trading. |
| Same study, by persistence | 2–50 days: 9,978 people … >300 days: 1,551 | Share with positive net profit fell as people traded longer: 15.5% → 8.9% → 6.8% → 5.4% → 3.0%. Trading more did not make people better. |
| Barber, Lee, Liu & Odean (Taiwan, 1992–2006) | Complete Taiwan Stock Exchange transaction data | Aggregate day-trader performance is negative after costs; the vast majority are unprofitable, and many keep trading despite persistent losses; unprofitable traders are more likely to quit. A small, persistent group does show skill. |
| Barber & Odean (US discount broker) | Individual accounts | The most active traders earn the least after costs. |

**Takeaway for the user:** a small minority does profit consistently, so the goal is not "impossible", but the base rate is brutal. The skill's rules (small risk, tested setup, journal, kill switch) exist to make losing cheap while the user finds out whether they are in that minority.

## Leveraged retail products (CFD / forex)

- EU/UK brokers must publish the share of retail CFD accounts that lose money. ESMA's 2018 intervention cited national-regulator analyses showing **74–89%** of retail CFD accounts lose money; brokers must publish their own current figure.
- Türkiye: leveraged forex is capped at **1:10** with a **50,000 TL** minimum, and only through SPK-authorized firms (see `markets-regulation.md`).

## Prop firm evaluations

- FPFX Tech data reported by Finance Magnates (≈300,000 accounts): **14%** passed the challenge, about **7% of all traders** received a payout, and the average payout was about **4% of the account size**.
- The data covered over 300,000 accounts of about 100,000 traders at 10 firms. Pass rate per attempt and per trader are different numbers; ask which one a firm publishes.
- Prop firms earn mainly from evaluation fees. Treat a challenge fee as the price of a lottery-like option, and calculate expected value before paying (formula in `small-account-paths.md`).

## LLMs trading on their own

- **Alpha Arena (nof1), Season 1, Oct–Nov 2025:** six frontier LLMs got $10,000 each to trade crypto perps with the same prompt. Four of six ended in the red; the worst (GPT-5) lost about 63%. Coverage also described erratic, over-active trading by some models.
- **Alpha Arena, US stocks round:** eight models including Claude traded tech stocks across four modes; only 6 of 32 results were positive and the combined portfolio fell about 33%. nof1's founder said it is not yet feasible to hand an LLM money and let it trade on its own.
- **Lesson used by this skill:** Claude is strong at planning, checklists, journaling, research summaries and writing backtest code. It should not be the autonomous decision-maker on live money. Numbers go through code.

## Published "profitable day trading" research, read carefully

- Zarattini & Aziz (2023): a 5-minute opening range breakout on QQQ, 1% risk per trade, reported 33.2% CAGR vs 14.9% buy-and-hold (Jan 2016–Feb 2023, 1,795 trades) **with zero slippage assumed**.
- Zarattini, Barbon & Aziz (2024): 5-minute ORB on "stocks in play" (top-20 by opening relative volume) reported a 1,637% total return 2016–2023, stated net of commissions. Borrow costs, partial fills and data costs are separate real-world frictions to check.
- Independent replications are mixed: one replication on index CFDs (NQ, SPX, Dow, DAX, FTSE, 2015–2026) reproduced the gross edge but found it about equal to a typical round-trip cost (net ≈ 0); another found that a single extreme day drove much of a classic ORB backtest.
- **Takeaway:** the edge, if any, is small per trade and lives or dies on costs, filters and execution. Treat any backtest without costs as unproven.

## Sources

- Chague, De-Losso, Giovannetti — SSRN 3423101; FGV EESP TD 525
- Barber, Lee, Liu, Odean — "The cross-section of speculator skill: Evidence from day trading", Journal of Financial Markets 18 (2014); "Do day traders rationally learn about their ability?"
- ESMA CFD risk warning framework; BrokerRank retail loss-rate research (2026)
- Finance Magnates, "Only 7% of 300,000 prop trading accounts achieved payouts" (FPFX Tech data)
- Forklog, Protos, Benzinga on Alpha Arena Season 1; KuCoin News / ThinkAdvisor (May 2026) on the stock rounds
- Zarattini & Aziz, SSRN 4416622; Zarattini, Barbon & Aziz, SSRN 4729284; MQL5 and QuantInsti replications (2026)
