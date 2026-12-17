"""Generic P&L attribution for synthetic fills."""

from __future__ import annotations

import pandas as pd


def add_inventory_and_cash(
    fills: pd.DataFrame,
    *,
    fee_per_unit: float = 0.0,
) -> pd.DataFrame:
    """Add signed quantity, inventory, cash, and cumulative fees to fills."""

    if fills.empty:
        return fills.assign(
            signed_quantity=pd.Series(dtype="float64"),
            inventory=pd.Series(dtype="float64"),
            cash=pd.Series(dtype="float64"),
            fees=pd.Series(dtype="float64"),
        )

    frame = fills.copy().sort_values("timestamp").reset_index(drop=True)
    direction = frame["side"].map({"buy": 1, "sell": -1})
    if direction.isna().any():
        raise ValueError("side must contain only 'buy' or 'sell'")

    frame["signed_quantity"] = direction * frame["quantity"]
    frame["cash_change"] = -frame["signed_quantity"] * frame["price"]
    frame["inventory"] = frame["signed_quantity"].cumsum()
    frame["cash"] = frame["cash_change"].cumsum()
    frame["fees"] = (frame["quantity"].abs() * fee_per_unit).cumsum()
    return frame


def mark_to_market(fills_with_state: pd.DataFrame, *, mark_col: str = "mid_price") -> pd.DataFrame:
    """Mark synthetic inventory to the current mid price."""

    frame = fills_with_state.copy()
    if frame.empty:
        return frame.assign(mark_to_market=pd.Series(dtype="float64"), net_pnl=pd.Series(dtype="float64"))

    frame["mark_to_market"] = frame["cash"] + frame["inventory"] * frame[mark_col]
    frame["net_pnl"] = frame["mark_to_market"] - frame["fees"]
    return frame


def spread_capture(fills: pd.DataFrame, *, mark_col: str = "mid_price") -> pd.Series:
    """Approximate spread capture relative to the contemporaneous mid price."""

    direction = fills["side"].map({"buy": 1, "sell": -1})
    capture = (fills[mark_col] - fills["price"]) * direction * fills["quantity"]
    return capture


def attribution_summary(fills: pd.DataFrame, *, fee_per_unit: float = 0.0) -> dict[str, float]:
    """Return marked P&L after fees, fill count, inventory and estimated spread capture."""

    state = mark_to_market(add_inventory_and_cash(fills, fee_per_unit=fee_per_unit))
    if state.empty:
        return {
            "fills": 0.0,
            "net_pnl": 0.0,
            "final_inventory": 0.0,
            "fees": 0.0,
            "spread_capture": 0.0,
        }

    capture = spread_capture(state).sum()
    return {
        "fills": float(len(state)),
        "net_pnl": float(state["net_pnl"].iloc[-1]),
        "final_inventory": float(state["inventory"].iloc[-1]),
        "fees": float(state["fees"].iloc[-1]),
        "spread_capture": float(capture),
    }

