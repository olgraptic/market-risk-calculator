"""Small, dependency-free risk calculator for forex and crypto trades.

The calculator answers one practical question before a trade is placed:
how large can the position be if the trade risks only a fixed percentage
of the account?
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class TradePlan:
    account_balance: float
    risk_percent: float
    entry_price: float
    stop_loss_price: float
    take_profit_price: float | None = None

    @property
    def risk_amount(self) -> float:
        return self.account_balance * self.risk_percent / 100

    @property
    def stop_distance(self) -> float:
        return abs(self.entry_price - self.stop_loss_price)

    @property
    def position_size(self) -> float:
        """Units to trade so a stop-out loses approximately risk_amount."""
        if self.stop_distance == 0:
            raise ValueError("entry_price and stop_loss_price must differ")
        return self.risk_amount / self.stop_distance

    @property
    def reward_risk_ratio(self) -> float | None:
        if self.take_profit_price is None:
            return None
        reward_distance = abs(self.take_profit_price - self.entry_price)
        return reward_distance / self.stop_distance


def build_plan(
    account_balance: float,
    risk_percent: float,
    entry_price: float,
    stop_loss_price: float,
    take_profit_price: float | None = None,
) -> TradePlan:
    if account_balance <= 0:
        raise ValueError("account_balance must be positive")
    if not 0 < risk_percent <= 100:
        raise ValueError("risk_percent must be greater than 0 and at most 100")
    if entry_price <= 0 or stop_loss_price <= 0:
        raise ValueError("prices must be positive")
    if take_profit_price is not None and take_profit_price <= 0:
        raise ValueError("take_profit_price must be positive")
    return TradePlan(
        account_balance=account_balance,
        risk_percent=risk_percent,
        entry_price=entry_price,
        stop_loss_price=stop_loss_price,
        take_profit_price=take_profit_price,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Calculate position size from account risk.")
    parser.add_argument("--balance", type=float, required=True, help="Account balance")
    parser.add_argument("--risk-percent", type=float, required=True, help="Percent of account to risk")
    parser.add_argument("--entry", type=float, required=True, help="Entry price")
    parser.add_argument("--stop", type=float, required=True, help="Stop-loss price")
    parser.add_argument("--target", type=float, help="Optional take-profit price")
    args = parser.parse_args()

    plan = build_plan(args.balance, args.risk_percent, args.entry, args.stop, args.target)
    print(f"Risk amount: {plan.risk_amount:,.2f}")
    print(f"Stop distance: {plan.stop_distance:,.8f}")
    print(f"Position size (units): {plan.position_size:,.8f}")
    if plan.reward_risk_ratio is not None:
        print(f"Reward/risk ratio: {plan.reward_risk_ratio:.2f}")


if __name__ == "__main__":
    main()
