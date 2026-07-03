"""Synthetic order-book and fill generation.

The data generated here is deliberately artificial. It exists to make market
making mechanics easy to inspect without publishing competition data or
strategy-specific logic.
"""

from __future__ import annotations

import numpy as np
import pandas as pd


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
        (market["bid_volume_1"] - market["ask_volume_1"]) / market["top_depth"]
    )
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
        spread_to_mid_bid = max(float(row["mid_price"] - row["bid"]), 0.0)
        spread_to_mid_ask = max(float(row["ask"] - row["mid_price"]), 0.0)

        bid_fill_prob = np.clip(base_fill_probability / (1.0 + spread_to_mid_bid), 0.0, 0.8)
        ask_fill_prob = np.clip(base_fill_probability / (1.0 + spread_to_mid_ask), 0.0, 0.8)

        if rng.random() < bid_fill_prob:
            rows.append(
                {
                    "timestamp": int(row["timestamp"]),
                    "side": "buy",
                    "price": float(row["bid"]),
                    "quantity": int(fill_size),
                    "mid_price": float(row["mid_price"]),
                }
            )

        if rng.random() < ask_fill_prob:
            rows.append(
                {
                    "timestamp": int(row["timestamp"]),
                    "side": "sell",
                    "price": float(row["ask"]),
                    "quantity": int(fill_size),
                    "mid_price": float(row["mid_price"]),
                }
            )

    return pd.DataFrame(rows)

