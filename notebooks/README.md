# Notebooks

These notebooks are the public-facing research walk-throughs for the repo.

The first two notebooks use the curated competition-data layer included in this repo. The third notebook uses synthetic fills so I can show the diagnostic structure without publishing exact competition strategy logic.

1. `01_round1_market_structure_review.ipynb`
   - loads the raw Round 1 price and trade CSVs
   - checks products, days, timestamps, spreads, depth, and trade activity
   - builds product-level and product-day profile tables

2. `02_round5_family_and_trend_review.ipynb`
   - loads curated Round 5 product, family, correlation, lead-lag, and fair-value reports
   - reviews which families looked more tradeable and which looked fragile
   - turns the reports into a small strategy-hypothesis table

3. `03_strategy_variant_diagnostics.ipynb`
   - compares toy strategy variants on synthetic order-book data
   - tracks fills, inventory, cash, mark-to-market P&L, drawdown, and diagnostic flags
   - ranks variants by quality instead of raw P&L alone

The notebooks do not import private strategy files, replay logs, upload candidates, exact parameters, or leaderboard results.
