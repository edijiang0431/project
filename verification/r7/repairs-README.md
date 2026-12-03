# Approved R7 repairs and verification — 2026-12-02

Implementation: `339998f54c4f5754d382958177bf83af4966b082`, based on integration
`24984e4`. This is technical evidence, not the deferred final report/live release.
The user approved numeric large-grid transport, export-control isolation, the
eligible published-cost>100% caution, and retaining rows/values with specific
duplicate/component disclosures. Earlier R7 investigations and both contributors'
notes retain their original dates/attribution; they are not relabelled new checks.

## Ownership and implementation

Parallel performance worker owned `dashboard_display.py` and its new tests;
parallel caution worker owned new `data_cautions.py` and its new tests. Their
separate logs are `performance-worker.md` and `cautions-worker.md`. Neither edited
shared notes/UI/export files, committed or pushed. Main applied shared wiring
sequentially, added report binding/labels/combined regressions, and owns commits,
consolidated evidence and publishing. No existing teammate log was replaced.

- Grids over262,144cells use full numeric DataFrames plus supported NumberColumn
  formats. The threshold switches transport only, never limits records. Small
  grids keep the existing Styler; semantic companions keep their exact readable
  text, raw-value sorting, stable identity and bounded pagination. No failed HTML
  serializer prototype, renderer patch, data truncation or dependency change.
- Fixed money/percentage/count formats preserve units and ordinary precision;
  tiny-value columns use general notation to avoid negative zero/float tails.
  General notation can omit trailing zeros, as observed for component differences.
  Large-grid blank/dash numeric cells are explicitly explained as unavailable;
  non-transparent status stays visible and the companion gives literal missing
  text. The original grid still exposes raw precision in its accessibility tree;
  the existing companion remains the readable accessible alternative.
- A no-argument `@st.fragment` reads current widget settings and rehashes the
  selected evidence on **every export event**, then checks `session.matches`.
  `session.export` independently rechecks. No captured old `current=True` or
  settings. Pending/invalid inputs clear/hide old downloads and disable creation.
  Initial automatic analysis and later explicit Update workflow are preserved.
- Diagnostics use complete saved IDs and the owning validated prepared snapshot,
  never pending settings/search. Corresponding identity/prices/preparation must
  agree exactly, including rejection of a1e-12 source mismatch. A single report
  is cached per exact saved-result/source/preparation object, not by user filters;
  a new result replaces it. Reports from another result are refused.
- Dashboard and notebook-session HTML exports receive the full report. Legacy
  direct `export_briefing(results)`/`body_sections(results)` calls lacking source
  context still get the provider-only extreme-cost check and explicitly state
  that full retained-profile/component comparisons were **not assessed**. They
  do not misrepresent missing context as an all-clear. No API consumer is forced
  to invent hidden fields. The existing test-double change only accepts/forwards
  the new optional caution argument; none of its assertions were weakened.

## Detection, wording and current cases

| Signal | Exact rule and scope | Actual evidence |
| --- | --- | --- |
| Cost exceeds amount sent | Transparent, known selected-basket published cost strictly>100%; equality100 excluded; baskets tested independently | Nepal2023Q2,WesternUnion928234770,USD200:100.33%=USD200.66; one flagged row. Same selectionUSD500: no flag. Not an ID-based detector |
| Identical retained profiles | All44 prepared fields exceptID compare equal, missing to missing; includes both baskets, notes, dates and derived fields | All-history36rows in18groups for either basket; India2016Q3 pair920163598/920163603. No automatic removal |
| Components disagree materially | Transparent known cost,USD fee,recorded nominal USD amount equals chosen basket,fee/margin known; `abs(total_pct-(fee/nominal*100+margin_pct))>.05pp` | FourUSD200 records, twoUSD500. Independent source-vector checks show the same current sets lie outside conditional .0125/.011pp rounding envelopes; no further comparable rows were hidden by the documented diagnostic |

Component examples (published%, reconstructed%, differencepp/dollars):
DominicanRepublic1220163480/2016Q4/200=(7.82,5.32,+2.50pp,+USD5.00);
ElSalvador1220174030/2017Q4/200=(5.50,5.00,+.50pp,+USD1.00);
Ghana1220194555/2019Q4/200=(8.92,7.415,+1.505pp,+USD3.01);
Ghana1220194556/2019Q4/200=(7.42,6.42,+1pp,+USD2).
For500 the first two have+1pp/USD5 and+.2pp/USD1 respectively.
Nepal's extreme quote is component-consistent and is **not** labelled a residual.

