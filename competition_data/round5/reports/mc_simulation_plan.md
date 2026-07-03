# Future Monte Carlo Simulation Plan

Monte Carlo is a future robustness layer, not the immediate Round 5 setup focus.

Perturbations to add later:

- Price noise applied to mid-price paths.
- Spread widening and narrowing.
- Lower fill probability for passive orders.
- Random missing timestamps.
- Delayed signals and stale history.
- Trade slippage.
- Inventory shocks.
- Day order randomization.
- Regime shifts between structural families.

MC should stress candidate robustness. It should not be used to tune constants until they maximize synthetic PnL.
