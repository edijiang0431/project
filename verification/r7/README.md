# R7 technical evidence, 2026-12-02

Later approved repairs and current verification are recorded in
[R7 repairs and verification](repairs-README.md), implementation339998f.
The original investigation/check record below retains its original scope and
attribution; it is not rewritten as new evidence or final-live certification.

This is an evidence index, **not the deferred final hardening report**. All new
observations use integration code `25bad50be40326d8bc96e16acc900379a7e20c0e`.
No app, tests, production data, case/report/PDF, screenshot or deployment changed.
Prepared input SHA-256:
`fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`.
These probes investigate the prepared subset; they do **not** perform R5
original-publisher-workbook verification.

## Requirements actually read

- Professor combined feedback, local `dso576/project-dashboard/feedback/attach-4-M2-mvp-feedback-report.pdf`,
  SHA-256 `b4df7568ca16e58f14038caedc8137ee688a9566d2d3a03126512af75e32c72f`,
  pp.4,9–12: report all five categories; specific performance, no-match,
  tiny-group, duplicate, Nepal, Eritrea, residual and consistency examples.
- Final assignment `Downloads/05-final.pdf`, SHA-256
  `75983b850f2de955da89d94faeb8c654111a36d44bd03f1a8bbbf210f07fb083`,
  p.2 and its full Markdown counterpart `dso576/13-iterate/final.md`:
  exercise controls in varied orders, unusual inputs, tiny groups, data traps
  and consistency; a documented fixable problem is still a problem.
- Repository `AGENTS.md`, current `hardening-notes.md` and root dataset overview,
  including **every** Watch out for bullet. Source text extraction is not a new
  visual-layout audit of those unchanged PDFs.

## Prior evidence reused, not newly performed

| Evidence | Original attribution/date/commit | Reuse and limit |
| --- | --- | --- |
| Repeated country/basket changes, searches, ten provider sort combinations, invalid bounds/weights, empty selections and synthetic no-match recovery | Fresh-context behavior reviewer, recorded by Nicharee Ratanajaratkul in review notes incorporated at b82d7ad, 2026-12-01 | Historical local review. Does not establish new companion/export behavior. |
| 0/1/5/6 R2 boundary tests and pooled/quarterly separation | Prae/Nicharee, 2f2e488, 2026-11-26; integration 40a495f, 2026-12-01 | Original assertions preserved. New app/HTML probes below extend current evidence. |
| Original native CSV file capture, numeric/UTF-8/missing/tiny-negative round trips | Nicharee, b5e2115, 2026-12-01 | Physical 46-row and 3-row CSVs re-compared to current saved values; no claim they were freshly downloaded. Synthetic Unicode probe remains prior evidence. |
| Semantic tables, raw-value sorting, duplicate-index identity, 103-row pagination and warning association | Nicharee, eefba24, 2026-12-01 | Production helper unchanged. Current browser/provider pagination and focused probes supplement it. Not screen-reader testing. |
| Saved-result HTML cautions, complete records, before/after unchanged charts/evidence tables | Edison, 86f1f43, 2026-12-02; Nicharee integration review 25bad50, same date | Current base already tested Mexico/Cuba/Eritrea/Brazil and search 3 versus complete HTML 46. R7 adds other boundaries/data checks. |
| 189 passing full-suite tests | Nicharee integration review, 25bad50, 2026-12-02 | Same app/tests/data as this task. Not rerun without a code change. Fresh focused run: 32 passing tests below. |
| Quarterly and wider deliberate errors; portable Elena verification | Nicharee, 2e40f10/9797b0f/07cf549, 2026-12-01 | R6/R10 artifacts unchanged; not repeated or relabeled as R7 original-source verification. |

The professor's 2.4–7.3-second local timings, 35 live/ZIP values and source
anomalies in the feedback were initially external observations. Only the
independently reproduced findings below are new team checks.

## Reproduction commands and files

From repository root, after following README environment setup, use the app's
Python executable (Windows shown; use `.venv/bin/python` on POSIX):

```powershell
$env:PYTHONUTF8='1'
$env:PYTHONDONTWRITEBYTECODE='1'
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_data.py
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_ui.py
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_ui.py --boundaries
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_tiny_consistency.py
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_case_consistency.py
```

