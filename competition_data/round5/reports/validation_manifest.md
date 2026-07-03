# Round 5 Validation Manifest

## No Overfit Rules

- No timestamp-specific strategy rules.
- No day-specific thresholds.
- No choosing parameters because they maximize total PnL on days 2/3/4.
- No tuning on all days and reporting those same days as validation.
- No product-specific magic constants unless justified by stable structure.
- No “this made the most PnL once, therefore use it”.
- Do not use the known `profit_and_loss` column as a strategy target.
- Do not repeatedly adjust strategy after viewing holdout failures.

## Leave-One-Day-Out Protocol

- Train/research on days 2 and 3, validate on day 4.
- Train/research on days 2 and 4, validate on day 3.
- Train/research on days 3 and 4, validate on day 2.

Thresholds should be predeclared or chosen from structural reasoning, not optimized independently for each split.

## Candidate Reporting

Every candidate strategy should report PnL by day, worst-day PnL, average PnL, median PnL, drawdown, turnover, final inventory, max inventory, fill count, parameter sensitivity, why it should generalize, and why it might fail.

Rank by robust quality, not max total PnL.
