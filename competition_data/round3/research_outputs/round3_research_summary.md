# Round 3 Analysis Pack V1

## What are the main behaviors of `HYDROGEL_PACK` and `VELVETFRUIT_EXTRACT`?

- `HYDROGEL_PACK` looks like the cleaner market-making product: average spread is about `15.72`, average top depth is `24.80`, deeper levels are visible throughout the day, and lag-1 return autocorrelation stays negative around `-0.129`.
- `VELVETFRUIT_EXTRACT` is tighter and more directional: average spread is about `4.99`, average top depth is `75.63`, deeper levels are only partial, and closes move upward across the sample (`day 0 close 5244.0, day 1 close 5265.5, day 2 close 5295.5`).
- Both underlyings still show short-horizon mean reversion in returns, but the cleaner reusable signal is top-of-book imbalance rather than raw trend chasing.

## Which voucher relationships look most exploitable?

- The strongest structural relationship is the deep ITM synthetic proxy: `VEV_4000_proxy` has mean absolute error around `0.244` and RMSE `0.817` against `VELVETFRUIT_EXTRACT`.
- The voucher surface is almost perfectly well-behaved in the sample: monotonicity violations are zero, and convexity failures are essentially absent.
- Neighbor-strike anchors look more promising than a single smooth full-surface fit for center strikes such as `VEV_5200` and `VEV_5300`, especially when local books get sparse.
- `VEV_6000` and `VEV_6500` are not behaving like normal continuously-valued options; they live in a persistent `0/1` quote regime and should be treated separately.

## Implied Volatility Structure

- Black-Scholes call IV is computed with `spot = VELVETFRUIT_EXTRACT mid`, `r = 0`, `q = 0`, and a constant `tau = 5/365` years across days 0/1/2. This keeps the relative surface interpretable, but the absolute IV level depends on that fixed maturity convention.
- Deep ITM proxy spot checks remain very tight: the `VEV_4000` / `VEV_4500` proxy basket tracks the underlying within about `0.338` on average, so spot-definition error is not the main IV driver.
- The standard-regime voucher surface averages about `0.274` implied vol and the day-level quadratic fit runs at roughly `0.011` RMSE, which is tight enough for residual-style monitoring but not perfect enough to treat the fit as ground truth.
- The clear special regimes are still `DEEP_ITM_NEAR_PARITY` (`VEV_4000`, `VEV_4500`) and `FLOOR_PINNED_OTM` (`VEV_6000`, `VEV_6500`); they are IV-reportable, but they are excluded from the smooth surface fit because they distort the cross-section.
- Bucket-level IV residuals were more stable on day 1 than on day 2 only marginally (`corr 0.039` vs `0.040`), so IV residuals look more like a supporting relative-value diagnostic than a standalone first signal.
- Persistent rich names versus the fitted IV surface: `none`. Persistent cheap names: `VEV_5400`.

## What are the most important execution edge cases?

- Trade prints are overwhelmingly at the touch or at special zero prices; the touch-share is above `99.9%` on average and inside-spread prints are basically absent.
- The sparsest books are `VEV_5400`, `VEV_5500`, `VEV_6000`, and `VEV_6500`, with average top-only shares of `90.2%`, `96.0%`, `100.0%`, and `100.0%`.
- `VEV_6000` and `VEV_6500` spend the entire sample in a zero-bid / one-ask regime, and their public trades are special zero trades rather than normal quote interactions.

## Which ideas look robust enough to test in a first baseline strategy?

- `VELVETFRUIT_EXTRACT_imbalance`: recommendation `test_first`, average oriented correlation `0.142`, average oriented quintile spread `0.7741`.
- `HYDROGEL_PACK_imbalance`: recommendation `test_first`, average oriented correlation `0.135`, average oriented quintile spread `0.5416`.
- `VELVETFRUIT_EXTRACT_proxy_gap_from_VEV_4000`: recommendation `test_first`, average oriented correlation `0.094`, average oriented quintile spread `0.6845`.
- `VEV_5300_neighbor_mispricing`: recommendation `monitor`, average oriented correlation `0.062`, average oriented quintile spread `0.1868`.
- `VELVETFRUIT_EXTRACT_mean_reversion_20`: recommendation `monitor`, average oriented correlation `0.034`, average oriented quintile spread `0.1782`.

## Which hypotheses should be rejected for now?

- `VEV_5400_neighbor_mispricing` is not stable enough yet; average oriented correlation is `0.012`.
- `VOUCHERS_curve_mispricing` is not stable enough yet; average oriented correlation is `0.004`.
- `VELVETFRUIT_EXTRACT_trend10` is not stable enough yet; average oriented correlation is `-0.007`.
- `VEV_5200_neighbor_mispricing` is not stable enough yet; average oriented correlation is `-0.049`.
- A single global smooth extrinsic curve is not a standalone entry signal yet; it works better as a fair-value sanity check than as direct alpha.
- Pure short-horizon trend following in `VELVETFRUIT_EXTRACT` does not hold up cleanly across the validation and holdout days.
- Treating `VEV_6000` and `VEV_6500` as normal option books should be rejected for now; they behave like sparse queue products or lottery tickets.

## What open questions remain?

- Does the `VEV_4000` synthetic proxy lead the underlying enough in live simulation to justify trading off the proxy gap rather than using it only as a fair anchor?
- Are `VEV_5200` / `VEV_5300` better valued from neighboring strikes, from the underlying plus extrinsic, or from a hybrid rule that switches by book sparsity?
- Is the upward `VELVETFRUIT_EXTRACT` drift on day 2 a persistent state or just a sample-specific directional move?
- The TTE treatment still needs to stay explicit in later modeling; this pack assumes the same declared expiry structure across day 0/1/2.

## First Strategy Candidates

- `HYDROGEL_PACK` fair-value market making with strong inventory skew and imbalance gating.
- `VELVETFRUIT_EXTRACT` fair-value quoting with imbalance confirmation, but without committing to a pure momentum model.
- Deep ITM proxy anchoring for `VELVETFRUIT_EXTRACT` using `VEV_4000` and `VEV_4500` as sanity checks on spot fair value.
- Neighbor-strike relative-value quoting for `VEV_5200` to `VEV_5400`, especially when local books collapse to top-only quotes.
- Separate zero/one queue rules for `VEV_6000` and `VEV_6500`, including special treatment of zero-price public trades.
