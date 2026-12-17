# Round 3 vouchers and the underlying

## Order books

`HYDROGEL_PACK` traded with an average spread of about 15.72 and top depth of 24.80. `VELVETFRUIT_EXTRACT` (VFE) had a narrower spread of 4.99 and more depth at the best quotes, averaging 75.63. VFE closed at 5,244.0, 5,265.5 and 5,295.5 on days 0, 1 and 2. That upward drift alone was a poor guide to its next move.

The [five-tick signal rankings](signal_ranking_summary.csv) put order-book imbalance ahead of the trend signal. Average oriented correlations were 0.142 for VFE imbalance and 0.135 for HYDROGEL_PACK imbalance. The gap between VFE and the price inferred from `VEV_4000` averaged 0.094 on the same measure.

## Strike selection

I added the strike to the price of a deep in-the-money voucher to estimate the VFE spot price. The mean absolute error of the 4,000-strike estimate was about 0.244, with RMSE of 0.817. For the middle strikes I also compared prices with neighbouring vouchers.

I calculated Black-Scholes implied volatilities using the VFE mid, zero rates and dividends, and five days to expiry on all three days. Holding maturity fixed makes the fitted levels sensitive to this convention. The fit used the middle six strikes. The 4,000 and 4,500 strikes tracked intrinsic value closely, while the 6,000 and 6,500 strikes stayed at a zero bid and an ask of one.

The [fit statistics](voucher_iv_fit_stability.csv) and [strike residuals](voucher_iv_surface_residuals.csv) describe the surface. The next question was whether a price difference survived execution.

## Entry price and markouts

In the [VFE validation sample](vfe_signal_markouts.csv), the medium proxy-gap and imbalance signal had 137 observations at the five-tick horizon. Its average move before spread was 0.74. Half the spread averaged 2.38. Assuming a passive fill gave an estimated 3.12 per unit, while crossing the spread gave -1.64. The passive estimate depends on actually getting the fill.

For the 5,300 strike, the medium IV residual group had 793 validation observations at 20 ticks. The [markout table](iv_residual_markouts.csv) gives 1.16 for a passive entry and -1.00 for an aggressive one. I kept the residual as a pricing check.

## Allocation

I used `VEV_5300` as the benchmark. In the [strike comparison](evidence_matrix_by_strike.csv), the 5,200 strike ranked first frequently but both reported directional markouts after spread were negative. The 5,400 and 5,500 strikes also had limited evidence for a larger position.

The [allocator replays](allocator_summary.csv) put the reference at 2,537 and the version with smaller positions in other strikes at 2,547. A difference of ten units on the same sample gave me little reason to move capacity away from the benchmark.
