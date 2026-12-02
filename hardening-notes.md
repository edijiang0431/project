# Hardening notes

## R5 — original-workbook verification (Kanishk)

User chose direct calculation from the original workbook before implementation. Reason, copied exactly:

> The values are more likely to be accurate and the workbook already contains the relevant formulas and data

The checker computes statistics itself from published quote values; workbook formulas for dashboard summaries are not assumed. User requested “Finish R5” and authorized pushing to the team branch. Based on the newly fetched integration branch `40a495f`, preserving teammates’ merged work. No app arithmetic or prepared data is changed.

### R5 first run and correction

The first original-workbook check reached the supporting service-profile comparison, then stopped with `decimal.InvalidOperation` when attempting to convert an unavailable common-profile median to Decimal. The original workbook mixes numeric cell representations that the prepared CSV makes uniform. Added semantic Decimal normalization only to numeric profile-key fields; missing medians remain missing and become failed comparisons instead of conversion errors. Source workbook and app code are unchanged. The next run must establish the resulting profile counts rather than assume they match.

### R5 passing run on integrated snapshot

Command from prof-build-M2: `.venv/bin/python ../verification/check_original_workbook.py`. Completed successfully: 23,935 numeric/state/identity comparisons, zero failures. Expected price values are read from all 204,469 rows in the untouched modern worksheet, independently selecting 29,542 USA rows. The matching original-source SHA-256 is f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8. Source date, filename and size are in verification/r5-output/source-provenance.json. Full stdout and side-by-side comparison ledger are committed evidence candidates, not a count of tests or survey respondents.

Section 3.9 was added to validation.md and as a three-page R5 supplement before Part 4 in validation.pdf; original report pages remain intact. The standalone supplement is verification/r5-validation.pdf. The first PDF-render attempt could not import mistune in the bundled environment; a read-only import path to the existing app environment supplied that pure-Python parser. Re-render then succeeded. This was a document-building dependency issue, not an app/checker failure.

The user explicitly requested publishing their individual my-contribution file on the team branch. It is published separately on integration/module13-team, with .gitattributes export-ignore there keeping it out of source-archive submission ZIPs. The individual file is not part of this R5 branch. No student reasons or Part B text were changed.


### Destination correction

User instructed R5 to target feature/mvp-change-requests, with the individual record kept on integration/module13-team. Rechecking the MVP branch independently; integrated-branch counts above describe an earlier run and will not be misrepresented as the target-branch result.

### R5 final destination and matching evidence

Final target: origin/feature/mvp-change-requests, base 1bb8577. A dedicated fix/r5-original-workbook worktree preserves separation from teammate integration work. Ran the same checker against this exact MVP app: **20,741 comparisons, zero failures**. The earlier integrated run had 23,935 comparisons because it additionally checked the 3,194 payout-field values carried by R1; the MVP branch lacks that result field. No scalar calculation or data disagreement was hidden by this count change. The final committed comparison ledger, summary, stdout and Section 3.9 evidence all come from the requested MVP branch.

A separate exported integration snapshot without a .git directory also ran the checker successfully (23,935 comparisons, zero failures), proving the new checker does not depend on Git history. This does not fix the separate R10 case script, which remains another work item.

Rendered and visually inspected all three R5 PDF pages: methods/provenance/command, side-by-side values and discrepancy explanation, exact output and source-record inspection. Original report pages are preserved. Poppler initially produced fontconfig/cache errors; a working alternate renderer was used for visual QA. No app code or prepared data changed.

Git initially treated the rewritten PDF as text and reported trailing whitespace in valid PDF xref entries. Marked only the two R5-touched PDF paths as binary in .gitattributes, preventing text newline conversion and irrelevant whitespace diagnostics. The PDF bytes were not trimmed.

### R5 clean-export verification, requested MVP branch

Created a Git archive of the target MVP snapshot, added the two new R5 script files, and verified the directory has no .git history and initially no original workbook. Ran the existing app environment Python against the exported checker with `--download`. It downloaded the pinned official workbook successfully and exited 0: **20,741 comparisons, zero failures**. Its entire comparison ledger is byte-identical to the requested-branch local ledger. Preserved full stdout in verification/r5-output/archive-check-output.txt and its new download provenance in archive-source-provenance.json. No workbook/Git cache was needed for that run.

The final report has 50 pages: the 47 previous pages retain identical content streams, with the three R5 pages inserted before Part 4. All R5 pages were rendered and inspected. App source, dependencies and prepared data are unchanged; no full app-suite rerun was necessary for this documentation/checker-only change. The earlier baseline suite was 129 passed; this is separate from the 20,741 scalar comparisons. Remaining final-project feedback and live release checks are not declared complete by R5.
