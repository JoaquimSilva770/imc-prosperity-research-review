# How I compared the Round 5 strategies

1. **Screen the products.** I compared spreads, depth, volume and correlations over days 2 to 4. The [family table](../competition_data/round5/reports/family_summary.csv) gave me a starting point for basket and pair tests.
2. **Check the fills.** In the [PEBBLES replay](../competition_data/round5/research_outputs/phase2_executable/phase2_pebbles_replay_summary.csv) I checked whether each leg could trade at displayed prices and how much inventory remained.
3. **Replay the trader.** For the four-product passive strategy I compared the preliminary simulation with a replay of the trader itself. Total P&L matched, but the drawdowns differed. The [fill report](../competition_data/round5/research_outputs/phase2_7_v0_1_hardening/phase2_7_v0_1_fill_quality_by_product.csv) shows how the mid moved after each product traded.
4. **Change the execution assumptions.** For the later strategy I compared the baseline and the order-book filter under the same loss of fills. [Notebook 05](../notebooks/05_round5_execution_research_pipeline.ipynb) reports the lower tail of the results as well as the average.

The [validation plan](../competition_data/round5/reports/validation_manifest.md) describes the checks proposed at the start of the round. The saved results cover a subset of those checks.