The UI script's default command runs the combined workflow. Actual evidence was
collected in stages to avoid repeating completed expensive steps after probe
errors: first default run reached 21 successful reruns, `--skip-cycles` reached
32, then `--late` completed 54. An additional `--boundaries` run completed seven.
The first two snapshots are `ui-initial-21-steps.json` and
`ui-extended-through-companions.json`; `ui-results.json` contains the completed
late run; `ui-summary.json` summarizes that **54-step run only**, not all stages.
Total **114 successful AppTest reruns**, 198.012 seconds of measured `.run()`
execution, including repeated startups. This is repeated workflow testing, not
a long-duration soak, concurrent-user test or performance benchmark.

During probe construction, a wrong widget key (`provider_query` instead of the
actual `provider_search`) stopped the first script. A companion direction was
initially set while the column selection had not yet rerendered its disabled
state; inserted the intervening rerun. Tiny-group fixtures initially omitted the
app's required default Mexico option and then removed the sole globally available
test quarter in the empty-intersection fixture; retained a default-only Mexico
row and an independently present quarter, without weakening expected boundary
counts. A case-comparison call initially omitted the required formatter positions
argument. These were probe errors, not reproduced defects on the committed data.
The successful boundary/consistency assertions use the actual production paths.
Some earlier generic log `expected` strings for header-only/valid uploads say
reject malformed evidence; their actual successful load and following assertions
correctly distinguish valid/empty from malformed input. The executable probe's
wording now makes that distinction explicit.

Streamlit's bare-context and session-state/default warnings appear in scratch
console logs, without an `app.exception`; they are not application crashes.
Raw uploads in AppTest are named in-memory byte streams: **only file-chooser
transport is replaced**, and actual preview/validation/load/update code runs.
The wrong-column CSV also went through the real browser file chooser.

Probes write compact results here and generated HTML into sibling task scratch
`r7-runtime/`. Large HTML and machine-local downloaded files are not committed.
`export-check.json` and the tiny-group JSON record hashes of actual generated
HTML. Files are regenerated with timestamp/UUID provenance, so hashes need not
be identical across runs. Do not use these probes as a frozen R5 oracle.

From `prof-build-M2`, fresh focused tests on unchanged correct code:

```text
uv run pytest -q -p no:cacheprovider tests/test_preparation.py tests/test_selection_workflow.py tests/test_filter.py --basetemp ../../pytest-r7-focused
................................                                         [100%]
32 passed in 5.53s
```

See `focused-tests.txt`. Prior integration's 189-test full run and its 47 focused
tests remain applicable; no expensive full-suite or R6 mutation replay was needed.

## a. Heavy everyday use

Expected: controls respond, saved analysis changes only on Update (except the
documented latest-four preset), invalid/pending inputs block complete export,
and view-only controls preserve saved settings and values.

Actual automated coverage (`ui-*.json`):

- Three cycles of Cuba/Q3/200 → Mexico/four selected quarters/500 → Mexico/Q3/200:
  nine edits plus nine updates, with object-identity assertions on saved results
  before every update and stale-export assertions. No app exceptions.
- Latest-four calendar preset; explicit manual quarter clears preset; both
  baskets; both scoring modes; cost/disclosure boundaries and explicit zero
  community weight; mode-default recovery.
- Six search strings, all five provider orderings in both directions, all three
  numeric-filter families with contradictory bounds and recovery, missing-value
  inclusion checkbox; all four channel categories; both chart scales.
- Opened all 16 available result companions in one run. Provider raw cost/date/
  name sorting, both directions, original order, page 2→1→2→1 and search-clamping.
  Separate current probe traversed all 46 rows without overlap or omission.
- Four evidence-source choices, explicit Load then Update, invalid uploads,
  recovery through empty/header-only and valid **synthetic** ratings; complete
  HTML creation while search displayed three rows; all-selection complete export.
- Empty country/quarter lists = all; explicit 42-country/37-quarter choices
  produced exactly equal saved result frames at USD500.

Observed timings: original startup 3.505s; extended-run startup 3.568s and late-run startup 3.420s are recorded
in its own JSON rather than assumed identical; browser tab activations
Channels 902ms, Fees 536ms, Corridor 657ms, Provider 846ms measure automation
activation only. Broad empty-list USD500 update **19.937s**; equivalent explicit
all update **16.722s**; complete 29,542-row HTML export **31.332s**, **19,225,856
bytes**. They completed correctly but are slow enough to warrant a scoped
profiling/performance repair. Different versions/environments make comparison
with the professor's older timings unsuitable as proof of regression.

