# Round 5 validation plan

The three available days allowed three ways to hold out a full day.

| Research days | Held-out day |
|---|---|
| 2 and 3 | 4 |
| 2 and 4 | 3 |
| 3 and 4 | 2 |

I used these splits to check whether a relationship persisted when a day was left out. Only the first split runs strictly forward in time. The others measure stability across days.

The plan excluded day-specific thresholds, timestamp rules and the supplied `profit_and_loss` column as a target. Once a result has informed a change to the strategy, that day can no longer serve as an independent test of the revised rule.

The [shortlist](../research_outputs/phase1_basics/phase1_strategy_candidate_shortlist.csv) includes held-out fit measures for the PEBBLES replication tests. For the later replays I compare total and worst-day P&L, drawdown, fills, turnover and inventory where available. A replay over all three days is an in-sample result.
