# Quoting around fair value

[Notebook 03](../notebooks/03_strategy_variant_diagnostics.ipynb) compares a rolling mean of the mid with an exponentially weighted average. For each variant I shift the estimated fair value down when I am long and up when I am short.

```text
quote midpoint = fair value - inventory * skew
bid = quote midpoint - half spread
ask = quote midpoint + half spread
```

The [quote function](../src/market_making/quote_skeleton.py) also applies a price floor. The [simulator](../src/simulation/synthetic_order_book.py) draws bid and ask fills separately at each timestamp. Quotes further from the mid are less likely to fill. If both sides fill, their signed quantities offset before I set the next quote.

The simulation omits queue priority, latency, adverse selection and hard inventory limits. The three variants change several settings together, so the results cannot isolate the effect of skew.
