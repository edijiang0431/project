# R5 recorded-gap closure — integration base 6019e2a

This follow-up extends Kanishk's existing original-workbook checker, retaining
every earlier comparison and his historical evidence. It does not rebuild the
verifier, change application calculations/data, perform R7 repairs, or certify
publisher observations as factual truth. The main-result inventory is the
13-group inventory in root `hardening-notes.md`; a future video with new numbers
requires its own inventory/verification. Final report reconciliation is pending.

## Reproduce, including an extracted submission without Git

Extract the complete source ZIP with its directory structure. Install the locked
environment using root README (`cd prof-build-M2`, `uv sync --locked`). Then run:

```text
uv run python ../verification/check_original_workbook.py --download --output-dir ../verification/r5-output/local-rerun
```

The original workbook is **not bundled**. Internet access to the official World
Bank download is required on the first run. The command downloads it itself to
`prof-build-M2/data/raw/rpw_dataset_2011_2025_q3.xlsx`; no manual post-extraction
input copy or Git executable/history is needed. Alternatively supply
`--workbook PATH` to an untouched original. A changed/withdrawn download must not
be substituted or its expected hash changed merely to pass: obtain the pinned
release from an evidenced archive and document that copy's provenance.

Source URL:
<https://datacatalogfiles.worldbank.org/ddh-published/0037898/DR0095523/rpw_dataset_2011_2025_q3.xlsx>.
Required filename `rpw_dataset_2011_2025_q3.xlsx`, 50,780,339 bytes, SHA-256
`f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`.
Read-only modern sheet `Dataset (from Q2 2016)`; all 204,469 modern rows read,
29,542 unique USA service IDs retained across 37 periods/42 corridors. Older
sheet/non-USA rows are outside the defined app population. Prepared comparison
input remains SHA-256
`fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`.

Missing source explains `--download`/`--workbook`. Hash mismatch rejects the copy
before Excel parsing; no source corrections, deduplication or total recomputation.
Use a new output directory to preserve previous runs. Source expectations use
dictionary grouping and Decimal, with the existing absolute tolerance `1e-9`;
counts, labels, membership and order compare exactly. Application/case functions
are called only for observations. Case functions continue reading their actual
fingerprint-checked bundled prepared input, not original-source dictionaries.

## Original gaps and dispositions

| Recorded gap | Classification and disposition | Expected versus observed evidence |
| --- | --- | --- |
| E2 strict/common profiles, pairs and unmatched lists | Missing independent original-source case verification; covered by `r5_case_coverage.py` against the unchanged Elena case functions | Basic 43, strict 31; basic medians 4.610/4.700/4.600%, strict 4.610/4.590/4.370%; exact matched/unmatched IDs, counts, endpoint changes in ledger |
| E3 alternative starts | Missing original-source main-result verification; all 37 case quarters and four start sensitivities checked, plus actual dashboard quarter medians/counts | Starts 2023Q4/2024Q1/2024Q3/2024Q4: 4.300/4.700/4.485/4.620%; endpoint 4.485%; changes +0.185/−0.215/0/−0.135pp |
| L2 named Western Union exception | Missing case-specific original-source assertion; original row compared with existing schedule analysis and both actual saved provider results | ID1212255507; five USD200 transfers USD34.60 versus two USD500 transfers USD53.60, difference −USD19.00, not a saving for five transfers |
| I2 provider/location breadth | Missing original-source supporting analysis; original dictionaries compared with existing prepared-data composition script | AFG/CUB/BGD/GUY/ARM raw-name counts 3/3/9/5/5; missing locations 5/4/22/19/15; full name lists, counts and cash-payout counts also checked |
| N1 warning and combined search | Conditional final-decision result, proactively covered against actual presentation helpers using original-source membership | Mexico Q3/200 negative 2/46; minimum −2.44%, Walmart2World1212256148; exact negative IDs/quarter; MoneyGram query 3 Mexico IDs and 140 all-history IDs, in correct order |
| Arbitrary-copy retrieval date | Provenance/instructions defect; corrected without altering historical output | Existing unaccompanied copy = unknown; fresh download = actual UTC timestamp; matching metadata reused only after identity validation |
| ACS audience-size evidence | Different original publisher, not a missing RPW check | Existing checker reconstructs values/mapping from committed official Census source row/labels. No new Census download or unsupported remittance-participation claim |
| Nepal, duplicate-looking IDs, component residuals, reference-rate units | Broader R7 source-quality/provenance questions; not missing R5 verification of the audited main results | Still unresolved where recorded. Matching a published number does not prove its factual accuracy, service identity, charge definition or erratum |