The rounding envelope `.005/nominal*100+.005+.005` assumes independent nearest
0.01 rounding of fee, margin and total in their units; the publisher's actual
convention is not established. It is not an accuracy test. All published values
and rows remain, with no capped costs, replacement totals or score changes.
Messages identify affected country/quarter scope; the extreme message includes
provider/ID/percentage/USD. Complete detail tables are available near saved app
results and in HTML; companions retain associated cautions. Wording says accuracy
is not independently established, sampling units/cause remain unresolved, and
the original quote/included charges should be checked before citation. Recorded
removal sensitivity changes **some broad-selection** medians/scores; the app does
not claim every affected current selection changes or run an exclusion model.

## Identical broad workflow timings

Frozen source archive24984e4 versus final339998f, same locked Windows11/Python3.14.7
environment, 16 logical CPUs, Streamlit1.66.1, pandas3.0.6, matplotlib3.11.2,
Plotly7.1.0,PyArrow26.0.0. Both: all42countries/all37quarters,USD500,Cost&disclosure,
weights2/3,1/3,0,explicit No community evidence,blank search,Most recent order,
companions closed,zero-inclusive chart.29,542rows. Cold means first call in a
new process/session; **no OS-cache flush**. Warm repeats in the same session.

| End-to-end AppTest operation | Before seconds | Final seconds |
| --- | ---: | ---: |
| Fresh default startup |3.454|12.078|
| Load explicit no evidence |.658|1.371|
| First broad Update |12.549|8.847|
| Warm broad Update |12.245|9.020|
| First broad export, AppTest full script |19.082|17.471|
| Warm broad export, AppTest full script |19.924|17.896|

These are whole AppTest runs, not a one-table prototype or browser/network timing.
AppTest runs the whole script even when clicking fragment widgets, so its export
figures **do not measure fragment-only behavior**. Browser event measurements below
are separate and must not be substituted into that table. Earlier investigation
19.61/20.15s and25.80/28.16s remain historical, not this task's baseline.

Cold startup varied (first integration5.525s, final12.078s), so we did not claim a
startup speedup or invent its cause. A justified paired fresh-process follow-up,
after the suite/other timed work, measured6.626s before versus7.158s after. Main
execution3.507→4.561s, source loading1.017→1.163s, analysis.500→.537s; after adds
.507s diagnostics and two matches checks. App imports2.656→2.132s. Nested times
must not be summed. The12s reading was not reproduced in that small follow-up;
startup variability and new diagnostic/guard overhead remain transparent limits.

Actual local-browser production-function events, instrumented only by the
committed `browser_runtime_probe.py`, used the same broad selection/weights but
the default header-only ProjectCSV (same empty validated evidence). First/warm
export-control events12.186/11.652s retained saved-render counter7; **no full-app
or saved-render event occurred**. Nepal31-row export1.052s retained counter15.
These are complete server fragment-function durations, excluding client/network
latency. They demonstrate isolation, not a like-for-like browser speedup against
an unmeasured baseline. HTML construction remains substantial; no latency target,
long-duration soak, concurrent-user capacity or peak-memory guarantee is claimed.

Files: `repairs-performance-before.json`, `repairs-performance-after.json`,
explicitly preliminary `repairs-performance-initial.json`, paired
`repairs-startup-before.json`/`repairs-startup-after.json`, and actual event trace
`repairs-browser-events.jsonl`. The final after-run was justified by final warning
placement/duplicate-message cleanup after the first integration run.

## Actual verification and limitations

- Full suite after final application/test changes: **220passed235.96s**;
  `repairs-full-suite.txt`. Performance worker27focused passes; caution worker
  10passes; main combined30passes62.14s; additional combined-wiring5passes18.40s.
  Worker construction errors are recorded in their own logs; no existing
  assertion was weakened. Main's first focused invocation named a nonexistent
  test file and ran no tests; corrected command is below, not an app failure.
- `repairs-output-parity.json`: exact equality of all six broad frames and full
  metadata, all29,542 distinct provider IDs/order, **every** existing exported
  provider header/cell/missing label/payout/numeric, and both embedded chart hashes.
  New caution tables add36profile rows/twoUSD500residual rows. Full19MB HTML and
  generated snapshots are scratch, not committed. Timestamp/UUID naturally change.
- `repairs-saved-cases.json`: seven real saved/HTML cases (Nepal200/500,Cuba,Brazil,
  Mexico,India pair,Dominican residual), all complete IDs/order and six frames
  conserved. Cuba retains4-quote pooled/quarterly cautions; Mexico retains2/46,
  −2.44% and query3 versus briefing46. Normal Brazil has no new anomaly disclosure.
- Interactive browser: automatic Mexico defaults/no click; AX grid raw tails
  remain expected; semantic companion has literal4.485 and0.20973198, named table
  and18`th scope=col` provider headers. Keyboard Space opens/closes the control.
  Broad provider companion showed rows1–25 and final29,526–29,542 of29,542,
  page1182/1182 with17body rows; did not manually inspect every page. Existing
  automated tests cover no-overlap/full coverage, stable identities, raw numeric
  sorting, missing-last and tiny/negative values. Visible grid screenshot inspected
  in memory showed25.00,10.54,10.55,−.01 without floating tails; no screenshot saved.
  Nepal browser shows the full100.33%/USD200.66 message. Pending selections retained
  old saved results and disabled exports until Update. No screen reader was used.