Actual browser actions/details and download limitation are in
`browser-observations.md`. All five tabs, key expanders, native grid search,
column visibility restoration and fullscreen were operated. At narrow ~613px
width the sidebar overlays main content; closing it allowed intended main-panel
actions. This is not evidence of a desktop-wide layout defect. Native Deploy,
framework settings and external attribution links were deliberately not activated:
they are not analytical controls and deployment was prohibited. Dynamic
companions share one helper; all available ones were opened, with sorting/paging
families exercised on representative results, not every column of every table.

**Finding R7-PERF (confirmed latency, not a calculation defect):** profile the
all-selection render/export; reduce repeated presentation work while preserving
all records, sorting and saved-result semantics. Agree an acceptable latency
target and remeasure locally/final-live. No optimization was authorized here.

## b. Unusual selections

Expected helpful rejection/recovery, unavailable scores when evidence is missing,
and no fabricated median for a missing intersection. Results:

| Input and steps | Observed | Status/action |
| --- | --- | --- |
| Empty and explicit-all countries/periods, USD500, Update | 29,542 rows; all six saved frames exactly equal | Pass |
| `zzzz`, `[`, blank, ID, combined provider/quarter, whitespace/case variations | Literal matching/no-match/recovery; no saved-analysis mutation | Pass; browser `zzzz` had **one** no-match message, not the professor's earlier duplication |
| Min100/max-100 for each of cost, fee and margin | `Provider minimum cannot exceed maximum`; clear restores view | Pass |
| Cost lower bound 1e300, keep missing false; then clear | 0/46 view-only rows; saved analysis/export remains valid; 46 restored | Pass, not an analytical filter |
| Cost/disclosure weights1/1; three weights0/0/0; Update | Clear sum validation, export blocked; mode/default or valid boundary update recovers | Pass |
| Community weight0 with cost/disclosure .5/.5 and no ratings | Valid score; missing zero-weight input does not erase it | Pass |
| Community default positive weight, no ratings/header-only | Descriptive costs available, composite score unavailable | Pass |
| Upload source without file; Load | Choose-a-file message, Update/export blocked | Pass in actual browser and AppTest |
| Wrong columns, invalid UTF-8, unclosed CSV quote, rating99/date12/02/2026, destinationXXX; Load | Specific schema/parse/finite0–5/date/unknown-code errors; no fabricated new result | Pass; five byte-input cases AppTest; wrong columns also actual browser |
| Valid synthetic MEX rating3, rationale/source/date; Load, Update | Score available, explicitly synthetic probe only | Pass; not real community evidence |
| Browser weight `abc`, then2 outside0–1 | Nonnumeric keystrokes did not replace committed value;2 received explicit range error, not a new applied weight | Pass within widget boundary; not evidence of accepting an out-of-range analytical input |
| Synthetic country/quarter with no intersection; Update, then choose observed quarter | Helpful no-matching-quotes information, then recovery to one row | Pass; all1,554 real country-quarter intersections have records, so not misrepresented as naturally empty data |

Arbitrary unknown countries/quarters, reverse date ranges, other baskets and
negative/out-of-range weights cannot be selected through these enumerated/bounded
controls. They are not silently accepted merely because they cannot be typed.
Existing contract tests cover API-invalid choices. Missing physical project file
and corrupt prepared artifact handling reuse the existing preparation tests;
production files were not removed to manufacture a failure.

## c. Tiny groups

`tiny-consistency-results.json` records the actual production producer, app and
standalone HTML checks. All are USD200:

- Real Cuba2017Q1: **1/1**, median10.92%; nearby pooled, quarterly and Internet-only
  warnings. Real Somalia2025Q3: **5/5**, median6%; pooled and quarterly warnings.
- Afghanistan2025Q3: **6/6**, median8.875%, from three raw firm names (MoneyGram3,
  Western Union2, Walmart2World1). No pooled/quarterly1–5 warning; channel4/2
  warnings remain. Six quotes do not establish reliability or six independent
  companies; optional firm-breadth work is not automatically complete.
- Armenia/Egypt2025Q3: each Internet15/Counter1; channel cautions specifically
  name the one-quote sides. HTML channel warnings remain associated with results.
