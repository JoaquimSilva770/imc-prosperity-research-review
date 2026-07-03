from __future__ import annotations

import pandas as pd

from pnl.attribution import add_inventory_and_cash, attribution_summary, mark_to_market, spread_capture


def sample_fills() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "timestamp": [1, 2],
            "side": ["buy", "sell"],
            "price": [99.0, 101.0],
            "quantity": [1, 1],
            "mid_price": [100.0, 100.0],
        }
    )


def test_add_inventory_and_cash_tracks_state() -> None:
    state = add_inventory_and_cash(sample_fills(), fee_per_unit=0.1)

    assert state["signed_quantity"].tolist() == [1, -1]
    assert state["inventory"].tolist() == [1, 0]
    assert state["cash"].tolist() == [-99.0, 2.0]
    assert state["fees"].tolist() == [0.1, 0.2]


def test_mark_to_market_subtracts_fees_from_net_pnl() -> None:
    state = mark_to_market(add_inventory_and_cash(sample_fills(), fee_per_unit=0.1))

    assert state["mark_to_market"].iloc[-1] == 2.0
    assert state["net_pnl"].iloc[-1] == 1.8


def test_spread_capture_uses_side_direction() -> None:
    capture = spread_capture(sample_fills())

    assert capture.tolist() == [1.0, 1.0]


def test_attribution_summary_handles_fills() -> None:
    summary = attribution_summary(sample_fills(), fee_per_unit=0.1)

    assert summary["fills"] == 2.0
    assert summary["final_inventory"] == 0.0
    assert summary["spread_capture"] == 2.0
    assert summary["net_pnl"] == 1.8

