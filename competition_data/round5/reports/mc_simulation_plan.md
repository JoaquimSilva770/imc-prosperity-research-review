# Round 5 execution stress tests

At the start of the round I wanted to know how much of the result depended on receiving every fill. The [saved simulations](../research_outputs/phase4_3_v11_bookflow_guard_stress_mc/phase4_3_v11_mc_lite_summary.csv) use 100 seeds per scenario on the same three days.

I varied the share of fills retained, dropped timestamps and applied random slippage of up to two ticks. The [deterministic replays](../research_outputs/phase4_3_v11_bookflow_guard_stress_mc/phase4_3_v11_deterministic_stress.csv) also show the effect of worsening execution prices by a fixed number of ticks.

The comparable 50% fill scenarios give a fifth percentile for total P&L of 486,367 for the baseline and 570,163 with the order-book filter. The lowest total was slightly worse with the filter. These figures describe execution risk conditional on the original price paths.

The original plan also covered mid-price noise, spread changes, random delays, inventory shocks, shuffled day order and regime changes. The saved Monte Carlo table does not establish how the strategy performs under those conditions.
