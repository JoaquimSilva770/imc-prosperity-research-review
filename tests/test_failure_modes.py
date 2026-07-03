from __future__ import annotations

import pandas as pd

from diagnostics.failure_modes import diagnostic_flags, variant_scorecard


def test_diagnostic_flags_identify_risks() -> None:
    flags = diagnostic_flags(
        fills=250,
        turnover=100.0,
        max_abs_inventory=10.0,
        max_drawdown=-5.0,
        fair_value_error_std=1.0,
        fill_threshold=200,
    )

    assert flags["overtrading"] is True
    assert flags["inventory_accumulation"] is False


def test_variant_scorecard_penalises_risk() -> None:
    variants = pd.DataFrame(
        {
            "variant": ["A", "B"],
            "net_pnl": [10.0, 12.0],
            "max_drawdown": [-1.0, -10.0],
            "max_abs_inventory": [2.0, 20.0],
            "turnover": [20.0, 200.0],
        }
    )

    ranked = variant_scorecard(variants)

    assert ranked.iloc[0]["variant"] == "A"

