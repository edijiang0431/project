# Final live documentation and Edison handoff

Current documentation branch: `docs/final-live-e09`, based on verified public runtime `e09b2d02bf877b47b347573e9a5191694d59f307`. Runtime, tests, calculations, data and dependencies match that release; no changes to those files in this documentation pass. The five explicit UTF-8 reads in three test files remain. Fallback e3592d7 and the unrelated integration checkout are preserved.

## Completed

- Supplied startup log and actual browser downloads preserved under [deployment evidence](evidence/deployment-e09b2d0/README.md), with hashes, chronology and actual zero-failure output comparisons. The log records the watched branch/entrypoint, server start December 4 at 21:07:02.493 UTC / 13:07:02.493 PST, then the untimestamped full e09 SHA. No later deployment appears in this supplied copy.
- Eleven unedited final-live figures with applied settings are in [the figure manifest](../report-assets/final-live-e09b2d0/manifest.json). Elena pooled/chart/quarterly values, Ana channels/differences, cash-payout provider view, both Lea baskets, IFAD ranking/policy/cautions, and default opening replace affected figures in validation.md. Valid unchanged supporting figures and all original historical assets remain.
- Standard semantic table cell text, keyboard access, numeric sorting, stable pages, precise current-view CSV and complete saved HTML were checked. No actual screen-reader test is claimed.
- Root README.md, validation.md and response-letter.md reflect the live release. Required and optional numbering is preserved. Numeric report locators still reference the unchanged baseline PDF until the final build.
- Approved code recorded 247 passes in 87.33s. No new code/test changes: this pass reuses that evidence, R5 original-workbook results, R6 deliberate-failure records and R10 Git-free checks. No expensive reruns.

## Exact information required from Edison

1. The actual replacement MP4 path/file, final filename, measured duration and recording date/time zone. Preserve original demo.mp4; supply the replacement under a separate name. SHA-256 can be computed during coordinator integration.
2. Final script/transcript and observed timestamps (not target shot windows) for public address bar; applied Mexico/2025 Q3/USD200; 4.485%/46; standard channel table (4.01%/29,4.60%/15,4.73%/2); 0.59 percentage points/USD1.18; access checklist; actual Western Union search/payout inspection; any actual downloads.
3. Explicit user decision and options: should the historical channel comparison occupy the whole workshop or one section? Identify the chosen one-section answer and the concrete next action: draft the section, obtain current quotes/terms and ask access/recipient questions.
4. Continuous beginning-to-end playback WITH SOUND by a named reviewer, date, checked interval and any actual audio/action mismatch or unreadable number. If incomplete, identify the exact unchecked intervals/actions. Do not label a script, metadata or still frames a completed audio review.
5. For any narrated downloads: actual new saved filenames, counts and observed contents. Do not claim six-row Western Union CSV / 46-row full HTML unless actually downloaded and inspected in that recording workflow. Prior coordinator downloads are separate evidence.

Edison owns script/recording. No recording is claimed complete here. No prerecorded/local UI may be labeled final public footage. Existing root demo.mp4 stays unchanged until the new file is supplied and integrated.

## Deferred PDF build — prepared, NOT executed

Both existing PDFs remain byte-identical to e09/e359 baseline and TEMPORARILY OUT OF SYNC with edited Markdown. This intermediate checkout is not submission-ready. Do not use its existing 50/7-page counts as a promise of final pagination. Once final video evidence and Markdown are settled, use the separate existing document-tool environment (ReportLab, Mistune, Pillow, PyMuPDF; no runtime dependency changes):

```text
python -B documentation/build_documents.py --root . --validation-only
python -B documentation/reconcile_report_pages.py --root .
python -B documentation/build_documents.py --root . --letter-only
python -B documentation/check_documents.py --root .
```

The reconciler expects all 11 required + nine optional locators and reads the newly generated report page map. Both scripts compile and the preflight checks that all referenced source-page markers exist; no build was run here. After building, render and visually inspect EVERY report and letter page, checking new figure scale/paired-image page flow, text/table bounds, numbering, links/destinations and exact Markdown/PDF content. Adjust documentation layout only if required, rebuild/reconcile again and repeat affected QA. Reconcile README final page counts and video duration. Keep combined-score scope/rubric uncertainty, unverified typed-weight behavior and unresolved source questions accurate. Do not assert universal compliance.

## Remaining sequence

Edison supplies file and review evidence → coordinator integrates video and final Markdown facts → authorized PDF generation/page reconciliation/every-page visual QA → final protected-file/snapshot consistency check → separately authorized publication/packaging. No new application repair is proposed or needed by these documentation checks. No push, merge, restart, redeploy or ZIP in this task.
