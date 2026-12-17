# Comparing rounds

## Rounds 1 and 2

The [Round 1](../competition_data/round1/) and [Round 2](../competition_data/round2/) files both contain `ASH_COATED_OSMIUM` and `INTARIAN_PEPPER_ROOT`. I compare the same products across days. In Round 1 the average quoted spread on pepper root widened from about 12 to 14 ticks, while osmium stayed near 16.

[Notebook 01](../notebooks/01_round1_market_structure_review.ipynb) separates the quantities displayed at the best quotes from the quantities that traded. An empty book can carry a recorded mid of zero. Those rows are gaps in the price series.

## Round 3

The deep in-the-money vouchers tracked `VELVETFRUIT_EXTRACT` closely. Adding the strike back to the voucher price gave me a second estimate of the underlying price. I compared that estimate with the book imbalance, then measured the forward price move under passive and aggressive entry assumptions.

The [voucher review](../notebooks/04_round3_voucher_surface_signal_review.ipynb) also separates the 6,000 and 6,500 strikes. Their bids and asks stayed at zero and one, which made a smooth volatility fit misleading.

## Round 5

The names suggested ten groups of five products. For eight groups the average within-family return correlation was within 0.01 of zero. PEBBLES and SNACKPACK stood out with negative correlations.

The [replays](../notebooks/05_round5_execution_research_pipeline.ipynb) exposed different risks. PEBBLES required five fills for a complete basket. SNACKPACK had pairs whose price differences could drift. Even the four products I kept for passive quoting had negative average signed markouts ten ticks after a fill.
