# R7 investigation and repair options — 2026-12-02

Evidence discussion only; **no option is selected or implemented**. App/tests/data
remain at `99e4d05a2ce3fd5465c067d28ac2609352f4cf3a` (production code unchanged
since25bad50). Initial clean checkout and fetched origin matched0/0. Previous
R7 artifacts/notes remain unchanged. No final report/PDF, deployment or R5 branch
was modified. This follows AGENTS.md: present measured choices and obtain the
team's method and reason before repairs. R7 remains open.

## 1. Broad-selection profile

### Settings, method and repetitions

Reproduced the previous actual AppTest workflow: fresh default Mexico/Q32025/
USD200, explicitly load No community evidence, clear countries and quarters to
all42×37, chooseUSD500, Cost & disclosure, exact weights2/3,1/3,0. ChartStart at
zero, provider query blank, Most recent records/descending, no numeric bounds,
keep unavailable true, channelMexico/Internet-only; all companions closed.
29,542 matching rows; six full saved result frames. No limits/truncation introduced.

`profile_broad.py` loads the unchanged app functions via runpy and invokes the
actual `main()` in Streamlit AppTest's script thread. Temporary function wrappers
measure inclusive and child-subtracted times; no production file is edited. One
first and one warm Update, one first and one warm export; one additional cProfile
sample of each. Four ordinary broad operations are the latency evidence; profiling
overhead is reported separately. This is a small repeated workflow, not a soak.

“Cold” here means first startup/call in this process/session. It is **not** an OS
cache flush or a new host. First broad Update follows the recorded default-startup
workflow, so Python/pandas were already used for Mexico; it is not mislabeled a
fresh-process all-country startup. Cold loading and warm no-reload behavior are
measured separately below. No browser/network latency was timed in this task.

Environment:Windows11 build26300,16logical CPUs, AMD64 family26/model96,
Python3.14.7, Streamlit1.66.1, pandas3.0.6, matplotlib3.11.2, Plotly7.1.0,
PyArrow26.0.0, existing locked `.venv`, UTF8 and no bytecode. Source fingerprint
`fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`.
Machine/library facts, detailed timers, per-table sizes and cProfile call statistics
are in `performance-results.json`.

| Ordinary run | AppTest wall seconds | Analytical calculation | Table pipeline inclusive | Dedicated HTML construction |
| --- | ---: | ---: | ---: | ---: |
| Cold default startup |4.764|0.358|0.327|not requested|
| Warm explicit no-evidence rerun |1.499|not rerun|0.475|not requested|
| First broad Update |19.613|1.036|16.388|not requested|
| Warm broad Update |20.149|0.867|16.025|not requested|
| First broad export click |28.155|not rerun|14.926|9.536|
| Warm broad export click |25.798|not rerun|13.920|9.351|

Cold startup preparation metadata0.004s and actual data read/validation0.932s;
warm operations do not call the loader again. Tables include conversion, Styler
translation and Streamlit emission; those **nested** times must not be summed.
First/warm broad `st.dataframe`15.679/15.110s, of which Styler `_translate`
11.083/10.800s. Building the Styler object itself was only0.546/0.639s: the expensive
work happens on emission. Both full29,542-row provider and technical-value tables
render even while their tab/expander is closed. They dominate the table profile.

Companion controls while closed cost0.007/0.012s across the app; they do not build
semantic cells in this state. This run does not establish open-companion latency.
Plotly trend generation0.293/0.609s; fee-figure creation0.120/0.202s; emitting its
matplotlib figure0.901/1.413s. Chart work matters, but is substantially smaller
than the large Styler grids in this workflow.

Export's9.536/9.351s includes pandas HTML table generation7.302/7.334s and image
encoding1.231/1.181s; actual figure creation is another roughly0.25s. The export
button triggers ordinary app rerender first: `show_results`17.907/15.900s.
Therefore the reported31.33s export wait was not31s of file writing/calculation.
New total waits25.80–28.16s reproduce its order of magnitude under a different
short run. Export output retains29,542 actual records; full saved frames remain
exactly equal across both updates and all exports. Two ordinary exports are each
about19.2MB; changing timestamp/UUID prevents byte-hash equality, not result parity.

