"""Inventory risk metrics."""

from __future__ import annotations

import pandas as pd


def inventory_summary(inventory: pd.Series) -> dict[str, float]:
    """Summarise inventory exposure."""

    if inventory.empty:
        return {
            "max_abs_inventory": 0.0,
            "avg_abs_inventory": 0.0,
            "inventory_volatility": 0.0,
            "final_inventory": 0.0,
        }

    return {
        "max_abs_inventory": float(inventory.abs().max()),
        "avg_abs_inventory": float(inventory.abs().mean()),
        "inventory_volatility": float(inventory.diff().fillna(0.0).std(ddof=0)),
        "final_inventory": float(inventory.iloc[-1]),
    }


def inventory_penalty(inventory: pd.Series, *, penalty_rate: float = 0.01) -> pd.Series:
    """Apply a quadratic toy penalty to inventory exposure."""

    return penalty_rate * inventory.pow(2)


def max_drawdown(equity_curve: pd.Series) -> float:
    """Calculate max drawdown for a cumulative P&L curve."""

    if equity_curve.empty:
        return 0.0
    drawdown = equity_curve - equity_curve.cummax()
    return float(drawdown.min())

