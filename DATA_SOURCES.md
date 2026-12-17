# Competition data and replay results

| Round | Included files | What can be reproduced |
|---|---|---|
| [1](competition_data/round1/) and [2](competition_data/round2/) | Price and trade files, three days per round | Spreads, depth, imbalance and trade counts. Notebook 01 uses Round 1. |
| [3](competition_data/round3/) | Voucher metadata, surface estimates, signal scores and selected fills | Comparisons across strikes and the markout summaries in notebook 04. |
| [5](competition_data/round5/) | Product profiles, research decisions, replay results and stress tests | The family comparisons in notebook 02 and replay comparisons in notebook 05. |

The Round 3 and 5 notebooks read results saved during the competition. Strategy filenames in the tables identify the version used in each replay. The full traders, raw logs and replay software are outside this repository, so the notebooks cannot regenerate the original fills.

Notebook 03 is a separate Python simulation. It generates its own prices and fills using fixed random seeds. Its inventory and [P&L calculations](docs/pnl_driver_review.md) can be run from scratch.
