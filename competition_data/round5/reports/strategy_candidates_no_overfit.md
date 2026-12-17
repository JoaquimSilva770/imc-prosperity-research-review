# Round 5 candidate selection

I started with [family residuals](family_fair_value_candidates.csv), [pair correlations](correlation_stability.csv) and a lead-lag screen. The saved lead-lag file is empty. The [first shortlist](../research_outputs/phase1_basics/phase1_strategy_candidate_shortlist.csv) records the evidence available before replay.

| Idea | Initial check | Reason to drop it |
|---|---|---|
| Family mean reversion | Compare each product with its peers across all three days. | The residual drifts or widens on the held-out day. |
| Pairs and baskets | Check the hedge weights and the cost of trading every leg. | Coefficients change sign or the orders leave persistent inventory. |
| Passive market making | Compare spread, depth and trading activity. | Fills become scarce or subsequent price moves erase the spread. |
| Lead-lag | Check the direction of the relationship each day. | The lag changes sign or depends on a single day. |

I excluded rules tied to a particular timestamp or training day. The [first replay decisions](../research_outputs/phase2_executable/phase2_candidate_decision_board.csv) show why PEBBLES and SNACKPACK needed more work before committing inventory.
