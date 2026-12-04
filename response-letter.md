# Response to the professor’s RemitRight LA feedback

> **Verified live application and updated demo.** This documentation describes deployed release `e09b2d02bf877b47b347573e9a5191694d59f307` and its checked public behavior. The replacement demo is included at repository-root demo.mp4 (4:44, with an audio track). The team identified it as the updated recording. Full narration-to-screen review is not independently documented here.

<!-- Final report page locators are generated from the report page map; build evidence in documentation/PDF-HANDOFF.md. -->

December 4, 2026. This letter refers to validation.pdf, reconstructed from the supplied authoritative45-page report and updated with the agreed revisions. It preserves the cases’ attribution and correct evidence. The older50-page repository report was not used as replacement prose. Logical section locators identify the evidence for each response.

<!-- All20numeric page locators are reconciled by documentation/reconcile_report_pages.py. -->

The responses distinguish implementation, independent numerical verification, public observations and limits. The verified public release is `e09b2d02bf877b47b347573e9a5191694d59f307`. It changes result publication and standard semantic presentation without changing calculations,data,dependencies,weights or internal scores. The five UTF-8 reads in three test files remain; their repair did not change assertions or fix export generation. New presentation regressions are separate.

The [supplied original startup log](documentation/evidence/deployment-e09b2d0/streamlit-log-20261204T210733Z-original.txt) identifies the public app, watched `feature/mvp-change-requests` branch and `prof-build-M2/streamlit_app.py` entrypoint. New startup: December 4, 2026, 21:06:39 UTC (13:06:39 PST); server start: 21:07:02.493 UTC. Its final untimestamped runtime line records `e09b2d02bf877b47b347573e9a5191694d59f307`. No later deployment appears in this log. The 21:07:33.935Z filename is export metadata, not the exact SHA-line time or proof of an indefinitely later state. Earlier 7dbb343 entries and the [earlier configuration capture](documentation/evidence/deployment-2026-12-04/README.md) remain historical evidence. Public behavior and actual downloads were checked separately after the new startup; identity is not inferred solely from visible features. Optional dispositions below remain current decisions, not invented historical ones.

## R1.1 — Show how each quote is paid out

**Implemented.** The provider table and complete HTML briefing expose the published recipient payout method. Recorded Mexico, 2025 Q3, USD 200 evidence contains 46 service IDs, with 31 Cash, 14 Bank account and one Own/partner Bank account payout. The cash-pickup case uses this historical evidence while still requiring current provider eligibility, location, identification and timing checks. Sender access and recipient payout are distinct.

Evidence: `prof-build-M2/tests/test_recipient_payout.py`; provider schema and HTML rendering; recorded complete exports.

Report section: §2.3 and feedback-disposition appendix (R1).

[Report pp. 21–23, 46–48](validation.pdf#page=21) <!-- report-source-pages: 16,17,18,40,41 -->

## R2.1 — Flag results resting on few quotes

**Implemented, including both lettered checks.**

- **a) Rankings:** A nearby caution accompanies corridor medians based on 1–5 eligible cost quotes.
- **b) Quarterly results:** Cautions use each corridor-quarter’s eligible count and retain the complete grouped warning lists; a large pooled count does not suppress thin quarterly results.

Zero eligible costs have a separate unavailable-median explanation; six is outside the caution rule, not certified reliable. Tests cover 0, 1, 5 and 6, pooled versus quarterly groups, and unchanged calculations. Recorded public examples include Cuba (4) and Somalia (5); relevant cautions also appear in saved HTML. The threshold is descriptive, not statistical validation.

Evidence: `test_small_sample_cautions.py`, quarterly regression coverage and saved-briefing tests under `prof-build-M2/tests/`.

Report section: §4.2 and feedback-disposition appendix (R2).

