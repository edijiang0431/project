## 3.9 Original-workbook verification (R5)

This check extends the earlier prepared-CSV validation in Sections 3.1-3.8. Its expected price results start from the World Bank's untouched original workbook, not the app's prepared subset. The existing definitions and exclusions in those sections still apply. This R5 addition does not claim the rest of the final-project feedback is complete.

### Main results and definitions

The opening/case decision evidence checked here consists of corridor medians and their quote counts; non-transparent quote shares; corridor scores and ranked order; quarterly medians and cost coverage; channel medians and their dollar difference; fee/FX summaries and service-level dollar breakdowns. The check also recomputes the two supporting case analyses (Philippines paired baskets and Mexico common profiles), which are not dashboard features. Optional community scores are checked using the saved official ACS source row in addition to RPW prices.

One row is a historical surveyed service quote, not a customer or transaction. Scope is the modern worksheet's USA-origin rows. A median uses nonmissing published total-cost percentages for the selected USD 200 or USD 500 basket where the exchange rate is disclosed (`transparent=yes`); negative published values remain. Total and disclosure denominators include every matching quote. Shares have denominator all matching quotes; missing denominators stay unavailable. Quarterly medians use each quarter separately; pooled medians use all eligible rows across selected quarters. The channel dollar difference is (Counter-only median minus Internet-only median) times the basket / 100. Fees use their published currency; FX margins are percentages; component medians cannot be added. Service dollar components are fee in USD plus basket times margin / 100, with unknown components left missing.

The cost reference spans all USA corridors for the selected quarters and basket, before display filtering. Scores use the documented reference min/max and weights, not customer/market weights. Both default score modes, ranked order, missing-community states and applied ACS population shares are compared. The full ledger records each precise selection/metric, independent value, app value and PASS/FAIL.

### Original source and reproducible command

- File: `rpw_dataset_2011_2025_q3.xlsx`, **50,780,339 bytes**; project download recorded December 1, 2026 (Pacific).
- Publisher URL: [World Bank original Q3 2025 workbook](https://datacatalogfiles.worldbank.org/ddh-published/0037898/DR0095523/rpw_dataset_2011_2025_q3.xlsx).
- SHA-256: `f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`. This matches the app preparation metadata's source fingerprint. The earlier course downloader lists a different fingerprint; this check pins the preserved source actually used by the app.
- Worksheet: `Dataset (from Q2 2016)`, published columns A:AP. The checker streams every modern row and independently selects USA origin; it does not use the course sample. It reads 204,469 modern rows, yielding 29,542 USA rows, 37 periods and 42 destinations. The raw workbook is preserved unchanged in gitignored `prof-build-M2/data/raw/`.

From the repository root, after installing the README dependencies:

```text
cd prof-build-M2
uv run python ../verification/check_original_workbook.py --download
```

If an untouched copy is already available, supply `--workbook PATH` instead. No download is made when the pinned local copy exists. A changed publisher download is retained under a temporary name and rejected rather than silently treated as the recorded release. The check runs without Git history. The saved provenance includes source URL, filename, byte size, download/read date and hash.

Expected calculations use a separate original-file reader, Python dictionaries and Decimal arithmetic. No application calculation helper provides an expected value; the app runs separately to supply comparison values from its prepared input. The checker fails on any discrepancy beyond 0.000000001 in the stated numerical units; IDs, categories and counts must match exactly. Its nonzero exit status makes disagreement visible.

### Original and application results

Unless specified otherwise, the following rows use 2025 Q3, USD 200. The quarterly rows use the case's 2024 Q4-2025 Q3 window; 2025 Q2 remains missing, not zero. Full precision is shown where necessary to expose binary floating-point differences.

| Main result / selection | Original workbook | App value |
|---|---:|---:|
| Mexico USD 200: median (%) | 4.485 | 4.484999999999999 |
| Mexico USD 200: eligible quotes | 46 | 46 |
| Mexico USD 200: matching quotes | 46 | 46 |
| Mexico USD 200: non-transparent share | 0 | 0.0 |
| Mexico USD 200: score | 0.2097319802237835024720270622 | 0.20973198022378342 |
| Mexico USD 500: median (%) | 3.04 | 3.04 |
| Internet-only median (%) | 4.01 | 4.01 |
| Counter-only median (%) | 4.6 | 4.6 |
| Counter minus Internet (USD) | 1.18 | 1.1799999999999997 |
| Mexico 2024 Q4 median (%) | 4.62 | 4.62 |
| Mexico 2025 Q1 median (%) | 4.715 | 4.715 |
| Mexico 2025 Q3 median (%) | 4.485 | 4.484999999999999 |
| Afghanistan USD 200 median (%) | 8.875 | 8.875 |
| Cuba USD 200 median (%) | 7.75 | 7.75 |
| Bangladesh USD 200 median (%) | 7.525 | 7.525 |
| Philippines USD 500 eligible quotes | 57 | 57 |
| Mexico USD 200 median fee (USD) | 5.695 | 5.695 |
| Mexico USD 200 median FX margin (%) | 1.60 | 1.6 |

Every comparison passed. Differences such as 4.485 versus 4.484999999999999 and USD 1.18 versus 1.1799999999999997 are floating-point representation, far below tolerance; they do not change the result. Source rounding differences between a published total and a component-derived total remain separate fields rather than being called checker errors. No substantive calculation difference was found in these selections. This is not proof every market quote is accurate, and it does not validate current prices or campaign relevance.

### Recorded output and record inspection

```text
Original workbook: rpw_dataset_2011_2025_q3.xlsx; 50780339 bytes
Original SHA-256: f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8
Original downloaded (UTC): 2026-12-02T03:26:48+00:00
Original sheet: Dataset (from Q2 2016); modern rows read: 204469
Prepared SHA-256 (app input only): fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910
Original USA rows / unique IDs / periods / corridors: 29542 / 29542 / 37 / 42
Latest-quarter quotes: 1010
Numeric and state comparisons: 20741; failures: 0
ACS matched countries: 41; Mexico population share: 34.803171406%; community score: 0.244306914
Philippines paired: {'pairs': 57, 'favors_two': 50, 'ties': 6, 'favors_five': 1, 'median_difference_usd': '13.10'}
Common Mexico basic profiles: 43; medians: {'2024_4Q': Decimal('4.61'), '2025_1Q': Decimal('4.7'), '2025_3Q': Decimal('4.6')}
Scope: independent price expectations start from the untouched official workbook and use Decimal arithmetic and dictionary grouping; ACS expectations use the saved official Census source row. App code supplies comparison values only. No live-price or campaign-suitability claim. No Git history is needed.
```

Three original records behind the default selection were inspected: Wells Fargo 1212256111 (bank-branch access, bank-account payout, 4.12%); Wells Fargo 1212256112 (bank-branch access, cash payout, 4.12%); Walmart2World 1212256148 (Internet access, cash payout, -2.44%). These are historical service quotes, and sender access does not determine recipient payout. The negative quote is retained, not advertised as a current saving.

Reproducible evidence: `verification/check_original_workbook.py`, `verification/r5_original_source.py`, and `verification/r5-output/source-provenance.json`, `original-number-comparisons.csv`, `original-number-summary.json`, `original-number-output.txt`. The checks cover all 42 corridors in Q3 2025 at both baskets, both score modes, the Mexico case window and the older exclusion example; a new case or changed default requires a corresponding check update and rerun. Final live screenshots and final-code/hosting alignment remain the team's release checks.
