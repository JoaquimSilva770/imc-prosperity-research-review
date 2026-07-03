from __future__ import annotations

import pandas as pd

from risk.inventory import inventory_penalty, inventory_summary, max_drawdown


def test_inventory_summary_core_metrics() -> None:
    inventory = pd.Series([0.0, 2.0, -3.0, 1.0])

    summary = inventory_summary(inventory)

    assert summary["max_abs_inventory"] == 3.0
    assert summary["avg_abs_inventory"] == 1.5
    assert summary["final_inventory"] == 1.0


def test_inventory_penalty_is_quadratic() -> None:
    penalty = inventory_penalty(pd.Series([0.0, 2.0, -3.0]), penalty_rate=0.5)

    assert penalty.tolist() == [0.0, 2.0, 4.5]


def test_max_drawdown() -> None:
    equity = pd.Series([0.0, 5.0, 3.0, 7.0, 1.0])

    assert max_drawdown(equity) == -6.0