[Report pp. 45, 48–49](validation.pdf#page=45) <!-- report-source-pages: 39,41,42 -->

## R3.1 — Compare a named current tool for the same decision

**Same-decision comparison documented.** Part 1 compares the World Bank RPW U.S.–Mexico corridor page with a CHIRLA educator’s historical workshop question. Source records provide service terms; the app brings together the same-quarter/basket channel counts, 29 Internet-only and 15 Counter-only observations, their 0.590-percentage-point difference, underlying records and saved settings. The educator preparing that qualified explanation is the user who benefits from the combined inspection/briefing workflow. This is a reasoned task assessment, not measured adoption or time savings. Current provider quotes remain necessary for today’s transfer.

Report section: §1.5 and §2.2.

[Report pp. 4–5, 16–20](validation.pdf#page=4) <!-- report-source-pages: 3,12,13,14,15 -->

## R3.2 — Give supported reasons for unbuilt features

**Current scope rationale documented; historical attribution kept bounded.** National annual flow estimates do not directly identify Los Angeles workshop audiences or their channel use; a useful join requires defensible geographic/time alignment and coverage mapping, rather than being impossible. A common researcher-rating rubric requires staff-defined criteria and evidence of consistent use. The app already offers optional real ACS population context and a documented-rating template; population is not remittance participation, CHIRLA membership or validated campaign need.

Fixed-profile, paired-basket and company-weighted analyses need appropriate populations or mappings. Current transaction suitability needs current provider evidence. These are supported reasons for the bounded workflow, not invented retrospective design research. Section 1.6 now distinguishes present supported rationale from a retrospective account of every original design decision.

Report section: §1.6.

[Report pp. 4–6](validation.pdf#page=4) <!-- report-source-pages: 3,4 -->

## R4.1 — Show selections in every case screenshot

**Applied-selection final-live captures refreshed.** December 4 public-release figures show Elena’s applied window/pooled and quarterly results, Ana’s channels/gap, the six-row Western Union payout view, both Lea baskets, IFAD’s descriptive ranking with separate policy/caution capture, and the automatic default. Original assets remain historical. Runtime identity comes from the supplied log plus separately observed behavior, not screenshot appearance alone.

Evidence: `report-assets/final-live-e09b2d0/manifest.json`, existing case figures and screenshot evidence records.

Report section: Part 2, all five case figures.

[Report pp. 7–31](validation.pdf#page=7) <!-- report-source-pages: 5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,quarter-values-table,quarter-values-figure -->

## R5.1 — Check main results from the original publisher workbook

**Implemented, with both lettered checks supported.**

- **a) Independent repository verification:** `verification/check_original_workbook.py` and its original-source reader calculate expectations from the pinned untouched publisher workbook using independent grouping and Decimal arithmetic. Application/case code supplies observed comparison outputs, not the expected answers. Git history is unnecessary.
- **b) Report evidence:** §3.9 and the main-results crosswalk identify the input, command, 13 audited result groups, independent-versus-observed values and explained differences. The revised report gives the detailed side-by-side evidence.

The original file is `rpw_dataset_2011_2025_q3.xlsx`, 50,780,339 bytes, SHA-256 `f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`. The December 4 Git-free extraction also completed a fresh official `--download` run: **24,149 comparisons, zero failures**, with copy retrieval recorded at `2026-12-04T17:06:37.674918+00:00`. Historical totals 20,741 and 23,935 remain distinct from the expanded count. Tiny floating-point representation differences do not change results within the recorded tolerance; counts, labels, membership and ordering compare exactly.

This verifies audited calculations, not the factual accuracy of every publisher quote, sampling units or unresolved rate/component conventions. Evidence: `verification/r5-output/closure-6019e2a/` and `documentation/evidence/r5-run/`.

Report section: §3.9 and main-results crosswalk (Appendix A).

[Report pp. 38–41, 50–53](validation.pdf#page=38) <!-- report-source-pages: 32,33,34,35,43,44,45 -->

## R6.1 — Show tests catching wrong main results

**Implemented and supported by recorded deliberate failures.** The R6 mapping covers 13 main-result groups and 38 deliberate faults: 37 assertion failures and one production selection-guard rejection, followed by restored passing checks. Separate quarterly mean-for-median evidence includes wrong results 3.6667 instead of 1 and 30 instead of 15. Other recorded failures include a channel mean of 4.381724137931035 instead of the expected 4.01 and incorrect dollar scaling.

Evidence: `verification/r6/README.md`, raw mutation/restoration logs and tests. The correct-code suite recorded **220 passes in 91.30 seconds** on the Git-free `7dbb343` snapshot. This baseline pass is separate from the historical fault injections. The current presentation candidate recorded 247 passes in 87.33 seconds; unchanged numerical mutation targets did not need replay. The fresh test-only repair candidate separately passed all 220 tests in 92.36 seconds; calculation assertions and mutation targets remain unchanged. The evidence is bounded to the demonstrated mechanisms, not universal protection against every possible error.

Report section: §4.1 and test-change inventory (Appendix B).

[Report pp. 42–44, 52–53](validation.pdf#page=42) <!-- report-source-pages: 36,37,38,45 -->

## R7.1 — Hardening in all five categories

**All five categories have recorded evidence; their scopes remain explicit.**

- **a) Heavy everyday use:** Repeated updates/exports cover 29,542 quotes. Recorded paired local broad-update timings changed from 12.549/12.245 seconds to 8.847/9.020; isolated server-fragment exports took 12.186/11.652 seconds. These do not establish concurrent or long-duration capacity, or end-to-end network latency.
- **b) Unusual selections:** Checks cover empty/explicit-all selections, malformed or invalid evidence, invalid weights and contradictory bounds. Pending analytical settings retain saved results and block stale briefing creation. This covers the recorded recovery paths, not every possible interaction.
- **c) Tiny groups:** Tests cover 0/1/5/6; public observations and HTML checks cover actual thin groups. Missing results remain unavailable rather than zero; counts above five are not certified representative.
- **d) Data problems:** Scope-specific cautions disclose above-100% historical costs, identical retained profiles and component discrepancies. The Nepal 100.33% example, 18 retained-profile groups and four USD 200/two USD 500 diagnostic component residuals are recorded. Published values/rows are retained. Sampling identities, source accuracy, actual rounding and rate meanings remain unresolved source questions, not silently repaired or universally declared inherent.
- **e) Consistency:** Broad-export checks preserve six result frames, 29,542 provider IDs in order, provider cells and embedded charts. The recovered full CSV’s828cells agree with saved results; separate HTML checks preserve46Mexico,31Nepal and4Cuba provider records/order/costs/payouts and relevant cautions. This does not claim an unlocated CSV/HTML pair was joined. View-only search does not truncate the complete briefing.