- Real all-quarter Cuba: pooled147 has no pooled tiny-group warning while all29
  small-quarter groups remain listed. Reuses original R2 logic, newly exercised
  through this renderer; no pooled substitution for quarter counts.
- Explicitly synthetic India Q1 has one matching row and **zero usable costs**:
  median unavailable, observed usable-cost coverage0%. Its absent Q3 group has
  unavailable coverage, not0%. Separate no-eligible-quarter explanation appears.
  This distinction is intentional: zero usable costs among one observed row is
  measured0% coverage; absence of any sampled rows is unavailable coverage.
- Synthetic Cuba Q1 `[1]` and Q3 `[11,12,13,14,15]`: quarterly medians1/13 with
  counts1/5; pooled six median12.5 has no pooled tiny warning. Somalia five and
  Afghanistan six fixtures verify the threshold's other boundary. Missing2025Q2
  is `No survey data` with unavailable median, never interpolated/filled with0.

All requested0/1/5/6 boundaries, pooled versus quarterly distinction and nearby
HTML caution text passed. The threshold is a caution rule, not a reliability test;
volume, market share, company independence and customer representativeness are
not inferable from those quote counts.

## d. Data problems and disposition

The current prepared subset has29,542 rows,42 countries,37 quarters; all IDs are
unique. Detailed row evidence and definitions are in `data-results.json` and
the six CSVs. The rate/fee residuals are **diagnostics**, not replacement values.

| Check | Actual finding / expected meaning | Status and remaining action |
| --- | --- | --- |
| Duplicates excluding ID | 18 groups/36 involved rows,18 excess. Sensitivity removal affects counts in7 pooled+17quarterly groups;13 medians change. ECU pooled3.80→3.85, IND3.215→3.21; LBN2020Q2 8.64→7.28 | **Unresolved source/retention policy**, not proved duplicate data entry. ID checks cannot detect it. Source investigation/disposition needed; propose flagging affected selections with IDs/counts while preserving published rows unless correction is substantiated. Do not call unavoidable or silently deduplicate. |
| Nepal2023Q2, Western Union928234770 | USD200 fee193.22, margin3.72%, published cost100.33%; USD500 fee8 and cost5.32%. Nepal median31quotes4.23%, sensitivity without extreme30quotes4.125% | **Confirmed missing specific outlier caution** in app (browser alerts empty) and shared pricing-caution path. Published value is not proved erroneous. Propose nearby affected-result/briefing warning plus traceable record; preserve published value pending R5/source clarification. |
| Eritrea2016Q2 | Raw benchmark1 for three rows; MoneyGram provider16.1, published margin1%, total6%. Diagnostic-1510% incompatible with published margin | **Unresolved reference units/provenance**; original source check remains separate. Do not reinstate retired heuristic or substitute implied margin. |
| Margin versus raw rates | USD20028rows differ by>1pp (18 MoneyGram2021Q3);142>0.02pp of29,519 eligible. USD5000>1pp and1>0.02pp of28,976 | Matches professor examples. Need comparable-unit/source evidence, then decide any flag; not a confirmed calculation bug. |
| Published total versus fee/actual basket+margin | USD2004rows, USD5002rows differ by>0.05pp. CSVs include IDs/components. El Salvador2017Q4 WU1220174030:5.50 versus5.00% (200),2.20 versus2.00% (500) | **Unresolved published-field inconsistency**; ordinary source-rounding explanation does not establish the cause of these larger residuals. Propose distinguish material residuals from rounding near provider results; no recomputation of published total without authorized/source-backed rule. |
| Category spelling | Casa de cambio/Cambio Delgado; Credit Card/card; Own/partner bank/Bank account; Less/less than one hour. No case/space-normalized variants in other inspected category fields | Observed free-text variants. Group on ISO code; do not count normalized brand names as verified firms without crosswalk. Optional alias/pay-in/speed views remain separate. No corridor calculation defect reproduced. |
| Missing/sentinel values | 22 non-transparent rows; raw zero margins not all eligible. No missing dates; one missing USD200 provider rate;544 missing USD500 cost/fee/margin/rate values. `..` classification retained. No numeric literalN/A/NA sentinel survived; blanks remain missing | Pass exclusion/missing handling. Missing true rates/costs cannot be recovered from zero placeholders; requires external evidence, not zero substitution. |
| Nonpositive/impossible values | Fees>=0, provided FX rates>0, amounts exactly200/500 in this USA subset; USD200 costs-9.85…100.33%, USD500-10.47…34%. Transparent eligible negatives126/191 retained with warnings | Negative or >100 cost is not mathematically impossible. Negative-cost warning behavior reused/current negative fixtures verified; Nepal flag gap remains as above. |
| Period/country completeness | All42×37 country-quarter pairs present;2025Q2 absent globally. Latest2025Q3=1,010 rows,42countries, collectionJuly22–Sept10 versus983rows Q12025 | No country dropout in submitted latest period; not proof publisher covered all services or market. Missing survey is an inherent input limit; changing counts are coverage/composition, not transaction growth. |
| Join cardinality | Enrich with42 valid synthetic evidence rows:29,542 provider rows/unique IDs,42corridors,1,554quarters; channel/quarter/corridor totals all29,542; all non-score frames exact equal. Duplicate evidence country rejected | Pass; real crosswalk/evidence completeness still needs scrutiny, ACS population is not campaign need. |
| Related O2/O4 patterns | Q32025 rate=1 on301rows across24mixed corridors;42negative margins/14negative totals. Nigeria rate-one share100%2021Q1–2023Q4,0%from2024Q2. Ethiopia benchmark57.4313→109.0843 Q22024→Q32024 | Reproduced prepared-data patterns. A rate-one proxy alone is not independent confirmation of payout currency. Interpretation/source questions remain; not automatic new optional features. |