cProfile adds overhead: Update29.482s; export59.816s. It identifies Styler body
cell construction and pandas HTML scalar printing/escaping. Runtime polling/
`time.sleep` cumulative statistics are not reliable wall-time partitions and are
not evidence the app deliberately sleeps; ordinary wrapper timers above supply
the operation attribution. No cache benefit or speedup is inferred from those
inflated totals. Pure saved frames total7,081,228 deep bytes; this excludes Python
Styler/figure/transient HTML overhead and is not a peak-memory measurement.

### Three optimization choices — not recommendations

| Choice / operation changed | Measured benefit or bound | Consistency/cache/memory/export risks and required verification |
| --- | --- | --- |
| **P1. Remove per-cell Styler transport from large grids**, retaining the same `st.dataframe` numeric frame plus supported column formatting and the existing semantic companion | Isolated exact29,542×18 provider frame: Styler emission6.402s vs NumberColumn0.224s first/0.205s warm; raw frame/row/column values exact. Both large grids are dominant in full profile, so this targets the measured Update cost. No whole-app speedup is claimed from this microbenchmark. | No calculation cache needed; format the immutable saved/current-view frame each time. Keep numeric/date sorting and raw CSV values. Prototype fixed formats **do not certify** adaptive score precision, thousands separators, tiny-sign behavior, or visible unavailable/undisclosed labels. Require exact R9 presentation acceptance and browser/AX checks before adoption; reject any variant that replaces missing values with zero or loses their explanation. Companion remains necessary for the known grid AX precision issue. No new component/dependency, record cap or truncation. Arrow conversion remains; transient memory improvement unmeasured. HTML path unchanged. |
| **P2. Isolate Create/Download HTML in a small Streamlit fragment** so an export click does not rebuild saved-result grids/charts | Existing export-only construction9.35–9.54s versus total25.80–28.16s; avoiding the measured15.90–17.91s result rerender targets most extra export latency. This is a measured opportunity bound, not a tested end-to-end fragment speedup. It does not speed the explicit Update calculation/render. | Keep full ordinary render after successful Update. Fragment must use current input/evidence tokens and `session.matches`, never a captured old `current=True`; pending/invalid settings must still block Create and hide stale Download. No result cache required. Existing19.2MB saved download bytes still consume session memory. Browser tests must cover upload changes, failed updates, mode/weight changes, latest-four callback, repeated exports and correct new timestamp/settings. Export content/calculations stay untouched; view-only search must not truncate records. |
| **P3. Optimize the HTML table serializer**, retaining the renderer's eligibility transforms, exact floats, escaping and complete rows | Disposable scalar encoder: full body9.146s baseline versus3.606s candidate, identical chart PNGs and saved frames. **Candidate failed semantic equivalence** on missing string text and newline handling; it is not production-ready. This demonstrates a hotspot and also why a simplistic fast writer cannot be accepted. | No cache invalidation if serialization is purely from the saved snapshot; all dates, objects, `<NA>`/Unavailable/undisclosed distinctions, Unicode, line breaks, exact floats and untrusted text must match an explicitly approved presentation contract. Current failure was preserved, not assertions weakened. Headers/order/all29,542 records must parse identically; style/print/AX layout needs browser validation. Memory behavior unmeasured; joining strings still creates large transient allocations. No source/scoring change. |

`experiment_presentation.py` is explicitly a disposable experiment. The grid
prototype's original attempt omitted the production pandas max-elements context;
it failed at531,756cells before a result was emitted. Added the same context as
the actual `table()` helper, without changing production. The successful grid
samples retain every numeric value and all rows. Its HTML prototype records
`all_table_cells_equal=false` and exits1 on the preserved equality assertion:
baseline missing `relevance_rationale`/`relevance_evidence_source` text `<NA>`
became `Unavailable`; a synthetic newline also differs. Charts and numeric saved
frames match. See `presentation-experiment-results.json` and the actual assertion
trace in `presentation-experiment-failure.txt`. This is an experiment failure,
not a new failing application test. No candidate is silently installed.

