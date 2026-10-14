from types import SimpleNamespace

import pandas as pd
import pytest

from market_making.quote_skeleton import add_quotes_to_market
from pnl.attribution import add_inventory_and_cash
from simulation.synthetic_order_book import (
    FILL_COLUMNS,
    simulate_inventory_aware_market,
    simulate_toy_fills,
)


def constant_market(periods: int = 4) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "timestamp": range(periods),
            "mid_price": [100.0] * periods,
            "fair_value": [100.0] * periods,
            "spread": [2.0] * periods,
        }
    )


@pytest.mark.parametrize("first_side, direction", [("buy", 1), ("sell", -1)])
def test_fills_change_only_subsequent_quotes(
    monkeypatch, first_side, direction
) -> None:
    draws = iter(
        [0.0, 1.0, 1.0, 1.0, 1.0, 0.0, 1.0, 1.0]
        if first_side == "buy"
        else [1.0, 0.0, 1.0, 1.0, 0.0, 1.0, 1.0, 1.0]
    )
    rng = SimpleNamespace(random=lambda: next(draws))
    monkeypatch.setattr(
        "simulation.synthetic_order_book.np.random.default_rng", lambda seed: rng
    )

    quotes, fills = simulate_inventory_aware_market(
        constant_market(), inventory_skew=0.1, fill_size=2
    )

    assert fills["side"].iloc[0] == first_side
    assert fills["timestamp"].tolist() == [0, 2]
    assert fills["quantity"].tolist() == [2, 2]
    assert quotes["inventory_before"].tolist() == [
        0.0,
        2 * direction,
        2 * direction,
        0.0,
    ]
    assert quotes["inventory_after"].tolist() == [
        2 * direction,
        2 * direction,
        0.0,
        0.0,
    ]
    assert quotes["quote_mid"].tolist() == pytest.approx(
        [100.0, 100.0 - 0.2 * direction, 100.0 - 0.2 * direction, 100.0]
    )
    assert quotes["bid"].tolist() == pytest.approx(quotes["quote_mid"] - 1.0)
    assert quotes["ask"].tolist() == pytest.approx(quotes["quote_mid"] + 1.0)
    for _, fill in fills.iterrows():
        side = "bid" if fill["side"] == "buy" else "ask"
        assert fill["price"] == quotes.loc[fill["timestamp"], side]


def test_same_timestamp_fills_use_the_same_quote_pair(monkeypatch) -> None:
    draws = iter([0.0, 0.0, 1.0, 1.0])
    rng = SimpleNamespace(random=lambda: next(draws))
    monkeypatch.setattr(
        "simulation.synthetic_order_book.np.random.default_rng", lambda seed: rng
    )

    quotes, fills = simulate_inventory_aware_market(
        constant_market(2), inventory_skew=0.5
    )

    assert fills["side"].tolist() == ["buy", "sell"]
    assert fills["price"].tolist() == [99.0, 101.0]
    assert quotes["inventory_after"].tolist() == [0.0, 0.0]
    assert quotes["quote_mid"].tolist() == [100.0, 100.0]


def test_inventory_reconciles_with_fill_accounting() -> None:
    quotes, fills = simulate_inventory_aware_market(constant_market(50), seed=19)
    state = add_inventory_and_cash(fills)
    assert not state.empty
    inventory = state.groupby("timestamp")["signed_quantity"].sum()
    inventory = inventory.reindex(quotes["timestamp"], fill_value=0.0).cumsum()

    assert quotes["inventory_after"].tolist() == inventory.tolist()
    assert (
        quotes["inventory_before"].tolist()
        == inventory.shift(1, fill_value=0.0).tolist()
    )
    assert quotes["inventory_after"].iloc[-1] == state["inventory"].iloc[-1]


def test_zero_skew_matches_fixed_quotes_with_the_same_random_draws() -> None:
    market = constant_market(50)
    fixed_quotes = add_quotes_to_market(market, inventory_skew=0.0)
    fixed_fills = simulate_toy_fills(fixed_quotes, seed=19)
    quotes, fills = simulate_inventory_aware_market(market, inventory_skew=0.0, seed=19)

    pd.testing.assert_frame_equal(fills, fixed_fills)
    pd.testing.assert_frame_equal(quotes[["bid", "ask"]], fixed_quotes[["bid", "ask"]])
    assert quotes["inventory_before"].ne(0.0).any()


def test_no_fills_leave_inventory_flat() -> None:
    quotes, fills = simulate_inventory_aware_market(
        constant_market(), base_fill_probability=0.0
    )

    assert fills.empty
    assert fills.columns.tolist() == FILL_COLUMNS
    assert quotes["inventory_before"].eq(0.0).all()
    assert quotes["inventory_after"].eq(0.0).all()
    assert quotes["quote_mid"].eq(100.0).all()


def test_empty_market_preserves_output_columns() -> None:
    market = constant_market(0)
    quotes, fills = simulate_inventory_aware_market(market)

    assert quotes.empty
    assert fills.empty
    assert fills.columns.tolist() == FILL_COLUMNS
    assert quotes.columns.tolist() == list(market.columns) + [
        "bid",
        "ask",
        "quote_mid",
        "inventory_before",
        "inventory_after",
    ]


def test_processing_is_chronological_and_does_not_mutate_input() -> None:
    market = constant_market(50).iloc[::-1].copy()
    original = market.copy(deep=True)
    quotes, fills = simulate_inventory_aware_market(market, seed=19)
    repeated_quotes, repeated_fills = simulate_inventory_aware_market(market, seed=19)

    assert quotes["timestamp"].tolist() == list(range(50))
    assert fills["timestamp"].is_monotonic_increasing
    pd.testing.assert_frame_equal(market, original)
    pd.testing.assert_frame_equal(quotes, repeated_quotes)
    pd.testing.assert_frame_equal(fills, repeated_fills)


def test_future_market_rows_cannot_change_earlier_quotes_or_fills() -> None:
    market = constant_market(30)
    quotes, fills = simulate_inventory_aware_market(market, seed=19)
    market.loc[market["timestamp"] >= 15, ["fair_value", "mid_price"]] = 200.0
    changed_quotes, changed_fills = simulate_inventory_aware_market(market, seed=19)

    pd.testing.assert_frame_equal(quotes.iloc[:15], changed_quotes.iloc[:15])
    pd.testing.assert_frame_equal(
        fills.loc[fills["timestamp"] < 15],
        changed_fills.loc[changed_fills["timestamp"] < 15],
    )
