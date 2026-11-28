#!/usr/bin/env python3
"""Monte Carlo risk simulator: what a strategy's stats do to a small account.

Each trade wins +avg_win R or loses -1 R (plus a cost in R), sized as a fixed
percent of current equity. Reports drawdown odds, ruin odds and the spread of
outcomes, so "double my account this month" can be checked against math.

Examples
  python3 risk_sim.py --win-rate 0.45 --avg-win 1.5 --risk-pct 1 --trades 200
  python3 risk_sim.py --win-rate 0.45 --avg-win 1.5 --risk-pct 10 --trades 200
  python3 risk_sim.py --win-rate 0.55 --avg-win 1.0 --cost-r 0.1 --risk-pct 2 --trades 250
  python3 risk_sim.py --compare      # table of risk % vs drawdown/ruin for one strategy

Standard library only. Results are a model, not a forecast.
"""
import argparse
import random
import statistics


def simulate(win_rate, avg_win, cost_r, risk_pct, trades, sims, ruin_dd, seed):
    rng = random.Random(seed)
    finals, max_dds = [], []
    ruined = dd30 = dd50 = 0
    f = risk_pct / 100.0
    for _ in range(sims):
        eq = peak = 1.0
        mdd = 0.0
        hit_ruin = False
        for _ in range(trades):
            r = avg_win if rng.random() < win_rate else -1.0
            r -= cost_r
            eq *= max(0.0, 1 + f * r)
            if eq > peak:
                peak = eq
            dd = 1 - eq / peak
            if dd > mdd:
                mdd = dd
            if dd >= ruin_dd:
                hit_ruin = True
            if eq <= 0:
                break
        finals.append(eq)
        max_dds.append(mdd)
        ruined += hit_ruin
        dd30 += mdd >= 0.30
        dd50 += mdd >= 0.50
    finals.sort()
    q = lambda p: finals[min(len(finals) - 1, int(p * len(finals)))]
    return {
        "expectancy_r": win_rate * avg_win - (1 - win_rate) - cost_r,
        "median_final": statistics.median(finals),
        "p5": q(0.05),
        "p95": q(0.95),
        "p_loss": sum(x < 1 for x in finals) / sims,
        "p_dd30": dd30 / sims,
        "p_dd50": dd50 / sims,
        "p_ruin": ruined / sims,
        "median_maxdd": statistics.median(max_dds),
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Monte Carlo account simulator")
    p.add_argument("--win-rate", type=float, default=0.45)
    p.add_argument("--avg-win", type=float, default=1.5, help="average winner in R (loser = 1R)")
    p.add_argument("--cost-r", type=float, default=0.05, help="fees+slippage per trade in R")
    p.add_argument("--risk-pct", type=float, default=1.0)
    p.add_argument("--trades", type=int, default=200)
    p.add_argument("--sims", type=int, default=5000)
    p.add_argument("--ruin-dd", type=float, default=0.5, help="drawdown counted as ruin, 0.5 = -50%%")
    p.add_argument("--seed", type=int, default=7)
    p.add_argument("--compare", action="store_true", help="print a table across risk levels")
    a = p.parse_args()

    if a.compare:
        print(f"Strategy: win {a.win_rate:.0%}, avg win {a.avg_win}R, cost {a.cost_r}R, {a.trades} trades, {a.sims} sims")
        print(f"{'risk%':>6} {'median x':>9} {'p5 x':>7} {'p95 x':>8} {'P(DD>=30%)':>11} {'P(DD>=50%)':>11} {'med maxDD':>10}")
        for rp in (0.5, 1, 2, 3, 5, 10, 20):
            s = simulate(a.win_rate, a.avg_win, a.cost_r, rp, a.trades, a.sims, a.ruin_dd, a.seed)
            print(f"{rp:>6} {s['median_final']:>9.2f} {s['p5']:>7.2f} {s['p95']:>8.2f} "
                  f"{s['p_dd30']:>11.1%} {s['p_dd50']:>11.1%} {s['median_maxdd']:>10.1%}")
        return

    s = simulate(a.win_rate, a.avg_win, a.cost_r, a.risk_pct, a.trades, a.sims, a.ruin_dd, a.seed)
    print(f"Expectancy per trade : {s['expectancy_r']:+.3f} R (after costs)")
    print(f"Median ending equity : {s['median_final']:.2f}x start")
    print(f"5th-95th percentile  : {s['p5']:.2f}x - {s['p95']:.2f}x")
    print(f"P(end below start)   : {s['p_loss']:.1%}")
    print(f"P(drawdown >= 30%)   : {s['p_dd30']:.1%}")
    print(f"P(drawdown >= {a.ruin_dd:.0%})   : {s['p_ruin']:.1%}")
    print(f"Median max drawdown  : {s['median_maxdd']:.1%}")
    if s["expectancy_r"] <= 0:
        print("Negative or zero expectancy: no position size turns this into a winning system.")
    print("Model only: real trades have streaks, regime changes and gaps beyond the stop.")


if __name__ == "__main__":
    main()