Caching calculations alone saves at most roughly the measured0.9–1.0s Update work
and none on ordinary exports, which already reuse saved calculations. If caching
is later added to any option, cache only a measured costly immutable artifact,
bound entry count/memory, and key it by prepared fingerprint, canonical periods/
countries/basket/mode/exact weights, validated evidence snapshot, view-only scope
where applicable, display/template version and relevant chart scale. Do not cache
“last successful” or reuse an old export timestamp/settings wrapper. At19.2MB per
HTML body plus frame copies, unbounded multi-selection caches are a memory risk.

Before accepting any optimization: exact equality of all six saved frames and
metadata (including score/ranking order); parsed complete provider IDs/order/
payouts/numerics; baseline-vs-candidate HTML tables/charts; all R9 missing/negative/
adaptive formatting cases; numeric/date sorts and full companion pagination;
stale-input/invalid-update/evidence/export guards; search3versus briefing46 and
all29,542 rows; existing focused and full tests on final correct production code.
No production change occurred here, so the prior189-test suite was not rerun.

## 2. Nepal quote and three caution choices

`record-investigation-results.json` contains the stored record and actual saved
outputs for both baskets. Nepal,2023Q2,WesternUnion,ID928234770,collected2023-05-11,
Cash-funded, Agent access, Cash payout, transparent=yes; source notes blank.
USD200 amount/denomination200, fee193.22USD, margin3.72%, published cost100.33%,
provider rate126.3109, raw benchmark131.185. Fee contribution96.61percentage points
plus3.72=100.33; component and published totals bothUSD200.66. Thus this quote's
fee/margin/total are arithmetically consistent. We have not established whether
the fee is an accurate survey observation. USD500 fields instead fee8USD,
margin3.72%, total5.32%, both dollar totals26.60: flagging the entire ID across
baskets would misdescribe its USD500 result.

For the USD200 selection it contributes to pooled and quarterly median4.23/31,
Counter-only median5.615/8 (Internet4.02/23), the shared-reference-normalized score,
median fee5.00 and margin1.60 summaries, fee distribution and provider/export
evidence. It is not itself a median simply because it is retained. Prior R7
single-row-removal sensitivity gave median4.125/30, not an adopted exclusion.
Same country/quarterUSD500 has median2.94/30. Broad all-quarter selections
containing2023Q2 also include this quote; default2025Q3 does not. GUI-created
Nepal HTML already proved complete31rows under1-row search at99e4d05; no repeat
download attempt was made in this investigation.

Each choice below would derive from the **saved complete provider records**, not
the view-only search. Show the summary near saved results and associated corridor/
quarter/channel results; put the same summary before affected HTML evidence.
Provider rows can carry a textual marker without overwriting any numeric field.
Use accessible wording and preserve all existing negative/small-sample cautions.

### E1. Semantic cost-exceeds-principal rule

- **Exact rule:** among transparent quotes with a known published total and valid
  selected basket, `published_total_usd > selected nominal basket_usd`; equivalently
  published total-cost percentage>100. This boundary comes from the definition
  of “cost exceeds amount sent”, not a newly invented statistical cutoff or a
  publisher accuracy rule. The team must still explicitly choose this signal.
- **Current flags:** one record across the entire USD200 prepared subset:
  Nepal928234770/2023Q2; noUSD500 records. A saved selection warns iff it contains
  that eligible record. Quarter/country filters excluding it show no warning.
- **Proposed wording:** “Historical quoted cost exceeds the nominal amount sent:
  Nepal,2023Q2,USD200,service928234770. Published cost100.33% (USD200.66), including
  feeUSD193.22 and margin3.72%. Values are retained as published; verify the
  original record and current terms before using this quote.”
- **Multiple records:** count per receiving country/quarter/basket, followed by
  an accessible paginated detail list with all IDs, dates, fees and totals; all
  details in complete HTML. No silent first-N truncation.
- **Limit:** misses unusual-but-below100% costs and fee-only anomalies. A real
  high-cost service can legitimately satisfy it; wording must not say “error”,
  “invalid” or imply a live offer. Equality100% does not satisfy “exceeds”.

### E2. Fingerprinted reviewed-record register

