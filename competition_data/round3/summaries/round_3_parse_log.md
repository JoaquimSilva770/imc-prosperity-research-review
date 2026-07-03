# Round 3 parse log

- Generated at: `2026-04-24T15:26:21`
- Bundle zip: `/Users/joaquimsilva/Desktop/round3_full_ingestion_bundle.zip`
- Price rows total: `360000`
- Trade rows total: `4048`
- Price duplicates on (`source_day`, `timestamp`, `symbol`): `0`
- Mid-price rows checked: `360000`
- Mid-price mismatches: `0`

## Legacy items moved

- `already archived: data/archive/round0_raw_20260414_141538 -> data/archive/round_0/round0_raw_20260414_141538`
- `already archived: data/archive/active_backup_20260414_134837 -> data/archive/round_1/legacy_snapshots/active_backup_20260414_134837`
- `already archived: data/archive/cleanup_pre_round1_20260414_144224 -> data/archive/round_1/legacy_snapshots/cleanup_pre_round1_20260414_144224`
- `already archived: data/round1/prices_r1_combined.csv -> data/archive/round_1/legacy_derived/prices_r1_combined.csv`
- `already archived: data/round1/trades_r1_combined.csv -> data/archive/round_1/legacy_derived/trades_r1_combined.csv`
- `already archived: data/round1/trades_r1_comparison.csv -> data/archive/round_1/legacy_derived/trades_r1_comparison.csv`
- `already archived: data/round1/trades_r1_with_book.csv -> data/archive/round_1/legacy_derived/trades_r1_with_book.csv`
- `already archived: data/round1/trades_r1_with_prev_book.csv -> data/archive/round_1/legacy_derived/trades_r1_with_prev_book.csv`

## Round 3 source files staged

- `data/round3/raw/prices_round_3_day_0.csv`
- `data/round3/raw/prices_round_3_day_1.csv`
- `data/round3/raw/prices_round_3_day_2.csv`
- `data/round3/raw/trades_round_3_day_0.csv`
- `data/round3/raw/trades_round_3_day_1.csv`
- `data/round3/raw/trades_round_3_day_2.csv`
- `data/round3/raw/Welcome to Salvinar.docx`
- `data/round3/context/round_3_intro_transcript.txt`
- `data/round3/context/images/round3_data_capsule_vouchers.png`
- `data/round3/context/images/round3_aria_pipe_clocks.png`
- `data/round3/context/images/round3_magritte_pipe.png`
- `data/round3/context/images/round3_intro_goods.png`

## Curated outputs written

- `data/round3/curated/round_3_prices_all_days.csv`
- `data/round3/curated/round_3_trades_all_days.csv`
- `data/round3/curated/round_3_symbol_metadata.csv`
- `data/round3/curated/round_3_symbol_summary.csv`
- `data/round3/curated/round_3_underlying_summary.csv`
- `data/round3/curated/round_3_option_surface_snapshot.csv`
- `data/round3/curated/round_3_trade_activity_by_symbol.csv`
- `data/round3/curated/round_3_data_quality_report.json`
- `data/round3/curated/round_3_parse_log.md`
- `data/round3/context/round_3_open_questions.md`

## Interim copies refreshed

- `data/round3/curated/round_3_prices_all_days.csv -> data/interim/prices_combined.csv`
- `data/round3/curated/round_3_trades_all_days.csv -> data/interim/trades_combined.csv`
- `data/round3/curated/round_3_symbol_metadata.csv -> data/interim/round_3_symbol_metadata.csv`
- `data/round3/curated/round_3_data_quality_report.json -> data/interim/round_3_data_quality_report.json`
- `data/round3/curated/round_3_parse_log.md -> data/interim/round_3_parse_log.md`