### Dataset overview Watch out for ledger

All bullets inspected; “source-only” means the described original/global condition
was not independently re-extracted in this task and is not claimed as a fresh fact.

| Overview trap | Current app disposition/evidence |
| --- | --- |
| Two sheets do not stack; duplicate legacy IDs | Modern-only preparation, no legacy merge. Source-only global legacy condition; prepared IDs unique. |
| Zero margins overloaded; yes/Yes/no | Lowercasing in preparation; prepared yes/no only;22non-transparent excluded from medians and retained in disclosure denominator. |
| Extra unnamed columns | Preparation explicitly reads modern `A:AP`; prepared schema validation/tests. No source workbook reread/R5 claim. |
| Missing2025Q2 | Reproduced absent; explicit gaps and unavailable medians/coverage. |
| Russia origins stop | USA-only question; no Russia-origin conclusion supported. Source-only global observation. |
| Mixed date formats | Preparation mixed/dayfirst parse; prepared0NaT,2016-05-09…2025-09-10. |
| `..` categories | Retained (e.g.29,542source-region entries); not dropped as missing. |
| Blank payout location |14,339blank,6,584recordedCash with blank location. Method retained separately; cannot locate pickup sites/requirements from it. |
| Firm names/renames/brands | Actual variants inspected; no verified firm crosswalk inferred from text. Quote counts are not independent-firm counts. |
| List-valued instruments/access | Classification splits and case-folds access tokens; preserves Mixed/Other. Payment instrument remains source text/supporting analysis, not inferred from channel. |
| Local fee currency; fixed nominal baskets | Both currency columns USD, local amounts200/500 for USA subset. No generalization to non-USA baskets or live prices. |
| Negative/zero costs | Retained; negative warnings. Raw293USD200zero-cost rows versus292transparent zeros: one undisclosed zero excluded, not a free service. |
| Row growth/coverage | Period counts recorded; within-quarter medians, pooled interpretation explained. No volume-growth claim. |
| Identical modern rows excluding ID | USA18excess reproduced with sensitivity ledger; global183groups/189excess is overview-source context, not fresh verification. |
| Workbook resource cost | Prepared gz loads; no Excel on app startup. Full-workbook performance not retested; not an excuse to skip subset verification. |
| Unicode | Existing b5e2115 actual download preserved Unicode; fresh physical-file comparison only on existing ASCII real-provider files. No new Unicode download claimed. |
| Country display-name variants | Zero conflicting names per source/destination code in prepared subset; grouping/join uses codes. Global aliases are source-only. |
| Missing sending-network coverage | No sender-network claim/view inferred from receiving-only field. Source-only original-schema limitation. |
| Publisher corridor-count discrepancies | App explicitly42USA corridors/37periods; not global367/372/377 scope. Source global totals not reverified here. |
| Conflicting published provider-type ranking | No new single-quarter provider-type ranking inferred from report text. |
| Later-release changes; regional vocabulary | Frozen fingerprint, no automatic source refresh; latest release/provenance requires R5, not silent data replacement. |
| Changed policy targets | No revised target or policy comparison added; source-only report-edition context. |
| Methodology sheet image | No attempt to infer rules from unreadable sheet; retained methodology/report references. |

