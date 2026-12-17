# IMC Prosperity 4

In Round 5, the five PEBBLES prices added up to almost 50,000. I could estimate the fifth price from the other four with very little error. Trading that relationship meant getting all five legs filled. In the first aggressive replay, the strategy finished each day long 20 units of every leg.

The [Round 5 notebook](notebooks/05_round5_execution_research_pipeline.ipynb) follows that basket, a four-product market maker and an active mean-reversion strategy. I compare daily P&L with inventory at the close and check what happens when fewer orders fill.

## Notebooks

| Study | Data | What I checked |
|---|---|---|
| [Round 1 order books](notebooks/01_round1_market_structure_review.ipynb) | Competition price and trade files | How spreads and depth varied across three days |
| [Round 5 product families](notebooks/02_round5_family_and_trend_review.ipynb) | Reports for 50 products | Whether products with similar names moved together |
| [Inventory and quotes](notebooks/03_strategy_variant_diagnostics.ipynb) | Simulated quotes and fills | How earlier fills change the next quote and the risk of carrying inventory |
| [Round 3 vouchers](notebooks/04_round3_voucher_surface_signal_review.ipynb) | Strike, markout and fill summaries | How the same signal looks when I post a bid or cross the spread |
| [Round 5 execution](notebooks/05_round5_execution_research_pipeline.ipynb) | Replay and stress results | Which ideas still worked under less favourable fill assumptions |

The [data notes](DATA_SOURCES.md) distinguish the calculations you can repeat from the competition files and the results I saved from earlier runs. The competition submissions and full replay engine are separate. All P&L figures refer to simulations or local replays.

## How I measure P&L

In the synthetic example I value the inventory at the current mid after each fill, add the cash balance and deduct cumulative fees. I report estimated spread capture separately. Drawdown, peak inventory and turnover affect the [score used to compare variants](docs/pnl_driver_review.md).

## Run locally

From the repository root in macOS or Linux, run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
export PYTHONPATH="$PWD/src${PYTHONPATH:+:$PYTHONPATH}"
python -m pytest -q
```

Open the notebooks with `jupyter notebook notebooks/`. To try the quote calculation in the same terminal, start `python` and run

```python
from simulation.synthetic_order_book import make_synthetic_market
from market_making.fair_value import rolling_fair_value
from market_making.quote_skeleton import make_inventory_aware_quote

market = make_synthetic_market(seed=11)
market["fair_value"] = rolling_fair_value(market["mid_price"], window=20)
last = market.iloc[-1]
for inventory in (0, 3):
    quote = make_inventory_aware_quote(
        fair_value=last["fair_value"], base_spread=last["spread"], inventory=inventory
    )
    print(inventory, quote)
```

With the default skew of 0.05, holding three units shifts both quotes down by 0.15. [Notebook 03](notebooks/03_strategy_variant_diagnostics.ipynb) takes the inventory from the preceding fills.
