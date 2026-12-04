# RemitRight LA

**Verified live application; final video pending.** This documentation describes recorded deployed release `e09b2d02bf877b47b347573e9a5191694d59f307` and its checked public behavior. Austin is recording the replacement demo; Edison will cross-check, integrate and submit it. The existing root demo.mp4 is historical and must be replaced before submission. No new recording, duration, timestamps or completed playback review are claimed.

Historical U.S.-origin remittance-price evidence for outreach researchers and consumer educators. Define a historical question, inspect quoted costs and coverage, inspect the underlying services, and save a traceable briefing. These are sampled historical quotes, not current offers, transaction volumes, market shares or proof of switching savings. Optional ACS population context is not remittance participation or validated campaign need.

Public app: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/

Final assembly: [Edison/video/PDF handoff](documentation/FINAL-LIVE-HANDOFF.md).

## Documents

- [Validation report](validation.pdf) and its [editable Markdown source](validation.md): revised from the supplied authoritative 45-page PDF, with attribution, figures and citations preserved. The current PDF is rebuilt from this editable source using the verified live figures; the current report has **53 pages**.
- [Response letter](response-letter.pdf), **seven pages**, and its [editable Markdown source](response-letter.md), with all 11 numbered required points, their lettered checks and O1–O9 in order. Report page references are reconciled to the current validation PDF.
- [Demo](demo.mp4): the current root file is the preserved historical recording. Austin’s final-live replacement and Edison’s full playback/cross-check are pending; replace this file before submission. No final duration or timestamps are asserted.
- [Documentation build and reconstruction record](documentation/README.md), including source provenance, page mapping and visual verification.
- [Current scope decisions](documentation/evidence/current-scope-decisions.md) and [hardening/evidence notes](hardening-notes.md).

The original authoritative PDF is retained as a reference outside the submission root. The report and letter explicitly retain unresolved evidence/interpretation limits; these documents do not certify full rubric compliance. No final submission ZIP was built for this documentation revision.

## Application version

Recorded and behavior-verified deployed release: `e09b2d02bf877b47b347573e9a5191694d59f307`. The documentation working branch is `docs/final-live-e09`, based on that release; its runtime, data, dependencies and tests are unchanged. The authorized five UTF-8 reads in three test files remain. Candidate 00645ce was integrated with Nicharee’s concurrent `.devcontainer/devcontainer.json` change, preserving attribution; the integration changed no reviewed runtime files. Fallback `docs/final-submission-7db` remains at e3592d7.

The [supplied original startup log](documentation/evidence/deployment-e09b2d0/streamlit-log-20261204T210733Z-original.txt) identifies the public app, watched `feature/mvp-change-requests` branch and `prof-build-M2/streamlit_app.py` entrypoint. New startup: December 4, 2026, 21:06:39 UTC (13:06:39 PST); server start: 21:07:02.493 UTC. Its final untimestamped runtime line records `e09b2d02bf877b47b347573e9a5191694d59f307`. No later deployment appears in this log. The 21:07:33.935Z filename is export metadata, not the exact SHA-line time or proof of an indefinitely later state. Earlier 7dbb343 entries and the [earlier configuration capture](documentation/evidence/deployment-2026-12-04/README.md) remain historical evidence. Public behavior and actual downloads were checked separately after the new startup; identity is not inferred solely from visible features.

## Install and start from an extracted ZIP

Extract the complete repository/submission structure. Python and uv must already be installed or acquired from their official distributions. Package installation may need internet. The recorded check used CPython 3.14.7 on Windows and the committed lock file.

From the extracted root:

```text
cd prof-build-M2
uv sync --locked
uv run streamlit run streamlit_app.py
```

Open the local URL printed by Streamlit. The app uses bundled prepared data and can start without the original Excel workbook or Git history. Startup SHA logging may be unavailable without Git metadata; calculations do not depend on it. The isolated extracted-source check created a fresh environment using an existing package cache; the local server health/HTTP smoke check passed. No empty-cache operating-system bootstrap is claimed.

## Tested test execution and explicit encoding repair

From `prof-build-M2`, use the verified Windows PowerShell setup:

```powershell
$env:PYTHONUTF8 = "1"
uv run pytest -q --basetemp ../../pytest-temp
```

The recorded Git-free `7dbb343` run passed **220 tests in 91.30 seconds**. A dedicated writable temporary path was needed on the checked host because its default Windows temporary directory was restricted. Use an empty path dedicated to pytest scratch files. That historical pass predates the repair; its assertions and expected values were not changed.

For a POSIX shell, the corresponding environment setting is `export PYTHONUTF8=1` before the same pytest command. A fresh POSIX run is not claimed; the recorded verification was on Windows.

