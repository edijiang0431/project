# R5 integration evidence and status

**Historical integration record:** the specific remaining R5 gaps below are
addressed by the later [R5 gap-closure evidence](../closure-6019e2a/README.md).
This original run and its limits are preserved rather than rewritten as new work.

Integration base: `e0ac14ac0617d1b921019619c7fa443deb2f77d7`.
Merged contribution: Kanishk Balasubramaniae's
`34455962fc2230beee08af89244ee06cf0500d4c`. This supplements, rather than replaces,
the teammate's original MVP-run evidence in the parent directory and Section 3.9.
No R7 application repair, shared-branch update or deployment is included.

## Fresh run already completed before the pause

From `prof-build-M2`, existing locked Python3.14.7 environment, UTF-8/no bytecode:

```text
.venv/Scripts/python.exe -B ../verification/check_original_workbook.py --download --output-dir ../verification/r7/r5-integrated-run
```

Exit0: **23,935 numeric/state comparisons, zero failures**. The four output files
were moved byte-for-byte from that temporary classification to this R5 directory;
the completed expensive verification was not repeated during finalization.

To repeat independently without overwriting either historical run, follow root
README environment setup, then run from `prof-build-M2`:

```text
uv run python ../verification/check_original_workbook.py --download --output-dir ../verification/r5-output/local-rerun
```

Use `--workbook PATH` for an untouched copy of the pinned original. The checker
rejects a fingerprint mismatch and exits nonzero on numerical disagreement.
Original data is downloaded separately, not committed or required at app startup.
The documented default command still writes to the parent `r5-output` directory;
use a different output directory when retaining its historical evidence.

Actual input: `rpw_dataset_2011_2025_q3.xlsx`, 50,780,339 bytes, downloaded
2026-12-02T22:36:05.106626UTC (December2,14:36:05 Pacific), official World Bank URL
recorded in `source-provenance.json`, SHA-256
`f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`.
Modern sheet `Dataset (from Q2 2016)`,42published columns,204,469modern rows;
29,542USA rows/unique IDs,37periods,42corridors. Prepared SHA-256
`fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`.
The source was not modified. Independent expectations use original workbook rows,
dictionary grouping and Decimal arithmetic; application helpers provide observed
comparison values. This is original-source verification, not a relabelled
prepared-CSV check. It does not establish every publisher observation's accuracy.

## Reconciliation with the teammate's 20,741-comparison run

Matched on `(selection, metric)`, not row position. Every earlier metric remains;
all common independent answers and PASS results are identical. Added3,194checks
are exactly `.pickup_method` comparisons enabled by integration's R1 result field:

| Selection | Additional payout checks |
| --- | ---: |
| All USA corridors,2025Q3,USD200,Cost & disclosure |1,010|
| All USA corridors,2025Q3,USD500,Cost & disclosure |1,010|
| All USA corridors,2025Q3,USD200,Community + ACS |1,010|
| Mexico latest-four calendar window,USD200 |138|
| Mexico2017Q1 exclusion check,USD200 |26|
| **Total** |**3,194**|

There are236 common app-value **text representation** differences, all numeric,
maximum absolute difference`1e-14`, below the existing`1e-9`tolerance. Examples
include7.525 versus7.5249999999999995. No independent answer, metric membership,
rank/category or PASS state changed. No precise cause for cross-environment
floating-point representation is asserted. See
`numeric-representation-differences.csv`; the ledgers are not called byte-identical.
An initial byte-exact row-reconciliation assertion exposed these differences;
keyed/numeric inspection explained them without changing the checker/tolerance.

Files: the four `original-number-*`/provenance outputs, `integration-manifest.json`
(counts, reconciliation, hashes), `numeric-representation-differences.csv`,
`document-preservation.json`, and `link-audit.json`. Earlier MVP/ZIP outputs in
the parent directory remain unchanged and attributed to Kanishk.

## Coverage limits retained from fresh-context review

