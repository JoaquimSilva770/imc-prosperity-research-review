"""Small plotting helpers."""

from __future__ import annotations

import matplotlib.pyplot as plt
import pandas as pd


def plot_market_and_quotes(
    frame: pd.DataFrame,
    *,
    timestamp_col: str = "timestamp",
    mid_col: str = "mid_price",
    fair_col: str = "fair_value",
) -> plt.Figure:
    """Plot synthetic mid price, fair value, and quotes."""

    fig, ax = plt.subplots(figsize=(11, 5))
    ax.plot(frame[timestamp_col], frame[mid_col], label="mid")
    ax.plot(frame[timestamp_col], frame[fair_col], label="fair value")
    if "bid" in frame.columns and "ask" in frame.columns:
        ax.plot(frame[timestamp_col], frame["bid"], alpha=0.7, label="bid")
        ax.plot(frame[timestamp_col], frame["ask"], alpha=0.7, label="ask")
    ax.legend()
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    return fig

