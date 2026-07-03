"""Generic quote scaffolding around fair value."""

from __future__ import annotations

import pandas as pd


def make_inventory_aware_quote(
    *,
    fair_value: float,
    base_spread: float,
    inventory: float = 0.0,
    inventory_skew: float = 0.05,
    min_price: float = 0.0,
) -> dict[str, float]:
    """Create a toy bid/ask quote around fair value.

    Positive inventory shifts the quote midpoint lower, which makes selling more
    attractive than buying in the toy model.
    """

    quote_mid = fair_value - inventory * inventory_skew
    half_spread = base_spread / 2
    bid = max(min_price, quote_mid - half_spread)
    ask = max(bid, quote_mid + half_spread)
    return {"bid": bid, "ask": ask, "quote_mid": quote_mid}


def add_quotes_to_market(
    market: pd.DataFrame,
    *,
    fair_col: str = "fair_value",
    base_spread_col: str = "spread",
    inventory_col: str = "inventory_before",
    inventory_skew: float = 0.05,
) -> pd.DataFrame:
    """Add toy bid/ask quotes to a market table."""

    rows = []
    for _, row in market.iterrows():
        quote = make_inventory_aware_quote(
            fair_value=float(row[fair_col]),
            base_spread=float(row[base_spread_col]),
            inventory=float(row.get(inventory_col, 0.0)),
            inventory_skew=inventory_skew,
        )
        rows.append(quote)

    quote_frame = pd.DataFrame(rows, index=market.index)
    return pd.concat([market.copy(), quote_frame], axis=1)