The fresh Git-free test-only repair candidate `5c4543b` passed all five affected tests under a confirmed cp1252 default (**5 passed in 13.75 seconds**) and UTF-8 mode (**5 passed in 11.34 seconds**). The full suite then ran once with the README command: **220 passed in 92.36 seconds**. Assertions and expected values are unchanged; only five exported-HTML test reads now specify `encoding='utf-8'`, matching the existing writer. This fixes test decoding, not export generation. Exact commands, environment probes and logs are in [the repair evidence](documentation/evidence/encoding-repair/README.md). The subsequent Markdown/evidence revision preserves the tested application/test tree. The retained UTF-8 command remains a consistent documented environment; the explicit arguments now fix the five reads themselves. A fresh POSIX or genuine GBK-default operating-system run is not claimed, and no portability or rubric guarantee is implied.

## Independent verification

From `prof-build-M2`, run the prepared-data case checks without Git:

```text
uv run python ../cases/elena/verification/verify_elena_trends.py
uv run python ../cases/ana/check_ana_channels.py
```

Elena’s script resolves its bundled input relative to the script and checks the prepared SHA-256 before independent calculations. The documented relative command and an absolute-script invocation from another working directory produced matching output in the extracted-source check. This is prepared-data case verification, not original-workbook verification.

R5 original-source verification requires an untouched publisher workbook, approximately 50.8 MB, not bundled in the submission ZIP:

```text
uv run python ../verification/check_original_workbook.py --download --output-dir ../verification/r5-output/submission-rerun
```

This command downloads the original input itself and requires network access on the first run. Publisher URL: https://datacatalogfiles.worldbank.org/ddh-published/0037898/DR0095523/rpw_dataset_2011_2025_q3.xlsx . Required filename `rpw_dataset_2011_2025_q3.xlsx`, 50,780,339 bytes, SHA-256 `f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`.

Alternatively supply an existing untouched copy:

```text
uv run python ../verification/check_original_workbook.py --workbook PATH_TO_UNTOUCHED_WORKBOOK --output-dir ../verification/r5-output/submission-rerun
```

The December 4 Git-free extraction completed the official download workflow and **24,149 comparisons with zero failures**. Its copy retrieval timestamp is `2026-12-04T17:06:37.674918+00:00`; this is not the publisher release date or the historical project-copy retrieval date. An unaccompanied older copy’s retrieval date remains unknown. A changed/withdrawn publisher file must not be silently substituted or its expected fingerprint changed to force a pass. Use an evidenced pinned copy and retain its provenance.

Expected answers are calculated independently from original publisher rows; app/case functions supply observations for comparison. This verifies audited calculations, not every quote’s factual accuracy or all possible future results. See `verification/r5-output/closure-6019e2a/README.md`, `documentation/evidence/r5-run/` and `documentation/evidence/verification-record.md` for definitions, selections, differences and reproduction records.

## Data, score interpretation and current scope

Bundled prepared input: `prof-build-M2/data/rpw_usa_clean.csv.gz`, SHA-256 `fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`. The modern original sheet has 204,469 rows; the app’s defined population retains 29,542 unique USA-origin service IDs, 37 observed survey periods and 42 corridors. Older/non-USA rows are outside this population. Optional ACS B05006 context is supplied through bundled evidence files; acquiring a fresh official source copy can require internet. It is not required for the opening Cost & disclosure mode.

Cost & disclosure uses two-thirds normalized cost and one-third non-transparent quote share. **In 2025 Q3 all 1,010 quotes across the 42 corridors are transparent**, so disclosure contributes zero and the retained internal combined-score order is exactly cost order. The deployed release withholds that redundant combined result and scoring status in the comparison, technical views and HTML. It presents costs, counts and disclosure separately, preserving internal values and order.

Disclosure varies in other supported historical selections. Read-only prepared-data checks for 2017 Q1 and 2021 Q1 show differing disclosure shares and combined orders that differ from cost-only orders with the cost reference held fixed. The original-source ledger separately corroborates Mexico’s 2017 Q1 share of 1/26. The diagnostic ranking checks are not a new original-workbook verification or a priority recommendation. This explanation **does not eliminate the latest-quarter rubric risk**, validate the nominal weights or justify changing a user’s period to obtain a more favorable example.

The team’s **current**, not retroactively attributed, scope decisions are:

- **O1:** Defer the additional payment/rates/proceeds view. It needs defensible mapping of payment fields, currency/rate units, basket and quoted charges; prospective recipient amounts also require current terms. Existing payout/cost components remain available.
- **O2:** Defer payout-currency classification pending defensible source mapping. Do not infer currency from country, cash/bank payout method or rate=1 alone.
- **O6:** Preserve the explanation and deferral of additional scenario/ceiling UI. The subsequent authorized publication guard withholds a redundant result only under its tested narrow condition; it does not manufacture a varying component or validate weights. The browser’s response to typing an out-of-range weight such as 1.5 remains explicitly unverified, not fixed or reproduced.
- **O8:** Retain the documented Korea/Iran/Taiwan RPW-coverage limitation and defer the app notice. ACS population cannot fill missing price surveys or establish remittance need.
- **O9:** The subsequently authorized test-only repair is implemented and checked under cp1252 and UTF-8; retain the documented UTF-8 instructions. This supersedes the earlier unmade status, not the historical record. No export-generation repair or rubric guarantee is claimed.

