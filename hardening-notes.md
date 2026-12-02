# Hardening notes

## Main results checked for R2.1

- Current prepared data, USD 200, 2025 Q3: the new ranking caution list identifies Cuba (4 eligible cost quotes) and Somalia (5).
- Cuba across all selected quarters: the pooled ranking has no small-sample caution; the quarterly cost list identifies 29 affected points. These are different aggregation levels.

## Work list

- R2.1: implement the user's chosen nearby warning lists for 1–5 eligible cost quotes in the app ranking and cost trend. Preserve values, scores and markers; explain zero eligible costs separately. Implementation added; new tests pass. Full suite in UTF-8 mode has one pre-existing normalization failure; the user explicitly directed that it remain documented without changing scoring or its test during this refinement.

## Checks and findings

- Before implementation, ran `.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider tests/test_small_sample_cautions.py` from `prof-build-M2`: 8 failed, 2 passed in 11.99s. Missing zero/small-count messages, quarterly cautions despite a pooled count of six, and missing visible ranking warnings caused the failures.
- After implementation, same command: 10 passed in 6.79s. Includes counts 0/1/5/6, pooled versus quarterly counts, Streamlit AppTest visibility in both tabs, unchanged calculated tables and existing marker mode.
- Full suite in the sandbox: 1 failed, 103 passed, 35 errors in 87.87s. Setup errors included denied access to pytest's system temporary directory. Rerun with approved filesystem access: 2 failed, 137 passed in 86.95s. Failures: existing ACS export year-range assertion (test_acs_evidence.py:93), and pre-existing untracked selected-country normalization expectation (test_excluded_data_filtering.py:61, expected 0.0, actual 0.9). Neither test was edited; all-pass requirement remains unmet.
- Ran a direct real-data analysis using the application helpers to obtain the warning examples above. No browser or deployed-app inspection performed in this change.
- `git diff --check` returned no output.

## Limits

- The count threshold is a caution rule and does not establish statistical reliability.
- A long selection can create a long warning list; results remain visible as the user requested.
- This change targets the app ranking and cost trend. Export presentation is unchanged.

## Continued verification

- An isolated git archive HEAD copy, with the existing untracked filtering test copied in, reproduced expected normalized cost 0.0 versus actual 0.9. The ACS test in that diagnostic copy timed out at 60 seconds; that timeout does not establish the cause of the earlier text failure.
- Current ACS test under Python UTF-8 mode: 1 passed in 6.28s, without changing any test.
- Full suite: .venv/Scripts/python.exe -X utf8 -B -m pytest -q -p no:cacheprovider --tb=short --basetemp C:/Users/nr_pr/dso576/tmp/r2-utf8-suite-0926: 1 failed, 138 passed in 77.56s. Only test_excluded_data_filtering.py:61 fails, expected 0.0 versus actual 0.9.
- The existing app deliberately builds cost references from all countries before display filtering (src/dashboard_workflow.py:34). Asked the user how to handle the separate scoring/test disagreement while preserving their instruction to keep calculations and scores. No decision assumed, and no test expectation edited.

## Quarterly warning grouping refinement

- User reported that the repeated quarterly warnings were not user friendly and requested one caution sentence followed by complete, compact country groups in chronological order. Zero-cost groups must stay separate; thresholds, calculations, scores and markers stay unchanged.
- Updated presentation tests before production changes: 6 failed, 5 passed in 4.69s. After grouping implementation: 11 passed in 4.95s. Tests cover counts 0/1/5/6, pooled versus quarterly groups, complete chronological output of 40 affected quarters from reversed input, separate zero-count output, and the visible Streamlit presentation.
- Ran the helper on all Cuba quarters, USD 200: every one of the 29 affected quarters appears in a single country group, with counts; no zero-cost group for that selection. The app health endpoint returned ok. This is helper/AppTest verification, not a manual browser observation.
- Full UTF-8 regression suite: 1 failed, 139 passed in 75.43s. Only the documented normalization test at test_excluded_data_filtering.py:61 fails (expected 0.0, actual 0.9); all eleven revised R2 tests pass. Existing normalization test hash matches the unchanged baseline diagnostic copy. No scoring or test expectation changed for that failure.

