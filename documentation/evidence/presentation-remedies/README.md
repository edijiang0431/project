> Historical local test record, preserved with its original scope. Later public e09b2d0 identity/checks are recorded in [deployment evidence](../deployment-e09b2d0/README.md).

# Local presentation remedies — December 4, 2026 (Pacific)

Baseline e3592d7eb10361d2e4456db2c66dfb3ccd88e953; isolated local branch local/presentation-remedies-e359. This is local implementation evidence, not a new public deployment. The supplied host evidence continues to identify only recorded7dbb343. The local server ran the dirty implementation checkout and its Git HEAD logger consequently printed e3592d7; [tested code blobs](tested-code-blobs.json) bind this run to the actual source, independently of that old log line.

## Implementation and scope

Five runtime presentation files changed: shared narrow score publication, standard semantic tables and explicit CSVs, shared Streamlit wiring and HTML publication. Source calculations/contracts/workflow/loaders/data/inputs/dependencies are unchanged. Cost & disclosure, positive cost weight, complete applicable components and zero disclosure contribution throughout the saved selection suppress Score/status and weighted contributions. Zero disclosure weight is explicitly tested. Nonzero constant disclosure, varying disclosure, other modes, zero cost weight and unavailable components retain their existing behavior. Agreement of rankings is not the trigger. All configured inputs/internal numerical values/order remain unchanged. This narrow rule is not universal composite-score certification.

The shared table route emits semantic markup, no affected numeric grids or opt-in grid alternative. Existing raw numeric/date sorting and25-row pages remain, ties stable and missing last. Current-view CSV contains all pages in the chosen raw sort order. Empty fields are unavailable; raw disclosure shares use an explicit0-to-1 CSV header. Provider search scopes only the current-view CSV, not full saved HTML. Copying formatted cells intentionally differs from downloading exact values. Native grid menus/header-sort/fullscreen are no longer offered.

## Actual commands and results

Recorded environment: existing locked Windows CPython3.14.7 app venv, PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1. Commands below ran from prof-build-M2, invoking its existing environment's python executable; dedicated basetemp directories were under the task workspace, not project input.

```text
python -B -m pytest -q -p no:cacheprovider --basetemp <dedicated-temp> tests/test_score_publication.py tests/test_export_consistency.py tests/test_dashboard_improvements.py
38 passed in11.58s (score worker)
python -B -m pytest -q -p no:cacheprovider --basetemp <dedicated-temp> tests/test_accessible_tables.py tests/test_semantic_downloads.py tests/test_r9_display.py tests/test_recipient_payout.py tests/test_dashboard.py::test_ui_initial_results_and_blocks_stale_export
37 passed in21.04s (semantic worker, before sixth CSV test)
python -B -m pytest -q -p no:cacheprovider --basetemp <dedicated-temp> tests/test_semantic_downloads.py
6 passed in3.88s (semantic worker)
python -B -m pytest -q -p no:cacheprovider --basetemp <dedicated-temp> tests/test_saved_publication.py tests/test_r7_saved_presentation.py
6 passed in8.38s (coordinator)
```

Worker results are attributed summaries from actual worker tool output, not fabricated raw stdout. [Coordinator integration output](targeted-integration.txt) is retained.

The first full suite found a real integration regression: complete quarterly caution lists repeated4times with always-on semantic tables: **246passed,1failed in84.89s** ([raw output](full-suite.txt)). The chart now retains its complete list once, zero-eligible cases remain separate info, and all quarterly tables explicitly refer to those lists. The original test_small_sample_cautions.py is unchanged. The old optional-companion test was migrated to assert the separate zero info and additionally enforce one full grouped warning/no zero IDs in warnings/table association. A wrong scratch cwd initially prevented applying the fix; its following scoped test reran unchanged failing code ([output](quarterly-correction.txt)). The first applied fix exposed the old companion's contrary zero-in-warning assertion ([output](quarterly-correction-final.txt)); no numerical expectation was weakened.

```text
python -B -m pytest -q -p no:cacheprovider --basetemp <dedicated-temp> tests/test_small_sample_cautions.py tests/test_accessible_tables.py
20 passed in5.92s
python -B -m pytest -q -p no:cacheprovider --basetemp <dedicated-temp>
247 passed in87.33s
```

[Focused final correction](quarterly-verified.txt); [final full suite](final-full-suite.txt). The second full run was necessary after a production presentation correction, not an unexplained repeat.

## Numerical preservation