Previously reconciled composition analysis, negative-total cautions/open reference-rate concern, provider-name evidence and paired-basket case analysis retain their recorded scope. CR-11/12/14 remain open rather than being relabeled implemented or rejected. No optional item is automatically converted into a new mandatory feature.

Survey composition varies. Missing 2025 Q2 remains a gap. Non-transparent and missing costs are excluded from cost medians, not disclosure denominators. One-to-five cautions do not establish reliability above five. Above-100% costs, retained-profile duplicates and component residuals are disclosed without altering published records. Sampling units, source accuracy, rate meanings and publisher rounding remain unresolved source questions. Current prices and recipient suitability require current provider evidence and human judgment.

The separately supplied narration-and-screen review identifies the video’s user/alternatives, chosen option at approximately 3:49–3:57 and next action at 4:03–4:11. It is distinct from independent frame inspection; the original video bytes are unchanged. Full narrated-action coverage is not established solely by these timestamps; recorded deployment identity is supported separately by the supplied host evidence.


Export consistency relies on the recovered historical 46-row/18-column Mexico CSV, three-row MoneyGram CSV and complete Mexico/Nepal/Cuba HTML checks against saved results. Their file hashes were rechecked without rerunning calculations; the historical checks retain their dates and scope. An unlocated, separately named CSV/HTML pair is not used to claim pairwise agreement. See [export provenance](documentation/evidence/final-review/export-evidence.json).


The [historical video checklist](documentation/evidence/final-review/video-checklist.md) separates supplied narration review from frame observations. Austin is preparing the final live recording and Edison will independently cross-check it; neither recording completion nor continuous sound-and-action review is claimed here. See [final media/PDF handoff](documentation/FINAL-LIVE-HANDOFF.md).


## Deployed presentation remedies and verification status

The saved-result publication guard applies only to Cost & disclosure, positive cost weight, complete positive-weight components and finite internal scores, with zero disclosure contribution for every saved corridor. Zero disclosure weight contributes zero without imputing a missing zero-weight component. Nonzero constant disclosure, varying disclosure, zero cost weight, other modes and unavailable applicable components retain their existing behavior. Ranking agreement alone is never the trigger. Configured mode and weights remain provenance. This narrow remedy does not certify every possible composite-selection state or guarantee a rubric score.

All affected result tables now use semantic headers and explicitly formatted cells as their standard view. Use the labeled numeric/date sort, descending control and 25-row page control. Ties retain original row identity; missing values sort last. Each current-view CSV includes all pages in the selected raw-value sort order, with full numeric precision and empty unavailable fields. Raw disclosure-share CSV values retain a clearly labeled 0-to-1 unit; visible cells use percentages. Copying table cells copies formatted text. Native grid header sorting/fullscreen/column menus are no longer offered. Provider searches scope current-view CSVs; full HTML briefings retain all saved provider rows. Historical native-grid downloads and local explicit downloads are distinct evidence.

**Verified public release:** `e09b2d02bf877b47b347573e9a5191694d59f307`. Fresh default Mexico / 2025 Q3 / USD 200 results appear automatically (4.485%, 46 eligible of 46). Standard semantic cell text, numeric sorting, provider pagination 25 + 21 without overlap, “MoneyGram 2025 Q3” search 3/46, stale-setting export blocking and Update recovery to USD 500 (3.040%, 45/46) were observed. Mexico negative-cost, Cuba four-quote and Nepal 100.33% cautions remain. All-corridor 2017 Q1 retains combined-score publication with varying disclosure. Actual CSVs contain 46 original-order, 46 sorted and 3 filtered rows; complete HTMLs contain 46 Mexico, 4 Cuba, 31 Nepal and 496 all-2017-Q1 rows despite view-only search. Saved-ID/order/cost/payout comparisons report zero failures. See [live evidence](documentation/evidence/deployment-e09b2d0/README.md). This is accessibility-tree/keyboard inspection, not actual screen-reader testing or new original-workbook verification.

Existing R5 source-number, R6 deliberate-error and R10 Git-free verification remain applicable to unchanged numerical logic and inputs. New presentation behavior has separate regressions and live evidence. Austin’s final recording and Edison’s continuous audio/action review remain pending; original video bytes are unchanged. If integration changes any video-dependent document statement, update its editable source and rebuild/reconcile/check the affected PDFs before packaging.


Approved candidate final correct-code test result: **247 passed in 87.33 seconds**, after the recorded quarterly-warning duplication correction. The prior 220-pass encoding/release records are historical, not this run. No original-workbook or numerical mutation replay was needed for unchanged calculations.