- **Exact rule:** a versioned review entry for tuple
  `(prepared SHA fe8d6f29…, USA, NPL, 2023_2Q, 928234770, basket200)` whose recorded
  fee193.22/margin3.72/total100.33 match, intersected with saved selected records.
  This is a documented observed record under review, with **no statistical
  threshold**. A changed dataset/field value requires re-review; do not transfer
  an old conclusion silently to a new fingerprint/basket.
- **Current flags:** exactly the same oneUSD200 quote asE1; USD500 is not listed.
  UnlikeE1 this will not automatically identify a newly added extreme quote.
- **Proposed wording:** “Record awaiting source clarification: WesternUnion,
  Nepal2023Q2,service928234770,USD200. FeeUSD193.22; published total100.33%.
  Retained unchanged. Consult the review evidence before relying on this quote.”
- **Multiple records:** one count/status panel and complete register entries with
  evidence links and review dates, grouped near affected summaries; identical
  detail in HTML. Source resolution would update register status, not secretly
  rewrite prices. Define visible behavior for a fingerprint mismatch before use.
- **Limit:** manual maintenance and stale/unreviewed-data risk; “awaiting
  clarification” must remain an accurate team status. Some listed values may
  prove correct; absence from register does not certify other quotes.

### E3. Expose the existing fee-boxplot outliers in text

- **Exact rule:** reuse current fee-distribution grouping: transparent, known
  fee, receiving country × actual fee currency, **pooled over saved selected
  periods**, separate for each basket. Existing Matplotlib defaultwhis1.5/IQR
  finds fliers beyondQ1−1.5IQR orQ3+1.5IQR (outside its actual observed whiskers).
  No newly invented multiplier or minimum sample size is introduced. This is an
  optional textual counterpart to an already implemented chart, not a published
  reliability/accuracy threshold. Small/zero-IQR groups need explicit explanation.
- **Current flags:** NepalQ22023/USD200 one fee flier928234770; groupn31,
  Q1USD3.695,Q3USD7.995,IQR4.30,upper observed whisker13.19; theoretical upper
  fence14.445. AtUSD500 it flags **two different** Nepal records928235981/22.49
  and928230258/28.61, not the target's fee8. Current MexicoQ32025 flags3/2 and
  Brazil3/4 across200/500. All-country/all-quarter flags829/2,385. Complete ID
  lists are in `boxplot-candidate-flags.csv`, with basket/selection/currency.
- **Proposed wording:** “Fee lies outside this selection's boxplot whiskers:
  service928234770,USD193.22;31eligible Nepal/USD fee quotes. This is relative to
  the selected historical sample and does not establish an incorrect price.”
- **Placement/multiple records:** count at saved-result/fee-distribution scope;
  link each affected quarter/country result to the full grouped, paginated list,
  stating that the fence uses the selected multi-quarter pool. HTML includes all
  flagged records, not hundreds of repeated top-level notices.
- **Limit:** substantial alert volume, often legitimate different service types;
  changing periods changes fences and flags. Fee rule misses margin-only cost
  extremes, and tiny groups are unstable. Needs interface/performance evaluation
  before accepting thousands of flags. It is not “normal selection = no alert”.

No new threshold/flagging policy has been installed. Select one signal (or state
an explicitly reasoned combination), exact wording and list behavior before coding.

## 3. Duplicate-looking rows and component discrepancies

### Established matches and effects

All18two-row groups match in **41published non-ID fields** plus derived
`period_start`/`corridor_label`; only `id` differs. This includes country/period,
firm/type, pay-in/access/speed, both amounts/currencies/fees/rates/margins/totals,
benchmark/transparency, notes/network/payout method/location and collection date.
`duplicate_groups` lists every ID pair and the matching fields. Example
India2016Q3 MoneyGram920163598/920163603. This proves equality in the prepared
schema, not original byte identity or equality of unrecorded product attributes;
preparation normalizes whitespace/missing values and excludes undocumented fields.

All duplicates are outside the tested opening/Elena/Ana/Lea/Jiayi date scopes.
Eight current-vs-sensitivity comparisons (four case/default scopes × two baskets)
have exactly equal six result frames. Therefore no changed audited main result
was reproduced from duplicate removal for those scopes. This does not justify
calling arbitrary broad results unaffected:

