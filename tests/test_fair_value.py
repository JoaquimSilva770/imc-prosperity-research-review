from __future__ import annotations

import pandas as pd

from market_making.fair_value import ewma_fair_value, fair_value_error, rolling_fair_value
from market_making.quote_skeleton import make_inventory_aware_quote


def test_rolling_fair_value_uses_window_mean() -> None:
    prices = pd.Series([100.0, 102.0, 104.0, 106.0])

    fair = rolling_fair_value(prices, window=2, min_periods=2)

    assert pd.isna(fair.iloc[0])
    assert fair.iloc[1] == 101.0
    assert fair.iloc[3] == 105.0


def test_ewma_fair_value_returns_same_length() -> None:
    prices = pd.Series([100.0, 101.0, 102.0, 103.0, 104.0])

    fair = ewma_fair_value(prices, span=3)

    assert len(fair) == len(prices)
    assert fair.notna().sum() > 0


def test_fair_value_error_is_mid_minus_fair() -> None:
    frame = pd.DataFrame({"mid_price": [100.0, 101.0], "fair_value": [99.0, 102.0]})

    error = fair_value_error(frame)

    assert error.tolist() == [1.0, -1.0]


def test_inventory_quote_skews_lower_when_inventory_is_positive() -> None:
    flat_quote = make_inventory_aware_quote(fair_value=100.0, base_spread=2.0, inventory=0.0)
    long_quote = make_inventory_aware_quote(fair_value=100.0, base_spread=2.0, inventory=5.0)

    assert long_quote["quote_mid"] < flat_quote["quote_mid"]
    assert long_quote["bid"] < flat_quote["bid"]
    assert long_quote["ask"] < flat_quote["ask"]