Evidence: `verification/r7/` and hardening notes.

Report section: §4.2–4.4.

[Report pp. 45–47](validation.pdf#page=45) <!-- report-source-pages: 39,40 -->

## R8.1 — Final-live decision video

**Updated recording included at repository-root demo.mp4, approximately 4:44.** The observations below apply to the earlier recording.

- **a) Narration/actions:** Independent frame inspection observes readable channel values, the 0.59-percentage-point/USD 1.18 comparison, provider inspection and HTML creation. The supplied narration/screen-review summary identifies key decision passages; it does not itself enumerate every narrated action. Complete action-to-screen coverage is not claimed from that summary alone.
- **b) User decision and next step:** A separately supplied review of transcribed narration and screen content identifies the user and alternatives, the chosen option at approximately **3:49–3:57**, and the next action at **4:03–4:11**. This is supplied review evidence, distinct from independent visual inspection; no independent coordinator audio review or invented transcript quotation is claimed.

Evidence: historical original in repository history; `documentation/evidence/supplied-video-review.md`; the compact timestamp checklist in report §4.4.1 and `documentation/evidence/final-review/video-checklist.md`. No continuous audio/action verification is inferred from sampled frames.

Report section: §4.4.1 and feedback-disposition appendix (R8).

[Report pp. 46–49](validation.pdf#page=46) <!-- report-source-pages: 40,41,42 -->

## R9.1 — Opening readability

**Implemented and verified on the public release with standard semantic tables.**

- **a) Startup:** A fresh session automatically shows the default Mexico results, with 46 eligible quotes and median 4.485%, without requiring Update.
- **b) Numbers:** The deployed release replaces affected numeric grids with standard semantic tables whose actual cell text is formatted. Existing raw-value sort/pagination is retained and explicit CSV downloads preserve full precision across all current-view pages. There is no affected numeric-grid alternate. Native grid menus/fullscreen/header sorting are replaced by labeled controls. Public DOM/accessibility-tree and keyboard checks confirm formatted cells; actual screen-reader testing is not claimed. Exact machine-readable exports intentionally retain precision.
- **c) Headers:** Result tables use meaningful labels and units in place of code-derived headers.

