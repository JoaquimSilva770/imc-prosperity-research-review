# P&L in the quote simulation

Suppose I buy two units at 99, the mid is 100 and the fee is 0.02 per unit. Starting flat, my cash is -198 and the position is worth 200 at the mid. After fees the account is worth 1.96.

[The ledger](../src/pnl/attribution.py) repeats that calculation after each fill.

```text
marked P&L = cash + inventory * mid
net P&L = marked P&L - cumulative fees
```

The example also records 2 units of spread capture, measured from the fill price to the mid at that timestamp. Adding this number to net P&L would count the same gain twice. A later fall in the mid can wipe out the gain while the inventory is still open. The ledger reports the combined value of cash and inventory without splitting realised and unrealised gains.

## Comparing variants

The [scorecard](../src/diagnostics/failure_modes.py) applies three penalties.

```text
score = net P&L - 0.5 * abs(max drawdown) - 0.2 * peak absolute inventory - 0.01 * turnover
```

Here turnover is the number of units traded. These weights are assumptions for ranking the variants. They do not change the cash balance or fees. Drawdown and inventory in this notebook are sampled at fills, so the series can miss moves between trades.
