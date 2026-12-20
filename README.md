# Market Risk Calculator

A small, dependency-free Python tool that calculates position size from:

- account balance
- percentage of the account you are willing to risk
- entry price
- stop-loss price
- optional take-profit price

It is designed for forex and crypto trade planning, where controlling the loss on a single trade matters more than predicting every market move.

## Example

```bash
python3 risk_calculator.py \
  --balance 10000 \
  --risk-percent 1 \
  --entry 1.1000 \
  --stop 1.0950 \
  --target 1.1100
```

Output:

```text
Risk amount: 100.00
Stop distance: 0.00500000
Position size (units): 20,000.00000000
Reward/risk ratio: 2.00
```

In this example, risking 1% of a 10,000 account means risking 100. With a stop distance of 0.005, the position size is 20,000 units.

## Run the tests

```bash
python3 -m unittest -v
```

## Notes

- Position size is expressed in units of the traded instrument.
- Broker contract sizes, spreads, commissions, slippage, and leverage rules can change the real risk.
- Always confirm the calculation against your broker's contract specification before trading.

> This project is an educational calculation tool, not financial advice.
