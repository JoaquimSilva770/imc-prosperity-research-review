# Round 5 Strategy Candidates - No Overfit

This document intentionally contains hypotheses, not final trading rules.

## Candidate Families To Investigate

1. Family-relative mean reversion
   - Use rolling family mean or median fair value.
   - Require cross-day residual stationarity.
   - Validate with leave-one-day-out.

2. Stable pair or basket fair value
   - Use return correlations and residual stability.
   - Avoid one-day pairs.
   - Prefer simple relationships that survive all three days.

3. Passive market making in wide/spread-stable products
   - Use spread/depth/trade activity profile.
   - Inventory controls first.
   - Do not tune quotes to known-day PnL.

4. Lead-lag candidates
   - Only if lead-lag relation is stable across all days.
   - Require robust lag sign and product-family explanation.

## Explicit Rejections For Now

- Timestamp gates.
- Product-specific magic levels.
- Day-specific behavior.
- Brute-force threshold scans ranked by known-day total PnL.

## Next Step

Review `family_fair_value_candidates.csv`, `correlation_stability.csv`, and `lead_lag_candidates.csv`, then select a tiny number of structurally explainable candidates for leave-one-day-out sanity testing.