Profile matching follows the case's stated whitespace/case/comma-token rule.
The original workbook's numeric amount cells can spell equal amounts as `200`
or `200.0`; independent original keys normalize those two **numeric** fields
semantically, as the earlier checker already does. Observed case code is unchanged
and receives prepared CSV spelling. Comparison uses service-ID membership, counts
and medians, not an assertion that differently spelled keys are byte-identical.
Ambiguous original or case profiles raise, rather than guessing matches.
Profiles are not proven persistent products or a causal decomposition.

## All 13 audited main-result groups

| Group | Original-source coverage now used |
| --- | --- |
| D1 opening/default median/counts | Existing full latest-USA/200 ledger plus preserved cash export |
| D2 default score/reference/rank | Existing independent shared min/max, normalized cost, weights, scores and complete country order |
| E1 quarterly and pooled trend | Existing 138-row calendar-window ledger, missing Q2 coverage and separate quarter/pooled medians |
| E2 profile sensitivity | Existing basic case values plus new basic/strict matching counts, memberships, pairs, unmatched IDs, medians and changes |
| E3 start sensitivity | New original-source 37-quarter case series and actual dashboard start/end medians/counts/differences |
| W1 channel comparison | Existing independent sender-channel grouping, medians/counts and percentage-point/dollar difference |
| C1 full provider evidence/payout | Existing complete service-ID membership, basket/component values, payout assignment and historical CSV check |
| L1 two-basket medians/illustrations | Existing latest200/latest500 corridor eligibility/medians; new independently sourced USD1000 schedule illustrations |
| L2 paired analysis/exception | Existing 57 pairs/50+6+1/medianUSD13.10; new named exception, both saved app values and schedule difference |
| I1 top-ranked corridor list | Existing full-country rank membership/order and score ledger, not just top row |
| I2 fee/FX/name/location composition | Existing fee/FX/total medians and counts; new five-country recorded-name/location composition |
| A1 ACS-informed score | Existing saved original Census row/mapping and independently sourced RPW cost/denominator/score comparisons |
| N1 negative-cost/search decision evidence | New original-source warning basis and exact ordered MoneyGram search records |

E2, historical sensitivity analysis, provider-name/location composition and repeated
schedule illustrations remain **case-only supporting analysis**. They are not
new dashboard features. A1 is population evidence, not participation/membership/
validated campaign need. No final-video-specific results are certified.

## Copy-specific provenance dates

`r5_original_source.py` now distinguishes:

- Publisher release label: Q3 2025 release, workbook 2011–2025Q3; exact release
  date is explicitly unknown (`publisher_release_date_utc: null`). USA observed
  period list is separate (`usa_data_periods`).
- Documented historical project retrieval: `2026-12-02T03:26:48+00:00`, attributed
  to the unchanged teammate provenance file; never automatically assigned to an
  arbitrary matching supplied copy.
- Actual copy retrieval: recorded immediately after this run's successful pinned
  download, also saved beside the workbook as `.xlsx.retrieval.json`. An existing
  copy with no valid accompanying metadata gets JSON null/Unknown. A matching
  sidecar must identify filename, byte size, SHA-256, URL and timezone-aware date;
  mismatched/invalid metadata cannot supply a date. No file mtime is used.
- Verification start and workbook-read completion timestamps: freshly recorded
  for each run and distinct from retrieval. Legacy `downloaded_at_utc` now has the
  same truthful value as `copy_retrieved_at_utc`, including null when unknown.

The first local run truthfully reports unknown for the existing unaccompanied
copy. Its byte identity remains verified. The archive run performs a fresh
download and records the actual new date; it is the final current-code evidence.
Historical provenance files remain unchanged, with this caveat supplied alongside.

## Commands and results

From `prof-build-M2`, Python3.14.7 locked environment, UTF-8 and no bytecode:

```text
.venv/Scripts/python.exe -B -m pytest -q --basetemp ../../r5-final-pytest-temp tests/test_r5_verification.py tests/test_r6_main_results.py tests/test_elena_zip_verification.py
25 passed in 7.66s

.venv/Scripts/python.exe -B ../verification/check_original_workbook.py --output-dir ../verification/r5-output/closure-6019e2a/local
Numeric and state comparisons: 24146; failures: 0
```

