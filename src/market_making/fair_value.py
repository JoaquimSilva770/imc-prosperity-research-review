"""Simple fair-value functions for market-making research."""

from __future__ import annotations

import pandas as pd


def rolling_fair_value(
    mid_price: pd.Series,
    *,
    window: int = 20,
    min_periods: int | None = None,
) -> pd.Series:
    """Estimate fair value with a simple rolling mean."""

    if min_periods is None:
        min_periods = max(2, window // 3)
    return mid_price.rolling(window=window, min_periods=min_periods).mean()


def ewma_fair_value(mid_price: pd.Series, *, span: int = 30) -> pd.Series:
    """Estimate fair value with an exponentially weighted moving average."""

    return mid_price.ewm(span=span, adjust=False, min_periods=max(2, span // 4)).mean()


def fair_value_error(frame: pd.DataFrame, *, mid_col: str = "mid_price", fair_col: str = "fair_value") -> pd.Series:
    """Measure how far the current mid is from the estimated fair value."""

    return frame[mid_col] - frame[fair_col]