The original-workbook evidence is integrated and its covered comparisons verified.
Zero failures is **not** complete coverage of the13-group final inventory:

- **E2:** seven-field Mexico common profiles are checked; strict11-field/31-profile
  sensitivity medians and pair/unmatched counts are not fully covered.
- **E3:** alternative trend starts2023Q4/2024Q1/2024Q3 are not covered.
- **L2:** paired-basket aggregates are checked; the named Western Union exception
  lacks its separate assertion.
- **I2:** recorded provider-name breadth and missing pickup-location counts are
  not calculated by this checker.
- **N1, if retained as final decision evidence:** warning/search counts and exact
  combined MoneyGram search outputs are not established merely by checking source
  service prices. Existing app/R6 tests are separate evidence.
- **Provenance reuse caveat:** `r5_original_source.py` supplies the project's fixed
  earlier retrieval date for any pre-existing matching `--workbook` copy. Hash
  equality establishes file identity, not that supplied copy's download date.
  Our fresh download has its actual recorded date; arbitrary-copy provenance
  wording/handling still needs a separately scoped correction.
- Nepal, duplicate-looking ID pairs, material component residuals and raw-rate
  units/source questions are not resolved by this ledger. Do not infer an erratum
  or all-fields historical row-equivalence bridge from matching aggregate results.

The existing reader, independent arithmetic, pinned source, commands and selected
main-result checks are useful and runnable; these specific gaps remain explicit.
The teammate's preserved PDF output still correctly describes its own20,741-check
MVP run. Final report reconciliation is deferred, not silently rewritten here.

## Document and integration checks

- All16 staged contribution paths reviewed. Application code/data/tests/cases,
  R6/R10 verification and prior R7 evidence are unchanged from integration HEAD.
- Both branches' complete notes and authorship preserved. Merge parent retains
  Kanishk's attribution; integration includes e0ac14a's newer R7 notes.
- Root validation PDF mechanically uses the existing47pages plus the contribution's
  three R5 pages inserted at46–48 before Part4. All50pages rendered; contact sheets
  and all inserted pages visually inspected. Prior47pages are pixel-identical,
  text/content-stream-identical and retain all link annotations.
- Existing repaired Jiayi references/screenshots remain; no historical screenshot
  is claimed as the final-live app. Root Markdown adds only the teammate's78lines.
- Local Markdown/PDF targets, anchors and filename case audited from repository
  locations. See `link-audit.json`. External live/deployment/video URLs were not
  crawled; the pinned publisher download actually succeeded in the preserved run.
- Poppler reports missing Symbol/ArialUnicode display fonts on this host. Same-host
  baseline comparison and visual inspection establish preservation; no claim of
  a new font repair or universal viewer certification.
- Verifier`--help`checked without rerunning calculations; original full-suite189pass
  evidence remains applicable because no app/test/dependency changed. No completed
  R7 workflow, performance profile, mutation or source calculation was repeated.

## Consolidated remaining work — one list

1. **R5 completion:** fill the explicit coverage gaps above; correct copy-specific
   provenance-date handling/wording. Refresh affected checks and final R5 claims.
2. **R7 repairs, still deferred here:** implement the already approved large-grid
   numeric transport then export isolation; add the approved eligible-cost>100%
   caution and affected-result duplicate/component disclosures, preserving values.
   Do not reopen the approved method choices. Remaining source questions concern
   sampling units, quote/charge definitions, rate units and any supported errata;
   latency acceptance targets still need to be stated when repairs resume. No
   unsupported deduplication, recalculated published total or retired rate warning.
3. **Final release/deliverables:** after separately authorized repairs/deployment,
   verify final-live code/data/downloads, refresh historical screenshots, reconcile
   final validation/R10 wording and R7 report, response letter and decision video.

Both contributors' R7 evidence remains historical evidence with original
commit/date/environment attribution. R5 full completion, R7 closure and final-live
certification are not claimed by this merge.
