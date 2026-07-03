"""Failure-mode diagnostics for market-making research."""

from __future__ import annotations

import pandas as pd


def diagnostic_flags(
    *,
    fills: int,
    turnover: float,
    max_abs_inventory: float,
    max_drawdown: float,
    fair_value_error_std: float,
    fill_threshold: int = 200,
    turnover_threshold: float = 300.0,
    inventory_threshold: float = 20.0,
    drawdown_threshold: float = -20.0,
    fair_error_threshold: float = 2.0,
) -> dict[str, bool]:
    """Flag common synthetic strategy failure modes."""

    return {
        "overtrading": fills > fill_threshold or turnover > turnover_threshold,
        "inventory_accumulation": max_abs_inventory > inventory_threshold,
        "large_drawdown": max_drawdown < drawdown_threshold,
        "stale_or_noisy_fair_value": fair_value_error_std > fair_error_threshold,
    }


def variant_scorecard(variants: pd.DataFrame) -> pd.DataFrame:
    """Rank synthetic strategy variants by risk-adjusted quality, not raw P&L alone."""

    frame = variants.copy()
    frame["drawdown_penalty"] = frame["max_drawdown"].abs()
    frame["inventory_penalty"] = frame["max_abs_inventory"].abs()
    frame["quality_score"] = (
        frame["net_pnl"]
        - 0.5 * frame["drawdown_penalty"]
        - 0.2 * frame["inventory_penalty"]
        - 0.01 * frame["turnover"]
    )
    return frame.sort_values("quality_score", ascending=False).reset_index(drop=True)
