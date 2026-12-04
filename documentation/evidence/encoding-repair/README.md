# Test-only UTF-8 repair — December 4, 2026

Exact tested local code commit: `5c4543bdc11cc80377c315db71f5f327d80c5905`. Fresh Git-free export of that commit only: no project files borrowed from other branches/worktrees/output folders. The three README executable workflows were followed from its root/prof-build-M2; document/evidence-only follow-up keeps the exact tested application/test subtree `eba9beb499ef0f4ecb0135579205c3c1293c14d8`. The final follow-up commit can be identified through Git history; no self-referential commit hash is invented here.

Only five exported-HTML test reads changed to `encoding='utf-8'`: tests/test_integration.py22/80/91, test_acs_evidence.py90, test_mvp_requests.py153. AST comparison in test-diff-check.json proves all remaining syntax/assertions/expected values unchanged. Existing writer already writes UTF-8 and declares it; this is not an export-generation repair.

## Fresh commands and actual results

Executed in the disposable committed export's prof-build-M2:

```text
uv sync --locked
```

CPython3.14.7,126packages resolved,118installed into a fresh .venv from an existing package cache. No application lock/dependency change. Host-specific UV_CACHE_DIR points to a writable package cache, not project input. Python/uv were already installed; no empty-cache bootstrap claimed.

The five node IDs are recorded in commands-and-results.json. With PYTHONUTF8=0:

```text
uv run python -X utf8=0 -B -m pytest -q --basetemp ../../cp1252-temp <five node IDs>
```

Confirmed utf8_mode0,locale/default file reader cp1252: **5 passed in13.75s**. With PYTHONUTF8=1:

```text
uv run python -B -m pytest -q --basetemp ../../utf8-temp <same five node IDs>
uv run pytest -q --basetemp ../../pytest-temp
```

UTF-8 five checks: **5passed11.34s**; full suite **220passed92.36s**, run once after the repair. PYTHONDONTWRITEBYTECODE=1, PYTHONIOENCODING=utf-8 (stdout only) kept temporary artifacts/console capture predictable; default file reader was probed independently. No new genuine GBK-default host/POSIX run. Prior audit cp1252 failure1/4 and prior baseline220/91.30 remain historical, not new results. No assertion weakened.

```text
uv run python ../cases/elena/verification/verify_elena_trends.py
uv run python ../cases/ana/check_ana_channels.py
uv run streamlit run streamlit_app.py
```

Both independent case checks exited0; Elena's absolute-script invocation from another cwd matched. Ana's printed live-MATCH is a fixed historical comparison, not a new public-app observation. A new disposable local server used headless mode/port18739 via process environment; healthok/HTTP200 and actual browser default4.485%/46 with existing cautions were confirmed. Only this owned local process tree was stopped. No public process restarted/deployed.

R5 original-workbook command remains the README --download workflow, requiring the unchanged official50,780,339-byte workbook SHA f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8. The prior committed fresh-download24149/zero run remains valid because all verification helpers/data are unchanged. It was not redone and no untracked source was copied in. Source retrieval/network prerequisites are documented in root README and verification/r5-output/closure-6019e2a/README.md.

## Remaining qualifications and PDF handoff

See ../../PDF-HANDOFF.md. At the repair stage both PDFs were unchanged/out of sync. That historical status is superseded by the later final build recorded in ../../PDF-HANDOFF.md. R6/R10 evidence remains applicable: calculations/data, calculation assertions and verifier scripts are unchanged. Supplied host evidence now establishes recordedSHA/source configuration within its stated limits. Complete independent audio/action review, typed1.5 behavior and the exact separately named historical CSV/HTML pair retain their bounded gaps; latest-quarter combined-score rubric risk is not removed. No optional deferral besides this newly authorized test repair was reversed.