**Genuine inherent limits**, unlike pending repairs/source questions: survey quotes
do not contain transaction volumes/customer usage or market shares; absent actual
cost of undisclosed rates cannot be reconstructed; missing2025Q2 has no observed
trend point; historical quotes cannot establish today's offer, recipient access
or a causal saving from switching. ACS population cannot establish remittance
participation, CHIRLA membership or validated need. Existing nearby captions
explain key limits; final documentation must accurately carry them over.

## e. Consistency

`case-consistency-results.json`:28 specific scalar comparisons match the existing
Markdown case/report values, including Mexico4.485/46, Ana4.01/29 versus4.60/15
and0.59pp/USD1.18, Elena quarterly4.62/4.715/4.485 and pooled4.61, and Jiayi top5
median/count list AFG8.875/6,CUB7.75/4,BGD7.525/24,GUY7.35/21,ARM6.95/16.
These are current prepared-data consistency comparisons, not original-source
verification or fresh public-live observations. Case-only profile/pair/schedule
analyses retain their separate R6 evidence and are not relabeled dashboard output.

Current saved metadata matches selected scope after Update; UI view-only actions
preserve saved object; complete HTML retains46Mexico rows under3-row search.
Comparison companion/HTML median match4.485; channel totals29+15+2=46; all-selection
join/totals reconcile. Historical downloaded46/3-row Mexico CSV files were
re-compared by ID, payout and exact total-cost numeric value against current saved
results. Native CSV is the **current filtered view**; standalone HTML is the
**complete saved analysis**. Current GUI-created Nepal briefing preserves31rows
under one-row search (see browser ledger). Existing output can show4.610 versus
4.61 without a numerical discrepancy.

Still pending: validation's old127-test statement, case2.3 historical payout
omission wording, R10 obsolete Git wording, MVP README/deployment description,
response letter and new video/final-live screenshots. They are documented known
delivery gaps, not newly fixed here or claimed as current screenshots. No final
video script/file was supplied by this patch, so video-added values cannot be
certified. This task deliberately does not rewrite final documents.

## Prioritized repairs / remaining checks

1. **R7-OUTLIER, P2:** add a narrowly supported nearby positive-outlier/data-quality
   caution for Nepal and applicable saved/exported results, with traceable IDs,
   preserving source prices. Include a regression for presence/count/value and
   a normal selection without a false warning. This fixes an observed missing
   qualification; it does not assert the source value is wrong.
2. **R7-PERF, P2:** profile broad update and HTML construction, agree latency
   target, then optimize presentation work without truncating evidence/changing
   results. Current slow completion is real; no performance regression attribution
   established. Retest targeted broad workflow after a separately authorized fix.
3. **R7-DATA, unresolved:** decide source-row retention/disclosure after original
   provenance handoff, including18duplicate-looking excess rows and material
   component/rate residuals. An observational flag can precede source correction;
   changing published data/formulas requires evidence/authorization. Do not
   automatically merge this with R5 or reinstate retired rate heuristics.
4. **Fresh download transport gap:** the current tool activated native CSV/HTML/
   template/ACS controls, but fresh files were not confirmed. A download-event
   capture configured for5s instead failed after979.326s with expired automation
   continuation. This is not an app performance measurement or evidence that
   download is broken. Reuse the verified b5e2115 files for prior transport evidence;
   repeat final-native downloads with a working capture environment, especially
   the newly changed HTML. No long-duration soak claim follows from tool waiting.
5. Final R7 Part4/response-letter text must cite actual dated checks/findings,
   repair regressions or justified limits and removed-test inventory. Recheck on
   the final authorized live deployment; no current public/deployed-SHA claim.

All five categories now have concrete local technical evidence. R7.1 as a whole
remains **open** until repair dispositions, remaining transport/final-live checks
and deferred final report are complete. This task fixes no app behavior and
does not certify every possible column/browser/device, an extended soak,
concurrency, original-workbook provenance or screen-reader behavior.