[compare_internal.py](compare_internal.py) was executed against a disposable Git-free export of baseline e3592d7 src/data/inputs, then this candidate. It takes a repository/export root as its sole argument; execute from any cwd. Compare the JSON outputs directly. Six selections: MEX2025Q3/200,CUB2025Q3/200,NPL2023Q2/200,all2017Q1/200,all2025Q3/200,PHL2025Q3/500. [Baseline](baseline-internal.json) and [candidate](candidate-internal.json) match exactly for all six SCHEMA frames: counts,columns,dtypes,values,index,order and full score reprs. Prepared SHA256 remains fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910. This is baseline parity, not independent publisher verification. Unchanged R5/R6/R10 evidence is retained, not rerun wholesale.

## Interactive local browser checks

CUA in-app browser on127.0.0.1:18741 only; public URL was not opened. Fresh default4.485%/46 appeared without Update; no Score/status appeared in summary/exact table. Actual AX cell text showed0.59/1.18/-2.44 and money with two decimals. DOM had zero stDataFrame components and semantic table captions/th scope=col. No screen reader was used. Nine-digit score displays in legitimate combined states remain deliberate rounding, not proof of binary tails.

Keyboard opened sort and selected raw Total cost ascending: first IDs1212256148(-2.44),1212255473(-0.24),1212255598(0.39),1212255224(1.26),1212255897(1.67). Keyboard paging gave25+21rows,46uniqueIDs,no overlap. Combined search MoneyGram2025Q3 gave3/46. Tab focused the labeled table region (tabindex0); ArrowRight scrolled its overflowing table (scrollLeft0to17,client294,total470 at the browser's default narrow viewport). Screenshot inspection confirmed table/briefing layout within that viewport; horizontal access is explicit. Full desktop/responsive certification is not claimed.

Pending USD500 controls kept savedUSD200/4.485, showed stale warning, disabled briefing creation and removed the previous HTML download. Keyboard Update appliedUSD500/3.040,45/46 and restored export; Ria1212255415 cost/components were explicitly Unavailable. Cuba2025Q3/200 showed7.750%/4 with thin-group caution. Nepal2023Q2/200 showed service928234770100.33%/USD200.66 caution. All2017Q1/200 retained Score/status and496quotes. Current-view search did not truncate saved briefings.

The first local server lacked worktree export-directory write permission; observed WinError5 was a test-environment restriction. It was stopped and a permitted local-only server was started with workspace access; no app code was changed for that. Actual downloads then succeeded. Pointer/chip attempts sometimes did not apply the intended selection; fresh state and explicit clear/keyboard selection recovered them. Only settled saved settings were treated as evidence. No app defect is inferred from those automation attempts. The final caution-routing-only correction was checked by unchanged regression plus independent diff review; earlier downloaded HTML is unaffected because that correction only changes app warning association.

## Physical downloads and independent review

[Manifest](download-manifest.json) retains original names,byte sizes andSHA256; downloaded contents are copied byte-identically. FullMexicoCSV46rows/18columns and filteredMoneyGramCSV3rows/18columns were captured in original current-view order, not as proof of a physically sorted CSV. Sorting of CSV payload is separately tested. The files preserve UTF8BOM,exactnumericcosts,payouts,country/quarter. CSV has no separate basket column; saved settings and basket-sensitive numeric comparison identifyUSD200.

From repository root:

```text
python -B documentation/evidence/presentation-remedies/verify_downloads.py
```

[Actual output](download-checks.json): zero failures; MEX46,CUB4,NPL31,2017all496provider records retain exact ID order/payouts/eligible costs; the two undisclosed2017costs remain unknown. Suppressed cases omit score/status/exact weighted contributions; varying2017retains them. MexicoHTML keeps46despite3-rowsearch; negative,small-sample and above-principal cautions remain. This uses app observations for consistency, not original-workbook expected calculations.

Independent fresh-context reviewer received requirements/repository evidence, not implementation chat or another reviewer's conclusions. It inspected the final diff/new tests and performed its own five-selection real-data/raw-sort probes and physical-file comparisons. No confirmed runtime defect found; it separately reviewed the final caution correction and unchanged R2 regression. Reviewer scratch assumptions about physical CSV sort order and unknown2017markers were corrected, not counted as product defects. No files were changed by that reviewer.

## Deferred

No live push/merge/restart/redeploy/settings change. No PDF generation, screenshot replacement, original video alteration or final ZIP. Both PDFs are intentionally stale relative to current Markdown. Final-live behavior/version, affected screenshot/video replacements, continuous audio/action review and final PDF/page QA remain pending. See [handoff](../../PRESENTATION-REMEDIES-HANDOFF.md). Typed1.5,reference-rate units and other source questions remain open; no new feature or source correction was silently added.
