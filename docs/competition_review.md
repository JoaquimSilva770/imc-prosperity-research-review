# Competition Review

I include selected real competition data to make the review concrete. The public repo still avoids final strategy code and exact upload logic.

## What I Include

- Round 1 and Round 2 raw price/trade files.
- Round 3 curated summaries for the underlying product, voucher products, option-surface snapshots, and trade activity.
- Round 5 high-level reports covering inventory, product profiles, structural families, correlations, lead-lag candidates, and validation discipline.

## What The Rounds Show

### Round 1: Basic Market Structure

Round 1 is useful for learning the mechanics:

- top-of-book bid/ask data
- mid-price construction
- spread and imbalance
- trade activity versus quoted liquidity
- simple market-making intuition

The useful public lesson is not a final rule. It is the process of turning raw order-book columns into interpretable features.

### Round 2: Multi-Product Research Discipline

Round 2 extends the same workflow to more products and more cross-product comparison.

The main research habit is to separate:

- product-level liquidity
- price movement
- spread behaviour
- trade activity
- inventory risk

That separation matters because a strategy can look good in aggregate while being fragile in one product.

### Round 3: Underlying And Voucher Relationships

Round 3 introduced a stronger structural research problem. The public summaries show how I looked at:

- an underlying product
- related voucher-style products
- strike-style metadata
- option-surface snapshots
- trade activity by symbol
- data quality and parsing checks

The useful trend was that related products needed to be analysed as a surface, not as isolated instruments. Mispricing ideas only make sense after checking structure, liquidity, spread, and capacity.

### Round 5: Product Families And No-Overfit Research

Round 5 had 50 products across obvious structural families. I include high-level reports because they show the research process clearly:

- product inventory
- product profiles
- structural groups
- family summaries
- correlation stability
- lead-lag candidates
- family fair-value candidates
- validation rules

The main takeaway was that structural groupings are only the first pass. A family label is not a trading rule. The research process has to check stability across days, liquidity, depth, spread, and residual behaviour before turning an idea into a strategy candidate.

## Public Interpretation

The real-data layer shows what I looked for:

- stable structure
- explainable relationships
- robust cross-day behaviour
- manageable inventory
- clean execution assumptions
- clear failure modes

I do not publish the final implementation choices that converted those observations into competition submissions.