## Personal app recheck reported by the user

- Earlier failed check: the exact error supplied in the user's screenshot was `ImportError: cannot import name 'QUARTERLY_COST_SAMPLE_CAUTION' from 'src.dashboard_presentation'`. The original check time remains unknown; A2 records this as a failed check. The user's correction supersedes the earlier statement that the error text was not supplied.
- After restarting, the user checked Cuba, all quarters, USD 200, in Survey quarters and saw one caution sentence followed by grouped quarters and quote counts. Assessment: “much better.” This is user-reported evidence, not an agent browser check.
- The app now displays successfully after restarting. No code change was made for the reported import error in this step, and the evidence does not establish that a code fix was needed.

## Checkout and deployment-source verification

Verified local checkout evidence:
- Repository root: C:/Users/nr_pr/dso576/project-dashboard.
- origin fetch/push URL: https://github.com/edijiang0431/project.git.
- Branch: feature/mvp-change-requests. HEAD: dafaffb349ad460a4a6021b9290d3e21ab4bfe10 (Add final product collaboration rules).
- .git points to C:/Users/nr_pr/dso576/project/.git/worktrees/project-dashboard; the common Git directory is C:/Users/nr_pr/dso576/project/.git. git worktree list confirms project on main at 6e8c3db715412037ede109440762b972eb35d55f and project-dashboard on feature/mvp-change-requests. git rev-parse --git-path info/exclude resolves to project/.git/info/exclude. This shared exclusion location is expected for linked worktrees.
- Upstream is origin/feature/mvp-change-requests. Local HEAD and the locally cached upstream ref differ by 0/0 commits; no fetch or remote-state verification was performed.
- R2 application edits: prof-build-M2/src/dashboard_presentation.py and prof-build-M2/streamlit_app.py. New R2 tests: prof-build-M2/tests/test_small_sample_cautions.py. R2 validation notes: hardening-notes.md. Paths are relative to project-dashboard. The ignored my-contribution-prae.md records the work and stays outside the proposed commit.
- Root README.md:7 names feature/mvp-change-requests and prof-build-M2/streamlit_app.py; README.md:9 links https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/. README.md:45-52 documents Streamlit settings: repository edijiang0431/project, branch feature/mvp-change-requests, main file prof-build-M2/streamlit_app.py, Python 3.14, dependencies prof-build-M2/uv.lock and root requirements.txt. The lockfile, requirements file and entry file are tracked. No tracked .github workflow or .streamlit configuration was found by the targeted Git inventory. README evidence documents intended hosting settings; it does not verify current settings on the host.
- Other folders: project is the linked main checkout of the same Git repository. project-prof-build-M2 is a separate repository (https://github.com/USC-DSO-576-PS/project-prof-build-M2.git), main at f4c8f02ba15709992cb443258afff85b8661119f; its README describes a local notebook. project-mvp-M1 is a separate repository (https://github.com/USC-DSO-576-PS/project-mvp-M1.git), main at 718ea5f4e9dc9c8e79baa8be797530c0b0bc3359; its README links a different cvs-loss-prevention app. The nested project-dashboard/README.md is an Ana submission relocation note. These do not override the root deployment README.

Hosting verification limit and conditional conclusion:
- The web tool could not access the public app URL or the requested official Streamlit update documentation. No authenticated Streamlit hosting settings or deployment logs were inspected. Local evidence supports that R2 is in the checkout documented for the published MVP, but actual hosting wiring remains unverified.
- If the live app's settings match the root README and automatic deployment is active, pushing future R2 commits to origin/feature/mvp-change-requests would target the live app directly; no merge into main would be needed. A push now would not include the uncommitted R2 edits. If the host instead watches main or another branch/repository, a later merge or other explicitly authorized integration into that configured source would be required. No live update is guaranteed by this inspection.
- Check the app's Streamlit Community Cloud management/deployment details for repository owner/name edijiang0431/project, branch feature/mvp-change-requests, main file prof-build-M2/streamlit_app.py and the app URL project-c2b8ykvnwmkqm8o59iqymy.streamlit.app. Check deployment/build logs for the deployed commit SHA and successful latest deployment, and whether source updates are deploying automatically. Confirm Python 3.14 in advanced settings. Compare the deployed SHA with GitHub branch HEAD; local cached origin refs are not proof of current remote HEAD.

## R2 contribution branch decision

- Read AGENTS.md final-product rules; no different branch workflow is specified. User chose a separate contribution branch so the team can review and combine contributions before updating the live dashboard.
- Created fix/r2-small-sample-cautions at dafaffb349ad460a4a6021b9290d3e21ab4bfe10. SHA-256 checks confirmed all four R2 files and the ignored contribution log were unchanged by branch creation. A2 and these notes were then updated as authorized. Application/test content remains unchanged.
- Contribution log remains ignored and untracked; Part B unchanged; staging area empty. No commit, push, merge or deployment.

## Module 13 integration — scope and repository state (2026-12-01 PST)

- The sections above are Prae's historical contribution record, preserved verbatim. Their earlier checkout, test counts and deployment observations are not claims about this integration session.
- The task directory contained no checkout or local files to preserve. Cloned https://github.com/edijiang0431/project.git into `work/project`, inspected the clean `main` checkout at db617f3, then fetched all remote branches. Read the shared branch's AGENTS.md before changes, and read this notes file from the R2 branch before bringing it in. No hardening-notes.md existed on the shared branch.
- `git log --all --graph --oneline --decorate` and branch diffs showed the four contribution tips below were not ancestors of the shared branch and their changes were absent there. The known commit IDs were still the actual remote tips, rather than assumed current. A second `git fetch origin` after verification confirmed every listed remote tip unchanged.
- Created `integration/module13-team` from the latest `origin/feature/mvp-change-requests` at 1bb857713e28b31df90cd2daa4265e09d0db694b. Yuqian's final commit and its prerequisite fc26537 are inherited directly. No other local checkout, shared branch, work log or evidence file was replaced.

## Module 13 integration — branches, commits and attribution

| Teammate / branch | Fetched source tip | Integrated commit / disposition |
|---|---|---|
| Yuqian / feature/mvp-change-requests | 1bb857713e28b31df90cd2daa4265e09d0db694b | Already in base; retained unchanged |
| Kanishk / fix/r1-recipient-payout | c72a01375beeca0ce89009ab372826b031933c5a | 7107cec3ef39782ef365ce0284b5649155d05087 |
| Nicharee/Prae / fix/r2-small-sample-cautions | 6ef320ac9892130e09965e443c6aa66f8fe7b0f3 | 2f2e488d9d929a663cecd75a42286bde10ae5d99 |
| Jiayi / fix/r41-case-screenshots | 7e1babd034984fb7b5bdbc30a0468bbcfe65ef94 | 5fad1ef5784526a7da8f90660de5a47dc39b1a6f |
| Edison / feature/provider-evidence-search | 3592bae22aede4b947242c3fca7fecf149a642d7 | f02b5e79aba901f3b04b79cedf70c1d7bdb834c7 |

- Applied the four missing commits with `git cherry-pick -x`, in the table's order. Original authors and source-commit trailers are preserved. Inspected the individual diffs and final combined app/presentation diff; no whole-file substitution was used.
- R2 produced two routine content conflicts: the import list in streamlit_app.py, and adjacent helper additions in src/dashboard_presentation.py. Resolved by retaining both sides' additions: pricing_caveats plus R2 constants/functions/imports. Yuqian's negative-cost warning remains beside saved results. Her removed reference-rate warning was not restored. No product behavior choice was needed.
- R1, R4.1 and provider-search changes applied without conflicts. Kept grouped quarterly warnings, complete chronological lists/counts, separate zero-cost explanations, original chart markers and calculations. All original screenshots, case artifacts and teammate notes remain in place.

## Module 13 check — environment and commands

Commands below ran from prof-build-M2 unless a different location is stated. Logs and the additional comparison script are retained outside the repository in the task's work directory; user-facing copies are in outputs/verification. No extra integration test files or changed test expectations were committed.

- `uv --version`: 0.12.5. `uv python list --only-installed`: CPython 3.14.7, matching the README's Python 3.14 requirement.
- `uv sync --locked --python 3.14`: succeeded, resolved 126 packages and installed 118; lockfile unchanged. Initial sandbox attempts failed at the default uv cache and then blocked dependency-download sockets; retried with a workspace cache and approved network access. An initial invocation from the repository root failed because pyproject.toml is in prof-build-M2; corrected the working directory.
- Environment for verification: `UV_CACHE_DIR` set to the task's work/uv-cache, `PYTHONUTF8=1`, `TEMP` and `TMP` set to the task's work directory. Notebook also used workspace `JUPYTER_RUNTIME_DIR` and `IPYTHONDIR`. This avoids the historical sandbox temporary-directory and encoding issues without editing application/tests.
- Root checks: `git status --short --branch`, `git remote -v`, `git branch -a`, `git log --all --graph --oneline --decorate -35`, `git show --stat <source>`, individual branch diffs, and two successful `git fetch origin` calls. Clone/fetch required approved network access. A scratch subprocess needed command-local Git safe.directory for the freshly cloned directory; global Git configuration was not changed.

## Module 13 check — recipient payout methods

- `uv run pytest -q tests/test_recipient_payout.py tests/test_small_sample_cautions.py tests/test_part4_provider_search_sort.py tests/test_pricing_caveats.py --basetemp ../../pytest-contributions`: **23 passed in 9.88s**.
- R1 tests confirm source payout methods survive in the result contract, visible provider table and complete HTML export, including missing/unusual values and escaped text. Mexico 2025 Q3 has 31 Cash, 14 Bank account and 1 Own/partner Bank account records. Search does not truncate exports; sender channels are not used to infer payout methods.

## Module 13 check — R2 boundaries and aggregation

- All 11 R2 contribution tests passed in the 23-test run and full suite. These exercise eligible counts 0, 1, 5 and 6 in rankings and quarterly groups; a pooled six with small quarterly groups; separate zero groups; complete chronological output for 40 quarters supplied in reverse order; and visible AppTest warnings/captions in both result tabs.
- Tests also compare calculated corridor/quarterly tables and retain lines+markers. No calculation or score change was introduced to obtain these results.

## Module 13 check — provider search and sorting

- The three provider-search/sort tests passed: literal special characters, ascending/descending numeric ordering with missing values last, and multiple query terms spanning fields.
- Additional real-data check across all selected countries/quarters, USD 200: `MoneyGram 2025 Q3` returns exactly 140 service IDs, matching independently selected provider/quarter records. Single-field provider, Mexico, raw quarter and service-ID searches returned the expected sets; blank and whitespace-only searches produced identical frames; a nonexistent provider query returned zero rows.

## Module 13 check — negative costs and unchanged calculations

- Both Yuqian tests passed, including AppTest visibility and absence of the removed published-reference-rate warning.
- Independently inspected the prepared-data Mexico / 2025 Q3 / USD 200 rows: two negative transparent quotes, service 1212255473 at approximately -0.24% and service 1212256148 at -2.44%. The latter provider is Walmart2World. Actual saved-results message: `Mexico: 2 of 46 selected historical quotes have a negative total cost. Lowest: -2.44% (service 1212256148, 2025 Q3). Check the original quote and current terms before treating a negative value as an available saving.`
- The first scratch assertion mistakenly assumed one negative quote; it failed. Printed the actual message, checked the two source rows, and corrected the scratch check to derive the count from source eligibility. No tracked test or application change was made for that mistaken expectation.
- Archived the base 1bb8577 using `git archive`, ran 12 identical real-data analyses in isolated Python processes against base and integrated code, and compared 72 result tables exactly plus all 12 metadata objects. Selections: all periods/all countries; Q3 2025/all; Q3 2025/MEX; Q3 2025/MEX+PHL; all periods/MEX+ARM; all periods/CUB; each at USD 200 and 500 in Cost & disclosure mode. **All comparisons passed**, excluding only R1's intentionally added pickup_method column from provider-details parity. Every existing value, count and score in these comparisons is unchanged.
- `git diff --exit-code origin/feature/mvp-change-requests -- prof-build-M2/src/calculate_summaries.py prof-build-M2/src/dashboard_workflow.py prof-build-M2/src/filter_data.py prof-build-M2/data prof-build-M2/uv.lock`: exit 0, unchanged. Existing full-suite notebook/dashboard parity and scoring tests also pass.

## Module 13 check — full tracked suite and notebook

- `git ls-files '*test*.py'` confirmed all tracked test modules are in prof-build-M2/tests. The historical untracked test_excluded_data_filtering.py mentioned above is absent from this clean clone and was not copied in or changed.
- `uv run pytest -q --basetemp ../../pytest-full`: **148 passed in 47.19s**. No failing tracked tests, and no tests edited merely to pass. The only existing test modification brought in is Edison's authored search test contribution; R1/R2 add their authored tests.
- `uv run python scripts/smoke_notebook.py`: **passed, 9 cells; no explicit export requested**. Emitted Windows zmq/Proactor selector-thread and local kernel TCP warnings; no notebook execution error. Generated only ignored artifacts.
- `git diff --check`: exit 0, no output after integration.

## Module 13 check — validation references and screenshot integrity

- Additional checker inspected validation.md and verification/r41-case-screenshots.md. **All 23 Markdown image references in validation.md resolve** and existing image files decode with Pillow. The R4.1 record's nine local screenshot links resolve (two figure entries intentionally reuse one image). The eight new screenshot assets remain present.
- Compared Git blob IDs for all 11 R4.1 files against 7e1babd and checked clean working files: identical, including validation.pdf. The initial raw text-byte comparison was unsuitable because Windows checkout line endings differ from Git blobs; canonical tracked-file checks passed. No new PDF render/visual audit is claimed in this integration; Jiayi's original recorded visual review remains historical evidence.
- **Observed unresolved reference failure:** two links in validation.md point to `cases/jiayi/Jiayi_Liu_Module11_Individual_Case.pdf`, which does not exist. `git show origin/feature/mvp-change-requests:validation.md` reproduces both old links; `git ls-tree` shows only `cases/jiayi/Jiayi_Liu_Module11_Individual_Case_CR-14.pdf`. Expected local document links to resolve. The additional checker exits 1 for these two occurrences, even though all images and R4.1 preservation checks pass. Left this pre-existing documentation issue unchanged under the instruction not to fix unrelated issues. A separate authorized correction should verify both Markdown and PDF link targets/captions together.

## Module 13 remaining work — final live verification and evidence

- This integration is ready for team review, not a declaration that all feedback is complete. No deployment, merge into the shared branch, push to a shared/deployment branch, deletion, or live hosting settings change was performed.
- TODO after separately authorized release: verify actual hosting repository/branch/entrypoint/Python settings and deployed commit in build logs, then rerun the relevant live selections. Check payout values/export, R2 0/1/5/6 and pooled-versus-quarterly grouping, multi-field search with sorting/empty queries, and Mexico 2025 Q3 USD 200 negative-cost warning including Walmart2World. Compare live values/scores to local evidence; do not infer code deployment from data fingerprints.
- Every existing screenshot predates the integrated code and is historical evidence. In particular, the eight verification/screenshots/r41/*.png assets were captured November 22, 2026 and cannot establish the final combined app's behavior. Refresh the nine report views on pages 16, 17, 22, 23, 27, 28, 29, 34 and 35 after deployment if used as final-version evidence; pages 27/29 currently reuse one capture. Provider views on pages 22/23 need to show the payout column, with the clipped header disclosed in Jiayi's record replaced by a readable view.
- Retained report screenshots on pages 6–11, 21, 33 and 36–37 also remain historical; their capture-time Update actions were not independently confirmed in R4.1. Re-execute and recapture them if the final report claims they represent the final live version. Add final-live captures for saved-result negative-cost warnings, small ranking/quarterly sample lists and combined provider search, including executed controls and saved settings. Update validation.md/PDF captions and paths together while preserving originals.
- TODO: team decision/work on the intentionally open reference-rate concern; do not restore its removed warning as part of this integration. The caution threshold is not evidence of statistical reliability. Final current-price/community checks remain outside historical-data integration.