- Native CSV and HTML download buttons were clicked. Fresh files were **not
  observed** at expected Downloads locations; no new physical-save pass is claimed.
  Actual generated HTML exists and was parsed/compared; Arrow/CSV payload coverage
  and previous actual-file evidence remain valid. This is a file-capture/tool
  limitation until a target-browser save is observed, not proof of an app defect.
  View-only search controls native per-table CSV, while HTML uses complete saved
  results. No export warnings were added to CSV.

Installed Streamlit1.66.1 frontend source independently confirms the CSV writer
uses each numeric column's raw `getCellValue` rather than formatted `displayData`;
the writer uses UTF-8 with BOM and CSV quoting. Bundle hash and small exact source
excerpts are recorded in `repairs-download-contract.json`. Together with exact
Arrow tests this supports unchanged numeric CSV/copy content under NumberColumn
formatting; it still does not establish a new physical browser save.

## Commands

Root, with existing locked app environment; set PYTHONUTF8=1 and
PYTHONDONTWRITEBYTECODE=1. Frozen baseline was made with
`git archive --format=zip --output=../r7-repair-baseline.zip 24984e4` and
`Expand-Archive -LiteralPath ../r7-repair-baseline.zip -DestinationPath ../r7-repair-baseline`
before workers changed files. Run benchmarks in
separate processes; these commands generate their scratch frame snapshots:

```text
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/benchmark_repairs.py --app-dir ../r7-repair-baseline/prof-build-M2 --output ../r7-repair-baseline-results.json --label baseline-24984e4
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/benchmark_repairs.py --app-dir prof-build-M2 --output ../r7-repair-final-results.json --label final-r7-repairs
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_startup_repairs.py --app-dir ../r7-repair-baseline/prof-build-M2 --output ../r7-startup-before.json
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_startup_repairs.py --app-dir prof-build-M2 --output ../r7-startup-after.json
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_saved_cautions.py
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/verify_repair_outputs.py --before-snapshot ../r7-repair-baseline-results.frames.pkl --after-snapshot ../r7-repair-final-results.frames.pkl --before-html <baseline-generated-29542-row.html> --after-html <final-generated-29542-row.html> --output verification/r7/repairs-output-parity.json
```

Browser instrumentation: from `prof-build-M2`, set R7_TRACE_PATH to a scratch
JSONL path, then run:

```text
.venv/Scripts/python.exe -B -m streamlit run ../verification/r7/browser_runtime_probe.py --server.address 127.0.0.1 --server.port 8512 --server.headless true --browser.gatherUsageStats false
```

The probe defaults to the current app; R7_APP_DIR can select another build. UI
actions/timings in this record came from the real local browser, not AppTest.

From `prof-build-M2`:

```text
.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-r7-integration-first2 tests/test_r7_data_cautions.py tests/test_r7_numeric_transport.py tests/test_dashboard.py tests/test_export_consistency.py
30 passed in62.14s
.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-r7-saved tests/test_r7_saved_presentation.py
5 passed in18.40s
.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-r7-final-suite
220 passed in235.96s
```

Independent fresh-context reviewer received user requirements, repository rules,
actual final diff and recorded evidence, without implementation conversation or
worker conclusions. Reviewed again after final evidence: **no confirmed defect
or overclaim**; no files changed/tests repeated by reviewer.

## Remaining status

No confirmed functional blocker remains for these approved technical repairs.
Large HTML construction remains~12s in the measured browser/server workflow;
startup varies, and no latency acceptance target has been set. Do not describe
performance as instantaneous or universally certified. Framework raw AX values
remain, with the tested companion alternative; fresh physical file saving needs
the target browser/final host. These are explicit verification/performance limits.

Source questions remain: published quote accuracy/notes; original pre-normalized
cells and sampling units/unretained product distinctions for identical profiles;
included charges, nominal conventions and actual rounding for residuals; raw
reference-rate units/comparability. Their cause is unresolved, not declared
inherently unfixable. No source corrections, rate warnings or new R5 pipeline.

R5's24,149 original-source comparisons and R6 mutation/R10 ZIP evidence remain
unchanged. No source/math/score/data change warranted replaying those expensive
checks; existing regression oracles are included in220passes. New current cases
were checked for the changed UI/export wiring only.

Final-live code/data/settings/download verification, historical screenshot refresh,
video and final validation/R7/R10/R5 response wording remain separate deferred
deliverables. R7 is **not** declared fully handed in or closed by these commits.
