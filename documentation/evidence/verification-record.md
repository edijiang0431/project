# Recorded verification reused for documentation

The December4 clean Git-free7dbb343 extraction used a fresh isolated environment, CPython3.14.7 and an existing populated uv cache. uv sync --locked succeeded. The local Streamlit smoke check returned healthok/HTTP200 and was stopped. These are historical checks from the recorded audit, not newly performed for document edits.

From the extracted prof-build-M2 working directory, with PYTHONUTF8=1:

```text
uv run pytest -q --basetemp ../../pytest-temp
uv run python ../verification/check_original_workbook.py --download --output-dir ../../r5-fresh-download-output
uv run python ../cases/elena/verification/verify_elena_trends.py
uv run python ../cases/ana/check_ana_channels.py
```

The suite passed220tests in91.30seconds. The unqualified default-temp run had167passes/53fixture errors due host Windows temporary-directory permissions, not demonstrated calculation failures. A dedicated writable --basetemp resolved that environment issue without changing tests. Five export-HTML reads still omit explicit encoding; UTF-8 instructions are not a completed repair or compliance guarantee.

Fresh official workbook retrieval2026-12-04T17:06:37.674918+00:00,50,780,339bytes, expectedSHAf1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8;24,149comparisons/zero failures. The first restricted-socket attempt failed; an authorized network retry succeeded. Raw output, ledger, summary and provenance are in r5-run/. No original workbook is bundled here.

Elena also passed by absolute script path from another working directory with identical output. Ana's independent channels check returned29/4.010%,15/4.600%,2/4.730%,pooled4.485%,gap0.590pp/USD1.18,excluded0; source-ledger comparison agrees. Its printed live-MATCH label is a fixed comparison assertion, not a new live observation.

Historical R6 faults and R7 runs remain at their original paths/commits with attribution. No full suite, original-workbook run or mutation replay was repeated for the documentation reconstruction. The report also preserves distinct earlier220pass timing records, including235.96seconds and the supplied-report78.86-second record; they are not presented as the same execution or proof of deployed identity.


## Test-only repair follow-up

The preceding section describes the earlier7dbb343 run. Local test commit5c4543bdc11cc80377c315db71f5f327d80c5905 now explicitly decodes the five HTML test reads. Fresh Git-free cp1252 five-tests5passed13.75s; UTF-8five-tests5passed11.34s; one full run220passed92.36s. All assertions/expected values remain intact. See encoding-repair/ for commands/results. This is not an export-generation repair. That repair-stage pending-PDF status is superseded by the final build in ../PDF-HANDOFF.md.
