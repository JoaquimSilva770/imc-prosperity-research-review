# Notebooks

These notebooks are the public-facing research walk-throughs for the repo.

The notebooks mix real curated competition summaries with synthetic execution mechanics. I use the real tables where they explain the research process, and synthetic fills where publishing the exact strategy implementation would be the wrong artifact.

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

4. `04_round3_voucher_surface_signal_review.ipynb`
   - reviews the Round 3 VEV voucher strip as an options-style surface
   - compares proxy-gap, imbalance, IV residual, markout, and fill-attribution evidence
   - shows why some signals survived and others stayed as diagnostics

5. `05_round5_execution_research_pipeline.ipynb`
   - follows the Round 5 research path from family discovery to executable candidates
   - reviews replay summaries, hardening checks, fill quality, active mean reversion, and stress tables
   - emphasizes robustness checks instead of known-day max P&L

The notebooks do not import private strategy files, raw replay logs, upload candidates, deployable order logic, or leaderboard results.
