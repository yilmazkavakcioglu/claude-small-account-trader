#!/usr/bin/env python3
"""Position size calculator for small accounts.

Fixed-fractional sizing: you choose how much of the account you are willing
to lose if the stop is hit, and the size follows from the stop distance.

Examples
  # Stock: $2,000 account, risk 1%, entry 25.40, stop 24.90
  python3 position_size.py --account 2000 --risk-pct 1 --entry 25.40 --stop 24.90

  # Micro futures (MES: $5 per point), stop 5 points, $0.62 commission per side
  python3 position_size.py --account 3000 --risk-pct 1 --entry 6000 --stop 5995 --multiplier 5 --fee-fixed 0.62

  # Crypto perp with fees (0.05% per side) and leverage check
  python3 position_size.py --account 500 --risk-pct 1 --entry 64000 --stop 63360 --fee-pct 0.05 --max-leverage 3

Only the Python standard library is used. Output is information, not advice.
"""
import argparse
import math


def main() -> None:
    p = argparse.ArgumentParser(description="Fixed-fractional position sizing")
    p.add_argument("--account", type=float, required=True, help="account equity in quote currency")
    p.add_argument("--risk-pct", type=float, required=True, help="percent of account to risk, e.g. 1 for 1%%")
    p.add_argument("--entry", type=float, required=True)
    p.add_argument("--stop", type=float, required=True)
    p.add_argument("--multiplier", type=float, default=1.0,
                   help="currency value of a 1.0 price move for one unit (stocks/crypto 1, MES 5, MNQ 2)")
    p.add_argument("--fee-pct", type=float, default=0.0, help="fee per side as percent of notional")
    p.add_argument("--fee-fixed", type=float, default=0.0, help="fixed fee per side per unit (e.g. futures commission)")
    p.add_argument("--slippage", type=float, default=0.0, help="expected slippage in price units, applied to the stop")
    p.add_argument("--max-leverage", type=float, default=None, help="cap notional at account x this value")
    p.add_argument("--fractional", action="store_true", help="allow fractional units (crypto, some brokers)")
    a = p.parse_args()

    if a.account <= 0 or a.risk_pct <= 0:
        raise SystemExit("account and risk-pct must be positive")
    if a.entry == a.stop:
        raise SystemExit("entry and stop cannot be equal")

    side = "LONG" if a.stop < a.entry else "SHORT"
    risk_budget = a.account * a.risk_pct / 100.0
    stop_dist = abs(a.entry - a.stop) + a.slippage
    # loss per unit if stopped: price distance + round-trip fees
    fee_per_unit = (a.entry + a.stop) * a.multiplier * a.fee_pct / 100.0 + 2 * a.fee_fixed
    loss_per_unit = stop_dist * a.multiplier + fee_per_unit

    units = risk_budget / loss_per_unit
    if not a.fractional:
        units = math.floor(units)

    notes = []
    if a.max_leverage is not None:
        max_units = a.account * a.max_leverage / (a.entry * a.multiplier)
        if not a.fractional:
            max_units = math.floor(max_units)
        if units > max_units:
            units = max_units
            notes.append(f"size capped by max leverage {a.max_leverage}x")

    if units <= 0:
        print("Size rounds to 0. The stop is too wide for this account and risk %.")
        print("Options: tighter (still logical) stop, smaller instrument (micro contract, fractional shares), or skip.")
        return

    notional = units * a.entry * a.multiplier
    real_risk = units * loss_per_unit
    leverage = notional / a.account
    r_dist = abs(a.entry - a.stop)
    sign = 1 if side == "LONG" else -1

    print(f"Side            : {side}")
    print(f"Risk budget     : {risk_budget:,.2f} ({a.risk_pct}% of {a.account:,.2f})")
    print(f"Size            : {units:,.4f} units" if a.fractional else f"Size            : {int(units):,} units")
    print(f"Notional        : {notional:,.2f}  (effective leverage {leverage:.2f}x)")
    print(f"Loss if stopped : {real_risk:,.2f} incl. fees/slippage = {real_risk / a.account * 100:.2f}% of account")
    print(f"Round-trip fees : {units * fee_per_unit:,.2f}")
    for r in (1, 1.5, 2, 3):
        tgt = a.entry + sign * r * r_dist
        gross = units * r * r_dist * a.multiplier - units * fee_per_unit
        print(f"Target {r:>3}R      : {tgt:,.4f}  -> net {gross:,.2f}")
    for n in notes:
        print("Note            :", n)
    if leverage > 5:
        print("Warning         : effective leverage above 5x; a gap through the stop can lose far more than planned.")
    print("Information only, not investment advice.")


if __name__ == "__main__":
    main()
