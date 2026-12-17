# Inventory risk

A strategy that buys every dip can have positive marked P&L while leaving most of its risk open. In Round 5 I looked at the positions left at the close as well as the largest position held during the day.

The [active mean-reversion replay](../competition_data/round5/research_outputs/phase3_active_mr/phase3_active_mr_exact_trader_replay_summary.csv) ended days 2, 3 and 4 with 50, 49 and 50 products at their limits. Its three daily P&L figures were positive, but the cost of unwinding those positions matters.

In the separate synthetic example, [inventory_summary](../src/risk/inventory.py) reports average and maximum absolute inventory, the standard deviation of inventory changes and the final signed position. The [scorecard](pnl_driver_review.md) penalises peak inventory even if the last fill brings the book back to zero.
