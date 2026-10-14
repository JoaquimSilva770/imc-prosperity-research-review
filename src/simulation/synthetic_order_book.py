"""Synthetic order-book and fill generation.

The data generated here is deliberately artificial. It exists to make market
making mechanics easy to inspect without publishing competition data or
strategy-specific logic.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from market_making.quote_skeleton import make_inventory_aware_quote


FILL_COLUMNS = ["timestamp", "side", "price", "quantity", "mid_price"]


def make_synthetic_market(
    *,
    periods: int = 500,
    seed: int = 7,
    start_mid: float = 100.0,
) -> pd.DataFrame:
    """Create a toy mid-price, spread, and top-of-book volume table."""

    rng = np.random.default_rng(seed)
    timestamps = np.arange(periods)

    shocks = rng.normal(loc=0.0, scale=0.12, size=periods)
    mid_price = start_mid + np.cumsum(shocks)
    spread = np.clip(rng.normal(loc=1.0, scale=0.2, size=periods), 0.2, None)

    bid_volume = rng.integers(5, 40, size=periods)
    ask_volume = rng.integers(5, 40, size=periods)

    market = pd.DataFrame(
        {
            "timestamp": timestamps,
            "mid_price": mid_price,
            "spread": spread,
            "bid_price_1": mid_price - spread / 2,
            "ask_price_1": mid_price + spread / 2,
            "bid_volume_1": bid_volume,
            "ask_volume_1": ask_volume,
        }
    )
    market["top_depth"] = market["bid_volume_1"] + market["ask_volume_1"]
    market["book_imbalance"] = (
        market["bid_volume_1"] - market["ask_volume_1"]
    ) / market["top_depth"]
    return market


def simulate_toy_fills(
    quotes: pd.DataFrame,
    *,
    seed: int = 11,
    base_fill_probability: float = 0.18,
    fill_size: int = 1,
) -> pd.DataFrame:
    """Simulate toy fills from a quote table.

    Expected columns are `timestamp`, `bid`, `ask`, and `mid_price`. The fill
    model is simple: buy and sell fills are random draws with a small adjustment
    for quote aggressiveness.
    """

    rng = np.random.default_rng(seed)
    rows: list[dict[str, float | int | str]] = []

    for _, row in quotes.iterrows():
        rows.extend(
            _simulate_row_fills(
                row,
                rng,
                base_fill_probability=base_fill_probability,
                fill_size=fill_size,
            )
        )

    return pd.DataFrame(rows, columns=FILL_COLUMNS)


def _simulate_row_fills(
    row: pd.Series,
    rng: np.random.Generator,
    *,
    base_fill_probability: float,
    fill_size: int,
) -> list[dict[str, float | int | str]]:
    """Draw fills against one bid/ask pair, before either quote is updated."""

    spread_to_mid_bid = max(float(row["mid_price"] - row["bid"]), 0.0)
    spread_to_mid_ask = max(float(row["ask"] - row["mid_price"]), 0.0)

    bid_fill_prob = np.clip(base_fill_probability / (1.0 + spread_to_mid_bid), 0.0, 0.8)
    ask_fill_prob = np.clip(base_fill_probability / (1.0 + spread_to_mid_ask), 0.0, 0.8)

    rows = []
    for side, price_col, probability in (
        ("buy", "bid", bid_fill_prob),
        ("sell", "ask", ask_fill_prob),
    ):
        if rng.random() < probability:
            rows.append(
                {
                    "timestamp": int(row["timestamp"]),
                    "side": side,
                    "price": float(row[price_col]),
                    "quantity": int(fill_size),
                    "mid_price": float(row["mid_price"]),
                }
            )

    return rows


def simulate_inventory_aware_market(
    market: pd.DataFrame,
    *,
    fair_col: str = "fair_value",
    base_spread_col: str = "spread",
    inventory_skew: float = 0.05,
    seed: int = 11,
    base_fill_probability: float = 0.18,
    fill_size: int = 1,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return chronological quotes and synthetic fills, starting with no position.

    Each quote uses inventory from earlier timestamps. Both sides can fill at
    that quote; their net quantity changes inventory for the next timestamp.
    The fill model is shared with simulate_toy_fills and does not model queue
    priority, latency, adverse selection or hard position limits.
    """

    quoted = (
        market.sort_values("timestamp", kind="stable").reset_index(drop=True).copy()
    )
    rng = np.random.default_rng(seed)
    inventory = 0.0
    quote_rows = []
    fill_rows = []

    for _, row in quoted.iterrows():
        inventory_before = inventory
        quote = make_inventory_aware_quote(
            fair_value=float(row[fair_col]),
            base_spread=float(row[base_spread_col]),
            inventory=inventory_before,
            inventory_skew=inventory_skew,
        )
        quoted_row = row.copy()
        quoted_row["bid"] = quote["bid"]
        quoted_row["ask"] = quote["ask"]
        row_fills = _simulate_row_fills(
            quoted_row,
            rng,
            base_fill_probability=base_fill_probability,
            fill_size=fill_size,
        )
        for fill in row_fills:
            if fill["side"] == "buy":
                inventory += fill["quantity"]
            else:
                inventory -= fill["quantity"]

        quote_rows.append(
            {
                **quote,
                "inventory_before": inventory_before,
                "inventory_after": inventory,
            }
        )
        fill_rows.extend(row_fills)

    quote_state = pd.DataFrame(
        quote_rows,
        columns=["bid", "ask", "quote_mid", "inventory_before", "inventory_after"],
        index=quoted.index,
    )
    for column in quote_state:
        quoted[column] = quote_state[column]

    return quoted, pd.DataFrame(fill_rows, columns=FILL_COLUMNS)
