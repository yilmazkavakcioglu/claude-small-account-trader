#!/usr/bin/env python3
"""Trade journal analyzer.

Reads a CSV journal (see assets/journal-template.csv) and reports the numbers
that decide whether a system has an edge: R multiples, win rate, expectancy,
profit factor, max drawdown, streaks, results per setup / hour / weekday, and
rule breaks.

Required columns: date, symbol, side, entry, stop, exit, qty
Optional columns: time, setup, fees, multiplier, followed_plan (yes/no), emotion, notes

  python3 journal_stats.py journal.csv
  python3 journal_stats.py journal.csv --account 2000

Standard library only.
"""
import argparse
import csv
import statistics
from collections import defaultdict
from datetime import datetime


def fnum(row, key, default=0.0):
    v = (row.get(key) or "").strip().replace(",", ".")
    try:
        return float(v)
    except ValueError:
        return default


def summarize(rs, pnls):
    n = len(rs)
    if n == 0:
        return None
    wins = [r for r in rs if r > 0]
    losses = [r for r in rs if r <= 0]
    gp = sum(p for p in pnls if p > 0)
    gl = -sum(p for p in pnls if p <= 0)
    return {
        "n": n,
        "win_rate": len(wins) / n,
        "avg_win_r": statistics.mean(wins) if wins else 0.0,
        "avg_loss_r": statistics.mean(losses) if losses else 0.0,
        "expectancy_r": statistics.mean(rs),
        "profit_factor": (gp / gl) if gl > 0 else float("inf"),
        "net": sum(pnls),
    }


def main() -> None:
    p = argparse.ArgumentParser(description="Trade journal statistics")
    p.add_argument("csv")
    p.add_argument("--account", type=float, default=None, help="starting equity for drawdown in percent")
    a = p.parse_args()

    trades = []
    with open(a.csv, newline="", encoding="utf-8-sig") as fh:
        for row in csv.DictReader(fh):
            row = {k.strip().lower(): (v or "") for k, v in row.items() if k}
            entry, stop, exit_ = fnum(row, "entry"), fnum(row, "stop"), fnum(row, "exit")
            qty, mult, fees = fnum(row, "qty"), fnum(row, "multiplier", 1.0) or 1.0, fnum(row, "fees")
            side = row.get("side", "long").strip().lower()
            sign = -1 if side in ("short", "sell", "s") else 1
            risk_unit = abs(entry - stop) * mult
            if risk_unit == 0 or qty == 0:
                continue
            pnl = sign * (exit_ - entry) * mult * qty - fees
            r = pnl / (risk_unit * qty)
            ts = row.get("date", "") + " " + row.get("time", "")
            dt = None
            for fmt in ("%Y-%m-%d %H:%M", "%Y-%m-%d ", "%d.%m.%Y %H:%M", "%d.%m.%Y "):
                try:
                    dt = datetime.strptime(ts, fmt)
                    break
                except ValueError:
                    pass
            trades.append({
                "dt": dt, "r": r, "pnl": pnl,
                "setup": row.get("setup", "").strip() or "(none)",
                "plan": row.get("followed_plan", "").strip().lower(),
                "emotion": row.get("emotion", "").strip().lower() or "(none)",
            })

    if not trades:
        raise SystemExit("No valid trades found. Check the column names against assets/journal-template.csv")

    trades.sort(key=lambda t: t["dt"] or datetime.min)
    s = summarize([t["r"] for t in trades], [t["pnl"] for t in trades])

    eq = peak = a.account or 0.0
    mdd_abs = 0.0
    streak = worst_streak = 0
    for t in trades:
        eq += t["pnl"]
        peak = max(peak, eq)
        mdd_abs = max(mdd_abs, peak - eq)
        streak = streak + 1 if t["r"] <= 0 else 0
        worst_streak = max(worst_streak, streak)

    print(f"Trades            : {s['n']}")
    print(f"Win rate          : {s['win_rate']:.1%}")
    print(f"Avg win / loss    : {s['avg_win_r']:+.2f}R / {s['avg_loss_r']:+.2f}R")
    print(f"Expectancy        : {s['expectancy_r']:+.3f}R per trade")
    pf = s["profit_factor"]
    print(f"Profit factor     : {'inf' if pf == float('inf') else f'{pf:.2f}'}")
    print(f"Net P&L           : {s['net']:,.2f}")
    if a.account:
        print(f"Max drawdown      : {mdd_abs:,.2f} ({mdd_abs / max(peak, 1e-9):.1%} from peak)")
    else:
        print(f"Max drawdown      : {mdd_abs:,.2f}")
    print(f"Longest loss run  : {worst_streak}")
    if s["n"] < 30:
        print("Sample warning    : fewer than 30 trades; these numbers are mostly noise.")

    def table(title, keyfn):
        groups = defaultdict(list)
        for t in trades:
            groups[keyfn(t)].append(t)
        print(f"\nBy {title}:")
        for k, ts in sorted(groups.items(), key=lambda kv: -len(kv[1])):
            g = summarize([t["r"] for t in ts], [t["pnl"] for t in ts])
            print(f"  {str(k):<18} n={g['n']:<4} win={g['win_rate']:.0%}  exp={g['expectancy_r']:+.2f}R  net={g['net']:,.2f}")

    table("setup", lambda t: t["setup"])
    if any(t["dt"] and (t["dt"].hour or t["dt"].minute) for t in trades):
        table("hour", lambda t: f"{t['dt'].hour:02d}:00" if t["dt"] else "?")
    if any(t["dt"] for t in trades):
        table("weekday", lambda t: t["dt"].strftime("%a") if t["dt"] else "?")
    if any(t["plan"] for t in trades):
        table("followed plan", lambda t: t["plan"] or "?")
    if any(t["emotion"] != "(none)" for t in trades):
        table("emotion", lambda t: t["emotion"])


if __name__ == "__main__":
    main()