- All-quarterUSD200: two pooled medians change; shared reference minimum
  India3.215→3.210, changing40of42scores (>1e-12), although rank order stays the
  same. ECU pooled3.80→3.85. Prior R7 ledger records11additional changed quarterly
  medians (13changed medians including the two pooled).
- All-quarterUSD500: pooled medians unchanged, two scores change via disclosure
  counts; rank order/reference bounds unchanged.

Removing them would reweight quotes and denominators and is **not authorized**.
The distinct IDs might designate genuine different services with identical
recorded characteristics; alternatively they might be duplicate entries. Neither
explanation has been established from these prepared rows.

### Component units and rounding

For every listed anomaly, fee currencyUSD and nominal local amount200or500.
Component percentage = `fee_USD / nominal_basket_USD × 100 + published_margin_%`.
Published percentage minus components is in **percentage points**; multiply by
basket/100 to getUSD. This differs from adding aUSD fee directly to a percentage
or adding independently calculated group medians. App correctly keeps published
total and component-derived evidence separate.

| ID / country / quarter | Basket | Published cost% | Fee/basket+margin% | Difference pp | Difference USD |
| --- | ---: | ---: | ---: | ---: | ---: |
|1220163480 Dominican Republic2016Q4|200|7.82|5.32|+2.50|+5.00|
|same|500|4.82|3.82|+1.00|+5.00|
|1220174030 El Salvador2017Q4|200|5.50|5.00|+0.50|+1.00|
|same|500|2.20|2.00|+0.20|+1.00|
|1220194555 Ghana2019Q4|200|8.92|7.415|+1.505|+3.01|
|1220194556 Ghana2019Q4|200|7.42|6.42|+1.00|+2.00|

These are the existing professor/R7 diagnostic>.05pp cases, not a new warning
threshold. Binary float representation creates tiny extra tails in the stored
CSV; it does not explain0.2–2.5pp. **Conditionally**, if fee, margin and total are
each independently rounded to nearest0.01in their stated units, the maximum sum
of rounding errors is `.005/basket*100 + .005 + .005`:0.0125pp at200,0.011pp at500.
All six discrepancies exceed that conservative envelope. This is a conditional
arithmetic bound, **not verification that the publisher used those rounding rules**.
The extraUSD5/USD1across both baskets could be consistent with an unrepresented
fixed charge, but that is a hypothesis, not a discovered fee or authorized correction.

Source notes do not resolve it: Dominican row notes blank; ElSalvador saysCard
payment; both Ghana rows sayEconomy service; `note2` blank. Nepal notes blank.
Original publisher definitions, record history and quote-specific components are
still needed. No cap, exclusion or recomputed total is proposed as an established fix.

### R5 now available — relevant evidence and precise limits

Fetched remote inventory identifies Kanishk Balasubramaniae's
`34455962fc2230beee08af89244ee06cf0500d4c`, on
`origin/feature/mvp-change-requests`, **not integration**. Inspected actual code,
source provenance, recorded output, ledger selection labels and specific-ID hits;
did not run, copy, modify or merge their verifier.

Relevant links at that immutable commit:

