# Private Components Not Included

I keep this repo public-safe. It includes selected real competition data and high-level research summaries, but it does not copy final competition strategies, upload candidates, exact parameter values, replay logs, or platform results.

## Excluded Strategy Code

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| `src/round3/candidates/` | Candidate trader logic and exact implementation variants | High |
| `src/round3/final/` | Final fused competition trader | High |
| `src/round4/trader_*.py` | Actual Round 4 strategy variants and upload files | High |
| `src/round5/trader_*.py` | Later strategy variants and research logic | High |

## Excluded Parameters

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| `tools/verify_*` | Static checks expose exact caps, thresholds, and strategy assumptions | High |
| `tools/replay_*` | Replay harnesses reference exact strategy versions and parameters | High |
| `src/round*/` strategy files | Exact fair-value, quote, sizing, and risk constants | High |

## Excluded Logs / Fills / Outputs

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| `outputs/round*/` | Replay summaries, fills, scorecards, and diagnostics | High |
| `archive/` | Handoffs, old strategy packs, screenshots, and personal artifacts | High |
| `*.zip` handoff bundles | Bundled private strategy and result artifacts | High |

## Excluded Backtest Results

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| `outputs/round*/**/*.csv` | P&L by strategy, product, day, and variant | High |
| `outputs/round*/**/*.md` | Candidate recommendations and platform-upload decisions | High |

## Excluded Competition-Specific Artifacts

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| Full `data/round*/raw/` archive | Only selected compact files are included; full raw archives are unnecessary | Medium |
| `notebooks/round*/` | Real exploration notebooks contain strategy reasoning and result interpretation | High |
| `datamodel`-dependent trader files | Deployable competition-environment logic | High |
