# Market-Making Concepts

The public examples use a simplified market-making loop:

1. Estimate fair value.
2. Choose a bid and ask around that fair value.
3. Adjust quotes for inventory pressure.
4. Simulate fills.
5. Mark inventory to the current mid price.
6. Separate spread capture from mark-to-market risk.

The key trade-off is not just quote width. It is the interaction between fill probability, adverse selection, inventory accumulation, and execution costs.

The quote functions in `src/market_making/` are scaffolding. They are not copied from the competition strategy.