- [Original-source reader](https://github.com/edijiang0431/project/blob/34455962fc2230beee08af89244ee06cf0500d4c/verification/r5_original_source.py)
  and [independent checker](https://github.com/edijiang0431/project/blob/34455962fc2230beee08af89244ee06cf0500d4c/verification/check_original_workbook.py).
- [Source provenance](https://github.com/edijiang0431/project/blob/34455962fc2230beee08af89244ee06cf0500d4c/verification/r5-output/source-provenance.json)
  records50,780,339bytes, download2026-12-02T03:26:48UTC, official RPW URL,
  source SHA`f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`,
  matching current preparation metadata. Reader pins that hash and independently
  reads modernA:AP/USA, checks source unchanged, and rejects mismatched downloads.
- [Recorded output](https://github.com/edijiang0431/project/blob/34455962fc2230beee08af89244ee06cf0500d4c/verification/r5-output/original-number-output.txt)
  and [ledger](https://github.com/edijiang0431/project/blob/34455962fc2230beee08af89244ee06cf0500d4c/verification/r5-output/original-number-comparisons.csv)
  report20,741comparisons,0failures;29,542USA rows,37periods,42corridors. Independent
  Decimal expectations versus app observations, latest-both-basket comparisons,
  Mexico case window, ACS and supporting profile/paired analyses.

This materially advances original-source evidence beyond the earlier
different-checksum local-workbook spot-check. But these are **the teammate's
recorded results**, not a current-branch rerun or blanket proof of every source
value. Inspected ledger has no ID-specific metrics for Nepal928234770, the18
duplicate pairs or the component-residual IDs. Older exclusion scope isMexico
2017Q1, not Nepal2023Q2/Eritrea2016Q2/anomaly quarters. Source output supports the
main selections it checks; it does not explain the anomalies or provide a complete
field-by-field bridge for all historical prepared rows. Current calculation,
evidence-summary/filter and prepared-data files match that R5 commit, supporting
relevance without certifying integration/documentation. R5 requires its own
review/integration task; R7/reference-rate issues are not closed by its commit title.

### Focused source questions and disclosure choices

Ask the teammate/source owner to use the **existing pinned workbook/verifier**,
without a second competing R5 pipeline:

1. For the18IDpairs, do all42original published cells match apart fromID before
   normalization? Do catalogue/product/location fields outside retained schema
   distinguish them? What sampling unit does eachID designate, and is there a
   publisher erratum/retention rule?
2. For Nepal928234770, are both basket fees193.22/8and totals100.33/5.32actually
   the pinned source values? Does an original note/quote log explain the fee,
   product, tax or amount? Do not presume a decimal/column-entry error.
3. For the four residual IDs, what charges does published total include beyond
   visible sender fee and FX margin? Are receiver/payment-method charges present?
   Which basket/base and rounding rules apply? Can an untouched record or erratum
   substantiate any explanation or correction?
4. For Eritrea and other raw-rate discrepancies, what payout currency, quote
   direction, units, collection date and benchmark convention apply? A matching
   source hash establishes provenance, not benchmark accuracy or comparability.

Possible disclosures, pending team choice: **retain with observable-quality
markers** and traceable full ID lists for identical recorded profiles/material
residuals; or **add an explicitly labelled sensitivity view** alongside the
unchanged published-data result if that decision warrants it. The first does not
claim duplicate entries are invalid; the second changes the question and must not
replace the saved default calculation. A third disposition after source review
could explain a confirmed legitimate product/charge distinction and narrow/remove
the marker with cited evidence. No made-up correction or silent deduplication.

## Commands, guard results and decisions needed

From repository root with PYTHONUTF8=1/PYTHONDONTWRITEBYTECODE=1:

```text
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/profile_broad.py
  PASS: two ordinary broad updates + two exports + one cProfile sample each;
  29,542records; all six saved frames unchanged.
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/investigate_records.py
  PASS:18groups differ onlyID;8case/basket six-frame comparisons equal;
  six material residual records and three caution choices quantified.
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/experiment_presentation.py
  Grid raw-frame comparisons PASS.
  HTML guard FAIL (exit1): Prototype failed semantic equivalence;
  actual missing-label/newline differences recorded, no production change.
```

Large generated files remain in task scratch. Compact candidate flag CSV stores
all measured flagged records; JSON broad flag lists link to it instead of duplicating
thousands of rows. No repeated full application suite or R6/R10 experiment was
warranted by evidence-only work. Production source/data hashes and tracked diff
must remain unchanged before commit.

Team decisions before implementation:

1. Which performance option(s), in what order, and what measured broad Update/
   export latency target? P1needs full formatting parity; P2needs strict stale
   guards; P3is a failed prototype requiring compatibility work, not a ready fix.
2. Which caution signalE1/E2/E3 and reason? Approve exact neutral wording, saved
   scope and complete grouped/paginated detail behavior; do not quietly select a
   statistical or fixed-cost threshold.
3. Which interim duplicate/material-residual disclosure, while retaining source
   values? Assign the focused questions to the existing R5/source handoff and
   authorize a separate R5 integration review. A source-backed correction, if
   later warranted, is a distinct decision.

Fresh native download transport, final-live behavior and final report inclusion
remain pending. This investigation does not close R7, R5 or the reference concern.
