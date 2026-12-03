# R7 saved-result cautions worker

Owned additions only: `prof-build-M2/src/data_cautions.py` and
`prof-build-M2/tests/test_r7_data_cautions.py`, plus this log. No shared app,
export, contract, calculation, data or main-notes edit; no commit/push/deployment.

Read AGENTS.md, the current hardening notes (including R5 closure scope), R7
investigation options and both prepared-data probe scripts. Implemented the
coordinator's explicit approved method: retain source observations and disclose
selected-basket published costs strictly above 100%, retained profiles matching
all non-ID prepared fields, and established component residuals greater than
0.05 percentage points with the conditional rounding envelope explained.

## API and required wiring

`data_cautions(results, prepared_quotes, source_preparation) -> DataCautions`.
Use only complete saved results and the owning DashboardSession's already
validated prepared snapshot/preparation record. The helper verifies source
preparation equality (including the prepared fingerprint), unique IDs, complete
saved-ID membership, and shared saved identity/pricing fields. It rejects
inconsistent input. It does not re-read the CSV or reconstruct its compressed
file fingerprint from the DataFrame; callers must not modify hidden retained
fields and reuse an old preparation record.

Report fields: `exceeds_principal`, `identical_profiles`, `component_residuals`.
`report.sections()` returns every nonempty `(title, explanation, numeric_frame)`.
The title includes the selected record count (and duplicate group count). All
detail frames include country, quarter, provider, service ID, basket, published
percentage and its USD equivalent. Values remain numeric for existing formatting
helpers and accessible companions. No silent row truncation is implemented.

The app should use `data_cautions(saved, session.quotes, session.preparation)`
near saved results and show every section via existing accessible table helpers.
Never supply provider-search output or pending period/country/basket controls.
HTML must include the same sections ahead of affected evidence, rendering all
rows. Direct export consumers need explicit source snapshot/preparation inputs;
saved provider_details alone cannot establish equality of omitted retained
fields. The coordinator owns backward-compatible export API/workflow wiring.

For standalone raw exports only,
`published_cost_exceeds_principal(results) -> DataFrame` supplies E1 directly
from complete saved provider records, with `EXCEEDS_EXPLANATION` as the shared
wording. It deliberately returns no apparent all-clear duplicate/component
report: callers must disclose those source-dependent comparisons as unassessed
if the prepared snapshot is unavailable.

The existing residual comparison is used only when fee currency is USD, recorded
nominal amount equals the selected 200/500 basket, and transparent published
total/fee/margin are known. No conversion or denominator assumption is invented.
For the current data, independently comparing source vectors against the smaller
conditional rounding envelope finds precisely the same four/two IDs as the
documented >0.05pp diagnostic; no additional comparable affected IDs are hidden.

## Focused verification

From `prof-build-M2`:

```
.venv/Scripts/python.exe -X utf8 -B -m pytest -q -p no:cacheprovider tests/test_r7_data_cautions.py --basetemp ../../pytest-r7-cautions-worker-final
```

**9 passed in 10.12 seconds**. First eight-test run also passed (9.91 seconds).
Covered >100% vs exact100%, both baskets, multiple arbitrary affected records,
missing totals/components, undisclosed quotes, unsupported component currency/
amount, all-retained-field duplicate comparisons (including another basket and
unshown notes), empty saved selection, mismatched snapshot metadata/values/IDs,
and unchanged source plus all six saved frames.

After adding the standalone-export E1 utility and strict integer basket check,
the final command used `--basetemp ../../pytest-r7-cautions-standalone-final`:
**10 passed in 16.17 seconds**. Added coverage verifies provider-only E1
derivation and rejection of a floating-point basket masquerading as integer200.

Coordinator requested exact source-price correspondence rather than pandas'
default numeric tolerance. Added `check_exact=True` and a rejection assertion
for a source total changed by only1e-12. Final rerun with
`--basetemp ../../pytest-r7-cautions-exact-final`: **10passed in15.69seconds**.

Real prepared-data observations from these tests:

- Nepal/2023_2Q/Western Union/service928234770:100.33%,USD200.66, exactly one E1
  quote; no component residual. The same saved selection atUSD500 and unrelated
  quarter/country selections have no E1 quote.
- Both all-history baskets:36identical-profile records in18groups, including
  India pair920163598/920163603. All rows retained.
- USD200 residuals (published%,component%,delta pp,deltaUSD):
  Dominican Republic1220163480=(7.82,5.32,2.50,5.00);
  ElSalvador1220174030=(5.50,5.00,.50,1.00);
  Ghana1220194555=(8.92,7.415,1.505,3.01);
  Ghana1220194556=(7.42,6.42,1.00,2.00).
- USD500 residuals:1220163480=(4.82,3.82,1.00,5.00),
  1220174030=(2.20,2.00,.20,1.00). Conditional nearest-cent envelopes are
  .0125pp/.011pp respectively. Tests check these independently stated values.

`git diff --check` returned no output. No full suite, R5 pipeline, browser,
native download or deployment check was run by this worker.

## Remaining source questions

Source accuracy of Nepal's two basket fees/totals and original quote notes;
original pre-normalization duplicate cells, any unretained product distinctions,
sampling units and publisher retention/erratum policy; included charges,
nominal-amount conventions and publisher rounding for residuals. No cause,
correction or invalidity is inferred. Refer these to the existing R5/source
handoff; successful R5 arithmetic/provenance scope does not establish quote
accuracy or resolve these record explanations. No reference-rate warning added.