Evidence: startup/display/accessibility tests and recorded public observations.

Report section: §4.4 and feedback-disposition appendix (R9).

[Report pp. 46–48](validation.pdf#page=46) <!-- report-source-pages: 40,41 -->

## R10.1 — Reproducible Elena verification in the hand-in

**Implemented and verified without Git history.** Elena’s reconstructed independent script reads the bundled prepared input using a script-relative path and validates its fingerprint. It imports no application calculation helpers. Both the documented relative command and execution by absolute script path from another working directory passed with matching output in the extracted release.

From `prof-build-M2`: `uv run python ../cases/elena/verification/verify_elena_trends.py`.

This is prepared-data case verification, separate from R5 original-workbook verification. The extracted review package preserved the tested application bytes and contains no Git metadata.

Report section: §2.1 verification and feedback-disposition appendix (R10).

[Report pp. 13–14, 48](validation.pdf#page=13) <!-- report-source-pages: 9,10,41 -->

## O1 — Sender payment, rates and recipient amount

**Current decision: defer the additional payment/rates/proceeds view.** Existing payout and historical cost components remain available. An additional view needs defensible mapping of sender-payment fields, source currency/rate units, selected basket and quoted charges to the amount actually received. A prospective transaction also needs current terms. Existing source fields are not assumed absent, but they must not be conflated or used to invent a recipient amount. This is the team’s current scope decision, not a claim about its original rationale. No new cash-tax calculation or current tax advice is added to historical quotes.

[Report pp. 6, 21–23, 48](validation.pdf#page=6) <!-- report-source-pages: 4,16,17,18,41 -->

## O2 — U.S.-dollar payouts and currency mix

**Current decision: defer payout-currency classification pending defensible source mapping.** Recorded cash/bank payout method does not itself identify currency. Country or a rate of one is not sufficient on its own to classify payout currency. Source fields, definitions and units need an evidenced mapping before a currency split is asserted. The source question remains open; no classification or source correction is claimed implemented.

[Report pp. 6, 48–49](validation.pdf#page=6) <!-- report-source-pages: 4,42 -->

## O3 — Composition changes and pooled reversals

**Existing qualified case analysis retained; built-in diagnostic absent.** Elena’s profile matching and start-period sensitivity are supporting analyses. Pooled dashboard medians describe combined quote rows, not unchanged products. The report’s documented scope distinguishes the matching population from dashboard summaries; CR-11 remains open. No built-in composition/reversal diagnostic, future implementation promise or historical rejection is claimed.

[Report pp. 6, 13–15, 48–49](validation.pdf#page=6) <!-- report-source-pages: 4,9,10,11,42 -->

## O4 — Negative costs and unusual reference rates

**Negative-total cautions adopted; reference-rate concern remains open.** Saved app results and HTML retain the count, lowest cost, service ID and quarter while preserving published values. A general rate-outlier or negative-margin-only annotation is not claimed implemented. The earlier reference-rate warning was deliberately removed; investigation is not a verified source correction or complete resolution of O4.

[Report pp. 45–49](validation.pdf#page=45) <!-- report-source-pages: 39,40,42 -->

## O5 — Firm breadth and concentration

**Raw-name evidence retained; app enhancement absent.** Provider inspection and the IFAD case expose recorded provider names and supporting counts. The app does not consolidate parent companies/brand aliases or add a largest-firm-share panel. A company-weighted result needs an ownership map and a justified weighting rule; sample composition is not market share. CR-14 remains open.

[Report pp. 6, 28–29, 48–49](validation.pdf#page=6) <!-- report-source-pages: 4,23,24,42 -->

## O6 — Score interpretation

**Current decision: retain the limitation explanation and defer additional scenario/ceiling UI; subsequent deployed remedy: suppress the redundant combined result under a narrow saved-result policy.** The stated arithmetic is correct: S = (2/3) relative cost + (1/3) non-transparent quote share. In 2025 Q3 all 1,010 quotes across 42 corridors are transparent. The disclosure term is therefore zero, and the retained internal combined-score order is exactly cost order. The deployed release withholds Score/status and weighted contributions in summary, technical and HTML views when the narrow rule applies, showing costs/counts/disclosure separately. Configured weights, calculations and row order remain unchanged. Verified public behavior and saved HTML confirm this publication policy.

Disclosure is not constant throughout the supported data. Read-only prepared-data calculations for all corridors, USD 200 and the same weights in 2017 Q1 and 2021 Q1 found varying disclosure shares and combined orders different from cost-only orders, with the cost reference held fixed. The existing original-workbook ledger separately corroborates Mexico’s 2017 Q1 share of 1/26. The newer diagnostic ranking comparisons are prepared-data checks, not a new original-source verification or new priority recommendation.

This bounds the finding. The deployed publication remedy addresses the demonstrated redundant result; it does not establish validated weights or universal composite-score rubric compliance. Other modes, nonzero constant disclosure and unavailable components are not silently reinterpreted. No formula, default period or data was changed to find a more favorable example. Additional scenario/ceiling interfaces are deferred. **Browser behavior after typing an out-of-range weight such as 1.5 remains explicitly unverified**; it is not claimed repaired or reproduced.

Evidence: component/default-weight implementation; `documentation/evidence/combined-score-evidence.json`; existing original-source ledger.

[Report pp. 2–5, 28–29, 36–37, 48–49](validation.pdf#page=2) <!-- report-source-pages: 2,3,23,30,42 -->

## O7 — Same-quote baskets

**Existing paired case analysis retained; built-in paired panel absent.** Lea compares 57 matched records: 50 favor two larger transfers, six tie, one favors five smaller transfers, with a median paired advantage of USD 13.10 under historical repeated-price assumptions. Separate pooled medians use different eligible populations and give USD 11.00. These are distinct results, not interchangeable switching savings. The report documents that population/assumption difference; CR-12 remains open.

[Report pp. 6, 24–27, 37, 48–49, 51](validation.pdf#page=6) <!-- report-source-pages: 4,19,20,21,22,31,42,44 -->

## O8 — Large Los Angeles communities outside RPW coverage

**Current decision: retain the documented coverage limitation and defer the app notice.** The ACS context includes Korea, Iran and Taiwan, while the prepared RPW U.S.-origin corridor coverage does not. ACS population cannot supply the missing price observations or establish remittance participation, low need or low cost. No integrated app notice or inferred price for these corridors is claimed.

[Report pp. 48–49](validation.pdf#page=48) <!-- report-source-pages: 42 -->

## O9 — Encoding and video length

**Authorized test-only encoding repair implemented.** Five exported-HTML reads in three test files now explicitly specify UTF-8, matching the unchanged writer. Assertions and expected values are unchanged. Fresh candidate `5c4543b`: five affected tests pass under cp1252 (13.75 seconds) and UTF-8 (11.34 seconds); the full suite passed 220 tests in 92.36 seconds. This repairs test decoding, not export generation. Exact commands/evidence are in `documentation/evidence/encoding-repair/`. Keep the documented setup. From `prof-build-M2`:

```powershell
$env:PYTHONUTF8 = "1"
uv run pytest -q --basetemp ../../pytest-temp
```

For a POSIX shell, set `export PYTHONUTF8=1` before the same pytest command. The new full-suite run and both encoding-mode checks were on Windows; a fresh POSIX or genuine GBK-default host run is not claimed. The explicit arguments now repair the five reads themselves; the environment setting is retained for consistency. No export-generation fix, universal portability guarantee or rubric-compliance guarantee is implied. The prior 220-pass/91.30-second run remains a separate pre-repair record.

The original approximately 4:44 recording and its timing review are historical evidence. The replacement demo is included at repository-root demo.mp4 (4:44, with an audio track). The team identified it as the updated recording. Full narration-to-screen review is not independently documented here.

[Report pp. 48–49, 52–53](validation.pdf#page=48) <!-- report-source-pages: 42,45 -->

## Remaining qualifications

All optional dispositions are recorded as current decisions. The historical latest-quarter combined result had the stated one-varying-input rubric exposure. The deployed release suppresses its publication under the authorized narrow rule; public verification passed, while rubric interpretation remains uncertain, and documentation does not guarantee compliance. The fresh owner log supports recorded e09b2d0 and its watched source within the documented startup chronology; separate public checks confirm release behavior. The supplied video review identifies the stated key decision passages but its summary alone does not enumerate every narrated action. Typed-weight behavior remains unverified. The explicit test-only encoding repair is implemented and verified as described under O9. Source accuracy, sampling identities, rate units and component conventions remain unresolved where recorded.

The exact CSV/HTML pair originally named in the supplied report remains unlocated; its unsupported pairwise-equality claim is no longer used in the report. The recovered 46×18 CSV/three-row MoneyGram CSV and Mexico/Nepal/Cuba HTMLs support the saved values, payouts, cautions and complete-record scope actually audited, as described in report §4.4. The full CSV’s 828 cells were compared to saved results, not to the missing HTML. Original-source ledgers and the separate recorded verification outputs remain distinguishable from that record. Neither passing tests, historical screenshots nor this letter establishes full feedback completion. Completed fixes and already reconciled optional items are not reopened for confirmation.


No independent audio listening was available for any portion of the approximately 4:44 recording. The supplied review covers the stated key passages; a full action log for 0:22–3:49, 3:57–4:03 and 4:11–4:44 is not available, and none of those intervals is declared defective. Recorded e09b2d0 identity and public checks now support the deployed narrow remedy. The original-video review remains historical; The replacement demo is included at repository-root demo.mp4 (4:44, with an audio track). The team identified it as the updated recording. Full narration-to-screen review is not independently documented here.


## Verified public release and final-material handoff

**Verified public release:** `e09b2d02bf877b47b347573e9a5191694d59f307`. Fresh default Mexico / 2025 Q3 / USD 200 results appear automatically (4.485%, 46 eligible of 46). Standard semantic cell text, numeric sorting, provider pagination 25 + 21 without overlap, “MoneyGram 2025 Q3” search 3/46, stale-setting export blocking and Update recovery to USD 500 (3.040%, 45/46) were observed. Mexico negative-cost, Cuba four-quote and Nepal 100.33% cautions remain. All-corridor 2017 Q1 retains combined-score publication with varying disclosure. Actual CSVs contain 46 original-order, 46 sorted and 3 filtered rows; complete HTMLs contain 46 Mexico, 4 Cuba, 31 Nepal and 496 all-2017-Q1 rows despite view-only search. Saved-ID/order/cost/payout comparisons report zero failures. See [live evidence](documentation/evidence/deployment-e09b2d0/README.md). This is accessibility-tree/keyboard inspection, not actual screen-reader testing or new original-workbook verification.

Existing R5/R6/R10 evidence remains valid for unchanged calculations/inputs; no expensive source or mutation replay was repeated. The approved candidate full suite passed 247 tests in 87.33 seconds. The historical original demo and screenshot assets remain retained. Both PDFs are rebuilt from their editable sources, with report locators reconciled. The replacement demo is included at repository-root demo.mp4 (4:44, with an audio track). The team identified it as the updated recording. Full narration-to-screen review is not independently documented here. See [handoff](documentation/FINAL-LIVE-HANDOFF.md).
