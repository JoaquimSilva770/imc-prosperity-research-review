# Publication Boundary

I keep this repo focused on research review. It includes selected real competition data, curated research summaries, signal scorecards, replay summaries, and stress-test tables. It does not include final competition strategies, submission bundles, full execution traces, strategy archives, or submission-ready trader implementations.

## Excluded Strategy Code

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| `src/round3/candidates/` | Candidate trader logic and exact implementation variants | High |
| `src/round3/final/` | Final fused competition trader | High |
| `src/round4/trader_*.py` | Actual Round 4 strategy variants and submission files | High |
| `src/round5/trader_*.py` | Later strategy variants and research logic | High |

## Excluded Parameters

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| `tools/verify_*` | Static checks expose exact caps, thresholds, and strategy assumptions | High |
| `tools/replay_*` | Replay harnesses reference exact strategy versions and parameters | High |
| `src/round*/` strategy files | Exact fair-value, quote, sizing, and risk constants | High |

## Excluded Execution Traces And Outputs

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| `outputs/round*/**/*.log` | Full execution traces expose implementation details and environment-specific behavior | High |
| `outputs/round*/**/fill_log*.csv` | Full fill-level traces can reveal exact execution logic | High |
| `outputs/round*/**/candidate_files/` | Candidate trader source files are submission-ready or close to it | High |
| `archive/` | Strategy bundles, old strategy packs, screenshots, and personal artifacts | High |
| `*.zip` archive bundles | Bundled strategy and result artifacts | High |

## Included Aggregated Research Outputs

I do include selected aggregated outputs when they make the research process legible:

- Round 3 signal rankings, IV residual summaries, markout tables, and fill-attribution summaries
- Round 5 candidate boards, replay summaries, fill-quality summaries, deterministic stress tables, and MC-lite summaries

These are included because the competition is over and they show research discipline without publishing the complete implementation.

## Excluded Backtest Artifacts

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| Full raw fill logs and product-level trade traces | Too close to implementation behavior | High |
| Submission manifests and decision packs | Too close to the competition workflow | High |
| Exact candidate source files | Submission-ready strategy logic | High |

## Excluded Competition-Specific Artifacts

| Original Path | Reason Excluded | Sensitivity |
|---|---|---|
| Full `data/round*/raw/` archive | Only selected compact files are included; full raw archives are unnecessary | Medium |
| `notebooks/round*/` | Real exploration notebooks contain strategy reasoning and result interpretation | High |
| `datamodel`-dependent trader files | Submission-ready competition-environment logic | High |
