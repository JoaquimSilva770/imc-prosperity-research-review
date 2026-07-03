# IMC Prosperity Research Review

I built this as a public review of my IMC Prosperity trading-challenge research process.

The repo focuses on the parts of algorithmic trading research that matter beyond one competition submission: market structure, fair-value thinking, options-style relative value, inventory risk, P&L attribution, execution diagnostics, stress testing, and implementation discipline.

I include a curated layer of real competition data, research summaries, signal scorecards, replay summaries, and stress-test tables where they help explain the process. I do not include final competition strategy code, raw platform logs, submission-ready order logic, upload bundles, or working archives.

## Research Focus

The central question is:

> How do I evaluate a market-making strategy beyond headline P&L?

I break that into practical research problems:

- How do fair-value estimates translate into quotes?
- How does inventory change realised and mark-to-market P&L?
- When does spread capture become adverse selection?
- Which diagnostics reveal overtrading, stale fair value, or bad cost assumptions?
- How should strategy variants be compared without only ranking by total P&L?
- When does a clean structural relationship fail once spread, fills, and inventory are added?

## What I Show Here

- synthetic order-book and fill generation
- placeholder fair-value estimates
- generic quote scaffolding around fair value
- inventory tracking and risk summaries
- P&L decomposition into realised, mark-to-market, spread capture, costs, and inventory penalty
- diagnostics for common strategy failure modes
- clean notebook-style research flow backed by reusable Python modules
- tests for the core mechanics
- curated real competition data from selected rounds
- Round 3 voucher-surface, signal-ranking, markout, and fill-attribution summaries
- Round 5 candidate boards, replay summaries, fill-quality checks, and stress-test tables

## What I Exclude

I keep the actual competition work separate. In particular, I exclude:

- final strategy code
- exact quote logic
- exact thresholds and fair-value formulas
- exact position limits and order sizing
- upload candidates
- raw replay logs and platform logs
- archived working bundles and submission-ready files
- leaderboard or platform result output

See [PRIVATE_NOT_INCLUDED.md](PRIVATE_NOT_INCLUDED.md) for the exclusion ledger.

## Real Competition Data Included

The `competition_data/` folder contains selected research artifacts:

- `round1/`: raw Round 1 price and trade CSVs
- `round2/`: raw Round 2 price and trade CSVs
- `round3/summaries/`: curated Round 3 metadata, option-surface summaries, and activity summaries
- `round3/research_outputs/`: selected signal rankings, IV residual summaries, markouts, and fill-attribution tables
- `round5/reports/`: high-level Round 5 product profiles, family groupings, correlation summaries, and validation notes
- `round5/research_outputs/`: selected candidate boards, replay summaries, fill-quality checks, and stress summaries

I keep this layer curated. It is enough to show real market structure and research takeaways without turning the repo into an archive of raw logs, upload candidates, and working files.

## Repository Layout

```text
imc-prosperity-research-review/
  docs/                 Research notes and methodology
  competition_data/     Curated real competition data and summaries
  notebooks/            Public-facing research notebooks
  src/                  Reusable research modules
  tests/                Unit tests for core mechanics
```

## Notebooks

The notebook layer is designed to read like a research review rather than a strategy archive:

- `01_round1_market_structure_review.ipynb`: raw Round 1 market structure, spreads, depth, trade activity, and product profiles
- `02_round5_family_and_trend_review.ipynb`: Round 5 family profiles, correlation stability, lead-lag notes, and fair-value hypotheses
- `03_strategy_variant_diagnostics.ipynb`: synthetic strategy-variant diagnostics for fills, inventory, P&L attribution, drawdown, and failure flags
- `04_round3_voucher_surface_signal_review.ipynb`: Round 3 voucher-surface structure, signal ranking, IV residuals, markouts, and strike-allocation decisions
- `05_round5_execution_research_pipeline.ipynb`: Round 5 research funnel from discovery to execution replay, hardening, active mean reversion, and stress testing

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the tests:

```bash
PYTHONPATH=src pytest
```

## Example Usage

```python
from simulation.synthetic_order_book import make_synthetic_market
from market_making.fair_value import rolling_fair_value
from market_making.quote_skeleton import make_inventory_aware_quote

market = make_synthetic_market(seed=11)
market["fair_value"] = rolling_fair_value(market["mid_price"], window=20)
quote = make_inventory_aware_quote(fair_value=0.50, base_spread=0.04, inventory=3)
```

## Disclaimer

I present this as an educational research review. It is not financial advice, not a live trading strategy, and not a submission-ready IMC Prosperity trader. Some notebooks use real curated competition summaries; the reusable strategy mechanics are simplified so the research process is visible without publishing a complete competition implementation.