The local run preceded the final two endpoint-change assertions and lowest-provider
assertion. Its stdout/provenance and keyed reconciliation are retained as
preliminary evidence; every one of its24,146 comparison rows is identical to a
row in the final archive ledger, which adds three assertions. The duplicate
preliminary full ledger/summary and raw console log remain scratch artifacts,
excluded from the commit. Final archive output includes all214 added rows. Earlier23,935 and
20,741 runs remain attributed historical evidence, not newly performed tests.

The first provenance pytest command without `--basetemp` encountered 10 setup
errors because the sandbox denied its default temporary-directory inventory.
Workspace-local temp rerun: `10 passed in 0.93s`. No assertion was relaxed.
The archive builder initially required a command-scoped safe.directory setting
for this sandbox user. The first extracted-copy download was blocked by sandbox
network policy (WinError10013), before any comparisons. Authorized network retry
uses the identical extracted tracked code and explicit download step. See
`archive/restricted-network-attempt.json`; this is not an application defect.

Final archive result and keyed reconciliation are recorded in
`archive/archive-manifest.json`, `archive/original-number-output.txt`,
`archive/original-number-comparisons.csv` and `reconciliation.json`.
The full ledger shows every newly checked independent result beside its actual
app/case value. `new-comparisons.csv` is the smaller gap-only ledger.

**Final result: 24,149 comparisons, zero failures, exit0.** All23,935 previous
metrics and independent answers remain identical;214 comparisons were added.
Of the new comparisons,51 numeric representations differ, maximum absolute
difference `3.0E-15`; counts, membership, order and labels agree exactly. This is
round-trip representation of publisher numeric cells/prepared CSV floats, not a
changed definition or material result. The tolerance remains `1e-9`.

The fresh archive copy was retrieved at `2026-12-02T23:01:08.765912+00:00`;
verification started `23:00:44.123223+00:00` and workbook reading completed
`23:01:53.962775+00:00`. Source hash/size match before and after reading. The
archive was built directly from index tree
`d55f0b80103f2ae182ff514f1199569abd670cdb`, containing all intended tracked inputs
and the four staged code/test changes, with no separately overlaid inputs.
It contained no `.git`, no environment and no original workbook. The checker ran
from its `prof-build-M2` folder using the existing locked environment's absolute
Python executable and `PATH=''`; network access was explicitly permitted for the
retry. The four archived code/test files match the final staged source after
Git's configured CRLF/LF checkout conversion; raw archive hashes are in the
manifest. Initial byte-exact comparison exposed that line-ending conversion;
normalizing only CRLF established identical source content. No numeric assertion
or application behavior changed. Later evidence/notes additions do not affect
the verified runtime inputs. No source ZIP or 50MB workbook is committed.

Evidence reconciliation (no app imports, network or Git) can also be repeated:

```text
.venv/Scripts/python.exe -B ../verification/r5-output/closure-6019e2a/reconcile.py
previous_comparisons:23935; final_comparisons:24149; added_comparisons:214; failures:0
```

No production app code/formulas, production data, R6 mutation target, R10 case logic,
dependencies, or existing tests changed. The new provenance/oracle tests and
existing R6/R10 regressions pass; no full app-suite or mutation replay was needed.
Prior 189-test suite evidence remains historical. R7 investigations were not rerun.

## Remaining scope and report updates

Technical status applies to this exact 13-group inventory, not every possible
query/source field or future video result. No publisher-accuracy/source-quality
closure is inferred. Final-live checking, final screenshots/video and R7 repairs
remain separate authorized work.

Pending report/response wording, **not changed here**: validation Part3/Section3.9
must distinguish Kanishk's20,741-comparison MVP run, the preserved23,935 integration
run and this expanded current-source run; include the now-covered strict profiles,
alternative starts, named exception, composition and conditional warning/search
results, independent/app values and representation differences. Explain unknown
versus current-copy retrieval dates and give the ZIP command/download prerequisite.
Remove only obsolete R5 gap/status claims when reconciling the final documents;
retain broader R7 limits. The separate R10 case2.1 Git/frozen-input wording updates
and final-live/report reconciliation remain pending; no PDFs were regenerated.
