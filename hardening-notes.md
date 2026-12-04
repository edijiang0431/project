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

## Module 13 review — checkout, independence and scope (2026-12-01 PST)

- Review-only request. Read AGENTS.md and this file first. `git status --short --branch` showed a clean integration/module13-team checkout at 40a495fa4de4aa71e290376fc26e007b325a8676. Approved `git fetch origin` succeeded; `git rev-list --left-right --count HEAD...origin/integration/module13-team` returned 0/0. No checkout replacement or pull was necessary. Existing work and integration history were preserved.
- Two independent reviewer subagents received fresh contexts containing requirements, repository path/commit and the requirement to read repository evidence. They received neither the implementation conversation nor another reviewer's conclusions. One audited references/exports; the other exercised automated UI behavior. Their observations below are attributed; the coordinator separately operated the actual local browser.
- Started the integration checkout with `.venv/Scripts/python.exe -B -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false`. Browser observations used http://127.0.0.1:8501/, not the unchanged public deployment. No deployment controls were used.
- Only this notes file is intentionally edited by the review. No application, test, report, screenshot or other source changes; no commit, merge or push. The app created one ignored HTML briefing during the requested export workflow. Automated tools may create ignored caches/temporary runtime artifacts; no evidence originals were replaced.

## Module 13 review finding P2 — broken Jiayi report citations (existing issue)

- Feedback/main result: R4.1/report traceability; supporting individual-case evidence must be reachable.
- Exact reproduction: at the reviewed commit, resolve the two links at validation.md:13 and validation.md:27 to `cases/jiayi/Jiayi_Liu_Module11_Individual_Case.pdf`. The evidence reviewer checked existence and `git ls-files cases/jiayi`; only `Jiayi_Liu_Module11_Individual_Case_CR-14.pdf` is tracked. Both resolutions fail. No app selection is involved.
- Expected: each citation opens its referenced case PDF. Observed: both use a missing filename. Both identical bad targets are present in origin/feature/mvp-change-requests and Jiayi's source commit, so this is confirmed pre-existing, not an integration regression.
- Proposed separate repair task: establish the intended canonical case document, then either update both citations (and audit matching PDF hyperlinks), or provide a deliberate compatibility target for the old filename. Verify every resulting target and keep the original case evidence. No repair selected or performed in this review.

## Module 13 review finding P2 follow-up — app/export caution consistency (existing scope gap)

- Feedback/main result: negative-total-cost caution and R2; users can read the same historical values in an offline briefing without the new nearby app cautions. This is an observed presentation difference, not a failure of the app-only acceptance criteria.
- Exact negative-cost reproduction: select Mexico, 2025 Q3, USD 200, Cost & disclosure; click Update analysis. Browser saved results show `2 of 46`, lowest `-2.44%`, service `1212256148`, `2025 Q3`. In Provider evidence, search `no-such-provider-review-123`, press Enter, verify 0/46 and the unchanged-analysis explanation, then click Create HTML briefing. Inspect the generated `exports/remitright_briefing_20261202_032417_60e58589cd54.html`.
- Expected if cautions are required across delivery formats: the warning travels with the exported negative values. Observed: complete HTML has all 46 providers, Walmart2World/service 1212256148 and its values, but no `selected historical quotes have a negative` warning. The coordinator parsed this actual browser-created export; the evidence reviewer independently reproduced the omission using rendering.body_sections in memory.
- Exact R2 reproduction by evidence reviewer: analyze Cuba / 2025_3Q / USD 200 / Cost & disclosure, then compare cost_sample_messages and quarterly_cost_sample_groups with rendering.body_sections. App helpers produce the four-quote ranking caution and `Cuba: 2025 Q3 (4)`; neither new caution appears in briefing content. Older channel cautions remain, but represent a different grouping.
- Affected files: prof-build-M2/src/rendering.py:11,153–181 imports/renders existing current_warnings and channel small_sample_messages; app calls pricing_caveats at streamlit_app.py:218, ranking cautions at :228 and grouped quarterly cautions at :260. Negative warning helper is src/dashboard_presentation.py:99.
- Classification: renderer in the shared base already omitted pricing_caveats; R2's preserved notes explicitly leave export presentation unchanged. This is an existing/intentionally retained scope gap, not an integration regression. The removed reference-rate warning is not part of this proposed task and remains absent/open.
- Proposed separate product/repair task: decide whether the new cautions must accompany exports. If yes, use the same executed-result helpers in the briefing and verify count/group/zero semantics and app/HTML parity; alternatively retain app-only scope and explicitly describe the export limitation. No behavior change or decision assumed here.

## Module 13 review finding P3 — broken data-description citation (existing issue)

- Feedback/main result: evidence attribution/data description; no app selection applies.
- Exact reproduction by evidence reviewer: resolve datafit.md:5 target `dataset_wb-remittance-prices/data_overview_wb-remittance-prices.md#1-description-and-industry-context` from the repository root. Target directory/file is absent; the overview file exists at repository root. Same broken link is in the shared base.
- Expected: the Section 1 citation opens its data-description section. Observed: missing local target. Classification: pre-existing documentation defect, not integration regression.
- Proposed separate repair task: verify the intended overview and heading, then either point to the tracked root overview or use an explicit authoritative external document URL if that was the intended source. Recheck the resulting path/anchor. No document was changed.

## Module 13 review check — actual interactive browser observations

- Fresh browser session initially offered Mexico, 2025 Q3, USD 200, Cost & disclosure and disabled Create HTML briefing. Clicked Update analysis: saved header matched these selections; median 4.485%, 46 eligible/46 quotes, score 0.209732. Negative warning exactly identified 2/46, -2.44%, service1212256148 and quarter2025 Q3; no reference-rate warning was observed.
- Opened Provider evidence, entered `MoneyGram 2025 Q3`, pressed Enter and waited for rerender. Observed exactly three Mexico rows, IDs 1212255417, 1212255489 and 1212255632, with payout Cash, Cash and Bank account. The table header visibly includes Recipient payout method; its caption distinguishes recipient payout from sender access channel.
- Replaced query with `no-such-provider-review-123`, pressed Enter: observed 0/46 plus `The saved analysis is unchanged`. Create HTML briefing remained available and successfully produced the ignored artifact named in the export finding. Parsing its provider table confirmed 46 rows and payout distribution Cash31, Bank account14, Own/partner Bank account1. Search did not truncate the complete export.
- Changed selected basket to500 without Update: after rerender saved header remained USD200; pending-controls warning appeared; Create HTML briefing disabled and the old download button disappeared. Existing stale-result/export behavior worked in this observed workflow.
- Selected Cuba, restored USD200, kept Q3 2025, clicked Update. Observed saved Cuba result 7.750%, 4 eligible/4 quotes, score0.549571; nearby corridor warning named Cuba and four quotes. Opened Survey quarters: observed one caution explanation and `Cuba: 2025 Q3 (4)` below the cost chart. Inspected a live screenshot of this layout: caution and its count are readable directly below the chart, followed by coverage4/4. No screenshot file was saved or replaced.
- Browser actions used the local integration process. These are coordinator-operated interactive observations, distinct from subagent AppTest checks. Counts0/1/5/6 and pooled-versus-quarterly boundaries were tested automatically, not each manually through this browser session. Browser download transport itself was not exercised; creation and saved file content were checked.

## Module 13 review check — automated behavior and assignment coverage

The independent behavior reviewer exercised inline AppTest scenarios against the reviewed checkout, with no source edits or saved scripts:

1. Heavy everyday use: repeated MexicoUSD200 → CubaQ3 → Cuba all quarters → MexicoUSD500 → USD200; search changes, all ten field/direction combinations for the five provider orderings, numeric filters and recovery. No app exceptions. This represents repeated normal work, not a long-duration soak, concurrent-user test or performance benchmark.
2. Unusual selections: literal `[` query, nonexistent provider, blank query, raw quarter, service ID, case changes and repeated spaces. Across all countries, combined MoneyGram/2025Q3 returned exactly140 IDs matching an independent source-row selection. Every actual country/period pair in the current data has rows; a synthetic India/Q2 case with its rows removed displayed no-matching-quotes and recovered to two rows after selecting Q1. This synthetic empty case is not claimed as a naturally occurring data selection.
3. Tiny groups: all11 R2 tests passed for counts0/1/5/6 in both scopes, pooled versus quarterly counts, separate zero groups and complete chronological grouping. Fresh real-data AppTest showed Cuba4/Somalia5 in Q3; all-quarter Cuba pooled147 eligible quotes had no small pooled caution while retaining the complete29-quarter caution group. No threshold/calculation change was made.
4. Data problems: missing/unusual payout test passed. Inverted numeric provider bounds showed `Provider minimum cannot exceed maximum`; clearing bounds restored46 rows. Invalid weight sum blocked update/export; correcting weights still required Update before recovery. Community mode without evidence preserved unavailable scores; switching back to Cost & disclosure restored original metadata. Coordinator's six targeted preparation checks passed for malformed inputs and mismatched/read-only prepared artifacts. Fresh malformed evidence-upload handling in the browser/AppTest was not exercised; it remains covered only by the earlier full-suite record.
5. Consistency: view-only search/sort/filter retained saved results/export eligibility; pending analytical changes blocked export. Mexico warning matched count/minimum/ID/quarter, payout was visible, and removed reference-rate warning remained absent. Latest-four preset produced Q4 2024–Q3 2025 window with the three available survey periods. Existing 72-table/12-metadata integration parity record was inspected, not rerun; targeted state/metadata checks passed now. Export caution differences are separately documented above.

## Module 13 review check — commands and actual test results

- Inspected retained work/full-tests.txt: `148 passed in 47.19s`, consistent with the committed integration notes and unchanged fetched commit. Did not repeat that full suite without a new code change or observed test failure.
- Reviewer, from prof-build-M2: `.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider tests/test_small_sample_cautions.py tests/test_part4_provider_search_sort.py`: **14 passed in1.81s**. Reason: current-checkout boundary/search checks for the requested review.
- Reviewer: `.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider tests/test_recipient_payout.py::test_missing_or_unusual_payout_is_not_inferred_from_sender_channel tests/test_pricing_caveats.py`: **3 passed in2.77s**. Reason: missing-data payout and saved-result warning regression checks.
- Coordinator: `.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider tests/test_preparation.py::test_malformed tests/test_preparation.py::test_mismatched_and_readonly --basetemp ../../pytest-review-data`: **6 passed in0.14s**. Reason: requested data-problem assignment coverage, beyond reviewer UI inputs. Used PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1 and workspace TEMP/TMP. These23 tests are targeted fresh review checks, not a new full-suite result.
- Initial log-read commands used the wrong relative depth twice and reported file-not-found; corrected to ../../full-tests.txt from prof-build-M2 and inspected the actual retained log. These command-path mistakes were not app failures.
- Inline parsing of the actual browser-created briefing and independent in-memory rendering checks are described above. No tests were edited to change results.

## Module 13 review check — references, screenshots and limits

- Evidence reviewer scanned92 local Markdown image/document/data reference occurrences, including49 image references. Three genuine missing occurrences: two Jiayi links and datafit citation above. Two `screenshots/file-name.png` examples are inside HTML comments in cases/ana-cash-pickup/ana-mexico-remittance.md:87 and cases/elena/elena-remittance-trends.md:94; these are draft instructions, not broken rendered figures. Every existing image target decoded. All23 validation.md image references resolve. External websites and fragment-anchor validity across every source document were not comprehensively revalidated.
- Reviewer personally viewed verification/screenshots/r41/case-2.3-provider-left.png: Mexico/Q3/USD200/Cost & disclosure controls and Walmart2World -2.44% are visible, but the historical table has no payout column. That asset cannot verify integrated R1 presentation.
- The November22 capture dates and PDF/page/execution history in verification/r41-case-screenshots.md:23–45,78–96 are historical records, not a new live replay. No new PDF render, original capture reconstruction or deployed hosting audit was performed. Existing screenshot limits, clipped-header disclosure and final-live refresh list from integration remain outstanding. This review did inspect the current local app interactively; it does not establish deployed behavior.
- No high-priority functional defect or integration regression was reproduced in the covered checks. This does not certify untested behavior. The reference-rate concern remains an explicit open concern, not a newly observed regression or authority to restore its warning.

## Module 13 review — proposed task list and disposition

- Separate repair: correct the two case citations after confirming canonical evidence, then audit the Markdown/PDF link pair.
- Separate product decision/possible repair: resolve whether negative-cost and R2 cautions must accompany offline exports; preserve grouping/zero explanations and selected-result semantics if extended.
- Separate documentation repair: resolve the datafit overview citation.
- Evidence work after separately authorized release: verify deployed SHA/settings, rerun exact live selections, refresh affected screenshots/captions while preserving historical originals. Do not label current screenshots as final integration evidence.
- Additional validation if needed: long-duration everyday use/concurrency, fresh malformed-upload UI handling, download transport and fresh PDF visual/link inspection. No finding of failure is asserted for these untested checks.
- Review findings remain local and uncommitted in this file. No repair, deployment, merge or push is included in the review task.

## Module 13 citation repair — authorization and preserved work (2026-12-01 PST)

- User separately authorized verifying supporting documents and correcting only the confirmed broken references, including corresponding PDF hyperlinks. Purpose: citations should open their correct supporting evidence without changing the app or calculations. This supplies the repair method and reason required by AGENTS.md; no additional product decision was needed for these unambiguous sources.
- Read AGENTS.md, the integration notes and latest review sections before repairs. Initial git status showed only the uncommitted review additions in this file. Copied that complete pre-repair file into the task's work/pdf-link-repair/review-notes-before.md, and preserved it byte-for-byte as the prefix of the current notes. The historical review statements above describe that earlier review's disposition; this separate repair task now includes those review notes in its authorized commit.
- `git fetch origin` succeeded; HEAD and origin/integration/module13-team were both 40a495fa4de4aa71e290376fc26e007b325a8676, with 0/0 divergence. No reset, checkout replacement or discard of local changes. Backed up the original three repaired documents outside the repository before editing.

## Module 13 citation repair — two Jiayi Markdown citations and PDF hyperlinks

- Previous target, both validation.md:13 and :27: `cases/jiayi/Jiayi_Liu_Module11_Individual_Case.pdf` (missing). Corrected both, and only their URL text, to `cases/jiayi/Jiayi_Liu_Module11_Individual_Case_CR-14.pdf`.
- Source verification: read all six pages' extracted text of the tracked _CR-14.pdf and rendered/visually inspected its first two pages. Its title is “Choosing one corridor for further research,” by Jiayi Liu, November 7, 2026. It explicitly describes fictional Ana as an IFAD Financing Facility for Remittances project officer, discusses historical corridor shortlisting rather than automatic priority selection, and records CR-14, provider breadth. This directly matches both surrounding validation citations (“Ana, the illustrative IFAD project officer” and “IFAD research-priority case”). No source was substituted or invented, and the source PDF itself is unchanged.
- Inspected all 78 URI annotations in validation.pdf. Found exactly two annotations with the same old missing target, on PDF pages 1 and 2, over the corresponding cited phrases. Updated only their /A /URI strings to the verified _CR-14.pdf relative path. Used pypdf 6.21.4 incremental writing rather than regenerating the report. The entire original PDF byte sequence remains a prefix of the updated file; appended PDF objects override only the two destinations.

## Module 13 citation repair — data-description citation

- Previous target in datafit.md:5: `dataset_wb-remittance-prices/data_overview_wb-remittance-prices.md#1-description-and-industry-context` (missing nested document). Corrected only the URL to `data_overview_wb-remittance-prices.md#1-description-and-industry-context`.
- Source verification: the tracked root overview contains heading `## 1. Description and industry context`, whose GitHub-style anchor is exactly `1-description-and-industry-context`. That section contains the cited sentence: “One row is one firm's service, in one country pair, as priced in one quarterly round.” It also explains multiple rows per provider for differing payment/access/speed/receiving services. This supports the surrounding paragraph's service-quote interpretation and identifies the intended Section 1 unambiguously.

## Module 13 citation repair check — links, case and submission resolution

- Used bundled Python/pypdf/Pillow and installed Poppler via the read-only workspace dependency discovery tool; no application environment, lockfile, dependency or source changes. Repair/comparison scripts and audit JSON are intermediate files under the task's work/pdf-link-repair, outside the Git repository.
- Audited every inline local document/image URL in validation.md: **50 local reference occurrences resolve**, including **23 images** that decode successfully. Audited datafit.md: **one local reference resolves**, with its fragment matched to the actual overview heading. Exact-case directory-entry checks passed for every local target, including the Jiayi filename, rather than relying on Windows case-insensitive existence checks.
- Reopened validation.pdf and audited all **78 URI annotations: 29 local and 49 external**. All 29 local destinations exist with exact case. Both repaired destinations resolve from a repository-root validation.pdf URI to the verified six-page case PDF, which was reopened successfully at that resolved path. All other 76 annotation targets/properties are unchanged. External web content was not re-fetched; those 49 URI strings were preserved exactly.
- Expected submission layout is the repository hierarchy: validation.pdf at root alongside cases/, prof-build-M2/, verification/ and the referenced root files. Relative PDF destinations were verified using URI resolution against that root file location. Preserve that hierarchy when distributing the report. A PDF downloaded alone cannot carry its linked files, and viewer policy may block relative-file navigation; no cross-viewer click-through certification is claimed. The path/filename defects themselves are repaired. No unresolved local targets remain in the audited Markdown/PDF scope.

## Module 13 citation repair check — PDF appearance and preservation

- Commands: `pdftoppm -scale-to 1100 -png <original-or-repaired-validation.pdf> <prefix>` rendered both complete 47-page versions. A Pillow ImageChops comparison found **all 47 page images pixel-identical**, including every existing figure and caption at that render scale. Also compared extracted text, decoded page content streams, resource references, page boxes, rotation and all annotation dictionaries: identical except the two authorized URI string replacements. Page count remains 47; annotation rectangles/borders and all 49 external targets are unchanged.
- Commands: `pdftoppm -f 1 -l 2 -scale-to 1500 -png <source-or-repaired.pdf> <prefix>` rendered the relevant source pages and final report pages 1/2. Visually inspected the final report's affected pages: text, linked phrases, headings, footers and layout remain readable and unchanged, with no introduced overlap or clipping. No original screenshot content or report prose was edited.
- Poppler emitted `No display font for 'Symbol'` and `No display font for 'ArialUnicode'` warnings while rendering the baseline; rendering completed with exit 0. Both complete renders succeeded, and all pixel/text/content comparisons passed. These pre-existing renderer warnings do not establish a new PDF content defect.
- Reviewed `git diff -- validation.md datafit.md`: exactly two case-URL substitutions and one overview-URL substitution; surrounding text unchanged. The PDF diff is only the incremental annotation update (44 appended lines at Git's canonical-text level). `git diff --check`: exit 0. Only validation.md, validation.pdf, datafit.md and this preserved/extended notes file are included in the intended commit. Full application tests were not rerun because no app/test/dependency file changed.

## Module 13 citation repair — remaining scope and delivery

- The previously confirmed three broken Markdown reference occurrences and their two corresponding PDF hyperlinks are resolved. No missing/ambiguous source blocker remained.
- HTML-export propagation of negative-cost and small-sample cautions remains a pending product-scope decision; no exporter change was made. The reference-rate concern remains open. Other feedback, calculations, scores, tests, deployment settings and screenshot content remain unchanged.
- Existing screenshots are historical evidence and do not show the final integrated live app. Final-live verification and screenshot refresh remain tasks for a separately authorized deployment.
- Delivery is restricted to a normal commit and push of integration/module13-team. No merge, deployment, branch deletion or push to feature/mvp-change-requests/main is authorized or included.

## Final-deliverable gap audit — sources, checkout and status rules (2026-12-01 PST)

This is a notes-only audit, not implementation or a new final acceptance run. Read AGENTS.md, all prior hardening/integration notes and the committed review/repair record first. Fetched origin successfully; the initial checkout was clean at b82d7ad621a22a3b776af4271898bf7848506fe6 and matched origin/integration/module13-team (0/0). Remote deployment branch remains 1bb8577 and main db617f3. No R5 branch/PR was identified by the remote inventory. The user confirmed during this audit: **R5 is “in progress externally; branch and evidence pending.”** Coordination request made; no original-workbook implementation duplicated or external message sent to a teammate.

Actual assignment/feedback sources located outside the submitted repository:

| Source | Actual local location / identity | Use in this audit |
|---|---|---|
| Final assignment | `C:/Users/nr_pr/Downloads/05-final.pdf`, 6 pages; SHA-256 `75983b850f2de955da89d94faeb8c654111a36d44bd03f1a8bbbf210f07fb083` | Assignment PDF inspected with pypdf; full readable Markdown counterpart below supplies Sections 1–4/rubric wording. |
| Final assignment Markdown | `C:/Users/nr_pr/dso576/13-iterate/final.md`; SHA-256 `f5e42fba45dacb6b7acddec778918d401fa76303a55b8491cdd3ecbced43a8c7` | Read full assignment, including hand-in, main results, all five hardening categories and 12-criterion rubric. It identifies itself as the handout's Markdown counterpart. |
| Professor's combined feedback | `C:/Users/nr_pr/dso576/project-dashboard/feedback/attach-4-M2-mvp-feedback-report.pdf`, 13 pages; SHA-256 `b4df7568ca16e58f14038caedc8137ee688a9566d2d3a03126512af75e32c72f` | Read required points, optional items and detailed evidence. It explicitly specifies 10 required items with 11 numbered completion points; its wording controls incorporated peer comments. |
| Peer reviews, supporting context | `C:/Users/nr_pr/dso576/project-dashboard/feedback/attach-15-M2-peer-reviews.pdf`, 48 pages, six reviews; SHA-256 `fdba47566730cd4d5ee0aaf9d7bea905f20a660834483aec4794cc654cb90215` | Inspected page excerpts and relevant supporting passages on score interpretation, channel/payment mix, paired baskets, missing data, mutation checks and test encoding. Peer claims are not fresh audit observations or additional mandatory requirements. |

All required source documents are available; no conclusion below is provisional because of a missing assignment/feedback source. Some implementation, live or team-decision evidence is missing, as identified below. The sources' local availability does not mean they are committed in the ZIP. No supplied source, app, test, validation document, PDF, screenshot or deployment was changed. An initial PDF-text console read failed at a non-CP1252 character; UTF-8 reread supplied the remaining professor pages. Relevant PDF text was inspected, not a new visual-layout audit of these unchanged source files.

Status terms used below: **local requirement met** means all technical parts of that numbered point have applicable current-branch evidence, not merely a commit title; **partial/open** means one or more required parts remain. **Fully complete** additionally requires the point's named final-live/PDF/repository/video evidence to work on the handed-in version. **Result: 2/11 local requirements met (R1.1, R2.1); 0/11 certified fully complete for the final hand-in.** This is a conservative evidence status, not a grading estimate. R4.1 repairs historical selection visibility but does not supply final-live screenshots. No response letter is yet available to claim an accepted alternative to an unmet required point.

## Final audit — verified known progress and evidence reuse

- Inspected Git history and `git merge-base --is-ancestor 40a495f HEAD` (exit 0): integration contains Kanishk's 7107cec, Prae's 2f2e488, Jiayi's 5fad1ef, Edison's f02b5e7 and inherited Yuqian final 1bb8577, as mapped above. Inspected actual contracts/rendering/app/presentation and relevant tests; no credit assigned just from titles.
- `git diff --quiet 40a495f HEAD -- prof-build-M2` returned 0: application/tests/data/dependencies unchanged since the recorded integration runs. Inspected work/full-tests.txt: **148 passed in 47.19s**. Committed review notes record **23 targeted review tests**, plus actual local-browser and separate AppTest observations and a no-regression finding within their stated coverage. These are existing observations, not new test runs in this audit; passing tests alone are not deliberate-error detection evidence.
- Inspected b82d7ad's four-file repair diff and current source/PDF records: two validation Markdown citations and two PDF URI annotations point to the verified Jiayi _CR-14.pdf; the datafit link points to the root overview's exact Section 1 anchor. The prior repair records 51 local Markdown references and 29 local PDF references resolving and all 47 PDF renders pixel-identical. No repeat rendering/full test run was needed for this notes-only change.
- Existing captures and public-app checks date from earlier versions. Integration/review notes explicitly leave final-live verification pending. Remote branch positions show the integration commits have not been merged into the documented deployment branch; no deployment activity occurred in these tasks. Actual host wiring/deployed SHA is still unverified, so no independent claim about the host's current code is made.

## Final audit required checklist — R1.1 recipient payout (local requirement met; final-live pending)

- **Requirement (feedback p.2):** app quote table **or** export exposes each quote's cash/account payout, **or** change case 2.3 so its conclusion no longer rests on the hidden payout field. The selected implementation follows the exposure route; the alternative is not an extra mandatory feature.
- **Implemented/evidence:** c72a013 → 7107cec; `prof-build-M2/src/contracts.py` provider_details retains pickup_method, `streamlit_app.py:176` shows Recipient payout method and distinguishing caption, `src/rendering.py` includes it in complete HTML. `tests/test_recipient_payout.py` checks source mapping, missing/unusual values, escaping, complete exports and visible rows.
- **Verified locally:** committed review's browser saw payout values and all three combined-search MoneyGram rows; actual 46-row browser-created HTML retained 31 Cash, 14 Bank account and one Own/partner Bank account. Missing values are not inferred from access channel. Source-copy/export tests are part of the recorded passing suite/review.
- **Final documentation/live/action:** validation case 2.3 and original CSV/screenshots still describe a historical export missing payout; its present-tense conclusion/CR-13 status needs an accurate final-version update that preserves the old record as historical. Current availability/location/ID/timing still cannot be inferred from a historical payout field. After authorized deployment, reproduce MEX/Q3 2025/USD200 and export on the final live SHA, then refresh affected figures and response R1.1. Not fully complete yet.

## Final audit required checklist — R2.1 small samples (local requirement met; final-live pending)

- **Requirement, every lettered part (feedback pp.2,7–8):** **a)** each corridor median in the ranking and **b)** each trend point resting on too few quotes is warned about, hidden or explained nearby. A threshold is a caution rule, not proof of reliability.
- **Implemented/evidence:** 6ef320a → 2f2e488; `src/dashboard_presentation.py:117,134` ranking messages and complete grouped quarterly lists; `streamlit_app.py:228,260` displays them. Threshold 1–5 eligible cost quotes; zero-cost explanations separate from small-positive groups; groups/counts are not pooled substitutes for quarters.
- **Verified locally:** all 11 `test_small_sample_cautions.py` cases protect 0/1/5/6 in both scopes, pooled six versus smaller quarters, complete chronological 40-quarter output and separate zero groups. Recorded browser inspection confirmed readable Cuba/Q3/USD200 four-quote warnings beside ranking and below chart; review AppTest confirmed Somalia five and pooled Cuba147 with 29 affected quarters. No arithmetic/marker change.
- **Final documentation/live/action:** final Part 4 must state the threshold, why it is used and its limits; existing Part 1's general thin-evidence sentence is insufficient as a new hardening report. Final-live ranking/all countries/Q3/USD200 and Cuba/all quarters must be checked and captured; response letter must separately identify a/b. HTML export propagation remains a pending optional scope decision, not an added R2 acceptance condition.

## Final audit required checklist — R3.1 named same-decision comparison (open)

- **Requirement (feedback p.3):** Part 1 compares the app with at least one named tool users actually rely on for the **same decision**, states what each shows, and names a kind of user for whom switching is worthwhile and why. No lettered parts, but all three clauses must be met.
- **Inspected/implemented:** current validation.md §§1.1–1.6 and validation.pdf p.3 name World Bank corridor pages, Western Union estimator, CFPB guidance, original records and consultation; cases provide user-specific limits. Existing comparison assets should be extended, not replaced wholesale. §1.5 still supplies general complementary roles rather than a concrete same-selection comparison plus an explicit switching-beneficiary argument. No R3 implementation commit found after 40a495f/b82d7ad.
- **Local verification/documentation:** the presence of the named sources and text is confirmed by reading the actual Markdown/PDF. No new current-tool browser comparison was run; a source citation's existence does not establish what its tool currently displays. No final response-letter evidence exists. R3.1 is not locally complete.
- **Action/dependencies/live:** select an existing primary-user decision (for example, the workshop's historical channel comparison or Elena's qualified trend statement), inspect the relevant named tool on the comparable scope/date, record both outputs and each tool's advantage, then support a specific switching-user claim in Part 1. Current provider estimators may serve today's transaction decision better; do not claim universal superiority. Team chooses the comparison/user; do not invent adoption evidence. Any final-app behavior used in the comparison must be rechecked live after release.

## Final audit required checklist — R3.2 supported reasons for omissions (open)

- **Requirement (feedback p.3):** every feature not built, explicitly flow data and a relevance-rating rubric, has a user-specific reason supported **now** in Part 1. No instruction to implement every omitted feature.
- **Inspected/implemented:** validation.md §1.6 and PDF p.3 candidly say the records do not explain these omissions. `auxiliary.md` actually describes annual World Bank/KNOMAD corridor estimates, potential joins, year mismatch and country-code/name questions, plus LA ACS audience context. `one-shot-prompt.md` prioritizes CHIRLA and defers an IFAD adaptation. These are useful existing records but not a supported retrospective exclusion rationale.
- **Local verification/documentation:** confirmed optional **real ACS** input and saved official LA County source, linear population-share rule, and header-only researcher-rating template in README, `src/acs_evidence.py` and inputs. No standardized new researcher-rating rubric is supplied. ACS population is not remittance participation, CHIRLA membership or validated campaign need; it does not fill the flow-data/rubric gaps.
- **Action/dependencies/live:** preserve the user's recalled concerns about annual flow timing, mapping and coverage as recollection until supported by inspected data/source records. Annual and quarterly data **can** be joined under an explicit temporal/geographic rule; no claim that this is impossible. Team must evaluate the intended user decision, coverage/mapping/time alignment and meaning of any proposed auxiliary measure, then record a present supported scope rationale or choose a separately scoped implementation. Inventory remaining omissions (CR-11 composition, CR-12 pairs, CR-14 breadth, live-price/automatic-decision boundaries) and give specific reasons/status, without inventing why the team originally chose them. Update Part 1/response after that decision; confirm live scope statements match final behavior.

## Final audit required checklist — R4.1 case screenshot selections (partial; final-live dependency)

- **Requirement (feedback p.3):** Part 2, **every case/every screenshot**, shows its executed selections. Final assignment additionally requires final handed-in live app captures, not laptop/other deployment/earlier code.
- **Implemented/evidence:** 7e1babd → 5fad1ef updates validation Markdown/PDF and eight R4.1 captures, with explicit capture record in verification/r41-case-screenshots.md. b82d7ad repairs supporting-case links without changing images. Nine report views were replaced on pp.16,17,22,23,27,28,29,34,35; pp.27/29 reuse one USD500 capture.
- **Verified locally/documentation:** prior R4.1 record documents visible controls and executed selections for replacements; review confirmed the historical provider view lacks integrated payout. Retained pp.6–11,21,33,36–37 have unconfirmed capture-time Update actions in that record. Existing clipping is disclosed, not silently certified fixed. Pixel-preservation checks at b82d7ad confirm preservation, not final-app fidelity.
- **Action/dependencies/live:** after final deployment, audit every case figure, execute the actual selection, confirm saved settings/no stale warning, and capture readable selections and result in the same figure. Update final Markdown/PDF together, preserving originals. R4.1 cannot be counted fully or locally final-complete merely because historical screenshots now show controls.

## Final audit required checklist — R5.1 original publisher verification (in progress externally; branch and evidence pending)

- **Requirement, every lettered part (feedback p.3):** **a)** committed independent script starts from original World Bank workbook (or preserved dated copy if withdrawn/changed), calculates without app code **or** proves prepared check input equals original data row for row; **b)** Part 3 names workbook source and command, shows independent result alongside app for **each main result**, explaining every difference. Assignment also asks unchanged source copy metadata (download date, filename, size) and opening-result record inspection.
- **Existing assets inspected:** verification/check_mvp_numbers.py independently calculates from **prepared** CSV, then imports app helpers for observed comparisons; its committed 20,194-comparison output at 8220045 is valuable and not to be discarded. `prof-build-M2/scripts/audit_workbook.py` independently reads the original modern sheet for counts/IDs/source diagnostics, but does not prove all retained fields row-for-row or cover every main result. Preparation report records source hash f1d7265... versus unavailable course reference02e7ec01..., and prepared hash fe8d6f29.... BUILD_REPORT provides the catalog/full-workbook URL. These assets do not alone close R5.
- **Verified locally/documentation:** actual checker input/import order and saved output inspected; no new original-workbook extraction run. Part 3 explicitly limits itself to prepared data, while Elena case/PDF p.5 claims independent original retrieval/verification without a submitted corresponding script/output. That claim must be backed by the teammate's evidence or corrected; no fabricated validation history.
- **Coordination handoff:** obtain branch/PR, exact SHA, script/output paths, original source URL/filename/download date/size/hash, worksheet/column/USA/period scope, exclusion/mapping/numeric rules, and whether deliverable is independent results or row-equivalence bridge. Give teammate this inventory's complete main-result scope, including case-only supporting calculations, to avoid a narrow default-only check. Require own runnable command, preserved original, differences ledger and no Git-history prerequisite. Reuse existing checker only after admissible input is established. Publisher totals are allowed original evidence where appropriate; sample/course subset alone is not.
- **Dependencies/live:** source-to-prepared proof/primary values, provenance text and potentially general checker revisions depend on R5 handoff. Main-result test hardening and R3/R9 work need not wait. Once integrated under a separate authorization, compare final-live results at identical settings and document output in Part 3; merely merging R5 will not finish b.

## Final audit required checklist — R6.1 deliberate-error detection (open; next independent technical task)

- **Requirement (feedback pp.3–4,9):** repository tests **and Part 4 evidence**, for **each main result**, must catch an incorrect calculation, specifically a quarterly **mean replacing median**. A passing baseline or rerunning the app's own calculation is not such evidence.
- **Existing assets inspected:** tests/test_calculation.py::test_pooled_and_order has a skewed **pooled corridor** fixture; latest-quarter real checks assert corridor medians, not the whole Elena quarterly series. `test_amount_consistency.py` and `test_selection_workflow.py` assert quarterly values on two-row groups where mean equals median. R2 tests compare presentation/unchanged result tables, not independent quarterly expected medians. `verification/check_mvp_numbers.py:113` checks quarter medians but is not a pytest test and has R5/R10 input/runtime gaps.
- **Local verification/documentation:** professor reported the quarterly mutation escaped the former127-test suite; peer passages report some successful mutations. Neither supplies committed, current team-run failure output for every current main result. Current Part 4 pp.46–47 still shows old passing127 run, not deliberate failures. This audit did not mutate functions/run148 tests and does not assert the exact escape count of today's suite.
- **Action/dependencies/live:** add a separately authorized regression with at least one skewed quarterly group (e.g. costs1,1,9 -> median1, mean11/3), preferably also assert Elena real quarters, then demonstrate baseline pass and isolated mean mutation failure with actual captured test name/assertion/output. Extend a main-result-to-mutation matrix to wrong basket, filter, eligibility, ranking/order, score inputs and case-only formulas; restore original code after every experiment and retain reproducible harness/output. Preserve tests rather than modifying expectations just to pass. R6 work can start without R5 because synthetic semantics are independent; original-source provenance of real expected values remains an R5 dependency. Final Part 4 and final code tests must carry the evidence.

## Final audit required checklist — R7.1 five hardening categories (local evidence partial; final report open)

- **Requirement (feedback p.4):** Part 4 records for **a) heavy everyday use, b) unusual selections, c) tiny groups, d) data problems, e) consistency** what was tried, actual findings and each repair or supported inherent limit. Code tests alone are insufficient; fixable problems cannot just be called inherent limits.
- **a — existing evidence:** review notes record repeated Mexico200 → CubaQ3 → Cuba all → Mexico500 →200, search/sort/filter/error recovery and actual browser use. BUILD_REPORT has historical performance measurements, not current final-live timings. Professor pp.10 reports2.4–7.3s local updates,3–5.3s live and10.9s/17.7MB all-selection export. These are professor observations, not replayed audit timings. Remaining: cover every control in varied order and layout, document current slowdowns/problems and resolutions; no long-soak/concurrency claim.
- **b — existing evidence:** review AppTest covers empty lists=all, blank/special/unknown query, ten sort directions, contradictory bounds recovery and synthetic no-record intersection. Actual browser covers no-match search/stale basket/export. Professor reports all42×37/USD500 success and duplicate no-match message. Remaining: explicit malformed upload/typed-format/out-of-range/live cases and duplicate-message disposition; distinguish absent real data intersections from synthetic fixtures.
- **c — existing evidence:** R2 0/1/5/6, Cuba4/Somalia5 and pooled-versus-quarterly29-group coverage; channel cautions already exist. Professor notes Afghanistan6 from3 names and one-quote channel groups. Remaining: show these findings, threshold's rationale/limits and final-live warnings in Part 4; company/quote breadth optional O5 is not automatically solved by a quote threshold.
- **d — existing evidence:** six review preparation tests catch malformed/mismatched artifacts; negative-cost/payout missing-value cases pass. Professor p.10 additionally reports Nepal2023Q2 Western Union id928234770 fee193.22/total100.33%; Eritrea2016Q2 reference1 versus provider16.1;18 rows duplicated except ID;28 margin/rate residuals over1point;4 USD200 and2 USD500 total-component residuals over0.05point. These are **source-reported findings, not freshly reproduced here**. Current ID-based duplicate validation cannot establish absence of duplicate-looking services. Remaining: reproduce/trace these on retained data, assess effect on main results, coordinate original-record questions with R5, and record a correction/caution or evidenced source limitation. Do not deduplicate, repair publisher values or declare them inherently unfixable without evidence. O2/O4 related data concerns also need disposition.
- **e — existing evidence:** 72 exact table/12 metadata baseline parity checks, current app unchanged, local search/export row completeness, saved settings and stale guards; professor reports35 local/live values across7 selections agreeing and harmless4.610/4.61 precision differences. Remaining: final app/README/PDF/video/ZIP consistency ledger after final code, including new formatting and payout/cautions. Export warning omission remains a scope decision, not proof numeric values disagree.
- **Documentation/live:** all this evidence currently lives chiefly in notes, tests, old BUILD_REPORT and professor feedback. Actual validation Part 4 is still the old test table and127-pass statement. Transfer verified findings and accurate limits to final Part 4, include bug-to-regression links and removed-test inventory/reasons, then check all five categories against the final live app. R7.1 is not locally or fully complete as a deliverable.

## Final audit required checklist — R8.1 final-live decision video (open)

- **Requirement, every lettered part (feedback p.4):** **a)** every narrated action performed on screen; **b)** one named user's concrete decision and options, explicit chosen option/answer, readable pointed-out supporting numbers, and next action. Must be a new final-live recording; assignment asks about5minutes, README live URL visible in actual address bar at least once and playable video file submitted.
- **Inspected/implemented/documented:** README links the **MVP** YouTube demo, not a final recording. No committed final script, demo.mp4/demo.mov, response letter or final-video package was found in tracked files; targeted local filename searches located no final script. The professor's description of the6:36 screen tour and unperformed Remitly search is source-reported, not a new playback audit. Do not replace old evidence by assuming a new recording exists elsewhere.
- **Local verification/action:** no final video can be verified yet. Reuse a sound existing case/decision; team chooses its answer/options and next step, prepares a timed action script and rehearses every narration step, including actual search/sort if mentioned. Capture any newly introduced number/rank/list in the inventory below and expand R5/R6 coverage **before** recording. “More research” without a named option/alternative is not the required answer; an evidence-supported choice to use a named current tool may be valid.
- **Dependencies/live:** record only after final deployment/verified SHA, with visible readable numbers and a stated limit. Include playable root video (commit if under100MB; otherwise add to ZIP as assignment directs, or its permitted Drive fallback), check playback/duration and exact README URL. A YouTube-only old demo does not satisfy final-file delivery.

## Final audit required checklist — R9.1 opening/readability (open; routine technical repair)

- **Requirement, every lettered part (feedback p.4): a)** defaults' results automatically on opening without click; **b)** displayed numbers rounded, explicitly no binary tails or `0 / 6 (0.000000%)`; **c)** plain column words/units rather than code-derived `Fx margin usd`, `Transfer fee usd`, `Coverage pct`.
- **Inspected/implemented:** `streamlit_app.py:392` only analyzes when submitted/preset flag; else shows `Choose settings, then click Update analysis...`. Prior actual browser confirmed empty opening. `src/dashboard_presentation.py:46` still formats disclosure to6 decimal places; comparison_table rounds median/score but that does not solve b. `streamlit_app.py:33` still converts unspecified headers via underscore replacement/capitalize and leaves complete numeric columns as objects; USD/component/coverage labels remain mechanical. Current screenshot/review observations include raw-style Coverage pct. This is source/record-backed evidence, not a new browser replay.
- **Documentation/tests:** existing README explicitly tells users to Update and tests include test_ui_requires_update_and_blocks_stale_export; implementation must legitimately update startup expectations for the new requirement while retaining later pending-input guards. Do not change calculation precision, zero/missing semantics or stale-export protections. Neither PDF nor response letter records an R9 repair.
- **Action/dependencies/live:** separately repair one valid initial analysis per fresh session, rounded display copies and explicit unit-aware human labels throughout relevant views; protect later updates/evidence errors. Then verify fresh/incognito opening and every affected table on final live app, ensuring default/score/results remain identical at meaningful precision. No R5 dependency for the UI repair.

## Final audit required checklist — R10.1 reproducible case check from hand-in (open)

- **Requirement (feedback p.5):** case2.1's claim in Part2 that its script is reproducible must be true of the final submission, **or corrected**. Assignment R5 independently still requires a standalone admissible original-data checker.
- **Inspected/implemented:** `cases/elena/verification/verify_elena_trends.py:68` unconditionally calls `git show 208b0375...:prof-build-M2/data/rpw_usa_clean.csv.gz`; final case text/PDF pp.12–13 describe a reproducible frozen-blob check. No ZIP-compatible revision at b82d7ad. Broader check: `verification/check_mvp_numbers.py:277` unconditionally calls `git rev-parse HEAD` when building output metadata, so even its completed calculations depend on Git history being present. Its normal execution also rewrites tracked comparison outputs, so it was not rerun during this notes-only audit.
- **Local verification/documentation:** inspected both actual subprocess calls and current claims. `git -C .. rev-parse --is-inside-work-tree` from the checkout's parent (no repository) returned128, confirming the missing-repository context; no full final ZIP acceptance run was performed. A git archive lacks .git by design; retaining a commit string in a document is not the object database needed by git show.
- **Action/dependencies/live:** choose a separately scoped correction: make Elena's check use an explicit bundled/fingerprinted input (and optional history mode) or accurately withdraw its standalone claim; the former preserves useful evidence. Make general checker commit metadata optional/informational rather than a calculation prerequisite, coordinated with R5 to avoid competing edits. Test the actual extracted submission with no Git ancestry, following only README/Part3 commands, and retain output. Existing requirements/dependencies must be available via the documented download step. Correcting only Elena's prose can satisfy the R10 alternative but does not waive R5's runnable script or assignment-wide ZIP operation. Final-live equivalence is a separate release check.

## Final audit main-results inventory — definitions and evidence codes

Assignment definition: main results are the numbers/ranks/lists a decision rests on, including opening/default and cases/video; provenance lines/total file size alone are not main results. The current app opens with no result (R9 failure), so the intended default outputs below are identified as **after Update**, not falsely described as automatic opening evidence. This is not a lookup that legitimately postpones results. Inventory the final automatic view again after R9.

**Common analytical definition G:** one record is a modern RPW U.S.-origin surveyed service quote, not a sender, transaction, firm or market share. Choose cc1 for USD200 and cc2 forUSD500. Median total cost percent uses transparent=yes and observed selected-basket total cost; negative numeric costs remain; missing costs/non-transparent observations are excluded from cost medians but remain in all-matching denominators/provider evidence. Disclosure=no/all matching; coverage=eligible/all matching; absent denominator/quarter is unavailable, not0. Quarter points are separate medians; pooled results weight quote rows, not quarters equally. Current prepared hash is fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910, 29,542 rows,37 available quarters,42 destinations; historical prepared scope starts2016Q2, not the workbook's older2011 sheet. These are definition/provenance facts, not independent proof of original extraction.

**Independent check assets:** **V** = verification/check_mvp_numbers.py with saved comparisons/output/summary at8220045 (last script change3e589b7), Decimal/CSV expectations and app observed values,20,194 scalar comparisons/0 failures, prepared input only; **E** = cases/elena/verification/verify_elena_trends.py + saved output (last relocation6978eb5; frozen208b0375 prepared blob); **W** = cases/ana/check_ana_channels.py + case appendix; **C** = cases/ana-cash-pickup/verification/verify_ana_export.py + preserved46-row CSV. V/E/W/C are useful arithmetic evidence with different populations, not interchangeable original-publisher checks. **P** = professor's independent original-workbook recomputation of about60 case values (feedback pp.1–2), not a substitute for the team's submitted script/output. **T** test paths below are relative to prof-build-M2/tests/.

**Failure-evidence code F0 applies separately to every inventory row:** no current committed team-run calculation-mutation failure output mapped to that exact main result was found in Part4/repository. Existing passing tests offer the protections described, but do not prove R6 completion. Relevant professor/peer mutation observations are explicitly attributed, not invented team evidence. R5 provenance is pending for every prepared-data-derived row. Every row needs final-live/result-document parity; supporting case-only rows must be shown/labelled as external analysis rather than fabricated app features.

| ID / use | Exact selection and decision-driving result(s) | Definition, units, eligible records/exclusions | Independent coverage inspected | Existing test protection / wrong-calculation evidence |
|---|---|---|---|---|
| D1 — intended default after Update; validation§3.2; cash case2.3; MVP demo | USA→MEX,2025Q3,USD200,Cost & disclosure,weights2/3,1/3,0,no researcher evidence: median4.485%,46/46 eligible,0 disclosure flags; display4.485 or rounded4.49 must remain consistent. | G; quote collection2025-08-04–08-28; no cost exclusions here; lowest individual quote is not the median. | V, C, W, P and prior live/browser records; original bridge pending. This audit read the two central prepared records: Viamericas1212256012=4.37% (Internet/bank funding/Cash payout,Aug19) and Intermex1212256086=4.60% (Agent/cash funding/Cash payout,Aug20), whose mean is4.485. Records are service variants, not customer outcomes. | test_part4_calculation_claims::test_real_mexico_latest_quarter_independent_crosscheck; test_dashboard::test_real_notebook_dashboard_parity; payout visible AppTest also asserts4.485. F0. |
| D2 — default score/ranking if used; validation§3.6 | Same selection; MEX normalized cost≈0.314598 and score≈0.209732 using reference2.470%–8.875% across all42 available USA corridors in this quarter/basket, even when onlyMEX shown. | Unitless min-max cost and weighted index, not cost/probability; disclosure0 so score=2/3×relative cost. Missing positive-weight components unavailable; ties ordered by country/code. | V reference/score/display invariance; P, old live;12-analysis integration parity. | test_mvp_requests::test_cr04_shared_reference_is_display_selection_invariant; test_dashboard_improvements::test_two_component_weights_and_hand_calculated_scores; test_part4_dashboard_claims::test_display_filters_and_shared_reference_use_their_respective_scopes. Peer reported shared-reference mutation caught; no current submitted team output: F0. |
| E1 — Elena case2.1 publication, built-in outputs | MEX,USD200,Cost & disclosure,requested2024Q4–2025Q3 latest-four calendar window; observed2024Q4,2025Q1,2025Q3. Medians4.620%,4.715%,4.485%; each46/46 eligible/0 flags; Q2 absent,coverage unavailable. Pooled138 quotes median4.610%; endpoint−0.135percentage points. | G within each quarter versus all138 pooled; Q2 has no survey globally, not a zero-price point; no numeric exclusions in three observed samples. Collection windowNov18,2024–Aug28,2025. | E,V,P reproduce selected medians/counts/gap; original-source assertion in case awaits submittedR5 proof. | test_mvp_requests::test_cr05_calendar_window_has_no_backfill and ::test_cr06_cost_coverage_and_missing_surveys; grid gap tests; generic amount/selection tests. No identified exact independent quarterly-series pytest oracle; professor reported quarterly mean mutation escaped127. F0, highest-priority R6 gap. |
| E2 — Elena case-only common-profile sensitivity | Same three observed quarters, seven-field normalized key:43 common profiles, medians4.610%,4.700%,4.600%, endpoint−0.010pp; Q4→Q1 matches46,all-three43,three unmatchedQ1/Q3. Stricter11-field match31, medians4.610%,4.590%,4.370%. | **Not built-in dashboard.** Exact key listed in E/Part2: firm,payment instrument,access,payout,fee currency,200 principal/denomination; casefold/whitespace/comma-token normalize; exclude prices/dates/ID; reject duplicate ambiguous keys. Stricter key adds firm type,location,speed,network. Profiles are not proven persistent products. | E saved full output; V reproduces basic43 and three basic medians, not an equivalent proof of strict-key figures; P supports case values. | No dedicated automated profile-matching/strict-key main-result regression identified. Checker assertions alone are not pytest; input equivalence pending. F0. |
| E3 — Elena case-only starting-period sensitivity | Fixed MEX/USD200 endpoint2025Q3=4.485%; starts2023Q4=4.300(Δ+0.185pp),2024Q1=4.700(−0.215),2024Q3=4.485(0),selected2024Q4=4.620(−0.135). | **External supporting analysis**, per-quarter G on actual37-quarter history; start choice changes conclusion; no interpolation across missing surveys. Exact counts for each historical quarter are retained in E output (51,53,46,46 respectively). | E full-history and start-sensitivity output; V's chosen-window sweep does not cover every alternative start; P case-level check, original proof pending. | No dedicated assertion for all four start-sensitivity comparisons found. Generic median/filter tests do not certify these exact values. F0. |
| W1 — workshop case2.2; MVP video channel screen | MEX,Q3 2025,USD200,Cost & disclosure: Internet4.010%(29),Counter4.600%(15),Other/unknown4.730%(2),Mixed0/no median; overall4.485(46). Counter−Internet0.590pp=USD1.18. | G grouped by **sender access**; Internet-only/counter/Mixed/Other rule in W/app; no exclusion of the2Other rows from overall, but excludeOther/Mixed from the two-side gap. USD difference=basket×percentage-point gap/100, not a same-service saving. | W sorted Decimal check+actual case output, V, P; prior final-case numerical checks; original bridge pending. | test_kanishk_channel_costs::test_real_mexico_channel_medians_and_counts_match_independent_csv and ::test_internet_median_excludes_nontransparent_and_other_channels; test_mvp_requests::test_cr02_channel_dollar_difference. No current team mutation-failure output: F0. |
| C1 — cash-pickup case2.3 complete provider evidence | MEX,Q3 2025,USD200,Cost & disclosure: historical46-row provider list/export,median4.485,0flags; original CSV collectedAug4–28. Current added payout counts31Cash,14Bank account,1Own/partner Bank account; Internet label does not imply payout. | G full provider list kept even under view-only search; source pickup_method copied verbatim, unknown stays unavailable. Payout classifications are historical, not today's usability. Original preserved CSV predates payout implementation. | C checks original export numbers/column list; V numeric rows and preserved export; current R1 source-to-results/export comparisons/prior actual browser export. | test_recipient_payout::test_results_preserve_each_source_payout_method, ::test_complete_briefing_keeps_all_payouts_after_view_only_search, escaping/missing tests; search/sort tests. Source-copy invariant protects payout misassignment, but F0 for submitted deliberate corruption evidence. |
| L1 — Lea case2.4 two baskets, dashboard | PHL,Q3 2025,Cost & disclosure; USD200 median3.960%,58/58; USD500 median2.860%,57/58; both0flags. PerUSD1000 pooled-rate illustrations39.60 versus28.60 dollars, gap11.00. | G; one transparent Ria quote with200cost5.49% but blank500 excluded only from500/paired; identical total58 does not imply identical eligible sets. Repeated-installment prices assumed constant. | V both-basket medians/counts and case PDF; P. Root cases/lea has PDF/README, not an independently discoverable standalone paired-check script of its own; V contains it. | Generic amount/eligibility tests and V; test_part4_calculation_claims real cross-check is MEX, not a PHL-specific literal expected-value test. No dedicated exact PHL/58/57 regression identified. F0. |
| L2 — Lea case-only schedule decision | SamePHL/Q3,retain57 transparent rows with both basket costs; five200 versus two500:50 favor two,6 ties,1 favors five; median paired advantageUSD13.10. Western Union1212255507 exception rates3.46%/5.36% -> five34.60 versus two53.60 dollars (two costs19.00more). | **Not built-in paired-basket output.** Delta=10×(cc1pct−cc2pct) dollars perUSD1000; tied ifabs(delta)≤1e−9; exclude one missing500 row. No probability of actual future savings or guarantee a schedule meets family timing. | V asserts57/50/6/1/13.10; case PDF and P. Specific exception described in case/peer and data source; no independently saved exception-specific check result identified in general summary. | No dedicated pytest guarding paired counts/delta/ties/exception identified. V's command is useful external check, not test-failure demonstration. F0. |
| I1 — IFAD case2.5 highest corridor shortlist/rank | All42 destinations,Q3 2025,USD200,Cost & disclosure,1,010eligible/1,010quotes,0flags. Top5:Afghanistan8.875%(6),Cuba7.750%(4),Bangladesh7.525%(24),Guyana7.350%(21),Armenia6.950%(16). | G; rank corridor median or default score with all-zero disclosure (same order); universe all42, not global remittances. Six AFG quotes cannot establish market size/intervention benefit. Complete42-row values/order saved in V summary/ledger, not just top5. | V all-corridor/score checks, P, case PDF; R2 now flagsCuba but notAFG6 under threshold. | Generic median/scoring/order tests; R2 caution tests; no dedicated exact full42/top5 ranking mutation regression identified. Existing scorer normalization tests do not by themselves prove list membership/order. F0. |
| I2 — IFAD case explanatory fee/FX and composition, mixed built-in/supporting | SameAFG/Q3/USD200: median feeUSD7.745(n6),FXmargin4.945%(n6),total8.875%(n6); sum separate component medians8.8175% differs. Source provider-name counts3 (MoneyGram3,WU2,Walmart2World1),cash payout6,5blank pickup-location fields; case top5 name-count list3,3,9,5,5. | Fees/margins medians separately on transparent observed components with recorded currency; cannot add medians. **Name counts/location completeness are external case analysis**, not current corridor breadth feature; raw brands are not consolidated companies. | V fee/FX/total columns; Jiayi PDF states its separate prepared-CSV checks; P. No separate submitted Jiayi source-count script/output was found, and V does not assert its whole breadth/location list. | test_calculation::test_amount_currency_counts; test_mvp_requests::test_cr10_service_components_preserve_published_cost; generic fee tests protect semantics, not all literal AFG values/breadth fields. F0. |
| A1 — Part3 ACS explanatory result; potential video additions | MEX,Q3 2025,USD200,ACS loaded,Community mode weights.50/.25/.25:score0.244307; saved2020–2024ACS estimate1,141,433±9,233(90%MOE),county denominator3,279,681,share0.348031714,41mapped countries,SSD unavailable. | Population estimates/persons; modelrating=5×share then/5; scoreunitless. Fixed county denominator; country mapping explicit inclChina excludingHK/Taiwan; no remittance/member/need inference or uncertainty propagation. Not used live by current five cases. | V saved official ACS row/mapping checks; old liveACS screenshot; actual source JSON/CSV and tests. World Bank portion stillR5-dependent. | test_acs_evidence::test_population_share_uses_all_county_foreign_born_residents, ::test_country_mapping_and_unavailable_are_not_fabricated, ::test_acs_does_not_change_cost_mode; score fixture tests. Peer reports ACS-denominator mutation caught, not team-submitted current failure output: F0. |
| N1 — O4 added saved-result caution; any final video/provider decision | MEX,Q3 2025,USD200:2/46negative eligible totals;lowest−2.44%,Walmart2World1212256148,quarterQ3 (other1212255473≈−0.24%). Current MoneyGram2025Q3 search:3MEXIDs1212255417/5489/5632;140across allcountries with allperiods selected. | G; warning counts selected historical provider records, not negative market transactions. Search ANDs literal whitespace-separated terms across provider,country,quarter,ID; view filter, not analytical selection or best-provider list. | Prior direct prepared-row inspection/pricing helper+browser, source-ID match for search; this audit inspected Walmart row (Internet/debit-card/Cash,Aug28), not originalpublisher verification. Not yet a final-video main result unless used. | test_pricing_caveats both tests; test_part4_provider_search_sort::test_provider_search_matches_terms_across_fields and literal/numeric sorting. F0 if adopted as decision evidence; do not confuse passing warning-text assertions with calculation mutation output. |

Video inventory status: no final script/recording available, so **no final-video-specific result is marked verified**. Professor's account of the MVP video uses D1/W1 (4.485%,46/46 and0flags;4.01versus4.60 and0.59pp/USD1.18) and unperformed Remitly search. If the final script adds ACS weight reversals, payment-method comparisons, currency-specific results, paired schedules, new provider lists or a different period, add those exact selections/units/populations/oracles/mutation evidence before freezing R5/R6 scope. Do not silently promote peer-only figures to team results.

## Final audit optional disposition — O1 through O9 (not automatic required features)

No response-letter.pdf is present, so a documented team disposition is still needed for every optional item. An optional enhancement may remain unbuilt with a truthful reason; independently fixable misleading behavior still falls under the assignment's general correctness rules.

| Item / professor wording scope | Inspected current disposition and remaining decision/evidence |
|---|---|
| O1 — sender payment, provider/reference rates and amount received; optional case sentence about post2025cash tax | Payment/rates exist in prepared input but provider_details still omits payment instrument/rate fields; R1 payout is a different attribute. Dollar components already exist, so do not propose adding those from scratch. No new recipient-amount teaching card implemented. Team may adopt selected historical context or explain deferral. Any tax sentence needs current authoritative verification; never add2026tax to2025quoted cost, and do not treat peer cash-funded comparisons as existing same-service/currency evidence. |
| O2 — identify US-dollar payouts and shifting currency mix | No explicit payout-currency annotation/split in current provider/trend display. Professor gives301/1010rate1 quotes and24mixed corridors plus Nigeria/Ethiopia time shifts; these are source-reported, not audited calculations here. Country or pickup method alone does not establish currency. Pending optional disposition and, if adopted, explicit source/rate/currency interpretation plus tests. |
| O3 — composition change and pooled-versus-quarter reversal | POOLING caption explains row weighting and medians, and Elena separately matches43profiles. No built-in service-composition diagnostic/quarterly reversal explanation added. CR-11 remains open. Preserve existing analysis; team chooses annotation/view or evidence-backed deferral, without causal price-change claims. |
| O4 — negative costs and unusual reference rates | Negative-total warning **implemented locally** at1bb8577 and retained (count/min/service/quarter; prior review verified). No reference-rate warning: intentionally removed by that final commit; concern remains open. HTML negative/small-sample warning omissions remain a separate pending scope decision. Negative **margin-only** marking is not proven implemented; do not claim the whole optional item closed merely from total-cost warnings. |
| O5 — firm breadth/concentration and brand relationships | Raw provider rows/search exist; no corridor count/largest-share view or company consolidation. CR-14 open. Jiayi case-only name counts do not implement this feature. Cross-field search is fixed but does not aliasWesternUnion/Vigo. Optional adopt/decline/defer with truthful reason; if built, distinguish recorded names from companies. |
| O6 — score range/drivers, reference sensitivity, weight scenarios and out-of-range weight behavior | Component contributions, applicable weights, shared-reference scope and no-automatic-decision language already exist. No explicit current-data ceiling/explanation, side-by-side scenario retention or audited1.5-input resolution added. Professor's zero-disclosure/AFG-reference and ACSreversal examples are context, not freshly reverified final outputs. Review checked invalid sum recovery, which is not the same browser-level1.5typed case. Team disposition remains; no score/weight redesign inferred. |
| O7 — paired baskets on identical quotes | Lea's57-pair external comparison already exists in V/Part2/3. No built-in paired panel or missing500row-specific reason added; CR-12 open. Do not claim this analysis absent, nor mark optional view complete based on case-only code. |
| O8 — large LA communities absent from RPW | Source ACS JSON exists; app/README/report still lack the specific Korea/Iran/Taiwan coverage notice. Professor source gives136,573/105,498/61,809. Optional explanation/view pending; if adopted verify exact country category/mapping and preserve the population-not-participation distinction. |
| O9 — explicit encoding in tests; approximately5minute new video | Still five export reads without encoding: tests/test_integration.py:22,80,91; test_acs_evidence.py:90; test_mvp_requests.py:153. Existing148pass run usedUTF8mode, not a portability fix. Static issue persists; no fresh locale-failure claim. A small separate technical task can use explicitUTF8reads/documented command and verify actual default environment. Old6:36video is historical; final timing handled byR8. |

Professor p.7 explicitly does **not** require responses to additional peer-only suggestions (worked component example, ACSMOE at near ties, disclosure relabel, video multiquarter/ACS example, negative-sort/mixed fixture, shorter sidebar, live current-price links/features or adding tax to app prices). Do not turn these into mandatory scope or repeat a known mistaken peer claim that paired baskets were never compared.

## Final audit — hand-in requirements beyond the 11 feedback points

- Assignment deadline **Friday December4,2026,18:00Pacific**; one teammate uploads one ZIP. Final live app must be public without sign-in, run the same code/data as ZIP, and remain running/unchanged until grade email (December16at latest). These are source requirements, not actions performed here.
- Root README exists with introduction, live URL, data scope, app/test commands. It still names the deployment branch and old MVP demo/report, consistent with current pre-release state; update final artifacts/instructions when actually ready. Verify README alone on a clean extracted ZIP, including how prerequisites/data are obtained and Windows text encoding. No final ZIP acceptance run is recorded.
- Root validation.pdf exists but still has MVP title/content, Part3 “Numbers”/prepared-data scope and Part4 “Tests”/127pass snapshot. Assignment requires final Parts3 **Results** and4 **Tests and hardening**, complete main-result list, original-data check, deliberate-error outputs, all-five-category report, fixed-bug regression links and any removed tests with reasons. Actual current148pass evidence is in notes, not substituted into PDF in this audit.
- Root **response-letter.pdf** not found. Needs every R/O item in professor order, all11required numbered points and their parts, concrete changes/locations, and valid evidenced reason for each unmet required point (wrong/not applicable/data cannot answer/better alternative). Optional items also need disposition. A checklist here is not the response letter.
- Root **demo.mp4/demo.mov** and a final script not found; the existing YouTube MVP link is not a substitute for a new submitted final-video file. Follow under100MBcommit or explicit ZIP-add method/allowed Drive fallback, then check playback. Uncommitted/ignored work is absent from git archive by design.
- Screenshot refresh depends on final live SHA; do not put “refresh before final” markers in the handed-in cases or claim old captures show final integrated behavior. Preserve original evidence while updating final representations.

## Final audit — prioritized next tasks in dependency order

**Routine technical repairs, separately authorized (no implementation in this audit):**
1. **Next concrete independent task: R6 quarterly median regression and deliberate-error proof.** Add a skewed-quarter oracle, prove it fails under quarterlymean, restore baseline, record output/harness and expand to the main-result mutation matrix. It can proceed immediately without touching R5's original-workbook implementation.
2. R9a/b/c: automatic valid default analysis and human-readable display formatting/headers, preserving exact calculation results and later stale-state guards; update tests for the changed startup requirement, not merely to silence failures. O9 encoding portability is a small parallel repair if adopted, not a reason to rerun148tests now.
3. R10: repair Elena's ZIP-compatible input/claim. Coordinate any general-checker metadata/output changes with R5 because that teammate may edit the same file. Test extracted ZIP without Git only after the relevant fixes; no need to rebuild existing checks wholesale.

**Missing verification/documentation that can start now:**
4. Freeze this inventory's decisions/results for planned final view/cases; collect R6failure evidence per result, investigate/report professor R7data anomalies and actual user-flow hardening with source-versus-own observations explicit. Track each fix to a regression or appropriate visual/deployment check. Do not call duplicate-looking source rows an inherent limit before diagnosis.
5. Extend existing Part1 comparison assets forR3.1; gather evidence for supported present R3.2 rationale. Prepare Part4 all-five-category narrative and removed/changed-test inventory from records; preserve note history. Draft response-letter structure in the required item/point order once a separate document task is authorized. Current audit changes notes only.

**Work blocked by external R5 contribution:**
6. Confirm teammate branch/PR/SHA and manifest/script/output, then review whether it establishes original-source results or full prepared-row equivalence for all needed fields/populations. Reconcile all main-result differences and the case2.1unbacked workbook claim; integrate once separately authorized. Do not duplicate their verifier or infer progress from a branch title. R5.1b Part3 side-by-side final results and original-source provenance remain blocked until usable evidence arrives.

**Team decisions still needed (technical repairs above need no fresh product choice):**
- R3.1: select the named current tool and actual primary-user decision for the same-scope comparison/switching argument, consistent with existing case evidence; do not invent staff adoption/preferences.
- R3.2: decide, on supported present evidence, how to scope annual flow integration and a researcher-rating rubric. Record the actual timing/mapping/coverage/decision-validity findings; current ACS/template stay honestly described. A decision to retain a boundary is allowed if defended, not retrospectively fabricated.
- Decide whether offline HTML needs the app's small-sample/negative-total cautions; this remains pending, without automatically expanding requiredR2/O4scope.
- Record adopt/defer/decline and reasons for O1–O9, including the still-open reference-rate concern; a disposition is needed, not nine mandatory new implementations. Choose the final video user/decision/options/answer and next action, and identify any new main results. Confirm release/submission owners and timing; R5branch/evidence is missing coordination information, not a design decision.

**Final code freeze, deployment and submission dependencies:**
7. After authorized repairs/R5 integration and team review: run appropriate final tests once on the actual release candidate, retain results/mutation failures, check all main-result definitions/values/order/counts against independent admissible input. Update final README/validation/response letter claims accurately; no claim fully done from local code alone.
8. Under separate release authorization, deploy the approved code/data to the README's live app, verify actual deployed SHA/settings and anonymous/incognito access, and recheck main selections/controls/exports against the ZIP candidate. No shared branch push/deployment is part of this audit.
9. Capture **new final-live** case/default/hardening screenshots, update final Markdown/PDF consistently, visually verify all changed pages, and record the new≈5minute decision video with address bar and performed steps. Reaudit any video-added result before freezing. Finalize response-letter evidence links rather than treating these notes as the deliverable.
10. All teammates commit/push authorized final work, build the actual submission ZIP, confirm root required files and complete screenshot/supporting-document hierarchy, execute README+all-check commands without Git history, verify video playback and live/ZIP data+code identity. One owner submits by the deadline and maintains the live freeze. Local relative PDF hyperlinks need the distributed repository hierarchy; a standalone downloadedPDF remains viewer/hierarchy-dependent.

## Final audit — commands, findings limits and notes-only boundary

- Used git fetch/status/history/ancestor/diff inspection, tracked-file inventory and targeted searches; source searches covered this task/workspace, Documents/Downloads/Desktop and dso576 before identifying the exact source paths. Read relevant repository code/tests/cases, actual PDF text for current validationpp.3,12,46–47, Lea's full3-page case, Jiayi's case text, saved number ledgers/output and reviewer/repair notes. Peer feedback was supporting reading, not independently rerun peer scripts.
- Read-only prepared-CSV inspection confirmed actual default-median central quote types and Walmart record described in D1/N1; prepared hash still matches prior checks. This is opening-record evidence on the prepared input, **not a duplicate R5 original-workbook verification**. Do not treat checksum equality as live-code identity.
- One Windows rg call used a literal `tests/*.py` path and failed; corrected to a directory search with `-g '*.py'`. No conclusion depends on that failed search. pypdf emitted an existing startxref-recovery warning while reading a case PDF; text was recovered, but no new PDF corruption/visual defect was established or fixed in this audit.
- No expensive suite, mutation experiment, live deployment inspection, PDF rendering or archival acceptance run was repeated. Earlier passing counts retain their stated dates/code scope; no claim of current final-live completion. Source-reported performance/data anomalies are labeled and require follow-up, not invented audit reproduction.
- Only hardening-notes.md is changed for this audit. Final review must confirm this file alone is staged/committed and pushed to integration/module13-team. No app/test/document/PDF/screenshot/deployment change, source repair, branch deletion, merge or push to main/feature/mvp-change-requests is included.

## Final audit — concurrent work preserved before delivery

- The first normal push was rejected (fetch first), because Kanishk independently pushed 0a9dfd3c50fcbc0f5a47a3832ded107f947b1083 during this audit. Fetched and inspected its actual diff: only .gitattributes and my-contribution-kanishk.md, no app/test/data/validation changes. Rebased the single local notes-only audit commit onto that remote tip without conflict or force-push. Existing conclusions about unchanged application code and pending R5 remain applicable.
- Inspected the new contribution record's relevant sections: it preserves R1 before-fix failures, missing-payout display correction and historical local-browser/export checks. This supports fixed-bug test history, but is not a current main-result calculation-mutation matrix or final-live evidence. Do not confuse its instructional median example with a performed R6 experiment.
- New .gitattributes explicitly marks `/my-contribution-kanishk.md export-ignore`. Preserve that teammate's choice and work. The personal log is available in Git but excluded from a normal git archive/GitHub source ZIP; any final response/validation claim needing its evidence must carry the relevant evidence in a submitted deliverable or other included artifact. Do not rely on an excluded personal record to satisfy R6/R7/R10. The audit's own difference from the fetched integration tip remains hardening-notes.md only.

## R6 scoped implementation — quarterly median regression (2026-12-01 PST)

- Read AGENTS.md and the latest notes, including ef2c96e's requirements/results inventory, before editing. Initial checkout was clean on integration/module13-team at ef2c96e61b3c6593fd076164f46b2c85b4402c7f. Fetched origin before work and again after verification; both times HEAD versus origin/integration/module13-team was 0/0. Preserved Kanishk's concurrent 0a9dfd3 contribution record and export-ignore attribute; no teammate work was discarded.
- The user explicitly chose the method and reason: a deliberately skewed small dataset, exercised through the actual app quarterly-result path, should distinguish median from mean and prevent recurrence of the R6 failure. Scope here is one regression plus its actual deliberate-error evidence. No production calculation change was needed or made in the working checkout.
- Inspected tests/test_calculation.py::test_pooled_and_order (skew protects pooled corridor median), test_amount_consistency.py and test_selection_workflow.py (quarter groups of two, whose mean equals median), the R2 presentation tests, DashboardSession.analyze and calculate_summaries/measure_groups. Existing coverage did not adequately assert skewed, independently expected quarterly medians across multiple quarters, so the new test is not a duplicate of an adequate quarterly oracle.

## R6 quarterly regression — fixture, assertions and main result protected

- Added only `prof-build-M2/tests/test_quarterly_median.py`, function `test_quarterly_median_uses_each_quarters_eligible_quotes`, parameterized into two collected cases. It calls DashboardSession.analyze with MEX, USD200, Cost & disclosure and both 2024_1Q/2024_2Q, which invokes the same calculate_summaries result construction used by the Streamlit app.
- Synthetic eligible cost percentages: Q1 `[1, 1, 9]` -> independently known median **1**, mean **11/3**; Q2 `[10, 10, 20, 80]` -> median **15**, mean **30**. The seven eligible rows pooled together have median **10**, wrong for either quarterly point. Expectations are literal arithmetic, not computed by app helpers or copied from observed results. Both odd/even eligible counts are protected, with randomized input order.
- Each quarter adds one transparent missing cost and one non-transparent cost of1000. Assertions verify exactly two unique quarter rows for MEX,11 matching quotes overall; Q1 eligible3/total5/flagged1/disclosure1/5; Q2 eligible4/total6/flagged1/disclosure1/6; and each quarter's median. Missing/non-transparent costs must not enter either median, and a pooled value cannot satisfy either median assertion. All earlier assertions were retained unchanged throughout the demonstration; no existing test was weakened or edited.
- Main-results inventory connection: directly protects **E1**, the built-in per-quarter cost medians and their observation counts underlying Elena's historical-trend interpretation, against the professor's specific quarterly mean substitution. It protects the shared quarterly aggregation semantics, not a fresh original-workbook check of Elena's actual4.620/4.715/4.485 values. It does not implement the case-only E2/E3 profile/sensitivity calculations. This is **partial R6 coverage**; it does not close R6.1 for every main result or update validation Part4.

## R6 quarterly regression — passing correct-code check

Commands ran from `work/project/prof-build-M2` using the existing locked uv environment (CPython3.14.7). Environment: PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1, UV_CACHE_DIR set to the task's work/uv-cache, TEMP/TMP to the task's work directory. No dependency/lockfile change.

```text
uv run pytest -q -p no:cacheprovider tests/test_quarterly_median.py --basetemp ../../pytest-r6-correct
..                                                                       [100%]
2 passed in 0.43s
Correct-code pytest exit: 0
```

Full command output was retained in task-local `work/r6-correct.txt`; the above is the actual output, not an expected result.

## R6 deliberate-error check — isolated production mutation and actual failures

- Created a fresh **temporary copy**, not a linked/shared working checkout, outside the Git repository at the task's `work/r6-quarterly-mean`. From the correct repository root ran `git archive --format=zip --output=../r6-quarterly-baseline.zip HEAD prof-build-M2`, extracted that archive into the fresh directory, then copied the new test into its tests directory. No .venv/data preparation or R5 implementation was duplicated. Tests used the original environment's Python executable with the isolated prof-build-M2 as current directory and pytest's configured pythonpath `.`.
- Before mutation, printed/import-checked src.calculate_summaries.__file__: it resolved inside `work/r6-quarterly-mean/prof-build-M2/src/calculate_summaries.py`, not the real checkout. Main and isolated production-file SHA-256 matched `317aab581163d6df65c6318cc7f0e4e1a2bf11d375fc9b6906cf4dddbd6aa33f`. Ran the new test in that isolated baseline: **2 passed in0.46s**, establishing a working import/environment before the fault.
- Changed exactly one line in the isolated **production** measure_groups aggregation, so only the actual quarterly-result calculation uses mean. Corridor/channel aggregation remained median. Reproduction diff (never applied to the working branch):

```diff
-        median_total_cost=('_eligible_cost','median'), observations=('_eligible_cost','count'),
+        median_total_cost=('_eligible_cost','mean' if 'reporting_period' in extra else 'median'), observations=('_eligible_cost','count'),
```

From `work/r6-quarterly-mean/prof-build-M2`, the actual command was:

```text
../../project/prof-build-M2/.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider tests/test_quarterly_median.py --basetemp ../../pytest-r6-mutant
```

The captured output in task-local `work/r6-mutant.txt` contained these actual assertion excerpts (fixture/source echo omitted here):

```text
FF                                                                       [100%]
__ test_quarterly_median_uses_each_quarters_eligible_quotes[2024_1Q-1.0-3-5] __
>       assert point.median_total_cost == pytest.approx(expected_median)
E       assert np.float64(3.6666666666666665) == 1.0 ± 1.0e-06
E         comparison failed
E         Obtained: 3.6666666666666665
E         Expected: 1.0 ± 1.0e-06
tests\test_quarterly_median.py:56: AssertionError

_ test_quarterly_median_uses_each_quarters_eligible_quotes[2024_2Q-15.0-4-6] __
>       assert point.median_total_cost == pytest.approx(expected_median)
E       assert np.float64(30.0) == 15.0 ± 1.5e-05
E         comparison failed
E         Obtained: 30.0
E         Expected: 15.0 ± 1.5e-05
tests\test_quarterly_median.py:56: AssertionError

FAILED tests/test_quarterly_median.py::test_quarterly_median_uses_each_quarters_eligible_quotes[2024_1Q-1.0-3-5]
FAILED tests/test_quarterly_median.py::test_quarterly_median_uses_each_quarters_eligible_quotes[2024_2Q-15.0-4-6]
2 failed in 0.56s
Mutant pytest exit: 1
```

Both cases reached the final median-value assertion after passing the counts, flags, grouping and metadata assertions. The obtained numbers are exactly the introduced means. There was no import, fixture, collection or environment error. The orchestration checked pytest's exit was1 (the intended test-failure code); it did not reinterpret a crash as successful fault detection.

## R6 mutation disposal and final correct-code verification

- Discarded the intentional source edit by overwriting **only the temporary copy's** calculate_summaries.py with the untouched production file from the real checkout. The baseline ZIP already contains correct code. Rechecked main/restored temporary source hashes: both equal the original317aab58... hash above. `git diff --exit-code HEAD -- prof-build-M2/src prof-build-M2/streamlit_app.py prof-build-M2/uv.lock prof-build-M2/pyproject.toml` returned0; the real working branch's production median was never changed.
- From the restored temporary prof-build-M2 ran the same Python/pytest command with `--basetemp ../../pytest-r6-restored`. Actual output retained in `work/r6-restored.txt`:

```text
..                                                                       [100%]
2 passed in 0.43s
Restored-isolation pytest exit: 0
```

- Staged the new test before the complete run, so it is part of the tracked test inventory. Ran the documented full pytest suite once on final correct code, from the main prof-build-M2 with the environment above:

```text
uv run pytest -q --basetemp ../../pytest-r6-full
........................................................................ [ 48%]
........................................................................ [ 96%]
......                                                                   [100%]
150 passed in 51.21s
Full suite pytest exit: 0
```

- Full output retained at task-local `work/r6-full.txt`. The prior148 tests plus the two new parameter cases pass. `git diff --check`/staged whitespace check passed. Reviewed the final diff: only the new regression and appended evidence notes are intended for commit; production code, old tests, PDFs, validation documents, screenshots, .gitattributes and teammate contribution record are unchanged by this task. Historical earlier test counts remain historical, not overwritten.

## R6 status after this task — partial evidence, remaining work

- The scoped quarterly median task now has correct-code pass -> isolated production quarterly-mean failure -> restored-code pass -> full150-test pass evidence. This supersedes F0 **only for E1's quarterly median-versus-mean calculation mechanism**. Counts are asserted but no separate deliberate denominator/count mutation was demonstrated. Do not claim all E1 sensitivity/real-source values, all main results, or R6.1 fully complete.
- Remaining deliberate-error matrix includes default/pooled medians and exclusions, basket/filter scope, scoring/reference/ACS calculations, channel dollar gaps, ranking membership/order, payout/provider mappings, fees/components, case-only profile/starting-window analyses and paired-schedule calculations, as relevant to inventory D1/D2,E2/E3,W1,C1,L1/L2,I1/I2,A1 and any adopted N1/video results. Existing passing tests and source-reported peer experiments remain useful starting points, not replacements for actual current submitted failure evidence.
- Original-workbook verification remains **R5 in progress externally; branch and evidence pending**; synthetic arithmetic here neither duplicates nor certifies it. No R9/R10 implementation, final report or PDF update in this task. Transfer the scoped R6 evidence into final Part4 only in a separately authorized document task; final-live screenshots/video and release requirements remain open. No intentional error is staged/committed, no shared-branch merge or deployment is included.

## R6 main-results matrix — continuation scope, evidence and completion (2026-12-01 PST)

- Read AGENTS.md/latest notes before work. Initial checkout was clean at 2e40f10a5a1c3a58f336bc49fbfafeb05ba15574; fetched origin before changes and before final verification, with 0/0 divergence both times. Preserved all prior notes, Kanishk's record/export-ignore rule and the quarterly regression. No production app/calculation/weight/data changes, no R5 work, R9/R10 repair, export-warning change, final report/PDF/screenshot update or deployment.
- The agreed method is one plausible calculation fault at a time in an isolated copy, independently known expected answers, actual code paths and actual wrong-result assertions. Existing adequate tests were reused. This continuation adds one focused test module with **8 collected cases**, not13 artificial tests. It also adds reusable mutation/evidence tools and raw results under [verification/r6](verification/r6/README.md).
- **Technical result for the current 13-group inventory:** coverage is complete at the bounded deliberate-error-demonstration level requested here: **37 distinct mutations caught by wrong-value/list assertions, plus one additional production-guard rejection**, with every corresponding correct-code restoration test passing. The existing quarterly-only mean experiment at2e40f10 remains valid and was **not repeated**. The correct production paths it tested are unchanged. This supersedes the inventory's historical F0 labels for the covered calculations; it is not an exhaustive mutation score or proof against every possible error in every field.
- **R6.1 is not yet fully delivered:** the technical evidence still must be selected, explained and included in validation.pdf Part4/response letter on the final code. R5 original-publisher provenance remains external/pending, final-live consistency remains separate, and newly added video/main results require their own mapping. None of those limitations is disguised as completed work.

## R6 matrix — actual test paths and newly executable case evidence

- Dashboard tests execute DashboardSession/calculate_summaries or the real presentation/evidence helper used by the app. Existing protections for skewed pooled medians, eligibility, disclosure, basket selection, filters, shared references, weighted scores, ACS, payout copying, service components, channel arithmetic and search/sorting were reused with their assertions unchanged.
- New `prof-build-M2/tests/test_r6_main_results.py` closes gaps in: Elena's full basic/strict profile and starting-window output; Lea's actual paired-calculation statements on skewed and real prepared samples; the exact current top-five shortlist/counts and Afghanistan component medians; skewed fee/FX medians excluding opaque values; actual case-name/location counts; negative-warning count/minimum; and the previously prose-only pooled schedule dollar illustrations/exception. Expected answers are literal arithmetic or existing independently documented case values, not read from the result being tested.
- Elena's actual script `cases/elena/verification/verify_elena_trends.py` runs its main function, median/profile code and reporting. Tests supply the identical pinned prepared bytes at its Git I/O boundary, keeping its SHA check. No calculation is mocked; no original workbook check or standalone R10 repair is claimed. Adding quote IDs to the real matching key gives0 rather than43 common profiles; using its mean instead of median gives4.811 rather than4.610 for the first basic-profile median.
- Lea's existing monolithic checker `verification/check_mvp_numbers.py` writes reports and runs unrelated sweeps. The test compiles **six verbatim AST nodes from that actual file** (number/median helpers plus phl/paired/deltas/paired_summary assignments) and supplies its latest_rows input. There is no copied/reimplemented paired formula in the test. A structural assertion requires review if those nodes change. This tests that calculation, not the entire command or its Git metadata/output handling. The skewed fixture has missing/opaque exclusions, a different corridor, a tie and an exception:5 pairs,3 favor two,1 tie,1 favor five, deltas10/20/100/0/-20, median10 versus mean22. The actual PHL sample also asserts57/50/6/1,USD13.10 and exception−USD19.00.
- Some original case figures were documented only as prose arithmetic or a stated prepared-data check without a submitted script. Added **new, explicitly labelled evidence calculators**, not retrospective claims about what the authors ran: [check_provider_composition.py](verification/r6/check_provider_composition.py) for recorded names/cash/location counts, and [check_schedule_benchmarks.py](verification/r6/check_schedule_benchmarks.py) for the pooled-rate USD1000 benchmarks and the Western Union exception. They independently print actual prepared-data results outside pytest; captured output is [case-analysis-output.txt](verification/r6/case-analysis-output.txt). These do not become dashboard features or original-publisher-data verification. Names are raw recorded firm names, not consolidated companies; pooled schedule benchmarks remain distinct from paired savings.

## R6 coverage table — all 13 audited main-result groups

Test names below are in `prof-build-M2/tests/`. Full mutation replacement text, exact node IDs/commands, source/input hashes and complete assertion output are linked through each run's summary; the table gives concise actual failure values. One shared aggregation/formula fault can protect several groups; this is why the mapping is many-to-many rather than one synthetic test per inventory row. Synthetic fixtures test the same mechanism, not a claim that their values are actual historical quotes.

| Main-result group | Actual calculation / supporting source | Protecting tests used | Deliberate errors and actual failing result | Remaining R6 technical gap |
|---|---|---|---|---|
| **D1** default costs/counts/disclosure | calculate_summaries.measure_groups, eligibility/basket selection; filter_quotes | test_calculation::test_pooled_and_order / ::test_three_corridor_normalization_and_transparency; test_amount_consistency; test_part4_dashboard_claims scope test; negative-cost test | M01 mean gives3.6666666666666665≠1; M02 removed eligibility changes normalized value0.5≠1; M03 wrong disclosure denominator2≠2/3; M04 wrong basket3.5≠7; M30 clipping gives0≠−4; M35 valid quote dropped gives6≠4. | None for the demonstrated mechanisms; this is not original-source or current-offer verification. |
| **D2** default reference/score | build_cost_reference, normalization, weighted contribution loop | test_mvp_requests::test_cr04_shared_reference_is_display_selection_invariant; test_dashboard_improvements::test_two_component_weights_and_hand_calculated_scores; test_calculation::test_fixture | M06 displayed-only reference yields valid_corridors1≠2; M07 omitting minimum in numerator gives normalized3≠1; M08 ignored weights score1≠2/3; M15 wrong relevance scale produces[0.575,0.075]≠[0.65,0.15]. | None for current reference/score calculations demonstrated. |
| **E1** built-in quarterly trend/counts/gaps | actual period_summary construction, shared aggregation and coverage | Preserved tests/test_quarterly_median.py evidence at2e40f10; test_mvp_requests::test_cr06_cost_coverage_and_missing_surveys; scope test | Prior quarterly-only mean gives3.6667≠1 and30≠15; retained without repeating. M28 coverage denominator gives100%≠97.8260869565%; M35 silent row loss gives6≠4. | None for current demonstrated quarterly/coverage mechanisms; actual original-source provenance remainsR5. |
| **E2** case-only basic/strict profiles | Elena script's real main/profiles/median functions | test_r6_main_results::test_elena_profile_and_start_sensitivity_output | M20 adding quote ID to key gives common0≠43; M21 mean gives first profile median4.811≠4.610; M22 strict rule accidentally basic gives43≠31. | None for the documented basic/strict computations; profile identity remains a stated interpretive limit. |
| **E3** case-only start sensitivity | Elena script's history medians and endpoint-minus-start reporting | Same actual Elena main-output test | M23 sign reversal gives2023Q4 endpoint change−0.185 instead of+0.185; all four reported starting comparisons are asserted. M21 also guards the shared historical median function. | None for current arithmetic; start choices/causality are not validated by these tests. |
| **W1** workshop channels and dollar gap | channel_summary uses measure_groups; channel_cost_comparison | Existing test_kanishk_channel_costs::test_real_mexico_channel_medians_and_counts_match_independent_csv; test_mvp_requests::test_cr02_channel_dollar_difference | M38 channel-only mean produces4.381724137931035≠4.01 in the independent real-CSV channel oracle; M10 decimal scale produces+11.80/−11.80 instead of+1.18/−1.18. | None for current channel median/gap calculations. |
| **C1** complete provider/payout evidence | actual provider_details construction/copy; view-only search | Existing test_recipient_payout::test_results_preserve_each_source_payout_method; test_part4_calculation_claims::test_real_mexico_latest_quarter_independent_crosscheck; provider-search test | M16 payout overwritten by sender channel gives100% mismatched series; M31 truncation leaves1ID instead of complete46-ID set; M19 term union returns extra IDs. | None for source-row mapping/list mechanisms demonstrated; historical availability is not current eligibility. |
| **L1** basket summaries and pooled-rate dollar benchmarks | calculate_summaries basket field; new executable schedule_benchmarks evidence calculator | test_amount_consistency; test_cr06_cost_coverage; new test_schedule_benchmark_dollars_and_exception | M04 USD500 result3.5≠7 on controlled input; M28 coverage100%≠97.8261%; M36 real pooled benchmark396≠39.60 dollars. Test also checks58/57,28.60,11.00 and34.60/53.60 exception amounts. | None for these calculations; repeating historical prices is still an assumption. |
| **L2** case-only paired schedule | Verbatim existing check_mvp_numbers paired AST statements; exception dollar evidence calculator | test_r6_main_results::test_paired_schedule_case_calculation (skewed+PHL); schedule benchmark test | M24 scale gives1≠10 on skewed and1.31≠13.10 on real sample; M25 dropping ties leaves4≠5 pairs (also real mismatch); M26 mean gives22≠10; M36 protects individual exception dollar conversion. | None for paired filtering/counts/difference/median and documented exception mechanics. |
| **I1** IFAD top-five/42-corridor ranking | actual corridor median, score and descending sort | New test_ranked_corridor_shortlist; shared median/score tests | M09 reversed order begins[NGA,PAK,…] instead of[AFG,CUB,BGD,GUY,ARM]; M01/M02/M08 protect shared aggregate/eligibility/score. Oracle also checks top costs/counts,42 corridors,1010 quotes. | None for the current decision-driving shortlist mechanism; not an exhaustive fault injection at every interior rank. |
| **I2** components, recorded breadth and completeness | actual fee_summary/fx_margin_summary/service_cost_breakdown; new executable provider_composition evidence | test_fee_and_fx_medians_exclude_opaque_values; existing test_cr10_service_components_preserve_published_cost; test_ifad_case_recorded_name_and_location_counts; actual AFG component oracles in shortlist test | M11 fee mean4≠1; M12 FX mean3≠0; M13 FX dollars22≠2.20; M37 published dollars52≠5.20; M27 quotes-as-firms6≠3; M32 inverted missing-location count1≠5; M33 cash-from-access gives4 instead of6. | None for the documented calculations; raw-name counts are not company consolidation and blanks do not prove unavailable pickup. |
| **A1** ACS audience mapping/input/score | community_size_rating/acs_relevance; actual weighted scorer | Existing test_acs_evidence population denominator / country mapping tests; test_calculation::test_fixture; shared-reference/weight tests | M14 wrong county denominator produces0.533816938≠0.348031714; M34 omitted mapping yields40≠41; M15 wrong rating divisor changes known community scores; M06/M08 protect reference and weighting. | None for current arithmetic/mapping-count mechanisms; population validity/MOE propagation remain separate limits, not solved needs. |
| **N1** negative quote caution and searched/sorted provider view | pricing_caveats/recent_provider_rows; negative-cost preservation | Existing pricing test, literal cross-field/numeric-sort tests, negative-cost regression; new negative-count/minimum test | M17 wrong negative minimum makes assertion requiring−2.44%/service1212256148 false; M18 says4of4 instead of2of4; M19 extra IDs; M29 lexical order[B,A,C,D]≠[A,C,B,D]; M30 replaces negative median−4 by0. | None for these current mechanisms. Any new final-video result needs explicit scope review. |

## R6 execution evidence — commands, correct baselines and wrong-result failures

Environment: existing locked uv/CPython3.14.7, PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1; UV_CACHE_DIR and TEMP/TMP in this task's work directory. No new package/dependency. From prof-build-M2 ran:

```text
uv run pytest -q -p no:cacheprovider tests/test_r6_main_results.py --basetemp ../../pytest-r6-results-first
6 passed in 2.61s

uv run python ../verification/r6/run_mutations.py --run-id matrix-01
Correct-code baseline: 26 passed in 9.14s
uv run python ../verification/r6/run_mutations.py --run-id matrix-01 --review-existing
uv run python ../verification/r6/run_mutations.py --run-id matrix-02 --only M29 M30 M31 M32 M33 M34
Correct-code baseline: 5 passed in 3.21s
uv run python ../verification/r6/run_mutations.py --run-id matrix-03 --only M35
Correct-code baseline: 1 passed in 0.46s
uv run python ../verification/r6/run_mutations.py --run-id matrix-04 --only M36 M37
Correct-code baseline: 2 passed in 1.88s
uv run python ../verification/r6/run_mutations.py --run-id matrix-05 --only M38
Correct-code baseline: 1 passed in 1.20s
```

The first six-case command preceded adding the focused negative-count and pooled-dollar tests; all eight final cases subsequently passed in selected baseline/restoration runs and the full final suite. Exact expanded Python/pytest commands and stdout/stderr for every experiment are in the evidence logs, including their actual exit codes. Existing quarterly mutation commands/output at2e40f10 remain above, not recreated here.

- [matrix-01 summary](verification/r6/matrix-01/summary.json): M01–M28,27 assertion-based catches plus1 production guard; [correct baseline](verification/r6/matrix-01/correct-before.txt).
- [matrix-02 summary](verification/r6/matrix-02/summary.json): M29–M34,6 assertion-based catches; [correct baseline](verification/r6/matrix-02/correct-before.txt).
- [matrix-03 summary](verification/r6/matrix-03/summary.json): M35,1 assertion-based catch; [correct baseline](verification/r6/matrix-03/correct-before.txt).
- [matrix-04 summary](verification/r6/matrix-04/summary.json): M36–M37,2 assertion-based catches; [correct baseline](verification/r6/matrix-04/correct-before.txt).
- [matrix-05 summary](verification/r6/matrix-05/summary.json): M38,1 assertion-based catch; [correct baseline](verification/r6/matrix-05/correct-before.txt).

Every mutant log is named `<ID>-mutant.txt`, with a paired `<ID>-restored.txt` showing the relevant test passes again. Representative **actual** assertion excerpts:

```text
M01: E   assert np.float64(3.6666666666666665) == 1
     1 failed in 0.23s
M20: E   assert 0 == 43
     1 failed in 1.27s
M21: E     At index 0 diff: ['2024_4Q', '43', '4.811'] != ['2024_4Q', '43', '4.610']
     1 failed in 1.31s
M22: E   assert 43 == 31
     1 failed in 1.28s
M24: E         Obtained: 1.3100000000000000
     E         Expected: 13.10 ± ???
     2 failed in 1.26s
M26: E   AssertionError: assert Decimal('22') == 10 ± ???
     2 failed in 1.24s
M35: E   assert np.float64(6.0) == 4.0
     1 failed in 0.45s
```

Here `???` is pytest's actual short rendering for Decimal tolerance, not an invented number or missing experimental result. Raw files provide full context; the summary/table transcribes the observed values. Each assertion-based mutation exited1 at a numerical/list/series assertion with the intended changed result, not an import/syntax/collection/environment failure.

## R6 execution limits — guard, classifier correction and safe restoration

- **M05 is deliberately not counted as a wrong-value assertion demonstration.** Replacing the period mask intersection with union was rejected by calculate_summaries' existing `ValueError: Filtered rows disagree with resolved selections / destination labels`. It did not silently return a wrong number. That is useful fail-fast behavior, not a newly found production bug. To satisfy the numerical-filter proof independently, M35 drops one otherwise valid selected quote: its median changes6 versus expected4 and the existing scope test fails by assertion. No product decision or app fix was needed; no numerical survivor remains among the scoped experiments.
- Initial matrix-01 classification required the literal `AssertionError`; pytest --tb=short often emits `E assert ...` only. The initial outer runner returned1/flagged those traces for inspection despite the tests failing numerically as intended. Inspected and reclassified the **saved** logs without rerunning the mutations or weakening a test. [summary-initial.json](verification/r6/matrix-01/summary-initial.json) and all raw logs are retained. Corrected the classifier and distinguished M05's guard. M13's original over-broad W1 metadata label was corrected to I2 service components; the original metadata remains preserved, and W1 has its direct M10/M38 evidence.
- Each experiment used a fresh git-archive snapshot under a verified temporary descendant of the task's work directory, with current new tests/evidence calculators overlaid. Only one source replacement was installed at once. The runner restores exact original bytes in a finally block, runs the same selected test on the restored code, verifies all working source hashes, and removes only its own validated temporary directory. All38 restoration runs passed; all five reports confirm their temporary copy was removed. The working app/case scripts were never mutated.
- Input identity remains prepared SHA-256 fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910. Reports store the base2e40f10 SHA and source/test hashes; matrix-01–03 preceded the appended final pooled-dollar test, and matrix-04/05 include it. Existing assertions were not altered when that test was appended. New evidence calculators are correctly scoped prepared-data analyses, not original-data certificates or changes to historical data.
- Raw pytest output contains trailing spaces on blank `E` lines; those logs are preserved exactly. Whole-evidence `git diff --check` flags those captured whitespace lines. Scoped source/JSON/Markdown whitespace checks pass; no production formatting change or evidence sanitization was used to hide them. An initial staging command used repository-relative paths while in prof-build-M2 and failed; corrected from repository root. Test collection/execution itself succeeded and final test bytes are staged unchanged.

## R6 final correct-code verification and remaining delivery work

- A preliminary complete suite passed157tests in35.38s before the final audit identified that Lea's pooled-dollar illustrations lacked an executable case path. Retained that genuine run in [preliminary-157-suite.txt](verification/r6/preliminary-157-suite.txt). Added the focused benchmark evidence/test and demonstrated M36; this justified one final full run after the **last test change**. No unchanged expensive check was repeated without a new coverage change.
- Final command, from prof-build-M2 with the environment above:

```text
uv run pytest -q --basetemp ../../pytest-r6-matrix-final
........................................................................ [ 45%]
........................................................................ [ 91%]
..............                                                           [100%]
158 passed in 42.87s
Final full suite pytest exit: 0
```

- Actual final output: [final-correct-suite.txt](verification/r6/final-correct-suite.txt). The150 prior tests, including the preserved quarterly regression, plus8 new cases pass. M38 used an existing unchanged test after this run; only evidence/harness/notes changed afterward, so another full suite was unnecessary. Production app, existing case calculations, data, old tests, weights, lockfile and dependencies remain unchanged.
- **R6 technical evidence is complete for the current13 audited groups' calculation mechanisms**, with actual fault output, baseline/restoration checks and executable case-only support. No current numerical survivor or newly exposed production bug needs a silent behavior change. This is bounded evidence, not a claim every possible wrong calculation is caught, nor proof of decision validity, current prices or publisher-data correctness.
- Pending: include this evidence and interpretation in validation.pdf Part4/response letter in a separately authorized document task; revalidate after any later calculation/test refactor; extend the matrix for new video/default/case results. R5 original-workbook verification is still externally in progress with branch/evidence pending. R9/R10, export-warning scope and the reference-rate concern remain untouched/open as previously recorded. No shared-branch merge, deployment or final-live certification.
- Replay boundary: the isolated mutation harness uses Git archive and therefore requires a checkout. The new tests and executable prepared-data case calculators do not require history; this does not repair or certify the separate R10 commands. Final source/test/data comparisons and the last fetch still showed no production changes or concurrent integration commit. Only the new tests/evidence and appended notes are staged for this task.

## R9.1(a–c) — startup results and readable dashboard presentation (2026-12-01)

### Scope and repository state

Read AGENTS.md and the latest hardening notes, including the audit and preserved R6 records through9797b0f, before editing. Fetched origin and inspected local status/history: integration/module13-team was clean at9797b0fcf51e2346ba92eaa87c88a06c9c7897b3, with HEAD/origin ahead/behind0/0. No concurrent local edits were present. Changes are limited to streamlit_app.py, a new dashboard-only src/dashboard_display.py, necessary dashboard tests, and this appended record. No application dependencies, prepared data, score weights/formulas, analytical functions, HTML briefing generator, R5/R10 implementation, final validation report/PDFs or historical screenshots were changed.

### R9.1(a) — one automatic initial analysis, then explicit updates

After data and default community-evidence initialization succeeds, the app marks initial_analysis_attempted before calling the existing DashboardSession.analyze with the actual default controls and existing weights. Fresh sessions show Mexico, latest survey quarter2025 Q3, USD200, Cost & disclosure without an Update click. The marker prevents repeated automatic analysis on ordinary reruns, view-only changes, or after a failed initial attempt. An already executed session is preserved even when the new marker is absent (for example, a code reload); it is not silently replaced by defaults.

Subsequent control/evidence edits retain the saved result and the existing stale warning/export guard; Update analysis remains the explicit action to apply them. Initial analytical failure displays a retry instruction and blocks export; another rerun does not retry automatically. Prepared-data/metadata loading failure gives a useful bundled-file/reload message. Existing intentional actions such as the latest-four-quarter preset retain their existing workflow.

### R9.1(b) — display formatting, stored precision preserved

Pandas Styler display text is separate from the numeric table payload. All dashboard tables, including technical values, evidence previews, ACS details, coverage, channel comparisons, fee summaries and provider evidence, use the helper. Counts use whole numbers with grouping; USD and stated-currency fee values normally use two decimals; percentages and percentage-point differences use up to three decimals; coverage/disclosure percentages omit unnecessary zeroes. Scores start at nine decimal places with trailing zeroes removed and expand to distinguish nearby values. Small nonzero values that would round to zero retain their sign with a short significant-digit representation (e.g. -0.0004 or -1e-05), rather than displaying unexplained negative zero. Missing numeric/text cells are Unavailable; ineligible provider cost/margin display Unknown: non-transparent. Rounded weight summaries are labeled rounded; exact weights remain in advanced inputs and Complete executed settings.

The saved result frames, score values, sorting inputs, complete HTML export data and calculations are unchanged. Numeric display-table payloads retain precision; ineligible provider display cells retain missingness rather than a false zero. For Mexico2025 Q3 USD200 the stored median is4.484999999999999, the visible table shows4.485, and the stored score remains0.20973198022378342. Existing briefing rendering is deliberately unchanged; this does not extend export cautions or reformat HTML briefings.

A bounded large-table serialization check exercised276,000 cells (12,000 rows ×23 columns), above the default Styler limit, with no dropped display rows. The app scopes Styler render options around serialization, and the check confirmed original numeric values and pandas options were preserved.

### R9.1(c) — plain headers and accurate units

Added explicit labels for result schema fields and supporting tables. Examples: fx_margin_usd → Exchange-rate margin (USD); transfer_fee_usd → Transfer fee (USD); coverage_pct → Quotes with eligible total cost (%); non_transparent_exclusions → Costs excluded: exchange rate undisclosed (quotes). Missing-cost exclusions have their own label. Fees in an unconverted source currency are labeled stated currency, never relabeled USD; normalized components/weights specify0 to1, ratings0 to5, population counts people, and channel cost differences percentage points or USD as applicable. Service IDs, country codes, dates and technical values remain inspectable; numeric display values remain sortable.

### Automated checks — commands and actual results

Documented project environment: from prof-build-M2, use uv and the existing .venv. Set PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1, UV_CACHE_DIR to the task work/uv-cache and TEMP/TMP to task work. No dependency or lockfile changes.

```text
uv run pytest -q -p no:cacheprovider tests/test_r9_display.py --basetemp ../../pytest-r9-final-focused
...............                                                          [100%]
15 passed in 5.01s

uv run pytest -q -p no:cacheprovider tests/test_dashboard.py tests/test_dashboard_improvements.py tests/test_recipient_payout.py tests/test_small_sample_cautions.py tests/test_pricing_caveats.py tests/test_part4_provider_search_sort.py --basetemp ../../pytest-r9-existing-final
....................................................                     [100%]
52 passed in 30.56s

uv run pytest -q --basetemp ../../pytest-r9-final-suite
........................................................................ [ 41%]
........................................................................ [ 83%]
.............................                                            [100%]
173 passed in 49.40s
```

All final commands exited0. The full tracked suite ran once after the last source/test edits. New cases count actual analyze calls across initialization/reruns/control edits/Update; test failed-initial retry and data-loading messages; preserve an existing saved analysis; inspect formatted text and the serialized Streamlit Arrow display payload; distinguish close scores; preserve tiny negatives/missingness; and compare every SCHEMAS result frame exactly against a direct DashboardSession execution with the same real-data defaults. Existing payout, small-sample0/1/5/6 and pooled-versus-quarterly, negative-cost, search/order/no-match, stale/failed-update/export and calculation tests passed in the full suite.

The existing dashboard workflow test's old initial-export-disabled assertion was superseded by the explicitly requested automatic-startup behavior. Its replacement asserts initial export is enabled with saved USD200 results; all later stale-result, explicit-update, failed-update and export assertions remain. No calculation or caution assertion was weakened. During new-test authoring, the first command used a nonexistent Streamlit conversion-helper import (collection error); the next exposed an incorrect strict binary-float literal assertion and a display-precision expectation. The median check now uses the independently known4.485 within1e-12 AND exact equality with the stored/direct numerical result; production display precision was increased to nine places for scores. A later serialization check initially addressed proto.styler instead of this Streamlit version's proto.arrow_data.styler (AttributeError); corrected the test's API access. One focused command misspelled existing test filenames and collected no tests; corrected using the tracked test inventory. A subsequent run had64 passing tests and only that proto-access failure. These were test-construction/command errors, not hidden app failures; the final runs above pass with all intended assertions.

Additional scratch verification command: `.venv/Scripts/python.exe -B -` with an inline pandas/Arrow marshall_styler check creating23 numeric columns ×12,000 rows, the same scoped render options as table(), and assertions for full rendered shape, final formatted cell4.485, original stored float4.484999999999999 and restored pandas options. Actual output: `Large-table serialization: 276,000 cells; all 12,000 rows formatted; original numeric value and pandas options preserved.` Exit0. This is serialization coverage, not a 12,000-row manual browser observation.

### Interactive browser observations — local integration checkout only

Started `.venv/Scripts/python.exe -B -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false`; tested http://127.0.0.1:8501 with the actual in-app browser, including screenshots viewed in memory. No historical screenshot file was replaced.

- Fresh load, without clicking Update: Mexico2025 Q3 USD200 results appeared,46 matching/eligible quotes, visible median4.485 and score0.20973198, with the negative-cost warning2 of46, lowest-2.44%, service1212256148. The small-sample rule caption remained nearby.
- Selected USD500 without Update: saved USD200 median4.485 and46 eligible quotes remained; stale warning appeared and the browser button reported Create HTML briefing enabled=false. Clicked Update: saved USD500 result appeared, median3.040 in findings /3.04 numeric table,45 eligible out of46; export enabled=true. This was an observed control interaction, separate from automated state/call-count checks.
- Provider evidence, USD500: searched MoneyGram2025 Q3 and observed Showing3 of46 with service IDs1212255417,1212255489,1212255632; recipient payout Cash,Cash,Bank account. Fee/FX tables retained currency/percentage labels.
- Reloaded after final presentation changes: automatic USD200 result returned, rounded weight summaries0.667/0.333 were explicitly marked rounded, and Survey quarters coverage table showed the plain coverage/exclusion headings and100 coverage without floating tails.
- Browser CSV-download interaction did not complete: waiting for its download event timed out and reset the browser automation context. No downloaded file was read, so end-to-end browser CSV download is **unverified**, not claimed passing. The automated serialized numeric/display payload checks pass; existing HTML export tests pass. This tool limitation is not evidence of an app download defect.
- Streamlit's visual canvas displays rounded values, but its accessibility tree exposes the underlying full-precision numeric values (observed median4.484999999999999/score0.20973198022378342). Screen-reader announcement formatting is a remaining platform limitation, not certified by the visual checks. Wide evidence tables still require horizontal scrolling for long headers/units.

### R6 validity and remaining final-live work

Compared against9797b0f: no existing src calculation/presentation/export module, case-analysis script, data, R6 test or verification/r6 evidence file changed. The new display module is app-only; the shared comparison_table/HTML formatter and analytical orchestration are untouched. R6's13-group calculation evidence and quarterly mean-for-median failures remain applicable to the same calculation paths, with current full-suite and exact saved-frame parity checks passing. Did not rerun38 mutations without a calculation change. The new startup/default view uses the already audited Mexico2025 Q3 USD200 calculation; it adds no new analytical metric. This preserves R6 technical evidence, while its inclusion in validation.pdf is still pending a separate document task.

R9.1(a), (b) visible dashboard rounding, and (c) are implemented and verified locally as described, not certified on a deployed final app. After an authorized final deployment, repeat fresh-session startup, stale/update/export/download behavior, representative headings/numbers/payout/cautions, and refresh historical screenshots/video against that exact live commit. Recheck native CSV download there and assess assistive-technology precision if required. Historical images do not show this final local change. R5 remains in progress externally; branch and evidence pending. R10, export-warning extensions/pending scope decision and the reference-rate concern remain open. No shared-branch merge or deployment was performed.

Final repository check: fetched origin again before staging; integration HEAD/origin remained0/0 at9797b0f with no concurrent remote integration commit. Reviewed the final app/test/helper diff and staged only the five scoped files above. `git diff --cached --check` passed. The local Streamlit test server was stopped after browser checks; interrupting its Windows connection emitted a pipe ConnectionResetError during shutdown, separate from the passing application tests. No deployment or shared-branch update occurred.

## R10 — Elena prepared-data verification without Git history (2026-12-01)

### State, input identity and scoped implementation

Read AGENTS.md and current hardening notes through aa6daec; inspected local status/history and fetched origin. Working branch integration/module13-team was clean at aa6daec256ca9e30d8f76bf54571d4cad4295124, HEAD/origin ahead/behind 0/0. No concurrent local work was present to overwrite.

Before changing the loader, compared (1) `git show 208b0375b0816cb4ea05c17f303a6096ddd3024d:prof-build-M2/data/rpw_usa_clean.csv.gz`, (2) `git show HEAD:prof-build-M2/data/rpw_usa_clean.csv.gz`, and (3) the working file. **All three are 923,613 bytes with SHA-256 `fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`**, identical to the script's existing recorded EXPECTED_SHA256. Git was used for this one-time authoring comparison, not by the repaired verifier. The expected fingerprint and source data were not changed.

The verifier now resolves `Path(__file__).resolve().parents[3] / 'prof-build-M2/data/rpw_usa_clean.csv.gz'`, reads those bundled bytes, and verifies the original SHA-256 **before decompressing or calculating**. It uses only the standard library, without subprocess/Git calls or app calculation imports. Missing/unreadable input reports the resolved file and asks the user to extract the complete submission ZIP with the original directory structure. Mismatched input reports expected/observed SHA-256 and asks the user to restore the matching submitted prepared file or obtain the complete case submission; it explicitly says not to change the fingerprint/substitute data. CLI failures exit nonzero with the useful message and no plausible numerical output.

The old commit constant is retained as CASE_BASELINE_COMMIT for historical provenance only, never used to load data. Output now prints the bundled repository-relative input and labels that historical commit as provenance only. The saved historical output file remains unmodified. This is independent arithmetic/profile verification of **prepared data**, not original-workbook verification or evidence of the live deployment's code version. R5 remains in progress externally; branch and evidence pending.

Files changed: `cases/elena/verification/verify_elena_trends.py`; new `prof-build-M2/tests/test_elena_zip_verification.py`; the existing Elena test's obsolete Git-I/O fixture in `prof-build-M2/tests/test_r6_main_results.py`; this appended notes section. No application code/calculations/weights/data, report Markdown/PDF, screenshots, dependencies, other case scripts or prior R6 evidence files were changed.

### Commands and focused regression results

Project environment: existing prof-build-M2/.venv through uv; PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1, UV_CACHE_DIR=task work/uv-cache, TEMP/TMP=task work. From prof-build-M2:

```text
uv run pytest -q -p no:cacheprovider tests/test_elena_zip_verification.py tests/test_r6_main_results.py::test_elena_profile_and_start_sensitivity_output --basetemp ../../pytest-r10-focused
.....                                                                    [100%]
5 passed in 2.17s

uv run python ../cases/elena/verification/verify_elena_trends.py
```

Both commands exited 0. The existing documented uv command succeeds unchanged. The four new regression cases extract the actual distributed script/data/saved-output files from a newly made case ZIP; run the real script under an absolute interpreter with `-I -B`, PATH empty, no .git or app modules; exercise application-folder and unrelated working directories; compare every calculated evidence line; and require clear, nonzero missing/mismatched-input errors before output. Negative tests modify only disposable extracted test inputs. The separate R6 test now exercises the actual bundled-file read and hash guard instead of mocking subprocess.check_output; **all numerical/profile/sensitivity assertions are unchanged**.

### Fresh complete tracked-source ZIP acceptance

Also tested a complete candidate submission archive, independently of the focused fixture ZIP. Staged only the scoped script/test files, then ran `prof-build-M2/.venv/Scripts/python.exe -B ../r10_check.py` from the repository root. That scratch orchestrator ran these actual Git preparation commands (Git is needed to make this test archive, never to run the extracted verifier):

```text
git write-tree
# returned 9dd929215fc19ada913af25195bb91fbaa3f43ce
git archive --format=zip --output <task-work>/r10-check/submission.zip 9dd929215fc19ada913af25195bb91fbaa3f43ce
```

The 272-member archive had SHA-256 `e25ad0b0cb27cc5ee7f1360adc602ab483f0580e0a26ee9ff70f445b1732cba6`. It contains the actual staged script, tests and tracked prepared input, honors .gitattributes/export-ignore, and contains no .git path. Python zipfile extracted it once into the previously nonexistent task-work/r10-check/extracted directory, validating each extraction path. **No data file or other input was copied in after extraction.** The extracted input's SHA-256 is the original expected fingerprint above. Asserted script/data bytes equal the candidate checkout. This candidate tree precedes only this appended documentation; its script/test/data bytes are the final tested bytes.

Using the absolute existing Python interpreter `C:/Users/nr_pr/Documents/Codex/2026-12-01/integrate-our-five-teammates-module-13/work/project/prof-build-M2/.venv/Scripts/python.exe`, each command below used `-I -B`, an empty PATH (so no Git executable can be found), and exited 0:

| Check | Script argument | Working directory | Actual comparison |
|---|---|---|---|
| Checkout, other CWD | absolute work/project/cases/elena/verification/verify_elena_trends.py | task work/r10-check | 81 unchanged saved evidence lines |
| Full extracted ZIP, application CWD | absolute work/r10-check/extracted/cases/elena/verification/verify_elena_trends.py | task work/r10-check/extracted/prof-build-M2 | 81 unchanged saved evidence lines |
| Full extracted ZIP, other CWD | same extracted absolute script path | task work/r10-check | 81 unchanged saved evidence lines |

The interpreter is an external test runtime, not an input copied into the submission; this command needs only Python's standard library. The archive intentionally contains no .venv, Git object database, app import path injection or separately supplied source data. Raw scratch run output/commands and summary are under task work/r10-check; the committed regression reproduces the no-Git execution/output/error assertions without that scratch orchestrator. This is a local candidate-ZIP acceptance result, not certification of an eventual separately packaged/uploaded final submission.

### Output comparison and unchanged definitions

Compared current stdout with `cases/elena/verification/elena-verification-output.txt`: the first RECONSTRUCTED CHECK line is unchanged; the former `Commit: 208b0375...` line is replaced by two explicit input/provenance lines. **All remaining 81 lines match exactly after newline normalization**, including the fingerprint, counts, profile keys/unmatched records, 37-quarter history, sensitivities and final caution. There is no numerical difference to explain or silently revise.

Representative unchanged results: Mexico history 1,329 records; selected quarters 2024_4Q/2025_1Q/2025_3Q each 46 total/46 eligible, medians 4.620/4.715/4.485 percent; 2025_2Q absent globally and median Unavailable. Basic common profiles 43, medians 4.610/4.700/4.600 percent; strict common profiles 31, medians 4.610/4.590/4.370 percent. Endpoint-minus-start differences remain +0.185, -0.215, 0.000, -0.135 percentage points for the four documented starts. These profile comparisons remain case-only supporting analyses, not built-in app outputs or proof of identical products.

An additional AST comparison against aa6daec asserted exact equality of all six calculation helper definitions (eligible, median, normalized, signature, profiles, shown), and every main calculation/report statement after loading, except the explicitly changed provenance-header prints. Actual output: `AST parity: all six calculation helpers and every main calculation/report statement unchanged, excluding input loading and provenance header.` Exit 0.

### R6 refresh limited to the affected Elena boundary

Because the R6 test's former subprocess fixture would reference a removed API, removed that fixture and refreshed only its four existing faults M20–M23, reusing their unchanged specifications from verification/r6/run_mutations.py. Did not rerun the quarterly mutation or the unrelated matrix. Each fault was introduced separately in the full extracted **isolated copy**, never in the working script. The exact-byte original was restored in a finally block after each fault and the same selected test passed again. Assertions and expected values were not weakened.

For baseline, each mutant and each restoration, the actual command shape was the absolute existing Python interpreter followed by `-B -m pytest -q -p no:cacheprovider --tb=short --basetemp <task-work>/r10-check/pytest-<label> tests/test_r6_main_results.py::test_elena_profile_and_start_sensitivity_output`, with CWD task-work/r10-check/extracted/prof-build-M2. Correct baseline: `1 passed in 1.29s` (exit 0). Actual numerical failure excerpts:

| Original R6 fault | Deliberate change, isolated only | Actual wrong-result assertion | Mutant / restored exit |
|---|---|---|---|
| M20-profile-uses-quote-id | Add id to the seven basic profile matching fields | `E   assert 0 == 43` | 1 / 0 |
| M21-profile-mean | Replace `(values[(n - 1) // 2] + values[n // 2]) / 2 if n else None` with `sum(values) / n if n else None` | `At index 0 diff: ['2024_4Q', '43', '4.811'] != ['2024_4Q', '43', '4.610']` | 1 / 0 |
| M22-strict-profile-rule | Replace `profiles(selected[period], STRICT_FIELDS)` with `profiles(selected[period], FIELDS)` | `E   assert 43 == 31` | 1 / 0 |
| M23-start-difference-sign | Replace `shown(end - history[period])` with `shown(history[period] - end)` | `At index 0 diff: ['2023_4Q', '4.300', '-0.185'] != ['2023_4Q', '4.300', '0.185']` | 1 / 0 |

All four failed for the intended numerical/profile error, not an import, syntax, KeyError, collection or environment error. The scratch orchestrator exited 0 and verified restored isolated script bytes equal the working script. Original9797b0f logs/hashes remain historical and unmodified; this refresh establishes their affected E2/E3 assertions still catch those errors with the new file-reading boundary. Remaining calculation modules, data, R6 test oracles and mutation definitions are unchanged.

### Final correct-code suite

After the last script/test edits, from prof-build-M2:

```text
uv run pytest -q --basetemp ../../pytest-r10-final-suite
........................................................................ [ 40%]
........................................................................ [ 81%]
.................................                                        [100%]
177 passed in 53.76s
```

Exit 0; the full suite ran once after final code/test changes. This includes the previous173 cases plus4 new ZIP/error regression cases. Scoped staged whitespace checks passed. No intentional error was staged or committed, and no application/data change was needed.

### Deferred report wording — R10 documentation remains pending

Inspected Markdown sources plus actual PDF text with the PDF skill/bundled pypdf, read-only; did not regenerate PDFs or claim a layout review. Required later edits are precise:

1. **Case2.1, validation.md:163** and **validation.pdf physical page13** currently say: “Regardless of the checked-out branch, it reads the frozen prepared CSV stored at commit 208b0375 through git show” and “It does not read the working-folder CSV”. Those statements are now obsolete. The adjoining references to a SHA verified in supplied live screenshots must not imply screenshots establish the submitted input or final-live version.
2. The same paragraph appears at **cases/elena/elena-remittance-trends.md:191**, **cases/elena/elena-remittance-trends-final.md:105**, and **cases/elena/elena-remittance-trends.pdf physical page10**. The standalone PDF also still prints obsolete `cases/verification/verify_elena_trends.py` and `cases/verification/elena-verification-output.txt` paths, including `uv run python ../cases/verification/verify_elena_trends.py`; those need the current cases/elena/verification paths in the later PDF task.
3. **validation.md:161 / validation.pdf p12**, case Markdown:189/final Markdown:103 and standalone PDF p10 say “reads the exact committed prepared-data blob”. Clarify “reads the bundled prepared CSV and verifies its recorded SHA-256 before calculating”. Retain the explicit prepared-data-only/reconstruction qualification. The historical Data version paragraph identifying208b0375 and its fingerprint remains valid as provenance; clarify it is not a runtime Git lookup or evidence of the deployment commit.
4. **cases/verification/README.md:16** says “Only location assumptions changed. The verifier still checks the frozen data at commit `208b0375` and its required SHA-256.” Replace with the current bundled-file/hash behavior. **verification/r6/README.md:55–57** describes the former Git-I/O mock and says the standalone invocation is unrepaired; update that explanation later to the real bundled-file test plus this R10/R6 refresh. Earlier hardening entries and the recorded output's old Commit line are historical evidence and should remain preserved/clearly contextualized, not rewritten as new runs.

Proposed replacement paragraph for case2.1 and the related case documents (pending, **not applied**):

> Run `uv run python ../cases/elena/verification/verify_elena_trends.py` from prof-build-M2, or invoke Python with the script's absolute path from another directory. The script reads the submitted `prof-build-M2/data/rpw_usa_clean.csv.gz` using a path relative to the script, verifies SHA-256 `fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910` before calculating, and requires no Git history. Missing or mismatched input stops the check with recovery instructions. Commit208b0375 identifies the historical case baseline only. This is a reconstructed independent prepared-data check, not original-workbook verification or proof of the deployed code version; screenshots remain historical.

**Status:** Elena's scoped R10 technical ZIP/runtime repair is verified locally. **R10 report wording remains pending** until the authorized final-document task updates the listed text/paths and includes the archive/input/output evidence; eventual final ZIP packaging must retain these tracked files together. The broader verification/check_mvp_numbers.py Git-metadata dependency noted in the prior audit is unchanged and this task does not certify that separate command as ZIP-compatible. R5 stays external; no original-workbook claim was added. No shared-branch merge/push, deployment, deletion of branches or other feedback implementation occurred.

Additional replacement wording queued for the deferred documentation task:

- cases/verification/README.md:16: “The verifier reads the bundled prepared CSV relative to its own script path and checks the recorded SHA-256 before calculating; Git history is not required. Commit208b0375 is historical baseline provenance only. The submitted PDF has not yet been regenerated with this updated behavior and current paths.”
- verification/r6/README.md:55–57: “Elena tests call the script's main function through its real bundled-file reader and unchanged fingerprint guard. The numerical/profile/sensitivity oracles remain unchanged; the R10 refresh caught the original M20–M23 faults and every restored copy passed. The standalone prepared-data command also passed from a fresh tracked-source ZIP without Git metadata.”

Final pre-commit check: a second origin fetch still showed HEAD/origin0/0 at aa6daec. Reviewed the staged script/test changes and notes; scoped `git diff --cached --check` passed. Confirmed no diff in app source/data, validation Markdown/PDF, Elena case Markdown/PDF, or existing verification/r6 files. Only the four requested script/test/evidence-note files are included.

## R9 verification follow-up — actual CSV files and accessible cell precision (2026-12-01)

### State and scope

Read AGENTS.md and the latest hardening notes, including completed R10 commit07cf549. Initial origin fetch/status/history showed integration/module13-team clean at07cf549d11a7203f24c6bea2015a7302f1a37460, HEAD/origin0/0. Preserved the R10 loader, tests and evidence. Installed Streamlit is1.66.1. Ran the real local app from this checkout at http://127.0.0.1:8501; used a separate, explicitly synthetic formatting probe on port8502 under task work/r9_format_probe.py. No app/test/dependency/data/report/PDF/screenshot file was changed. This task appends evidence/options only; it does not silently select a different table component or alter calculation inputs.

### Limitation1 — CSV timeout: resolved as a verification/tool limitation, not a reproduced app defect

**Exact control/workflow:** fresh session → automatic Mexico /2025 Q3 /USD200 /Cost & disclosure results → Provider evidence tab → the main provider table's own toolbar **Download as CSV**. This is a Streamlit per-table CSV control, distinct from Create/Download HTML briefing and from the technical-values expander's table. Scroll until the complete target table/toolbar is positioned, click inside the table to reveal its hover toolbar, then click the visible download-arrow icon. Wait for the current view's Showing count to settle before activating. In the verified unfiltered view, client-side Recipient payout method ascending sorting was active. For the filtered check, used a fresh session, entered MoneyGram2025 Q3 and confirmed Showing3 of46 before revealing/clicking that table's CSV control.

Browser waitForEvent('download') did not report completion even after a real file was saved; one bounded5000ms event wait still returned late at the tool level. Initial offscreen/opacity-zero semantic targeting also produced a table-header/cell interaction instead of establishing a successful download. Changed **verification**, not functioning app code: grounded the target in a fresh screenshot, revealed the toolbar, used its visible icon, and inspected the actual local `Downloads/*export*.csv` files. Did not infer an app failure from missing events. A clean-session filtered download succeeded; not every earlier activation yielded a separately observed file, so no claim is made about the reason for those individual attempts. In particular, native save-picker availability, download-permission state or collision handling was not established. The read-only page-evaluation helper's undefined API result is not treated as proof of browser-native API availability.

**Actual downloaded files** (native UTC-style filenames preserved; task date is December1 locally):

| Browser file in C:/Users/nr_pr/Downloads | Bytes / records | SHA-256 | Confirmed contents |
|---|---|---|---|
| 2026-12-02T04-54_export.csv | 7,293 /46 | 1a2ce79492188ff77e736221a0d501841e6dcdfa0ea42bf76025d5eebdbe45ff | Full provider view: Mexico,2025 Q3, executed USD200 basket; all46 saved IDs,18 expected columns;368 exact numeric float round trips |
| 2026-12-02T05-04_export.csv | 850 /3 | ccfac59110a91b1104581706ae44cab24384dd53d2288596ca534f6ad87d28b4 | MoneyGram2025 Q3 view: IDs1212255417,1212255489,1212255632; all18 columns and24 numeric float round trips match the same saved USD200 analysis |
| 2026-12-02T05-01_export.csv | 208 /5 synthetic rows | 857410e9061784d80f07324f42d104ee0937da47670307bbbdcbe5fb7f0b799f | Isolated formatting probe, not real quote evidence; Unicode, raw decimals, numeric sort, missing cells and tiny negative preserved |

Inspected existing files and decoded bytes with strict utf-8-sig, then csv.DictReader. All three contain UTF-8 BOM efbbbf. Compared the downloaded provider files by Service ID with the **last/main** provider display frame from a fresh AppTest's actually saved default analysis; the earlier matching frame in the page is a29-row channel drill-down and is not the full provider export. Headers/order, all strings and every numeric value match; used exact float equality after parsing each numerical CSV string. Actual check output:

```text
2026-12-02T04-54_export.csv PASS 46 rows 368 exact numeric comparisons
First IDs: ['1212256111', '1212255188', '1212255189']; payout order nondecreasing: True
2026-12-02T05-04_export.csv PASS 3 rows 24 exact numeric comparisons
First IDs: ['1212255417', '1212255489', '1212255632']
UTF8/sorting/missing/tiny negative probe PASS; BOM efbbbf; all original numeric strings preserved.
```

The18 provider headers are Service ID; Provider; Receiving country; Survey quarter; Quote collection date; Service channel; Recipient payout method; Total cost (%); Exchange-rate disclosure; Transfer fee (stated currency); Fee currency; Exchange-rate margin (%); Transfer fee (USD); Exchange-rate margin (USD); Fee plus exchange-rate margin (USD); Published total cost (USD); Components minus published total (USD); Dollar breakdown availability. Full-view payout counts are31Cash,14Bank account,1Own/partner Bank account. Walmart2World service1212256148 has Cash payout, total cost-2.44%, exchange-rate margin-2.44%, transfer fee USD0, and margin/component/published totals USD-4.88, all matching the saved USD200 results. The CSV has country/quarter fields but **no explicit basket column**; the basket was confirmed from executed settings and exact equality of all basket-dependent costs with the saved USD200 analysis. Do not describe the CSV itself as carrying an explicit transfer-amount field.

**View/export distinction confirmed:** native per-table CSV contains the current provider search/filter view (46 unfiltered versus3 MoneyGram rows) and its current grid order. It is not the complete saved briefing. Native recipient-payout ascending order appears in the46-row file; in the probe, numeric ordering correctly puts2 before10 while preserving the original values. The separate HTML briefing uses the complete saved analysis and ignores view-only search/sort; existing complete-export tests below passed. This clarifies what “complete exports retain all matching rows” means; it does not extend export cautions.

The real provider data in these files are ASCII text, so strict UTF-8 decoding alone would not prove non-ASCII preservation. Downloaded the separate probe through the **same real Streamlit table toolbar**: `México – เงินสด` survived exactly, as did original cost4.484999999999999 and USD1.1799999999999997. The Missing row has three empty numeric CSV cells, not zeroes; the small negative remains-0.0004. File row order is Small negative,Missing,México – เงินสด,Two,Ten after numeric fee sorting. This is synthetic framework/export evidence, never a new case result.

For convenient local review, made byte-identical copies of the two real downloaded files under task outputs/r9-provider-evidence-MEX-2025-Q3-USD200.csv and outputs/r9-provider-evidence-MEX-2025-Q3-USD200-MoneyGram.csv, checking byte equality. They are local deliverables, not committed data or regenerated exports. One scratch inspection initially selected the29-row channel table, then an index dropped the Service ID column and raised KeyError during comparison; corrected the inspection to the actual main46-row table and drop=False, preserving the comparisons. Neither was an app failure or a changed test oracle.

**Classification:** reproduced app download defect: **no**. Verification/tool limitation: **yes**, event reporting/control targeting did not establish completion. Framework save implementation: inspected, but no broken save branch was proven. Status: **resolved for the tested real files/workflows**. Final-live download behavior still needs checking on the eventual deployment/browser; no app code fix was warranted.

### Limitation2 — real accessible-cell defect, attributable to the installed grid renderer; solution tradeoff remains open

**Reproduction on actual app tables:**

- Fresh Mexico,2025 Q3,USD200,Cost & disclosure → Corridor comparison. Visible median4.485 and score0.20973198; accessibility tree reports4.484999999999999 and0.20973198022378342. Read-only DOM inspection found the actual nodes `<td role="gridcell" ... id="glide-cell-1-0">4.484999999999999</td>` and analogous score cell. There is no overriding aria-label. These are **accessible cell contents**, not only hidden Arrow/component metadata. This establishes a user-facing accessibility defect; no screen-reader audio test was performed.
- Changed basket toUSD500, then Update analysis → Survey quarters → usable-cost coverage. Visible coverage97.826%; accessible cell97.82608695652173 (45/46quotes). Reproduced on a second actual result table, with readable labels/units intact.

Inspected installed `.venv/Lib/site-packages/streamlit/static/static/js/DataFrame.PZArLJF-.js`: numeric renderer uses `getAccessibilityString:e=>e.data?.toString()??''`, while drawing uses displayData. The accessible fallback table therefore receives the underlying numeric value instead of its display text. The [upstream numeric renderer](https://github.com/glideapps/glide-data-grid/blob/main/packages/core/src/cells/number-cell.tsx) likewise uses raw data for accessibility and displayData for painting. This source evidence explains the observed local behavior; it is not a claim all versions are unfixable.

**Supported presentation alternatives actually checked, in an isolated probe using production dashboard_display.display_table:** fixture values include4.484999999999999, USD1.1799999999999997, count29542, missing numeric cells, -0.0004, and2 versus10. Synthetic Unicode provider text was used only in this probe.

| Probe | Visible result | Accessible result | Behavior/tradeoff |
|---|---|---|---|
| Current production Styler |4.485;USD1.18;29,542;-0.0004 | Raw long decimals/29542; small negative remains-0.0004 | Native numeric sort/raw CSV preserved, but accessible rounding still fails |
| Supported NumberColumn with %.3f/%.2f/%,d | Rounded values/grouped count | Same raw long decimal cells as Styler | Does not fix accessibility; naive fixed precision additionally displays-0.000/-0.00 for the small negative |
| st.table with the same Styler |4.485;USD1.18;29,542;Unavailable;-0.0004 | Those same readable text values | Accessible values work, but this static component has no built-in numeric sorting/CSV toolbar; replacing the grid silently would change workflow |

The probe exposed an additional boundary of prior R9 serialization-only assertions: numeric missing cells have display payload Unavailable, but the actual **interactive** grid paints None and exposes blank accessible cells; st.table paints/exposes Unavailable. No zeros were substituted. This observation is from the production formatter in the synthetic probe, not a fabricated claim that the default46 real-provider rows contain missing costs. Earlier notes claiming all frontend missing values visibly say Unavailable should be read with this qualification.

Consulted official [NumberColumn formatting](https://docs.streamlit.io/develop/api-reference/data/st.column_config/st.column_config.numbercolumn), [dataframe behavior](https://docs.streamlit.io/develop/api-reference/data/st.dataframe), and [static table documentation](https://docs.streamlit.io/develop/api-reference/data/st.table). Supported numeric formatting overrides visible presentation, but the tested installed version does not expose a per-cell accessibility-string override. Current online docs may describe newer versions; the experiment and bundled renderer above establish the installed1.66.1 result.

**Classification:** reproduced user-facing app accessibility defect: **yes**; verification-tool artifact: **no**, confirmed actual DOM gridcell text and a second table. Framework limitation: **supported by local source and an actual NumberColumn experiment**. Status: **open, with demonstrated alternatives**, not declared unfixable. No supported in-place formatting-only fix preserving all required behavior was found in this installed version. Did not stringify numerical grid columns (would compromise native numeric sorting/raw CSV), round calculation inputs, monkeypatch third-party minified JS, upgrade dependencies without validation, or silently replace components.

**Product/implementation options requiring a team choice, none selected:**

1. Add a clearly labeled readable semantic-table view alongside the numeric grid. Keep full precision in the saved result and separate machine-readable downloads. To give assistive users sorting, add explicit controls that sort raw numeric data before formatting; handle pagination for large provider views. Adds a second interaction/view mode; native grid-only client sorts must not be misrepresented as also applied to the readable table.
2. Replace the shared table rendering with an accessible component or semantic-table implementation with numeric sorting, readable missing values, technical IDs, pagination and separate full-precision download/copy handling. Broader UI/test change; verify actual AX/DOM and files before accepting it.
3. Investigate an upstream renderer correction or a version that demonstrably uses formatted accessibility strings while retaining raw numeric values for sorting/copy/CSV. A patch at the renderer can conceptually preserve the data model, but Streamlit's supported Python formatting API does not provide that hook here; no suitable released fix was established or installed in this task.

Readable copy behavior and precise-download labeling must be explicitly tested for whichever alternative is selected. A static companion is demonstrably possible; that is why this record does not say accessible numbers are impossible. Under the user's instruction to document material component/workflow tradeoffs, no alternative was silently implemented. R9's visible rounding remains verified, while accessible rounding/missing-value labels are **not complete**.

### Current checks, commands and preserved R6/R10 evidence

Started the actual checkout with `.venv/Scripts/python.exe -B -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false`. The separate scratch probe used the same interpreter and flags on port8502. Screenshots were inspected in memory, not saved over historical evidence. Read-only source/DOM checks plus direct local filesystem reads established actual CSV files; did not generate a substitute CSV and call it downloaded.

From prof-build-M2 in the documented uv/.venv environment, with PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1, task work UV_CACHE_DIR and TEMP/TMP:

```text
uv run pytest -q -p no:cacheprovider tests/test_r9_display.py tests/test_dashboard.py::test_ui_initial_results_and_blocks_stale_export --basetemp ../../pytest-r9-limitations-check
................                                                         [100%]
16 passed in 8.70s

uv run pytest -q -p no:cacheprovider tests/test_recipient_payout.py::test_complete_briefing_keeps_all_payouts_after_view_only_search tests/test_recipient_payout.py::test_briefing_escapes_payout_text_and_preserves_missing tests/test_part4_provider_search_sort.py --basetemp ../../pytest-r9-limitations-exports
.....                                                                    [100%]
5 passed in 1.91s
```

Both exited0. Reviewed existing coverage: saved-state startup/call count, stale controls, failed/successful updates, download availability and complete HTML content are automated; numeric sort/missing-last and multi-field search have existing tests; serialized visible strings/raw numerical parity have R9 tests. Those tests do **not** automate a real browser-native CSV save or screen-reader announcements; the actual downloaded files and real AX/DOM observations above supply separate evidence. Passing serialization tests did not invalidate the reproduced frontend accessibility defect.

Interactive startup/guards also reconfirmed: fresh sessions show USD200 results without Update; changing toUSD500 retains saved USD200 values, displays the stale warning and reports Create HTML briefing enabled=false. Update applies USD500 (45eligible/46matching; median3.040 in findings), removes stale state and reports export enabled=true. Provider payout and negative-cost warnings remain visible. Test fixtures and app source were not changed. Consequently no full suite or R6 mutation was repeated without an affected-code reason; the latest full correct-code result remains **177passed in53.76s at07cf549**, not a newly claimed run. The R6 calculation evidence and R10 no-Git/archive checks remain unchanged and applicable to unchanged code/data.

Only hardening-notes.md is to be committed for this investigation. CSV download verification is locally closed; accessible precision requires the explicit implementation choice above. Final-live checks remain pending after authorized deployment. No other feedback/export-caution work, final-report/PDF edit, shared-branch update or deployment occurred.

Final remote preservation check: integration HEAD/origin remained0/0 at07cf549. The final fetch did discover that origin/feature/mvp-change-requests advanced independently from1bb8577 to3445596; this task did not inspect/integrate those out-of-scope commits, merge either branch or push to that shared branch. Preserve/review that new shared work in a separately scoped integration task. Final diff contains only this appended notes section; application/test/data/R6/R10 files match the completed R10 checkout. Stopped the two local test servers created for this investigation after finishing interactive checks.

## Accessible companion result tables — implementation and verification (2026-12-01)

### Repository state, scope and tables covered

Read AGENTS.md and latest hardening notes through b5e2115 before changes. Fetched origin and checked local status/history: integration/module13-team was clean at b5e2115df29e352560ebe8ef6c40d85cc776dff4, HEAD/origin0/0. Final pre-commit fetch still shows0/0 with no concurrent integration commit; the previously noted separate shared-MVP work was not merged or altered.

Implemented the user's chosen companion approach. The original st.dataframe grids, toolbar CSV/download controls, application calculations, score/ranking rules, datasets and HTML briefing renderer remain in place. Added src/accessible_tables.py; factored the existing R9 labels/formatters inside src/dashboard_display.py so both renderers use one set of precision/missing-value rules; wired named companions in streamlit_app.py; added tests/test_accessible_tables.py. No new dependency, upstream/minified-JS patch, R5 work, report/PDF/historical screenshot edit or export-caution extension.

A **Show accessible table — [table name]** checkbox appears directly below each shared result grid. It is optional/off by default and creates the readable cells only when selected. The affected shared numeric renderer covers Corridor comparison; Score contributions; Corridor calculated fields; Usable-cost coverage; Quarterly values and gaps; Quarterly calculated fields; Channel comparison; Channel median differences; Channel quarterly details; Channel provider evidence and technical values; Transfer fee medians; Exchange-rate margin medians; Visible-fee distribution; Provider evidence and technical values; and Applied community evidence when present. Existing nested technical/drill-down expanders still contain their associated controls. The optional ACS and community-CSV previews also use the shared rendering; the latter explicitly remains the existing first-ten-row preview, not the complete uploaded dataset or applied evidence.

### Semantic text, sorting and bounded pagination

- Added escaped semantic HTML with a visible caption-derived table name, real thead/th scope=col headers, tbody/td values, and a named horizontal-scroll region with tabindex=0. Cell/provider/caption/header text is escaped; no JavaScript is enabled. This supplies readable accessible cells without changing the existing grid's raw accessible precision.
- Shared the existing R9 rules rather than duplicating number calculations: whole/grouped counts; two-place USD and fee values; up-to-three-place cost/coverage percentages; adaptive score precision; explicit Unavailable/Unknown: non-transparent; tiny nonzero negative values retain their sign. Score precision is chosen over the complete input view before selecting a page, so nearby scores on different pages stay distinguishable.
- Default **Original table order** preserves the supplied saved ranking or provider view order. Explicit Sort accessible table and Descending order controls sort the underlying values, stably, before formatting. Numeric2 comes before10; ties keep their original order; missing values sort last in either direction. Date fields are compared as dates, including parsing the provider/evidence date strings already supplied in display-ready frames. Invalid/mixed sort values produce a useful choose-another-column message instead of silently sorting a numeric field as strings.
- Pagination is bounded at25 semantic data rows per page, with a labeled page input where needed and explicit Rows start–end of total / Page n of total text. Changing companion sort/direction resets to page1. Narrowing a search clamps an invalid page back into range. Positional sorting preserves complete rows/technical IDs even with duplicate DataFrame index labels; it never joins formatted values back to IDs or updates saved analyses.
- Scope text distinguishes saved-analysis tables from current view-only provider search/filter or channel drill-down rows. Provider companions receive the same filtered rows as their original grid. Grid header sorts are explicitly separate; they are not falsely described as mirrored into the companion. The supplied provider ordering controls do feed both views, while a companion-specific sort changes only its own display.
- Relevant pooled/quarterly/channel small-sample cautions and selected-analysis negative-cost messages are repeated beside **open** companions. Quarterly cautions retain grouped lists and separate zero-eligible explanations. Original nearby warnings remain unchanged when companions are closed. Provider payout context and the saved-analysis scope accompany the readable quote rows. No cautions were added to exported HTML briefings.
- Copy guidance explicitly states that copying companion cells copies rounded text; original grid CSV and saved briefing paths remain available for their existing full-precision/complete evidence workflow. Sorting and pagination here do not round calculation inputs, change scores, replace native table data, or filter the saved HTML export.

### Actual browser/DOM/accessibility observations — not screen-reader testing

Ran the app from this integration checkout with `.venv/Scripts/python.exe -B -m streamlit run streamlit_app.py --server.address 127.0.0.1 --server.port 8501 --server.headless true --browser.gatherUsageStats false`. Used the actual in-app browser; inspected accessibility trees, rendered screenshots in memory and read-only DOM cells/attributes. Reloaded the local app after final source changes. No screen reader/audio testing was performed or claimed.

1. **Fresh session, Mexico /2025 Q3 /USD200 /Cost & disclosure:** default saved results appear without Update. Focused Show accessible table — Corridor comparison and pressed Space: it opened. Pressed Tab: focus moved to Sort accessible table — Corridor comparison. Original grid remains above it.
2. **Named semantic comparison:** browser getByRole(table,name='Corridor comparison') resolved the companion. Actual DOM cells were `Mexico`, `4.485`, `46`, `0 / 46 (0%)`, `0.20973198`, `Available`; all six headers had scope=col. Accessibility tree exposed those readable numbers as actual cell text. This fixes the companion representation, not the original grid's framework-generated fallback cells.
3. **Provider pagination, original order:** opened Provider evidence companion. Page1 had25 IDs; page2 had21; combined distinct IDs46 with overlap[]—no omission or overlap. Range captions were Rows1–25of46 /Page1of2 and Rows26–46of46 /Page2of2.
4. **Provider numeric sorting:** chose Total cost (%), resetting to page1. Actual costs began `-2.44, -0.24, 0.39, 1.26, 1.67, 1.71, 2.24, ...`—including correct negative-value ordering. First row remained Walmart2World ID1212256148, Cash payout, -2.44%, USD-4.88 margin/published/component totals, with the negative-cost warning nearby.
5. **Search scope and independent order:** entered MoneyGram2025 Q3. Both views showed3 current rows; companion cost order was IDs1212255632/1212255489/1212255417 with readable costs1.71/2.6/7.02 and Bank account/Cash/Cash payouts. Original grid retained its supplied recent-record order1212255417/1212255489/1212255632. The companion reset/clamped to Rows1–3of3 and explained view-only scope and full saved briefings.
6. **Stale/update/export:** changed basket toUSD500 while companions were open. The displayed saved-analysis header still saidUSD200, the stale warning appeared, and Create HTML briefing reported enabled=false. After Update, saved header becameUSD500 and export enabled=true. Existing automated tests additionally establish saved-frame identity/unchanged values through companion sorting, paging and filter changes. One immediate browser read during a rerender returned an empty transient cell array; it is not used as retained-value evidence.
7. **Actual missing-cost record:** after the USD500 update, searched service1212255415 (Ria). Its companion retained the ID, Mexico/2025 Q3, Counter-only/Cash and Transparent status. Total cost, fee/margin and unavailable dollar components were explicitly **Unavailable**, never zero. DOM headers all retained scope=col; the region had tabindex=0. ArrowRight on the focused wide-table region produced a positive horizontal scroll position (scrollWidth1578/clientWidth810), confirming keyboard access to overflow. One broad row-range text locator also matched an open hidden comparison table; scoping inspection to the named Provider evidence table resolved that tool-locator ambiguity.

The semantic HTML tests also cover escaped malicious-looking cell/caption text, readable29,542 count, 33.333coverage, USD1.18 from1.1799999999999997, -0.0004 without negative zero, and distinct twelve-place scores split across pages. Those are focused synthetic cases, not newly asserted historical quote results.

### Existing grid/export preservation and download-check boundary

Existing R9 tests continue to check the raw/serialized numeric grid payload independently of display text, exact saved-frame parity and one-time startup. Existing payout/search/sorting/negative-cost/R2 tests passed, including the full saved HTML export behavior. A further current-code AppTest opened/sorted the provider companion and entered the MoneyGram query, then compared the untouched original grid payload against the actual CSV captured at b5e2115 (`2026-12-02T05-04_export.csv`, SHA-256 ccfac59110a91b1104581706ae44cab24384dd53d2288596ca534f6ad87d28b4). All18 headers,3IDs, strings and24 numeric float round trips matched exactly; the saved result object was unchanged. Actual output:

```text
Current grid payload matches all 18 headers / 3 IDs / 24 numeric values of the prior actual CSV; companion sorting/search did not mutate saved results.
This is payload comparison, not a new browser-download claim.
```

Revealed and clicked the original grid's native Download as CSV icon during this run while the companion was independently sorted. A fresh file was **not observed** in Downloads on subsequent inspection; only the previously verified b5e2115 files were present. Therefore a new end-to-end native browser CSV save is **not claimed passing** here. The prior positive download evidence is preserved, raw payload/export regression checks pass, and no app defect was inferred from the tool/file-capture limitation. The native control was retained; repeat fresh-file capture on the final target browser/deployment. This does not reopen the resolved prior file-content comparison or justify changing functioning export code for automation.

### Commands and actual automated results

From prof-build-M2 with the existing uv/.venv, PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1, task-work UV_CACHE_DIR and TEMP/TMP:

```text
uv run pytest -q -p no:cacheprovider tests/test_accessible_tables.py tests/test_r9_display.py tests/test_small_sample_cautions.py tests/test_recipient_payout.py tests/test_part4_provider_search_sort.py tests/test_pricing_caveats.py --basetemp ../../pytest-companion-focused
46 passed in 22.19s

uv run pytest -q -p no:cacheprovider tests/test_accessible_tables.py tests/test_r9_display.py --basetemp ../../pytest-companion-correct-focused
24 passed in 14.03s

uv run pytest -q --basetemp ../../pytest-companion-final-suite
........................................................................ [ 38%]
........................................................................ [ 77%]
..........................................                               [100%]
186 passed in 84.49s (0:01:24)
```

All final commands exited0. The46-case run preceded the final explicit date-string sorting test/parser refinement; the24-case run and single complete186-case run use the final source/tests. There are9 new cases (including parametrized pagination cases) beyond the previous177. No existing test assertion was edited. During new-test development, an initial assertion incorrectly expected Unavailable **coverage** for0eligible/1matching quote; corrected the new test to assert the exact0% coverage row and independently check unavailable **median** in quarterly values. A later new date fixture normalized None to NaN during pandas construction; declared its object dtype explicitly so the intended exact unchanged-None assertion remains valid. No production calculation was altered for either fixture/assertion issue.

New coverage exercises raw numeric and date sorting, stable ties/row positions with duplicate index labels, missing-last in both directions, all103 synthetic records across five pages with no omission/overlap, escaped semantic markup/headers, full-view precision consistency across pages, current provider scope/page clamping, unchanged saved result frames/export guards, and nearby pooled/grouped-quarterly/zero-count cautions. These checks supplement the actual AX/DOM/browser observations; they do not stand in for a real screen-reader session.

### Preserved evidence and remaining checks

Compared with b5e2115: calculation/workflow/presentation-formula/export/rendering modules, source data, cases/elena/R10 script, R6/R10 tests and verification/r6 evidence are unchanged. The display-only helper refactor retained all existing R9 formatting tests; no R6 deliberate-error replay was justified because the calculation mechanisms and expected numerical oracles did not change. The full suite includes the preserved R6 and no-Git R10 regression checks. R10 report wording remains deferred as recorded; no document/PDF was updated.

Local companion behavior is verified as described. Remaining limitations/checks: the retained interactive grid still has its known raw-precision/blank-missing-cell accessibility behavior; users must opt into its readable companion. Grid-header sorts and companion sorts are deliberately independent. Wide tables require horizontal navigation; semantic DOM/keyboard inspection is not screen-reader certification. Perform actual assistive-technology testing and final-live keyboard/table/page/caution/download checks after authorized deployment. Fresh native CSV file capture in this run was unconfirmed as stated. No further product decision was needed to implement the selected companion approach.

Final diff review: staged only the five scoped files named above; `git diff --cached --check` passed. Confirmed the provider producer already masks non-transparent costs/margins to missing values before either view receives them, so missing-last sorting also respects that eligibility boundary. Existing tests and R6/R10 evidence files are unstaged/unchanged. Stopped the local test server created for this task after the final browser checks. No intentional calculation error, generated CSV, scratch probe or unrelated file is included in the commit.

## Module 13 HTML briefing consistency check

- Started from a clean checkout of `integration/module13-team` at `eefba24` and worked on local branch `fix/module13-export-reference`. Reviewed the repository rules, change requests, prior hardening findings and export/dashboard tests. The standalone professor and peer feedback PDFs cited above were unavailable in this environment. Their requirement summaries in these notes supplied the feedback context.
- The dashboard guards export against pending analytical changes and sends the saved results to the briefing writer. The writer renders the saved selection and complete provider evidence into standalone HTML with embedded static figures. View-only search and sorting are independent of that export.
- Generated a briefing for Mexico and Cuba, 2025 Q3, USD 200, Cost & disclosure, with cost weight 0.6 and disclosure weight 0.4. Before the fix it omitted the negative-total-cost warning and both of Cuba's four-quote median cautions. Its comparison table displayed Mexico's score as 0.188759 while the readable dashboard comparison displayed 0.188758782 for the same saved result.
- Reused the dashboard's selected-quote warning, pooled and grouped-quarterly warnings, and readable comparison formatter in the shared HTML renderer. Small samples and quarters with zero eligible costs get separate lists near their results. On regeneration, the three missing warnings appeared and Mexico's displayed score matched the dashboard at 0.188758782. The same renderer also serves the notebook preview. Full-precision tables and chart data continue to use the saved result fields.

## Module 13 historical exchange-rate reference check

- The preparation schema reads the World Bank RPW workbook's `inter lcu bank fx`, both basket-specific provider rates and both published margins as numeric fields. The app selects the published margin and total-cost columns for the active basket and masks them for undisclosed rates. Scoring separately normalizes published total-cost medians across the USA-origin corridor reference set. The app uses no external historical-rate feed at runtime. The World Bank describes RPW as a historical price snapshot and names FXC Intelligence as its underlying data provider. [RPW methodology](https://remittanceprices.worldbank.org/methodology) · [About RPW](https://remittanceprices.worldbank.org/about-remittance-prices-worldwide)
- Compared published margins with the diagnostic formula `100 * (1 - provider_rate / interbank_rate)` on transparent prepared rows with positive rates and a nonmissing published margin. Of 29,519 USD 200 rows, 29,377 agreed within 0.02 percentage points (142 outside). Of 28,976 USD 500 rows, 28,975 agreed within that tolerance (one outside). This arithmetic assumes compatible units and quoting direction. For example, Eritrea service 620163864 lists 1 and 16.1 for the two USD 200 rate inputs and a published 1% margin. Substituting the implied −1,510% would require evidence that the rate fields are directly comparable and correct.
- All 46 Mexico quotes in 2025 Q3 spanned nine collection dates and 21 benchmark values. The retired 4% warning in `fc26537` assumed a single reference in the group, so it would skip this selection. For service 1212256148 the recorded reference of 18.6635 and provider rate of 19.1181 imply about −2.44%, matching the published margin. Service 1212255632's rates (18.8125 and 18.6687) imply about 0.76%, also matching the published margin. Both records' benchmark, provider rates and margins agree with the same-named local workbook. That workbook has SHA-256 `02e7ec01e461d027e4c805413839e3378f58366d2660cfeadfff140db288cf82`; preparation metadata records `f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`. Limit the workbook check to these spot comparisons. The exact archived preparation source and the cause of the outliers remain unverified.
- Kept published values and existing scoring formulas. Any replacement benchmark or anomaly warning requires a decision about comparable rate units and evidence for the flagging rule. The earlier reference-rate warning remains retired.

## Module 13 export and exchange-rate regression checks

- Used the locked project environment with Python UTF-8 mode and pytest temporary directories under the workspace. Baseline suite passed 186 tests. After the HTML change, 44 targeted integration, dashboard, pricing, small-sample and payout tests passed.
- Added two tests in `prof-build-M2/tests/test_export_consistency.py`. One verifies warnings in their relevant sections, separate zero-count quarters, summary precision, complete provider records and preservation of all saved frames. The other verifies that altering the raw benchmark and provider-rate fields does not replace the published margin or cost.
- The new test file passed both tests in 8.31 seconds. The complete suite passed 188 tests in 175.61 seconds. Run from `prof-build-M2` in the locked environment with `PYTHONUTF8=1`: `python -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-final`. This evidence covers the local checkout and actual generated HTML files. TODO: Verify the download on the final hosted version.

### Suggested response-letter wording

We extended the dashboard's negative-cost and small-sample cautions to the offline HTML briefing. We verified the repair with the Mexico and Cuba 2025 Q3 USD 200 selection and automated checks for warning placement, summary precision and exported provider rows. We identified the historical reference fields in the RPW workbook format and spot-matched two records against a local workbook whose checksum differs from the recorded preparation source. The app continues to use the published margins and costs. Regression tests verify that changing raw rate inputs leaves the saved results identical for both baskets. The final local suite passed all 189 tests. Verification of the final hosted download is pending.

## Module 13 review of the export and reference-rate work

- Fetched `integration/module13-team`. The fetched tip, the remote-tracking ref and the local branch base all resolved to `eefba24b44a9d8bde093f7cb4967541cdaabfe86`. The upstream commit range and file diff were empty. No upstream overlap was present at that tip.
- Reviewed the patch and obtained a separate fresh-context review under AGENTS.md. The renderer reuses the saved-results warning helpers and readable comparison formatter. Comparing the saved before/after HTML for Mexico and Cuba, 2025 Q3, USD 200, showed identical embedded chart images and 11 of 12 identical data tables. The only changed data table was the readable corridor comparison. The exported provider table contained 50 actual body rows. Calculation, scoring, preparation, workflow and source data files matched the fetched base.
- Independently reproduced the prepared-data rate diagnostics above. The separate reviewer also changed the raw benchmark and both provider-rate fields for the real Mexico/Cuba selection and confirmed exact equality for all saved result tables on both baskets. The added automated rate test covers USD 200. The new HTML test checks the displayed provider count and nonmutation of saved frames. Direct HTML inspection supplied the actual row count for the real-data sample.
- For final response-letter wording, specify that the review identified the RPW workbook fields and spot-matched two rows against a local workbook with a different checksum. TODO: Exact preparation-source provenance, the cause of rate discrepancies, the standalone feedback PDFs and the final hosted download remain unverified.
- Reran the full suite from `prof-build-M2` with `PYTHONUTF8=1` in the locked environment: `python -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-review-confirm`. All 188 tests passed in 174.19 seconds. The review edited only these notes. No existing tests were edited, and nothing was staged, merged, committed or pushed.

## Module 13 final regression evidence

- Parameterized the rate regression for USD 200 and USD 500. Each case supplies a deliberately inconsistent raw benchmark and basket-specific provider rate, then compares every saved result frame with the original run.
- Parsed the HTML provider table and compared all six actual rows, in order, against the saved service IDs, provider names, quarters, payout methods and total costs. This detects missing, duplicated or reordered rows even if the displayed count is correct. The fixture also verifies escaped provider text and the presentation of a missing total cost.
- The focused run passed all three cases in 8.41 seconds. The full suite passed 189 tests in 174.51 seconds using the locked environment with `PYTHONUTF8=1` from `prof-build-M2`: `python -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-strengthened-final`. `git diff --check` passed.

## Integration review: export/reference contribution (2026-12-02)

### Reviewed merge and accepted changes

Started clean at integration/module13-team eefba24b44a9d8bde093f7cb4967541cdaabfe86. Fetched source fix/module13-export-reference, which resolves to 86f1f435687ae42b2e45f00a2a7805b7fddad43e (Edison Jiang). Inspected the patch and applied `git merge --no-ff --no-commit 86f1f435687ae42b2e45f00a2a7805b7fddad43e`: no conflicts. A subsequent fetch confirmed unchanged tips and integration HEAD/upstream 0/0. Preserve attribution through the merge parent, and preserve both branches' existing notes. The current integration request authorizes accepting the previously deferred HTML-caution extension.

Accepted shared-renderer saved-result negative-cost cautions, nearby pooled corridor small-sample cautions, grouped quarterly small-sample lists and separate zero-eligible-quarter explanations. Corridor summary presentation now shares the R9 readable formatter/adaptive score precision. Provider records remain complete, including identifiers and payout methods. Notebook preview uses the same renderer. No reference-rate runtime logic/warning changed or was restored; that investigation adds documentation and dependency regression coverage. The dashboard-display changes are two docstrings.

Calculation/scoring/weights/data/preparation/workflow/dependency files, accessible companion implementation, R9 startup, Elena R10 verifier and R6 tests/evidence are unchanged. Integrated code/tests match source 86f1f43; only this notes section extends it. Existing R6 mutations and R10 archive evidence remain applicable and were not needlessly repeated. Their regressions remain in the full suite.

### Actual saved-result exports and browser checks

Used actual DashboardSession/export/rendering paths. Parsed real provider body rows and compared ordered IDs, providers, quarters, payout methods and numerical costs against saved evidence. All saved result frames remained exactly equal after export.

| Selection | Saved/exported rows | Expected and observed |
| --- | ---: | --- |
| Mexico, 2025 Q3, USD 200 | 46/46 | Median 4.485%; negative warning 2/46, minimum Walmart2World service 1212256148, 2025 Q3, -2.44%. No pooled/quarterly tiny warning; existing Other/unknown-channel two-quote caution remains. |
| Cuba, 2025 Q3, USD 200 | 4/4 | Median 7.75%; four-quote pooled caution beside comparison and grouped Cuba 2025 Q3 (4) caution beside quarterly results. No negative warning. |
| Eritrea, 2016 Q2, USD 200 | 3/3 | Median 5.25%; pooled/quarterly three-quote cautions. Rate-outlier service 620163864 retains published margin 1% and total cost 6%; no retired reference warning restored. |
| Brazil, 2025 Q3, USD 200 | 32/32 | Median 4.89%; no selected negative, pooled, quarterly or channel tiny-group warning (Internet 26/Counter 6). |

Compared against the baseline renderer from eefba24 for each selection: both embedded chart PNGs identical; 11 of 12 data tables identical, with only readable corridor-comparison presentation changed (13 tables including selection/provenance metadata). An initial Philippines candidate for a no-warning case had a legitimate existing two-quote channel caution. The scratch assertion expecting none failed; selected Brazil instead. No app defect was inferred, test weakened or warning suppressed.

Interactive checks used the integrated local Streamlit app, not public deployment. Fresh-session default Mexico results and negative warning appeared automatically. Keyboard Space opened the companion; semantic cells included Mexico, 4.485, 46, 0/46 (0%), 0.20973198, Available. Provider search `MoneyGram 2025 Q3` showed three rows. Clicking Create HTML briefing generated a new actual file; parsing it confirmed all 46 saved rows, payout information, Walmart ID, negative warning and Showing 46 of 46. View-only search therefore did not truncate the briefing. This confirms browser-triggered creation, not a newly completed native download or final-host check. Browser inspection of generated Cuba/Mexico/Eritrea/Brazil files confirmed nearby warnings and published outlier values. No actual screen reader was used. Automated stale-result/export guards and companion tests passed; not every workflow was manually repeated.

Scratch commands from repository root: `prof-build-M2/.venv/Scripts/python.exe -B ../review_export_reference.py` and `prof-build-M2/.venv/Scripts/python.exe -B ../review_export_reference_normal.py`. First run completed the first three case comparisons before the Philippines scratch assumption failed; second completed Brazil and diagnostics with all assertions passing. Actual generated HTML copies are in task outputs/export-reference-review-86f1f43; scratch scripts are outside tracked deliverables. Local servers were stopped after testing. No historical screenshots/final reports changed.

### Reference investigation: independently reproduced and still open

Reproduced the prepared-data diagnostic `100*(1-provider_rate/interbank_rate)` on positive-rate, transparent rows with published margins. USD 200: 29,519 eligible, 29,377 within 0.02 percentage points, 142 outside; USD 500: 28,976 eligible, 28,975 within tolerance, one outside. Mexico's 46 records span nine collection dates and 21 benchmark values. The retired single-reference heuristic is unsuitable for that selection. These diagnostics assume compatible units/direction; they do not establish benchmark correctness or identify which field is wrong. Eritrea's raw 1 versus 16.1 implies -1510% under that assumption, whereas published margin is 1%; source/units/provenance remain unresolved.

For all four real selections and both baskets, in-memory raw benchmark/provider-rate perturbations to 20/15 left every saved result frame exactly unchanged. New parametrized tests likewise protect the published-cost/margin path. This demonstrates calculation dependency, not original-workbook accuracy. The historical FX reference is distinct from the unchanged shared USA-corridor cost-normalization reference used for scores.

Prepared CSV SHA-256 remains fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910. Teammate reports two Mexico row spot-matches against local workbook SHA-256 02e7ec01e461d027e4c805413839e3378f58366d2660cfeadfff140db288cf82, while preparation metadata expects f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8. The workbook is not supplied by this patch; this integration review did not independently repeat that spot-match. Exact archived-source provenance, rate units/direction and outlier causes remain open. Official RPW methodology/about pages support historical snapshot/provider context, not row-level benchmark validation. No replacement benchmark or anomaly threshold was chosen.

### Commands and actual test results

From prof-build-M2 with existing uv/.venv, PYTHONUTF8=1, PYTHONDONTWRITEBYTECODE=1, task-work UV_CACHE_DIR and TEMP/TMP:

```text
uv run pytest -q -p no:cacheprovider tests/test_export_consistency.py tests/test_recipient_payout.py tests/test_small_sample_cautions.py tests/test_pricing_caveats.py tests/test_accessible_tables.py tests/test_r9_display.py --basetemp ../../pytest-export-integration-focused
47 passed in 56.88s

uv run pytest -q --basetemp ../../pytest-export-integration-full
189 passed in 164.48s (0:02:44)
```

Both exited 0. Full correct-code suite ran once on final merged source; no code/test edits followed. Three added cases protect local warning placement, grouped/zero-count distinctions, summary precision, complete ordered provider rows with escaping/payout/missing cost, saved-frame preservation and both-basket independence from raw rates. Existing assertions were not weakened. A notes-append attempt using the unavailable Windows `python` alias failed before writing; retried through PowerShell. This tooling failure is unrelated to app/test results.

### Separate remaining statuses

- Export cautions: implemented and verified locally in complete saved-result HTML. Final hosted create/download/open checks and final-report reconciliation remain pending authorized deployment/document work; screenshots remain historical.
- Reference-rate concern: investigated, still open. Require exact-source provenance and comparable unit/date evidence before selecting corrections or flags. Published values/formulas unchanged.
- R5: this patch does not deliver or complete original-publisher verification. Review the separate teammate branch, accepted source provenance, script and run evidence when available. Prepared-data diagnostics are not R5 verification.
- R7: concrete consistency, tiny-group and data-problem evidence is strengthened; this does not complete all five hardening categories or final validation/final-live documentation. Preserve the category inventory and prior findings.
- R6/R10/R9/accessibility evidence preserved; previous report-wording/final-live/assistive-technology limitations remain. No shared-branch merge, deployment, PDF/report/screenshot edit or unrelated repair is included.

## R7 technical hardening checks — 2026-12-02, code 25bad50

### Requirements, checkout, attribution and evidence reuse

Read AGENTS.md and current notes before checks. Initial checkout clean at25bad50be40326d8bc96e16acc900379a7e20c0e; fetched origin, integration HEAD/upstream0/0. Actual sources read: professor attach-4-M2-mvp-feedback-report.pdf pp.4,9–12 (SHA b4df7568ca16e58f14038caedc8137ee688a9566d2d3a03126512af75e32c72f), final assignment Downloads/05-final.pdf p.2 (SHA75983b850f2de955da89d94faeb8c654111a36d44bd03f1a8bbbf210f07fb083) and full dso576/13-iterate/final.md, plus every Watch out for bullet in the root data overview. Sources were available at the previously recorded local paths; no source-dependent conclusion is provisional for a missing assignment/feedback PDF. Text inspection is not a fresh PDF layout audit.

R7.1 requires actual running-app/data findings in all five categories and eventual Part4 reporting; passing tests alone are insufficient. This task records technical evidence only; repairs and final report/PDF writing remain separately authorized work. All new probes are by the coordinating assistant on Nicharee's integration checkout on December2; historical checks retain the dates/authors below. No reviewer subagent was used or represented as a fresh independent reviewer.

Existing-evidence map (not rerun/rebranded): a/b — fresh-context behavior reviewer recorded in December1 review notes incorporated atb82d7ad, repeated Mexico/Cuba/basket/search/sort/invalid input workflows; c — Prae/Nicharee2f2e488 November26 R2 boundaries, integrated/reviewed40a495f December1; a/e — Nichareeb5e2115 December1 actual46/3-row CSV capture/UTF-8 probe and eefba24 December1 semantic companions/sort/pagination; c/d/e — Edison86f1f43 and Nicharee25bad50 December2 HTML and reference-diagnostic review. R6(2e40f10/9797b0f) and R10(07cf549), December1, unchanged. Professor's older timings/anomaly reports were source observations until reproduced here, not our earlier personal checks.

Full technical ledger, exact reproduction steps/inputs, expected/observed/status/action and data-overview dispositions: [verification/r7/README.md](verification/r7/README.md). Actual browser observations, including tool failures and boundaries: [browser ledger](verification/r7/browser-observations.md). Machine-readable actual outputs and reproducible scripts are linked/listed there. These are prepared-data checks, **not R5 original-workbook verification**. Prepared fingerprint unchanged:fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910.

### a — Heavy everyday use: checks completed, broad-selection latency finding

114 successful AppTest reruns across four recorded stages (21+32+54+7),198.012seconds summed actual run execution, plus actual local-browser controls. Three cycles each Cuba/Q32025/USD200 → Mexico/four selected survey quarters/USD500 → Mexico/Q32025/USD200; nine edits/nine Updates retained saved objects and blocked stale exports before each update. Exercised both baskets/modes; latest-four/manual-quarter reset; evidence Project/ACS/Upload/None with Load/Update; six provider searches; five sort fields both directions; all three numeric filters with contradiction/recovery; missing inclusion; all four channel drill-down categories; both chart scales; all16 currently available result companions, representative raw numeric/date/text sort both directions, original-order restoration, page2→1→2→1 and narrowing-search clamping. Browser additionally opened ACS preview, all five tabs, result/settings/provenance expanders, native search/close, column hide/restore and fullscreen/close. Dynamic tables use shared controls; not every column/permutation/device was manually exercised. Deploy/framework settings/external links are not analytical controls and were not activated.

Default AppTest startups3.505/3.568/3.420seconds in the three main stages; broad empty-list all42countries×37quarters/USD500 Update19.937seconds; equivalent explicit-all Update16.722seconds; complete29,542-row HTML creation31.332seconds/19,225,856bytes. No app exceptions; all six result frames equal between empty and explicit-all selections. **Confirmed performance finding R7-PERF:** these broad tasks complete correctly but are slow; profile and improve repeated presentation/export work without truncating records or changing results, then agree/verify a latency target. Different environments/versions preclude calling the comparison with professor timings an integration regression. Native browser tab activation0.536–0.902seconds and Nepal saved-label appearance2.434seconds are tool-action/partial-render timings, not end-to-end benchmarks. This is repeated workflow use, not a soak/concurrency test; the later automation wait does not create long-duration-use evidence.

### b — Unusual selections: rejection and recovery checks pass within stated coverage

Empty lists and explicit all42×37 match. No-match `zzzz`, literal `[`, blank, service ID, mixed-case/spacing and combined-provider/quarter queries recover without changing saved analysis. Current browser has **one** no-match explanation, so professor's historical duplicate message did not reproduce. Contradictory bounds100/-100 for cost/fee/margin show the specific error; clearing restores the view. Huge finite view-only minimum1e300 yields0/46 without erasing saved evidence; clearing restores46. Invalid applicable weights1+1 and0+0+0 reject Update/export; valid1/0, explicit community0 with.5/.5 and mode-default recovery succeed. Missing positive-weight community evidence leaves scores unavailable, not zero.

AppTest exercised no upload, wrong columns, invalid UTF-8, unclosed quote, rating99/date12/02/2026, unknownXXX, header-only and valid explicitly synthetic MEX rating3. Specific messages, blocked invalid Update/export, no invented ratings and recovery all passed. Only file chooser transport was replaced with named in-memory bytes; production parser/validation/state code ran. Real browser uploaded the23-byte wrong-column fixture, previewed it as unapplied, then Load showed the exact required-column error with Update disabled. Browser weight `abc` did not become an applied number;2 showed an explicit0–1range error. Unknown arbitrary countries/quarters, reversed date ranges and other baskets cannot be entered through these enumerated controls; existing API tests cover invalid choices.

Every real country-quarter intersection contains records (1,554/1,554), so unmatched-intersection recovery was explicitly synthetic. Actual app showed no-matching-quotes, no fabricated cost, then recovered to one record after choosing an observed quarter. Synthetic fixtures preserve Mexico as the app's default option and retain the quarter globally; earlier probe failures without those prerequisites were fixture errors, not natural production failures.

### c — Tiny groups: 0/1/5/6 and grouping checks pass locally in app/HTML

Current real producer/HTML: Cuba2017Q1 one quote/median10.92 with pooled/quarterly/channel cautions; Somalia2025Q3 five/median6 with pooled/quarterly cautions; Afghanistan same quarter six/median8.875 has no1–5pooled/quarterly caution, while4/2channel warnings remain. Afghanistan has three raw provider names(MoneyGram3,WesternUnion2,Walmart2World1), not six independent companies. Armenia/Egypt both15Internet/1Counter, and named one-quote channel warnings remain in HTML. All-quarter Cuba pooled147 retains the29affected quarter groups while lacking a misleading pooled tiny warning.

Synthetic actual app/HTML boundary input: India one matching quote/zero eligible → unavailable median and observed0%usable-cost coverage; absent IndiaQ3 → unavailable coverage; these differ intentionally. CubaQ1[1]/Q3[11,12,13,14,15] gives quarterly1/13 with counts1/5, pooled six median12.5 and no pooled tiny caution. Somalia5/Afghanistan6 distinguish the other boundary. Separate zero-quote list remains separate from grouped small-positive quarters. Globally missing2025Q2 remains No survey data with unavailable median, never0/interpolation. Current pagination also traversed all46Mexico IDs without overlap/omission. Threshold is a caution rule, not reliability proof or market/firm breadth.

### d — Data problems: reproduced anomalies, no silent corrections

Read-only prepared-data probe outputs include full row IDs in duplicate-looking-rows.csv, duplicate-sensitivity.csv, cc1/cc2-rate-diagnostics.csv and cc1/cc2-component-residuals.csv. Numeric/missing/category/period/join findings are in data-results.json. Loader accepts29,542rows/42countries/37quarters, all IDs unique. Current findings:

- **Unresolved duplicate-looking rows:**18groups/36involved/18excess when ignoring only ID. Removing excess in a sensitivity COPY changes counts in7pooled+17quarterly groups and13medians; ECU pooled3.8→3.85, IND3.215→3.21, LBN2020Q2 8.64→7.28. This is not proof these are accidental duplicates, and ID uniqueness does not address it. Do not deduplicate or label unavoidable. Need source/retention disposition and a traceable qualification for affected results; R5 source work is separate.
- **Confirmed app qualification gap R7-OUTLIER:** Nepal2023Q2/USD200, WesternUnion928234770, fee193.22USD, margin3.72%, total100.33% reproduces in the actual browser/companion. No visible alerts beside saved results; pricing_caveats returns none. Nepal31quote median4.23 becomes4.125 with that one row omitted only in a sensitivity copy. Source value is not proved wrong. Proposed scoped repair: nearby record-specific positive-outlier/data-quality caution on affected saved results/HTML with regression coverage, preserving all published values pending source clarification. It is fixable presentation work, not an inherent data limit.
- **Reference concern remains unresolved:** Eritrea2016Q2 benchmark1/provider16.1 versus publishedmargin1%; diagnostic-1510% assumes compatible units. USD20028rows exceed1pp residual(18MoneyGram2021Q3);142exceed.02pp/29,519eligible. USD5000exceed1pp,oneexceeds.02pp/28,976. No arithmetic correction or retired warning was restored. Need original provenance/comparable quoting units; cannot infer which field is wrong.
- **Published component inconsistency unresolved:** fourUSD200/twoUSD500rows differ>.05pp from fee/actual nominal amount+margin. ElSalvador2017Q4 WU1220174030:5.50versus5.00%(200),2.20versus2.00%(500). Larger residuals cannot be dismissed as rounding without evidence. Propose separate traceable material-residual qualification; do not replace published costs or conflate this with score arithmetic.
- **Categories/missing/sentinels:** observed case variants in Delgado firm name, credit-card, own/partner-bank payout and less-than-one-hour speed; no ISO-code/name conflicts. Prepared transparency normalizedyes/no(29,520/22). One missingUSD200provider rate;544missingUSD500cost/fee/margin/rate values;0missingdates, date span2016-05-09…2025-09-10. `..`classification retained, literalnumericN/A/NA absent, blank metrics remain missing. Fees>=0, supplied rates>0; amounts exactly200/500andfeesUSD in this USA subset. Eligible negatives126/191retained; raw293USD200zero totals include one undisclosed row, correctly leaving292eligiblezeros. Blank pickup_location14,339includes6,584recordedCash rows; payout method is not inferred from location/channel.
- **Periods/coverage:** missing2025Q2 reproduced; latest2025Q3 has1,010rows/42countries(July22–Sept10), versus983Q12025. No submitted country dropout, but no claim publisher coverage is exhaustive or row growth measures transaction growth. Related O2/O4:301rate-one rows/24mixedcorridors,42negative margins/14negative totals in latest quarter; Nigeria rate-one share100%2021Q1–2023Q4and0%from2024Q2; Ethiopia median benchmark57.4313→109.0843inQ22024→Q32024. These are diagnostics, not independent validation of payout currency/FX units.
- **Joins:**42synthetic valid evidence rows preserve29,542providers/uniqueIDs,42corridors,1,554quarters; channel/quarter/corridor totals each29,542; all non-score frames unchanged. Duplicate evidence-country key rejected. Actual merge uses many_to_one validation. No lost/repeated rows due to the tested evidence join.

The evidence README maps **all** overview traps, including modern-only/legacy exclusions, A:APschema, mixed dates, code joins, list-valued access, aliases, fixed nominal baskets, negative/zero retention, Unicode, missing network field, frozen-release scope and report-global contradictions. Original/global workbook-specific claims are source context/code inspection, not newly re-extracted. True inherent limits remain: no customer volumes/market shares, actual undisclosed cost, missing-survey observation, current offer/recipient availability or causal switching effect; ACS population is not remittance participation, membership or validated need. Duplicate/rate/component provenance questions and slow/misqualified views are **not** waved away as inherent limits.

### e — Consistency: representative numbers reconcile; document/live/transport boundaries remain

28current scalar values match existing case/report Markdown: Mexico4.485/46; Ana Internet4.01/29,Counter4.60/15,Other4.73/2,delta.59pp/USD1.18; Elena quarterly4.62/4.715/4.485 and pooled4.61; Jiayi top-five median/count list AFG8.875/6,CUB7.75/4,BGD7.525/24,GUY7.35/21,ARM6.95/16. App saved metadata, companion and HTML summary values agree; channel counts29+15+2=46. This is prepared-data/current-code consistency, not R5. Case-only profile/paired/schedule analyses retain separate R6 evidence, not new built-in outputs.

Current Mexico search3 still yields complete46-row HTML. Browser-created Nepal file remitright_briefing_20261202_194929_9ab8436f2b8b.html was actually read/parsed:31provider body rows under1-row search, fee193.22/total100.33/payoutCash/ID928234770 preserved;116,155bytes/SHA1671e2529e11c37514d63c1cb26616ef21099230654e211be5df6fecdefed6ce. See browser-created-html-check.json. Historical physically downloaded46/3-row Mexico CSVs fromb5e2115 were freshly re-compared by ID/payout/exact cost to current saved results, both match. Native CSV covers current view; HTML covers complete saved analysis. Different displayed trailing zeros are not changed numerical results.

**Tool limitation, not reproduced download defect:** native current CSV/HTML/template/ACS controls were activated, but no fresh file was confirmed. Offscreen/covered control targeting initially hit grid headers; visible toolbar/keyboard/label activation corrected targeting. A supported download-event attempt with5000ms timeout failed after979.326seconds with expired automation continuation and no path; no app latency/download/long-soak conclusion follows. Existing successful actual-download/UTF-8 evidence remains attributed tob5e2115; fresh final HTML transport must be confirmed with working native capture/final browser. UI creation and parsed file correctness are established separately.

Historical screenshots/video were not refreshed or called final. Existing validation127-test text, case2.3old missing-payout wording, R10Git wording, README/shared-MVP deployment description and new final video/response letter remain deferred document/deployment work. No video-added values are certified. Public-live/ZIP consistency and actual screen-reader behavior were not newly tested.

### Commands, results, probe errors and delivery boundary

Reproducible scripts: probe_data.py; probe_ui.py(default/full sequence, --skip-cycles/--late resume stages, --boundaries); probe_tiny_consistency.py; probe_case_consistency.py. Actual successful probes and JSON/CSV outputs reside under verification/r7; generated HTML stays in ignored/task scratch. See README for root .venv command forms and exact staged run history. Earlier probe wrong-widget-key, disabled-control-before-rerender, synthetic-default/period prerequisites and missing formatter-argument failures are explicitly documented there as probe errors, not app findings. No production assertion was edited or weakened.

Fresh focused correct-code check from prof-build-M2(PYTHONUTF8=1,PYTHONDONTWRITEBYTECODE=1,workspace UV_CACHE_DIR):

```text
uv run pytest -q -p no:cacheprovider tests/test_preparation.py tests/test_selection_workflow.py tests/test_filter.py --basetemp ../../pytest-r7-focused
................................                                         [100%]
32 passed in 5.53s
```

Recorded25bad50full suite189passed/164.48s and focused47passed/56.88s remain applicable because app/tests/data are unchanged; not presented as new R7 runs. No new full suite/R6 mutation replay warranted. No app/data/tests/dependency/report/PDF/screenshot change. Only permitted R7 probes/evidence and this notes append are included. Preserve all existing notes, R6/R10 and teammate work; push only integration/module13-team.

### R7 disposition and proposed next tasks

All five categories now have concrete local running-app/data evidence and a reproducible ledger. R7.1 as a final deliverable is **not complete**: scope forbids fixing app defects/writing Part4, and identified repairs/transport/final-live gaps remain. Priority1: authorize R7-OUTLIER nearbyqualification with focused regression, preserving source data. Priority2: profile/repair broad-selection latency with result-parity checks and an agreed target. Separately decide duplicate retention/material-residual disclosure using source provenance; coordinate with R5 rather than duplicating its workbook work or assuming it is complete. Then refresh affected probes, confirm actual final native downloads, integrate accurate R7findings/fix/limit/test-removal inventory into final Part4 and recheck deployed finalSHA. No shared branch or deployment change occurred here.

Final evidence review: fetched origin again with integration HEAD/upstream0/0; all prior notes remain an exact prefix. All four probe scripts parse, all recorded JSON/CSV files parse, and all114UI records have zero app exceptions. App/tests/data/cases/R6/report diff is empty; only this notes append and verification/r7 evidence are staged. Stopped the local server created for these checks. git diff --check passed.

## R7 repair-option investigation — 2026-12-02 (99e4d05 baseline)

### Authorization, preserved work and evidence index

Read AGENTS.md, current hardening-notes.md and verification/r7/README.md. Initial integration/module13-team checkout clean at99e4d05a2ce3fd5465c067d28ac2609352f4cf3a; origin fetch succeeded and HEAD/upstream0/0. Investigation/temporary experiments only: no production app/data/tests/dependency/final report/PDF/screenshot or deployment edit. Existing R7 outputs and R6/R10 evidence are preserved. New full evidence, exact rules, tradeoffs and source questions: [R7 investigation options](verification/r7/investigation-options.md). No method was chosen or installed; AGENTS.md requires the team to state method and reason before repair.

### Broad workflow: actual cold/warm timings and bottlenecks

Used the existing locked .venv on Windows11 build26300,16logical CPUs,Python3.14.7,Streamlit1.66.1,pandas3.0.6,matplotlib3.11.2,Plotly7.1.0,PyArrow26.0.0. Actual production main/functions ran inside AppTest's script thread with temporary timing wrappers; no production-source edit. Exact prior broad settings: all42countries/all37quarters via empty lists,USD500,Cost&disclosure,weights2/3,1/3,0,explicit No community evidence; blank provider query,Most recent/descending,no numeric bounds,keep unavailable,channelMexico/Internet-only,Start at zero,companions closed.29,542matching records. Cold means first process/session use, not an OS disk-cache flush; first broad call follows default startup as in the prior R7 workflow, not a fresh-process broad-only launch. No browser/network latency claim.

Two ordinary Updates19.613first/20.149warm seconds; two ordinary export clicks28.155first/25.798warm seconds. Cold default startup4.764s, including data read/validation0.932s and prep metadata0.004s; warm no-evidence rerun1.499s, no loader call. Broad calculations1.036/0.867s; table pipeline16.388/16.025s, including dataframe emission15.679/15.110s and nested Styler translation11.083/10.800s. Styler construction itself0.546/0.639s. Both29,542-row provider grids render, including the closed technical expander. Closed companion controls0.007/0.012s; open-companion latency was not profiled here. Plotly generation0.293/0.609s, fee figure0.120/0.202s and its Streamlit emission0.901/1.413s.

The export click rebuilds saved-result views17.907/15.900s before constructing HTML9.536/9.351s. HTML's pandas table conversion7.302/7.334s dominates image encoding1.231/1.181s; figure creation is about0.25s. No fresh analysis on export. Export retains all29,542records; saved frames exact-equal throughout. Source fingerprint remainsfe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910. Six saved frames total7,081,228deep bytes, excluding Styler/figures/temporary strings; HTML about19.2MB per artifact, not a peak-memory measurement.

One additional cProfile sample each took29.482sUpdate/59.816sExport; these inflated numbers are profiling overhead, not latency targets. Source call statistics support Styler cell construction and pandas scalar HTML printing/escaping as hotspots. Runtime polling/time.sleep cumulative values are not wall-time partitions; do not infer intentional app sleeps. See performance-results.json for full ordinary inclusive timers, per-table dimensions, environment and profile samples. Nested times must not be added as disjoint costs. Caching the ~one-second calculation alone cannot repair most of the measured delay.

### Three measured optimization options — none selected

1. **P1, reduce per-cell Styler transport for large grids:** retain st.dataframe numeric frames/sort/CSV and accessible companions; use supported column formatting. Isolated actual29,542×18provider frame:6.402sStyler emission versus0.224sfirst/0.205swarmNumberColumn prototype, with exact raw-frame equality and complete rows. No whole-app speedup certified. Prototype fixed formats do not yet establish all R9 adaptive precision, separators, tiny signs or visible unavailable/undisclosed labels; implementation cannot silently lose these. No new cache/dependency/component required; memory benefit unmeasured; HTML unchanged.
2. **P2, export-control fragment:** avoid rerunning the measured15.90–17.91s of stable saved-result views on Create/Download; dedicated HTML still9.35–9.54s. This is an opportunity bound, not an implemented fragment benchmark. Must reevaluate current settings/evidence tokens/session.matches, block stale/invalid export and hide old downloads; do not capture an old current=True. Full result render after Update remains. No result cache needed; ~19.2MBdownload/session memory remains.
3. **P3, optimize HTML scalar serialization:** disposable prototype reduced complete body9.146→3.606s with identical chart PNGs and unchanged saved numeric frames, **but failed exact table-cell equality**: missing rationale/source text<NA>becameUnavailable; synthetic newline handling also differed. Preserved assertion and actual exit1; candidate is not ready/adopted. Need agreed presentation contract plus escaping/Unicode/missing/date/exact-float/header/order/full-row/style/AX/print compatibility before any rewrite. No cache required; memory/joined-string cost not measured.

See presentation-experiment-results.json and presentation-experiment-failure.txt. An initial microbenchmark omitted production's pandas max-elements context and failed at531,756cells; retried with exactly the existing context. This was a probe setup issue, not an app defect. New candidate guard failures remain failures, not changed assertions. Actual production never used the prototype. Any later cache must be bounded and keyed on full saved settings/evidence/fingerprint plus renderer/template/view/scale version, with new timestamp wrapper; unbounded cached19.2MBbodies are a memory risk. Verification plan for all options includes exact six-frame/metadata/score/ranking equality, parsed complete provider IDs/payouts/numerics, R9/AX/sorting/paging, stale/evidence guards, charts/HTML and final focused/full production tests.

### Nepal fields, affected results and three explicit caution rules

Stored quote928234770: Nepal2023Q2,WesternUnion,2023-05-11,Cash-funded/Agent/Cash payout,transparentyes,notes blank. USD200fee193.22,margin3.72%,published100.33%; fee contributes96.61points, plus3.72=100.33. Component/published totals bothUSD200.66: **no arithmetic inconsistency in this quote**. Accuracy of the fee observation remains unestablished. USD500sameID hasfee8,margin3.72%,total5.32%,dollar totals26.60; do not mark both baskets identically.

USD200saved Nepal median4.23/31,Counter-only5.615/8,Internet4.02/23,medianfee5,margin1.6; quote contributes to corridor/quarter/channel/scoring/distributions/provider/HTML. Prior sensitivity omission changes corridor median4.125/30, not an adopted exclusion. USD500Nepalmedian2.94/30. Broad selections containing2023Q2 include the record; default2025Q3 does not. Earlier actual browser-created31-row HTML remains evidence; no native download capture repeated.

**E1 semantic relationship:** flag eligible known published total dollars greater than selected nominal basket dollars (equivalent>100%): a cost-exceeds-principal definition, not invented statistical cutoff/publisher error rule. Exactly this oneUSD200record,noneUSD500in current full input. Proposed notice names country/quarter/basket/ID/date,100.33%/USD200.66,fee193.22,margin3.72 and says retained as published, verify original/current terms. Misses unusual values below principal and can flag a legitimate costly service.

**E2 reviewed-record register:** fingerprinted tuple(fe8d6f29…,USA,NPL,2023_2Q,928234770,USD200) and recorded193.22/3.72/100.33values; intersect saved records. No numeric threshold. Exactly one flag currently,none500. Notice says record awaiting source clarification, values retained; new fingerprint/value requires re-review/explicit visible handling. Manual maintenance; does not automatically find new anomalies or certify unlisted rows.

**E3 textual counterpart to existing fee-boxplot fliers:** same transparent known fees,receiving-country×fee-currency,pooled saved periods,basket-specific Matplotlib default1.5IQR fences. Reuses the installed existing plot rule, not a newly invented multiplier or publisher reliability rule. Nepal200n31,Q1=3.695,Q3=7.995,IQR4.30,fence14.445,observedupperwhisker13.19; one flagged193.22record. Nepal500flags two different IDs928235981/22.49 and928230258/28.61,notfee8target. MexicoQ32025flags3/2,Brazil3/4andall-period/all-country829/2,385 at200/500. Lists in boxplot-candidate-flags.csv. Notice states relative to selected sample,not incorrect price; large alert volume and changing/zero-IQR/tiny-group baselines are limitations. Fee-only rule misses margin-only extremes.

For each choice, proposed placement is near affected saved summaries/quarter/channel/provider evidence and corresponding HTML, always computed from complete saved rows rather than filtered search. Multiple flags need country/quarter/basket counts and an accessible paginated list with clear totals, IDs, dates, fees/totals; HTML keeps full lists. No silent first-N cutoff. Exact neutral wording and false-alarm limitations for each are in investigation-options.md. Team must choose the signal and reason; no new flag, threshold, cap/exclusion or reference-rate warning implemented.

### Duplicate groups, main-result sensitivity and residual interpretation

All18two-row groups match in41published non-ID fields plusperiod_start/corridor_label; onlyID differs. This includes notes,payment/access/payout/location/date and both baskets/rates, not merely costs/provider names. ExampleIndia2016Q3MoneyGram920163598/920163603; all pairs/fields in record-investigation-results.json. Equality in prepared normalized retained schema is not original byte identity or proof of accidental duplicate entry; unknown product attributes might distinguish IDs, but this is unproven.

Eight case/default-scope×basket comparisons(Mexicolatest,Elenaquarterwindow,alllatestJiayi,Philippineslatest;200/500) preserve all six frames after removing excess rows in a COPY. Thus no changed audited opening/case result was reproduced in these date scopes. All-period outputs do change:USD200two pooled medians and40/42scores; Indiaminimum3.215→3.210changes shared normalization,ECU3.80→3.85; ranking order unchanged. USD500pooledmedians/reference unchanged,two scores change via disclosure counts; ranking unchanged. Prior13changed pooled/quarterly medians ledger preserved. No source row removed/reweighted in production.

FourUSD200/twoUSD500published-total residuals are in percentage points, notUSD: DR1220163480/+2.50pp(200)/+1pp(500),ElSalvador1220174030/+.50/+.20,Ghana1220194555/+1.505(200),1220194556/+1(200). InUSD:5/5,1/1,3.01,2respectively. All useUSDfee currency and nominal amounts200/500. Conditional nearest-cent independent rounding of fee,margin,total could explain at most.005/basket*100+.005+.005=.0125pp(200)/.011pp(500); all six exceed it. Publisher rounding conventions not independently established, so this is an arithmetic envelope,not proof which field is wrong. Binary tails cannot explain these magnitudes. Notes are blank(DR),Card payment(SLV),Economy service(Ghana),note2blank; no known explanation. Hidden fixed charge,product mix/amount conventions or entry error are hypotheses only, not invented fees/corrections. App correctly keeps published and component totals separate.

Possible interim approaches, not selected: retain all rows with traceable identical-record/material-residual markers and full ID lists; or add a separately labelled sensitivity view alongside unchanged primary results if the team needs it. A source-backed explanation/erratum may later narrow a flag or justify a separate correction. Do not silently deduplicate or recompute published totals.

### R5 handoff now available; inspect rather than duplicate

Fetched branch inventory shows Kanishk Balasubramaniae34455962fc2230beee08af89244ee06cf0500d4c on origin/feature/mvp-change-requests,not integration. Inspected actual original reader/checker,source-provenance,recorded output,ledger labels/ID metrics and validation addition using git show; **did not run/copy/modify/merge R5**. Recorded untouched original50,780,339bytes,download2026-12-02T03:26:48UTC,SHAf1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8matches current preparation,unlike earlier different-hash spot-check. Reader pins hash,reads originalmodernA:AP/USAindependently; recorded20,741comparisons/0failures across main latest baskets,Mexicowindow,ACS/profile/pairs andMexico2017Q1exclusion. Actual calculation/evidence/filter/prepared files match current integration. Links to immutable source evidence are in options note.

This is new availability, superseding earlier branch/evidence-pending status as a current statement, without rewriting historical notes. It is the teammate's recorded evidence,not a new integration rerun or completion certificate. Ledger has no ID-specific checks for Nepal,18duplicate pairs or residual IDs; older exclusion isMexico2017Q1,not those anomaly scopes. It narrows original-source provenance uncertainty but does not explain row anomalies, benchmark units or prove all historical fields row-by-row. Separate R5 review/integration remains needed; R7/reference concern remain open.

Focused questions for existing R5/source owner: inspect raw42cells for the18IDpairs before normalization/any outside-schema product distinctions and publisher sampling-unit/erratum rules; confirm Nepal193.22/8and100.33/5.32in pinned original with quote notes; clarify included sender/receiver/payment charges,amount bases and rounding for four residual IDs; establish payout currency,quote direction,units,date/benchmark convention for Eritrea/rate discrepancies. No external message was sent and no competing original-workbook checker built.

### Commands, actual results and decisions before repairs

From root with existing app.venvPython,PYTHONUTF8=1,PYTHONDONTWRITEBYTECODE=1:

```text
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/profile_broad.py
PASS: ordinary cold/warm workflow + one profile each;29,542records;six saved frames unchanged.
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/investigate_records.py
PASS:18groups onlyIDdiffers;eight case/basket six-frame comparisons equal;flag/residual/R5evidence recorded.
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/experiment_presentation.py
Grid raw-frame comparisons PASS.
HTML guard FAIL (exit1): AssertionError: Prototype failed semantic equivalence; see recorded actual_mismatches.
```

The failed prototype is investigation evidence,not a production test failure. No production test assertion was changed; prior189-test full-suite/R6/R10evidence remains applicable. No expensive full-suite/mutation repeat for notes/probes. Large temporary HTML is outside tracked deliverables; all complete candidate flagIDs preserved in CSV. No caching,selection limit,truncation,feature removal,new dependency or production optimization introduced.

Team decisions needed: select performance method(s)/order and broad Update/export latency targets; select E1/E2/E3(or explicit reasoned combination),neutral wording/saved scope/multiple-record display; choose interim duplicate/residual disclosure and source-question ownership while retaining data,with separately authorized R5 review. All require method and reason before coding. Native transport/final-live checks,repairs and final-report inclusion remain pending; R7 is not closed.

Final investigation check: second origin fetch still integration0/0 and R5shared tip3445596. New probes/JSON parse; complete candidate-flag CSV agrees with829/2,385broad counts; all saved-frame/row guards pass while prototype semantic failures remain explicitly false. Original notes remain an exact prefix; protected production/data/tests/cases/R6/R10/report diff empty and prepared SHA unchanged. git diff --check passed. Only new investigation artifacts and this append are staged; no production repair is authorized by this commit.


## Publication context for Kanishk's R7 checks

The following audit was performed on 86f1f43 and is now appended to the team branch after a27ab96. The existing teammate running-app checks, profiling, source investigations and unresolved repair options above are preserved byte for byte. Local AppTest timings below describe that measured environment and do not override other hardware/browser measurements. This publication supplies additional evidence; it does not mark R7 or the final report complete, integrate R5, authorize production repairs or deploy the app.

## R7 remaining-check audit — Kanishk, reviewed snapshot 86f1f43

### Scope, preserved evidence and remaining-gap inventory

The user asked to take the remaining R7 checks and then asked what else remains. Their subsequent message was clarified as a teammate's report, not a claim these checks had been independently rerun here. Fetched the specific `fix/module13-export-reference` branch and verified HEAD `86f1f435687ae42b2e45f00a2a7805b7fddad43e`. Created isolated `audit/r7-remaining-checks` checkout at `~/dso576/project-r7`. Read AGENTS.md, the earlier R7 gap inventory, source overview Watch out for, current app, evidence loader and export notes. Existing history/notes above are preserved; no app, data, test, report, screenshot or hosting source file was edited by this audit. Only this notes file is changed.

Earlier reported 189 full-suite passes remain teammate evidence. Fresh work targeted the missing repeated-use, real maximum selection/export, malformed evidence, data anomalies and downloaded-file consistency checks. It is neither a replacement 189-test run nor a claim of final-hosted verification. R5 lives separately on feature/mvp-change-requests at3445596; its exact-source workbook remains available locally. No branch integration or deployment was performed here.

### R7.1(a) Heavy everyday use — fresh stateful run

Ran an inline scratch AppTest driver, using the existing locked project environment, against the reviewed checkout. The 39 successful recorded actions covered fresh automatic defaults; Cuba Q3; Cuba all periods; Mexico500; Armenia200; Mexico200; every five provider ordering options in both directions; blank, literal `[` and nonexistent searches; contradictory numeric bounds and recovery; invalid weight-sum submission and recovery; community mode without relevance; ACS select/load/update; explicit empty-evidence load/update; return to cost mode; latest-four shortcut; both chart scales; the all-countries/all-periods/USD500 selection; complete export; and return to default Mexico.

No app exception occurred. Invalid analytical weights produced the explicit sum-to-one error and blocked export. Contradictory provider bounds produced `Provider minimum cannot exceed maximum`; clearing them restored rows. Provider-only changes kept the exact saved-result object, so they did not silently recalculate scores. The fresh default loaded without Update and was46matching/46eligible at4.485%. The maximum selection contained29,542matching records; its update took9.795s in this AppTest process. The complete HTML export took13.965s and contained18,440,719bytes,29,542provider rows and29,542unique IDs in the saved result's exact order. All six saved result frames remained identical after export. Return to defaults succeeded in0.595s and recovered46rows/4.485%.

These are local AppTest wall times, not live response times, concurrent-user capacity or a long-duration soak. Normal API/state interactions and large export were checked; no broad performance guarantee is implied. Two scratch setup attempts are retained: the initial server start lacked socket permission and was retried with approved local-only binding; the first AppTest driver used a caller-relative file path under /private/tmp and failed before launching the app. Correcting the scratch path to the absolute checkout app path enabled the completed run. Neither was an application defect.

### R7.1(b) Unusual selections and malformed evidence — fresh checks

- Empty destination/period lists correctly meant all available records; all42countries/all37periods/USD500 completed. Latest-four resolved2024Q4/2025Q1/2025Q3 while retaining the absent2025Q2 in the four-quarter calendar window.
- Literal special-character/no-match/blank searches caused no app exception. Saved results were retained during view-only changes. The current no-match message was observed and preserved in the scratch output; it did not substitute a zero analytical median.
- Invalid analytical weight sum blocked export and produced a corrective message. Fixing the weights and explicitly updating recovered. ACS remained pending before loading and before Update. Community mode with empty evidence preserved unavailable scores; cost mode recovered without inventing community ratings.
- Created six clearly synthetic CSVs under /private/tmp, outside the repo. Directly ran the same pandas CSV reader and `validate_relevance` used by the UI: rating99 rejected with `row 2 relevance_rating: expected finite 0–5, got '99'`; bad date `12/01/2026` rejected with the YYYY-MM-DD instruction; repeated MEX rows rejected with the duplicate-code message; invalid UTF-8 rejected with a decoding error; an unterminated quoted field rejected with ParserError. A correct header-only CSV was accepted with0rows, not fabricated scores. These five rejections plus one empty acceptance are parser/validator checks, not six browser-upload claims.
- Actual browser, local port8504: selected Upload CSV, uploaded `invalid-rating.csv`, saw its one-row preview marked not applied, then clicked Load community evidence. The app displayed the rating99 validation error and kept Update/export disabled; existing Mexico results remained labelled with their original saved settings. Changed to No community evidence and loaded the explicit empty source; the error cleared,0rows loaded, default46-row saved result remained and export became usable. The browser's `setChecked` helper did not toggle one radio; inspecting unchanged state and using a native click recovered. This was an automation action issue, not evidence of app-state failure.
- The upload transport/tool call was delayed. Its duration is not reported as application processing time. The eventual upload, validation rejection and recovery were actually observed. Out-of-range typed numeric frontend behavior, every malformed-file variant in the browser, and assistive-technology behavior are not all certified by this one browser upload.

### R7.1(c) Tiny groups — current evidence checked

Fresh targeted command, from prof-build-M2:

```text
env PYTHONDONTWRITEBYTECODE=1 MPLCONFIGDIR=/private/tmp/r5-matplotlib /Users/balamahalingam/dso576/project-dashboard/prof-build-M2/.venv/bin/python -m pytest -q -p no:cacheprovider tests/test_small_sample_cautions.py tests/test_export_consistency.py
..............                                                           [100%]
14 passed in 3.40s
```

These are14regression cases, distinct from39AppTest actions and the189-test historical full-suite report. The small-group tests cover0/1/5/6eligible quotes, pooled versus quarterly grouping, complete lists, zero-count explanations and readable warning placement. The export tests additionally protect caution propagation/summary precision, complete actual provider rows and published-value preservation. No existing assertions were edited.

Fresh data counts:1,554USD200corridor-quarter groups,108with1–5eligible quotes and39with1–3. The repeated-use run exercised real CubaQ3 with4matching/eligible quotes and all-quarter Cuba with149matching quotes (the earlier147figure is eligible costs, not total quotes). A quote-count threshold is a caution convention, not a statistical-reliability guarantee or company/customer count. Prior R2 logic/evidence supplies the user's chosen1–5threshold; it was not redesigned here.

### R7.1(d) Data problems — independently reproduced, no silent corrections

Prepared SHA-256 remains `fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`. Direct standard-library CSV audit found29,542rows/29,542IDs,37periods,42destinations, no blank destination codes and no conflicting destination names per code. There are29,520yes and22no disclosure flags. No2025Q2survey is present. The USD500 basket has544transparent missing costs; these must remain excluded from cost medians rather than filled with zero.

Ignoring ID (including all other prepared columns) found18duplicate-looking groups containing36records:18excess rows if one arbitrarily retained one per group. A **diagnostic only** deletion changes11historical USD200quarter medians:

| Corridor/quarter | Original eligible count | Diagnostic count | Original median (%) | Diagnostic median (%) |
|---|---:|---:|---:|---:|
| IND2016Q3 |20|19|3.15|3.06|
| JOR2016Q4 |7|6|8.81|8.86|
| PHL2016Q4 |39|38|4.80|4.49|
| LBN2018Q4 |15|14|7.50|7.785|
| LBN2019Q1 |13|12|8.26|8.755|
| LBN2019Q3 |15|14|9.25|8.265|
| LBN2019Q4 |15|14|9.25|8.265|
| LBN2020Q1 |15|14|8.35|7.815|
| LBN2020Q2 |12|11|8.64|7.28|
| ECU2020Q4 |21|20|4.00|3.75|
| MEX2021Q1 |26|25|3.905|3.95|

These are sensitivity calculations, not an authorized deduplication or proof the IDs are duplicate real-world services. None of these quarters is the default2025Q3 or Elena's selected2024Q4/2025Q1/2025Q3. This observation does not settle how all historical users should interpret the affected selections. Team disposition remains needed; do not call a fixable presentation issue an inherent limit without justification.

Diagnostic rate formula `100*(1-provider_rate/reference_rate)`, restricted to disclosed quotes with positive, known rates and a known published margin, differs by more than1percentage point in28USD200rows and0USD500rows. Smaller residuals are not counted by that criterion. The absolute difference between published total and (fee/recorded-basket*100 + published margin) exceeds0.05point in4USD200rows and2USD500rows. Negative published totals remain126/USD200 and191/USD500. The checks assume compatible units/quoting direction; an arithmetic residual alone does not establish which source field is wrong or justify replacing a published margin.

Original-source provenance gap narrowed: independently opened the **exact** untouched workbook with SHA-256 `f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`, matching app preparation metadata and R5. Spot-read seven original records:620163864,920163598,920163603,1220174030,928234770,1212255632,1212256148. Eritrea620163864 has published reference1/provider16.1/margin1%/total6%; Nepal928234770 has feeUSD193.22,total100.33%; ElSalvador1220174030 has feeUSD10 on200, margin0,total5.5%. They are present in the exact original source, not invented during cleaning. India920163598/920163603 are identical on the published fields exceptID in that source. Mexico's two checked rate/margin examples also match that exact source. This resolves the *file identity/spot-provenance* limitation of the teammate's different-checksum workbook comparison; it does not establish why the publisher rates/components disagree.

The overview's list-valued access categories, currency units, quote-versus-transaction weights, negative/zero costs, two baskets, missing quarter, source sampling/composition and modern-versus-legacy separation were reviewed.301/1,010latest-quarter rows have provider rate1; this is a diagnostic fact, not by itself an independently verified payout-currency label. Old/legacy rows were not stacked into this app. No publisher value, ID or source row was removed or repaired during this audit.

### R7.1(e) Consistency and actual downloaded HTML — fresh verification

In the actual browser created `remitright_briefing_20261202_221132_4e1835f4b41a.html` from the restored Mexico/Q3/200/Cost&disclosure session, clicked Download HTML briefing, and received the real saved file at the user's Downloads path. Read that file from disk and compared it byte for byte with the app-created file: identical,127,426bytes, SHA-256 `5a92f748a02f40d6ad28c5dbca6ad28f17f7524645ba3d8710f55fdd6baff7c7`.

Parsed the downloaded provider table:46body rows,46distinct service IDs, complete ID set equal to the raw prepared Mexico/Q3selection, Recipient payout method present, and the2-of46negative-cost warning included. This is an actual current-commit browser HTML save plus file-content comparison, not a generated file misrepresented as a download. It closes the local HTML-download gap left in the teammate export notes. It does **not** claim a fresh native-grid CSV save or a final-hosted download. The separate max-selection AppTest verified29,542rows in saved order and all six saved frames unchanged.

Fresh local state tests agreed with the known default46/46/0and4.485% baseline and recovered that state after the large selection. Existing report/README/video do not yet describe one finalized combined release. Current validation source still says127passing tests/old prepared-only verification and describes Elena's old git-show check, despite newer code; those document-versus-code mismatches require the final report update. R5 remains on another branch, so the final merged snapshot must rerun its checker. Historical screenshots are not new evidence of this reviewed deployment.

### R7 disposition and what remains

- **Checked locally:** all five R7 categories now have fresh evidence, in addition to earlier records. No new app exception or arithmetic regression was reproduced in these covered workflows. Invalid inputs were rejected with recovery. Do not describe this as a complete final-release certification.
- **Team decision needed:** how to retain/explain/flag duplicate-looking historical records and unresolved publisher-rate/component anomalies. Two methods remain available: retain published IDs/values with a nearby scope/sensitivity explanation, or investigate source identities/units and apply only supported documented corrections with regression checks. No method or team reason was invented here. Historical price sampling, unknown transaction/customer weights and inability to infer true undisclosed prices remain data limits; the correct treatment of a specific duplicate/rate residual is not proven solely by those limits.
- **Reporting:** transfer the accurate five-kind findings and fixes/limits into validation Part4; include current suite and existing R6 mutation evidence, fixed-bug links and removed-test inventory. This audit changes only notes, as AGENTS.md requires of checks. It does not silently mark R7.1 fully handed-in.
- **Release:** integrate86f1f43 and R5 into one final branch; then verify the hosted commit/code/data, replay key public workflows/downloads and refresh final-live screenshots. Actual screen-reader certification, a long-duration/concurrency soak and every browser/file/locale combination remain untested and are not claimed necessary completed deliverables.
- **Other required work confirmed by source inspection:** R3 named same-decision tool comparison, switching judgement and user-specific reasons for omitted features; update R10 case wording to match the implemented portable command; finish the response letter for R1–R10/O1–O9; new final-live decision video and final README/ZIP checks. R6/R9/R10 implementation exists in the reviewed branch; do not redo them merely because the PDF is stale.

### Fresh state-check output (actual per-action record)

```jsonl
{"check": "Fresh automatic defaults", "elapsed_seconds": 2.797, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Repeated selection CUB/['2025_3Q']/200", "elapsed_seconds": 0.617, "matching": 4, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Repeated selection CUB/all periods/200", "elapsed_seconds": 0.634, "matching": 149, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Repeated selection MEX/['2025_3Q']/500", "elapsed_seconds": 0.634, "matching": 46, "basket": 500, "export_disabled": false, "errors": []}
{"check": "Repeated selection ARM/['2025_3Q']/200", "elapsed_seconds": 0.844, "matching": 16, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Repeated selection MEX/['2025_3Q']/200", "elapsed_seconds": 0.625, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Most recent selected records/False", "elapsed_seconds": 0.414, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Most recent selected records/True", "elapsed_seconds": 0.5, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Total cost (%)/False", "elapsed_seconds": 1.078, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Total cost (%)/True", "elapsed_seconds": 0.467, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Transfer fee/False", "elapsed_seconds": 0.482, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Transfer fee/True", "elapsed_seconds": 0.413, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort FX margin (%)/False", "elapsed_seconds": 0.399, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort FX margin (%)/True", "elapsed_seconds": 0.396, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Provider/False", "elapsed_seconds": 0.399, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Provider sort Provider/True", "elapsed_seconds": 1.064, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "View search 'MoneyGram 2025 Q3'", "elapsed_seconds": 2.096, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "View search '['", "elapsed_seconds": 0.489, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "View search 'r7-no-such-provider-2026'", "elapsed_seconds": 0.548, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "View search '  '", "elapsed_seconds": 0.417, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Inverted provider bounds", "elapsed_seconds": 0.444, "matching": 46, "basket": 200, "export_disabled": false, "errors": ["Provider minimum cannot exceed maximum"]}
{"check": "Recover provider bounds", "elapsed_seconds": 0.432, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Invalid weight sum pending", "elapsed_seconds": 0.352, "matching": 46, "basket": 200, "export_disabled": true, "errors": []}
{"check": "Invalid weight sum submitted", "elapsed_seconds": 0.045, "matching": 46, "basket": 200, "export_disabled": true, "errors": ["Analysis could not be updated: Weights must be finite, nonnegative and sum to 1 within 1e-9. Correct the settings and click Update analysis to retry. Export is blocked."]}
{"check": "Recover weights", "elapsed_seconds": 0.683, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Community mode without documented relevance", "elapsed_seconds": 1.11, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "ACS source pending load", "elapsed_seconds": 0.55, "matching": 46, "basket": 200, "export_disabled": true, "errors": []}
{"check": "Load ACS evidence", "elapsed_seconds": 0.738, "matching": 46, "basket": 200, "export_disabled": true, "errors": []}
{"check": "Apply ACS evidence", "elapsed_seconds": 0.663, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Choose no community evidence", "elapsed_seconds": 0.364, "matching": 46, "basket": 200, "export_disabled": true, "errors": []}
{"check": "Load explicit empty evidence", "elapsed_seconds": 0.494, "matching": 46, "basket": 200, "export_disabled": true, "errors": []}
{"check": "Apply empty community evidence", "elapsed_seconds": 0.662, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Restore cost mode", "elapsed_seconds": 1.026, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Latest four calendar quarters shortcut", "elapsed_seconds": 0.622, "matching": 138, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Chart scale Focus on variation", "elapsed_seconds": 0.445, "matching": 138, "basket": 200, "export_disabled": false, "errors": []}
{"check": "Chart scale Start at zero", "elapsed_seconds": 0.43, "matching": 138, "basket": 200, "export_disabled": false, "errors": []}
{"check": "All destinations/all periods/USD500", "elapsed_seconds": 9.795, "matching": 29542, "basket": 500, "export_disabled": false, "errors": []}
{"check": "Create largest HTML briefing", "elapsed_seconds": 13.965, "matching": 29542, "basket": 500, "export_disabled": false, "errors": []}
{"check": "Return to defaults after largest export", "elapsed_seconds": 0.595, "matching": 46, "basket": 200, "export_disabled": false, "errors": []}
```

Scratch drivers/output and synthetic files are under /private/tmp/r7* and are not added to the team product. Generated app briefings are ignored runtime artifacts. Only hardening-notes.md is changed by this audit.

## Preserved R5 contribution notes (Kanishk, 3445596)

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

## R5 integration finalized — preserved merge, evidence and status (2026-12-02)

Resumed only the pending R5 integration, not the previously approved R7 application repairs. Confirmed HEAD e0ac14ac0617d1b921019619c7fa443deb2f77d7, MERGE_HEAD 34455962fc2230beee08af89244ee06cf0500d4c and no unresolved conflicts; fresh origin fetch showed integration0/0. Reviewed all16 staged contribution paths and retained Kanishk's original authorship through the merge parent. Earlier integration work, both complete notes sets and e0ac14a's newer R7 audit remain preserved. Existing app/data/tests/cases/R6/R10 and prior R7 artifacts are unchanged. No shared-branch update/deployment or new anomaly/performance behavior is included.

The completed pre-pause original-workbook run exited0 with23,935comparisons/0failures. It downloaded the pinned50,780,339-byte original at2026-12-02T22:36:05.106626UTC, SHA f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8; prepared SHA fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910. Original-data expectations use independent dictionary/Decimal calculations; app helpers supply observed values. Kept all four generated outputs byte-for-byte, relocating verification/r7/r5-integrated-run/ to verification/r5-output/integration-e0ac14a/. The earlier20,741-comparison MVP ledger, archive evidence and original Section3.9 remain unchanged/historical. Raw original data, scratch console logs and rendered images are excluded from the commit. README now distinguishes the two runs and links the integration evidence; a separate --output-dir command avoids overwriting historical evidence. Verifier --help and the declared existing openpyxl dependency/README setup were inspected; no dependency installation or expensive rerun was needed.

Keyed reconciliation retains every20,741original metric and identical independent answer/PASS state; exactly3,194additional checks are recipient-payout comparisons enabled by R1 (1,010each latest200/latest500/latest200ACS,138Mexico calendar-window,26Mexico2017Q1). There are236 common app-value string differences, all numeric and at most1e-14, below the existing1e-9tolerance. An initial byte-exact reconciliation assertion exposed these; keyed/numeric inspection explains the distinction without changing the verifier, source data or tolerance. Ledgers are not described as byte-identical. Detailed counts, difference ledger, provenance and hashes are retained in the new R5 evidence directory.

R5 evidence is **integrated and its covered comparisons freshly verified**, not certified complete for the13-group final inventory. Fresh-context reviewer findings remain explicit in the evidence index: stricter/common-profile and alternative-start sensitivities, the named paired-basket exception, provider/location breadth, conditional warning/search main-result coverage, and copy-specific download-date provenance. Zero failures is not complete coverage. The reader's fixed earlier retrieval-date fallback for arbitrary existing matching copies remains a caveat; this actual fresh download records its real retrieval date. The source anomaly questions remain unresolved; no competing R5 pipeline or source correction was implemented.

PDF conflict resolution mechanically preserves our current47pages and inserts the teammate's three unchanged R5 pages at46–48 before Part4. Final50pages rendered using pdftoppm -scale-to1000; visually inspected both full-document contact sheets and all inserted pages. All47original pages have identical rendered pixels, text, content streams and link annotations; prior Jiayi link/screenshot repairs remain intact. Source R5 supplement and appended Markdown are preserved, with no independent final-report rewrite. Poppler's missing Symbol/ArialUnicode display-font notices are recorded; same-host preservation checks and visual inspection passed, not a new font fix. A link-audit helper initially tried enumerating an inaccessible ancestor directory; restricted exact-case checking to the repository, then audited all scoped local Markdown/PDF references/anchors successfully. Final link and document preservation outputs are included with the integration evidence.

The [R5 integration evidence index and single consolidated remaining-work list](verification/r5-output/integration-e0ac14a/README.md) is the current handoff for R5 gaps, deferred approved R7 repairs/source questions and final release/report/live requirements. Both contributors' R7 checks retain original dates/commits/environments; no R7 check was rerun or relabelled as new. Existing R7 performance/anomaly method approvals remain valid but were not acted on in this finalize-only task. R5 full completion, R7 closure and final-live certification remain pending. No full app suite/mutation replay warranted: production app/tests/dependencies are unchanged;189passes remains prior evidence, not a new run.

Finalization checks: exact README frontend uv run python ../verification/check_original_workbook.py --help from prof-build-M2 exited0 without recalculation; final scoped audit passed84local Markdown/image/PDF targets/anchors with exact filename case. Repeat origin fetch still0/0 at e0ac14a. All original notes/output and50-page preservation checks passed; only R5 merge/docs/evidence are staged. Raw workbook remains ignored, scratch artifacts excluded. No R7 repairs or repeated R7 checks.

## R5 recorded-gap closure — 2026-12-02, integration base6019e2a

Read AGENTS.md, current notes and `verification/r5-output/integration-e0ac14a/README.md`;
initial origin fetch confirmed clean6019e2a, integration0/0. Preserve Kanishk's
original20,741-comparison work, the23,935 integration ledger, both contributors'
R7 records, all app changes and R6/R10 evidence. User authorized independent
original-source extensions and copy-date correction; no new production behavior.
The [gap-closure evidence index](verification/r5-output/closure-6019e2a/README.md)
contains exact commands, scope/method, all13 result-group mappings and provenance.

### Gap classification and disposition

| Original recorded gap | Type | Current disposition |
| --- | --- | --- |
| E2 strict11-field sensitivity, pair/unmatched counts/lists | Missing original-source supporting main-result checks | Covered against actual unchanged Elena case functions: basic43/strict31; IDs, pair/unmatched counts, medians and endpoint differences |
| E3 alternative starts | Missing original-source main-result checks | Covered: all37 Mexico quarters' counts/medians from case code, four starts and endpoint from actual DashboardSession quarter results |
| L2 Western Union exception | Missing original-source case assertion | Covered: originalID1212255507/provider and both actual saved basket values; case scheduleUSD34.60 versus53.60, delta−19 |
| I2 raw provider-name/location breadth | Missing original-source case analysis | Covered against existing composition script for AFG/CUB/BGD/GUY/ARM: names3/3/9/5/5, missing locations5/4/22/19/15, full name/count lists and cash counts |
| N1 negative warning and combined MoneyGram search | Conditional main-result evidence | Covered from original rows against actual warning/search helpers:2/46, minimum−2.44%, Walmart2World1212256148/Q3; exact negative IDs;3Mexico IDs and140all-history records in correct order |
| Existing-copy date fallback | Provenance metadata/instructions defect | Corrected: unknown unless matching explicit retrieval metadata; fresh downloads record actual UTC copy date, separate from historical retrieval and verification |
| ACS input | Supporting analysis with different original publisher | Existing independent saved official Census source-row/label checks retained, not incorrectly relabelled as World Bank verification; no remittance/member/need inference |
| Nepal, duplicate-looking services, material component residuals, raw reference-rate units | Broader R7 data-quality/source questions | Still recorded/open as appropriate. Not missing independent arithmetic of this13-group inventory; do not claim factual accuracy/erratum or silently alter observations |

Added `verification/r5_case_coverage.py` and a call from the existing
`check_original_workbook.py`; original workbook dictionaries/Decimal supply new
expectations. Existing application/case helpers supply only observed values.
No app helper calculates an independent expected value. Case-only profile,
composition and installment illustrations remain supporting analyses, not new
dashboard metrics. Original numeric profile amounts use semantic Decimal
normalization for200/200.0, preserving the prior checker's established remedy;
other matching rules unchanged, ambiguous keys rejected, no company aliases.
Raw/app values sit side-by-side in full and gap-only ledgers; no invented source
correction, rounding inputs, relaxed tolerance or copied app expectations.

### Actual commands/results and difference explanation

From `prof-build-M2`, existing locked Python3.14.7, UTF-8/no bytecode:

```text
.venv/Scripts/python.exe -B ../verification/check_original_workbook.py --output-dir ../verification/r5-output/closure-6019e2a/local
Numeric and state comparisons: 24146; failures: 0

.venv/Scripts/python.exe -B -m pytest -q --basetemp ../../r5-final-pytest-temp tests/test_r5_verification.py tests/test_r6_main_results.py tests/test_elena_zip_verification.py
25 passed in 7.66s

# Final staged code in fresh extracted tracked-file archive, no .git, PATH='':
<absolute locked Python> -B ../verification/check_original_workbook.py --download --output-dir <absolute closure-6019e2a/archive>
Numeric and state comparisons: 24149; failures: 0
exit0

.venv/Scripts/python.exe -B ../verification/r5-output/closure-6019e2a/reconcile.py
previous23935; final24149; added214; failures0; all previous independent answers identical
```

Local preliminary run contained211 new rows. Before the final archive run, added
two explicit profile endpoint-change assertions and the minimum-cost provider
label assertion; final214 added comparisons cover every recorded missing group.
All original23,935 metrics remain; none removed/weakened. All new counts, labels,
memberships and order agree exactly.51 new numeric representations differ, at
most3.0E-15, within the unchanged1e-9 absolute tolerance. Example strict Q1 median
original4.590000000000001 versus prepared-case4.5900000000000007; both display
4.590%. Start changes+0.185/−0.215/0/−0.135pp agree. No genuine calculation defect
was found in these newly covered results. This does not establish every
publisher observation's accuracy or row-equivalence for every retained field.

New13 focused tests protect date unknown/fresh/reuse behavior, identity metadata,
missing/mismatched source rejection, skewed independent median and cross-field
search ordering/non-cost-eligible evidence, plus numeric profile equivalence and
ambiguity rejection. Existing R6/R10 regressions included in25passes; no production
code/data/dependency or mutation target changed, so prior R6/R10 evidence remains
valid. No repeated mutation sweep/full app suite/R7 check warranted;189passes is
prior suite evidence, not newly run here. Initial default-temp pytest attempt had
10setup permission errors; workspace temp rerun10passed0.93s. No assertions
relaxed. First archive preparation needed command-scoped safe.directory for the
sandbox user; first source download hit sandbox network WinError10013 before
comparisons. Authorized identical-code network retry succeeded. Initial archive
byte-equality audit exposed configured CRLF checkout versus LF index; source
content matches after only newline normalization, hashes retained. These are
environment/evidence-check issues, not app defects.

### Provenance and archive reproducibility

Actual fresh copy `rpw_dataset_2011_2025_q3.xlsx`,50,780,339bytes, SHA-256
`f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8`, official URL
retained in source-provenance.json and linked evidence README.204,469 modern rows,
29,542USA uniqueIDs,37periods,42corridors; prepared fingerprint remains
`fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`.
Fresh copy retrieval2026-12-02T23:01:08.765912+00:00; verification began23:00:44.123223,
workbook reading completed23:01:53.962775UTC. Original hash checked before/after
read. Historical project retrieval2026-12-02T03:26:48+00:00 retains attribution to
the unchanged earlier provenance file, never assigned automatically to another
copy. Exact publisher release date remains explicitly unknown; release label,
workbook coverage and actual USA period list are separately recorded.

`r5_original_source.py` writes matching filename/size/hash/URL/timezone-aware
retrieval sidecars on download. Existing copy with absent/invalid/mismatched
metadata reports null/Unknown; never uses filesystem mtime. Each verification
gets fresh start/read timestamps. Legacy downloaded_at_utc now truthfully agrees
with copy_retrieved_at_utc, including null. Local unaccompanied input date was
unknown; archive fresh download supplies known actual-copy provenance.

Git archive of staged tree d55f0b80103f2ae182ff514f1199569abd670cdb included the
intended tracked source/data/cases and four new/changed code/test files, no .git,
no venv and no original workbook. Extracted checker downloaded the pinned file
itself; no untracked input was overlaid. Used the existing locked environment's
absolute Python for dependencies, with PATH empty to exclude Git. All four
archived runtime/test sources match final staged content after Git EOL conversion.
Later evidence/notes do not change runtime inputs. Archive manifest, actual full
output, source metadata, final ledger, focused gap ledger and reproducible keyed
reconciliation script are committed under `verification/r5-output/closure-6019e2a/`.
50MB downloads/archive, scratch logs/drivers and environment are excluded. README
documents `uv sync --locked`, the explicit `--download` prerequisite, pinned URL/
fingerprint, alternative supplied-copy handling and separate output directories.

### Combined current status and deferred wording

**No remaining technical R5 blocker for the current13 audited groups.** Zero
failures alone is not the reason: each original gap is mapped to actual independent
publisher-input calculations, observed app/case outputs and reproducible evidence.
Future final-video additions need their exact new selection/result inventory;
current evidence is not universal-query certification. Both contributors' R7
records and their original attribution remain untouched; broader source questions
and approved performance/anomaly repairs retain their existing single work list.
No R7 check/repair, shared-branch push or deployment performed.

**Report/response updates still pending:** reconcile validation Part3/§3.9 and R5
response with20,741historical MVP,23,935integration and24,149expanded checks; add
the new side-by-side sensitivities/exception/composition/warning-search evidence,
representation explanation, correct retrieval-date distinctions and ZIP command.
Retire obsolete technical-gap wording while retaining genuine R7 source limits.
R10 case2.1's obsolete Git/frozen-input wording remains its already-recorded report
task. Final-live code/data/results/download checks, final screenshots/video and
final-report inclusion remain separate dependencies, not claimed complete here.
No final report/PDF/screenshots changed.

Final scoped review:19paths contain only R5 scripts, the new regression file,
evidence and notes; app/data/dependency/case/R6/R10/R7/report/PDF paths unchanged.
Evidence references resolve and `git diff --cached --check` passes. Reconciliation
also ran from outside the app directory without Git/network, retaining23935+214
checks. Fresh authorized origin fetch confirmed0/0 at6019e2a, with no newer
integration commit to overwrite. Duplicate preliminary ledger/summary and raw
console output remain scratch only: all24,146 preliminary rows were checked
byte-for-text identical to rows in the final24,149 ledger, with this preservation
record in local/ledger-manifest.json. Commit only scoped evidence; no downloaded
workbook/environment/archive included.

## Approved R7 performance and data-caution repairs — 2026-12-02

Started clean at 24984e4 on integration/module13-team. Read AGENTS.md, current
notes, investigation-options.md and R5 closure evidence; fresh origin fetch
confirmed 0/0. The user explicitly approved the method and reason: numeric
large-grid transport because rendering dominates; isolated export controls to
avoid rendering unchanged saved results; an eligible published cost >100% caution;
and retention of published rows/values with specific duplicate/component
disclosures. No new product approach, source correction or reference-rate warning.

Parallel workers had non-overlapping ownership: performance changed the display
helper/new numeric-transport tests; cautions changed the new data-caution helper/
tests. They returned shared UI/export instructions without modifying shared
files/notes, committing, pushing or deploying. Main integrated sequentially and
owns these consolidated notes and commits. Their own attributed construction/test
records remain in verification/r7/performance-worker.md and cautions-worker.md.
Earlier R7 evidence and both contributors' notes remain untouched/historical.

Implementation commit **339998f54c4f5754d382958177bf83af4966b082**. The
[R7 repair evidence index](verification/r7/repairs-README.md) records detailed
rules, commands, actual output, measured limits and remaining questions.

### Changes and observed behavior

- Tables over 262,144 cells use full numeric DataFrames and supported column
  formatting; smaller tables retain the existing Styler. No row cap/truncation.
  Labels, units, raw numeric/date sorting, identifiers, full CSV payloads and
  accessible companions remain. Fixed formats preserve ordinary money/count/
  percentage precision; tiny-value columns use general notation to avoid false
  negative zero and long binary tails, sometimes omitting trailing zeros.
  Blank/dash numeric cells have explicit unavailable/undisclosed explanations;
  companions retain literal missing text. Original grid AX raw precision remains
  a framework limitation with the existing readable companion alternative.
- A no-argument Streamlit export fragment reads live widget state and hashes the
  selected evidence each invocation, then rechecks session.matches. Session export
  independently guards again. Pending/invalid selections clear/hide stale downloads.
  Initial automatic analysis and later explicit Update behavior are preserved.
- Saved-record diagnostics use the complete validated source and saved IDs, never
  provider search or pending selections. Preparation/identity/prices must match
  exactly; tests reject even a 1e-12 source mismatch. Cache holds only the report
  for the exact saved result/source/preparation; new results replace it. A report
  from another result is rejected. No calculation-result cache or formula change.
- Dashboard/notebook-session exports receive complete diagnostic context. Legacy
  direct snapshot exports still check >100% from saved providers and explicitly
  label retained-profile/component checks unassessed without their source. No
  invented hidden fields or false all-clear. The existing dashboard test double
  now forwards the optional report argument; no assertion was weakened.

| Caution/disclosure | Exact rule | Current examples |
| --- | --- | --- |
| Cost exceeds amount sent | Transparent known selected-basket published total cost strictly >100%; exactly 100 excluded; each basket independent | Nepal, 2023 Q2, Western Union, 928234770, USD 200: 100.33%, USD 200.66, one quote. Same selection USD 500 has no flag. Detector does not hardcode the ID |
| Identical retained profiles | All prepared fields except ID equal, including both baskets, notes, dates and derived fields; missing matches missing | All history: 36 records in 18 groups. India 2016 Q3 IDs 920163598/920163603 are one example. All records retained |
| Published/component discrepancy | Known disclosed USD fee/margin/total; recorded nominal USD amount equals selected basket; absolute published minus `(fee/nominal*100 + margin)` >0.05 percentage points | Four USD 200 and two USD 500 records, the same sets beyond the conditional nearest-cent envelopes .0125/.011pp. No additional current comparable rows were concealed |

Messages identify count and country/quarter scope; extreme-cost messages include
provider, ID, percentage and USD equivalent. Nearby app/HTML tables retain every
flagged record and associated accessible cautions. Accuracy is not independently
established; original quote/charges should be checked before citation. Matching
retained fields does not prove distinct sampling units or invalid duplicates.
The documented removal sensitivity changes some broad medians/scores, not every
selection. Conditional rounding assumes independent nearest 0.01 rounding in
each field's units; the publisher convention/cause remain unresolved. Nepal's
components agree despite its extreme cost, so it is not falsely marked a residual.
No deduplication, cap, replacement total, changed score, or invented correction.

### End-to-end timings and preservation

Same host/locked environment, 16 logical CPUs, Python 3.14.7, Streamlit 1.66.1,
pandas 3.0.6, matplotlib 3.11.2, Plotly 7.1.0, PyArrow 26.0.0. Frozen baseline
24984e4 versus final implementation. Exact workflow: defaults, explicitly load
No community evidence, all 42 countries/all 37 periods, USD 500, Cost & disclosure,
weights 2/3,1/3,0, blank provider search, most-recent order, companions closed,
zero-inclusive chart, 29,542 rows. First call/new session is not an OS-cache flush.

| Whole AppTest operation | Baseline seconds | Final seconds |
| --- | ---: | ---: |
| Cold/default startup | 3.454 | 12.078 |
| First broad Update | 12.549 | 8.847 |
| Warm broad Update | 12.245 | 9.020 |
| First broad export, full script in AppTest | 19.082 | 17.471 |
| Warm broad export, full script in AppTest | 19.924 | 17.896 |

AppTest reruns the complete script for fragment widgets; its figures do not
measure fragment isolation or client/network latency. Actual browser fragment
events separately measured 12.186/11.652 seconds for first/warm broad exports:
saved-render counter stayed 7 and no full-app/render event occurred. Nepal's
31-row export took 1.052 seconds, counter stayed 15. Server-function timings
exclude client/network; no unmeasured baseline browser speedup is claimed.

Cold timing varied (initial integration 5.525 seconds; final 12.078), so no startup
improvement is claimed or unsupported cause assigned. A justified paired fresh-
process follow-up after the suite measured 6.626 baseline versus 7.158 final;
main 3.507 versus 4.561 seconds, analysis .500 versus .537, new diagnostics .507
and an additional input-match guard. The 12-second reading was not reproduced;
this is a small noisy check, not proof of a universal latency bound. Large HTML
construction remains material; no latency target/soak/peak-memory certification.
The preliminary after-run is retained and labelled, with the final rerun justified
by warning placement/duplicate-message cleanup. Prior investigation timings are
historical and were not substituted as the fresh baseline.

Exact parity: all six broad result frames and full metadata, scores/rank order,
all 29,542 unique provider IDs/order, every prior exported provider cell/header/
missing label/payout/numeric, and both embedded chart hashes match the baseline.
Only new diagnostic text/tables are added. Prepared SHA-256 remains
fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910.
Raw snapshots, generated 19MB HTML, downloaded data and server scratch logs are
excluded from commits. Compact measurements/parity and reproducible probes are
under verification/r7/repairs-* and linked in the new index.

### Commands, checks and independent review

Commands use the existing locked environment, UTF-8/no bytecode, from the root
or prof-build-M2 as specified in the evidence index. Actual main commands:

```text
# Repository root; frozen baseline created by git archive 24984e4 and extraction:
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/benchmark_repairs.py --app-dir ../r7-repair-baseline/prof-build-M2 --output ../r7-repair-baseline-results.json --label baseline-24984e4
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/benchmark_repairs.py --app-dir prof-build-M2 --output ../r7-repair-final-results.json --label final-r7-repairs
prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_saved_cautions.py
7 saved/HTML cases passed; all six frames and complete provider membership/order unchanged.

# prof-build-M2:
.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-r7-integration-first2 tests/test_r7_data_cautions.py tests/test_r7_numeric_transport.py tests/test_dashboard.py tests/test_export_consistency.py
30 passed in 62.14s
.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-r7-saved tests/test_r7_saved_presentation.py
5 passed in 18.40s
.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-r7-final-suite
220 passed in 235.96s (0:03:55)
```

Full suite ran once after final app/test changes. Its 220 passes include existing
R5/R6/R10 regression coverage; no repeat of the 24,149 original-source comparisons,
deliberate-error sweeps, original-workbook investigations or earlier R7 workflows.
New focused export probes cover Nepal 200/500, Cuba, Brazil, Mexico, the India pair
and Dominican residual; all preserve saved frames/complete membership. Cuba keeps
4-quote pooled/quarterly cautions. Mexico keeps 2/46, -2.44% and search 3 versus
briefing 46. Normal Brazil has no new anomaly disclosure. Worker-specific test
construction corrections remain in their logs; main's initial command named a
nonexistent test file and ran no tests, then the corrected 30-test command passed.

Interactive local browser used the actual current app functions, wrapped only
by the timing probe. Observed automatic Mexico defaults; stale old saved results
and disabled export under pending controls; Nepal's complete 100.33%/USD200.66
warning and generated 31-row briefing; broad 29,542-row results and report details.
Visible grid showed 25.00/10.54/10.55/-0.01 without tails. Raw grid AX precision
remains; companion actual cell text includes 4.485 and 0.20973198. Keyboard Space
operated its checkbox; provider table has a caption and 18 `th scope=col` headers.
Observed rows 1–25 and final 29,526–29,542, page 1,182/1,182, with 17 final rows.
Did not manually inspect all pages; full-range/no-overlap, numeric sorting,
missing-last and tiny/negative-value properties are protected by refreshed tests.
Screenshots were viewed only in memory; none saved/overwritten. No screen reader.

Native CSV and HTML Download controls were clicked, but no fresh files were
observed in expected Downloads locations. No new physical-save success is claimed.
Generated HTML exists and was parsed/compared; full-precision Arrow/CSV-payload
tests and prior actual-file evidence remain. This file-capture/tool limitation
does not prove a download defect; final target-browser saving remains to verify.
Some browser locator waits expired while UI reruns completed; subsequent visible
state and trace confirmed completion, so those are not claimed app failures.

Fresh-context reviewer received only requirements, repository rules/diff and
actual evidence, without implementation chat or worker conclusions. Initial
code review and final evidence review found **no confirmed defect or overclaim**.
Reviewer did not edit files or rerun tests. Implementation is committed separately
from this consolidated evidence/notes record.

### Remaining technical limits versus release/report work

No confirmed functional blocker remains for these approved repairs. Broad HTML
still takes about 12 seconds in the measured browser/server workflow; startup
varies and an acceptance target has not been set. Optional grid companions remain
necessary for readable AX numbers; fresh physical file saves need the target
browser. These limits are recorded, not converted into fabricated fixes/passes.

Unresolved source questions: quote accuracy/notes; original pre-normalization
duplicate fields, sampling units/unretained distinctions and errata; included
charges/nominal conventions/rounding for residuals; raw reference-rate units and
comparability. They are unresolved questions, not proven errors or inherently
unfixable limits. R5 technical coverage for the current 13-group inventory remains
complete; these are not new original-source arithmetic gaps. No reference-rate
warning, source edit, R5 implementation or changed scoring formula.

Final-live code/data/results/download checks, historical screenshot refresh,
decision video, final validation/response-letter reconciliation (including R7,
R5 and R10 wording) remain deferred. R7 is not declared fully closed/handed in.
Only integration/module13-team may be pushed; no shared-branch merge/deployment.

Additional download-contract check: inspected installed Streamlit 1.66.1's
DataFrame frontend bundle. Numeric `getCellValue` returns raw cell data; the CSV
writer serializes that accessor, not formatted `displayData`, using UTF-8 with
BOM and CSV quoting. Exact snippets and bundle hash are in
verification/r7/repairs-download-contract.json. This supports the Arrow tests'
raw numeric/copy/CSV contract without claiming a physical save. No app/framework
source was patched. Final scoped diff checks pass; fresh origin still points to
24984e4 (our implementation is one commit ahead), so no teammate commit is
overwritten. Temporary browser tabs and both task-owned local servers were closed.

## Release candidate published; Streamlit owner access pending — 2026-12-02

The user's new release request explicitly authorizes merging into/pushing
feature/mvp-change-requests and configuring the existing deployment. This
supersedes the earlier integration-only/no-deployment restriction for this task.
The final validation report, response letter, PDFs, screenshots and video remain
the teammate's work; none was rewritten/generated here.

Read AGENTS.md/current notes first. Three parallel, non-overlapping readiness
checks: repository/ancestry audit; fresh-context independent app review; read-only
hosting inspection. Workers did not edit shared production/notes, commit, push or
deploy. Main owns release and the new [release evidence/handoff](verification/release/README.md).

### Repository, candidate and actual release

Initial clean integration HEAD and fetched origin were
57465d4a53038c5163b19d8eb3793c6b37fafac8. Remote release was
34455962fc2230beee08af89244ee06cf0500d4c, an ancestor: 23 ahead/0 behind and no
release-only/newer work to lose. Audit confirmed all intended R1/R2/R4/search/O4,
R5/R6/R9/accessibility/R10/export/R7 contributions and preserved evidence. Source
search/R1/R4 patches are equivalent where cherry-picked; R2 conflict integration
retains authored tests and behavior; export-reference is an actual ancestor.
Both notes sets/report content and archive exclusion remain preserved.

Fresh fetch immediately before release again showed the same refs and a clean
tree. Method/reason: fast-forward the release to the reviewed descendant so the
exact tested tree, every contribution and attribution remain without an invented
merge resolution. Created local tracking branch, ran `git merge --ff-only
57465d4a53038c5163b19d8eb3793c6b37fafac8`, verified exact HEAD and zero tree diff,
then normal-pushed only feature/mvp-change-requests. Actual remote advance:
**3445596→57465d4**, HEAD/origin0/0. No force push, reset, branch deletion or main
merge/update. Returned checkout to integration for scoped audit evidence so the
release remains the exact tested candidate.

Tested/published release SHA: **57465d4a53038c5163b19d8eb3793c6b37fafac8**.
Whole prof-build-M2 tree432fbf804a0d4a67be39eaa8966b936545f33bd5;
src cad3548851a3895b5fea9fcd28764982acff0f1c;
data ad364f56f51e4304b984c006e6f3d522fe756851;
tests6519f4d7417897b4c6cd263aa00eed8836bb89d4.
Prepared SHA remains fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910.
The fast-forward carried already reviewed report/images exactly; it did not
rewrite the teammate's documents. No app/calculation/data/test/dependency repair
was needed. Subsequent evidence commit is integration-only and changes no tested
content; do not infer a deployment from either Git push.

### Fresh local release verification

Python3.14.7; Streamlit1.66.1; pandas3.0.6; matplotlib3.11.2; Plotly7.1.0;
PyArrow26.0.0; openpyxl3.1.5, existing locked environment. From prof-build-M2,
UTF-8/no bytecode, workspace cache/temp directories:

```text
uv sync --locked --check --offline
Resolved 126 packages in3ms; checked118 in1.06s; would make no changes.

.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-release-final-candidate
220 passed in188.32s (0:03:08)
```

Full tracked suite ran once for this release on exact candidate57465d4. Full
output is verification/release/candidate-57465d4-tests.txt. Independent fresh-
context reviewer inspected actual candidate/release diff and raw repository
evidence without implementation chat/another reviewer's conclusions. Focused
command covered test_r7_saved_presentation, test_accessible_tables,
test_recipient_payout, test_small_sample_cautions, test_part4_provider_search_sort,
test_r7_data_cautions and test_r7_numeric_transport: **48passed59.60s**, no
confirmed app defects. Independently reproduced Cuba4/Brazil32/Nepal31 rows,
India2016Q3 two matching-profile records and Dominican2016Q4 residual disclosure.
These are local checks, not live verification. R5's24,149 comparisons and R6
mutations/R10 archive evidence remain valid; no expensive investigation replay.

### Precise deployment blocker; no inferred source/deployment success

Phase1 read-only hosting inspection, **before release push**, observed
https://share.streamlit.io/ as "Sign in · Streamlit", heading "Streamlit Community
Cloud", button "Continue to sign-in". The known public URL displayed "Zzzz" and
"This app has gone to sleep due to inactivity", with a wake button. No login,
wake, reboot or hosting settings change was performed in that phase. App source
configuration/logs/runtime/deployed SHA were not exposed. The suspected
feature/provider-evidence-search branch is **unconfirmed**; neither UI behavior
nor README proves the branch. Public state after push has not yet been verified.

Only deployment-dependent work is blocked: sign into the existing Streamlit
Community Cloud account with owner/collaborator access, then return control.
Do not paste credentials into chat. Main can then inspect/change the existing
app's repository edijiang0431/project, branch feature/mvp-change-requests,
entrypoint prof-build-M2/streamlit_app.py, runtime/dependencies and logs/SHA where
exposed. No second deployment is authorized without the user's further approval.
Desired settings are not recorded as observed settings. Deployed SHA remains
unknown; a pushed release is not proof of a successful deployment.

### Live/report handoff — all dependent checks remain pending

Known URL: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/ . Not yet certified
ready for final screenshots/video. After source/deployment verification, check
fresh public access, automatic defaults, saved/pending Update/export behavior,
Mexico/Q3/200 payout/2negative/−2.44% and MoneyGram search3, Cuba4-quote cautions,
Nepal100.33% and applicable duplicate/component disclosures, normal selection,
accessible sorting/pagination/unavailable values, and one broad latency workflow.
Save actual live CSV/HTML and compare settings, complete versus filtered IDs,
payouts/numerics/cautions to the tested/independent records. None is marked passed
from local evidence. File-capture limitations must not be relabelled app defects.

Report teammate owns final writing/captures/video. Handoff index lists exact
released SHA/local results/evidence paths, R5 historical versus current counts,
R6/R7/R9/R10 wording, stale Elena Git wording, historical screenshot status and
R3/optional-item documentation that must not be invented or overclaimed. Source
accuracy, sampling units, component charges/rounding and raw-rate questions remain
unresolved. No whole-team submission/feedback completion claim or Brightspace
submission. Next actionable dependency is owner sign-in, not another local test.

## Public live behavior comparison — 2026-12-02 (Pacific), release 57465d4

Read-only public browser check at https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/ . This newer observation supersedes the pending public-behavior checks above only where explicitly tested below. No code, deployment settings, owner configuration or credentials changed/accessed. These are live browser/DOM/accessibility-tree observations, not screen-reader testing. Exact deployed branch/SHA/runtime remains unknown; matching visible features and output do not establish deployment identity. Local app files compare unchanged between release 57465d4 and HEAD 1de41d6 (`git diff --exit-code 57465d4 HEAD -- prof-build-M2`, exit 0).

### Observed selections and expected versus actual behavior

- Fresh public session: default Mexico / 2025 Q3 / USD 200 appeared automatically without Update. Median 4.485%, 46 eligible/46 quotes, zero non-transparent exclusions. Negative-cost caution identifies two records, lowest -2.44%, Walmart2World service 1212256148. Recipient payout column present. Expected release behavior observed.
- Provider search `MoneyGram 2025 Q3`: three of 46 rows, service IDs 1212255417, 1212255489 and 1212255632; Cash/Cash/Bank account payout evidence. Creating HTML while this view-only search was active retained all 46 saved records, rather than truncating to three.
- Changing country/quarter or basket retained the prior saved values and caution, displayed the stale-result warning, disabled Create HTML and removed the old download. Separate Update applied the exact new selections and restored export availability. Dropdown fuzzy-selection intermediates were corrected and selected controls confirmed before certifying cases.
- Nepal / 2023 Q2 / USD 200: median 4.230%, 31 eligible/31 records. Above-nominal caution identifies Western Union service 928234770, 100.33% / USD 200.66, preserving published values and unresolved accuracy wording. Actual downloaded HTML has the same caution and one affected-record detail row. Nepal / same quarter / USD 500 after Update: median 2.940%, 30 eligible/31 records, no above-100% caution. Correct basket-specific behavior observed.
- Cuba / 2025 Q3 / USD 200: median 7.750%, four eligible/four records. Nearby ranking caution and quarterly list `Cuba: 2025 Q3 (4)` present in app and actual HTML. No fresh exhaustive synthetic 0/1/5/6 boundary run is claimed by this public check.
- India only / 2016 Q3 / USD 200: median 3.150%, 20/20; identical-profile caution and detail records 920163598/920163603 (MoneyGram, 3.25%) present. No deduplication/correction claimed.
- Dominican Republic / 2016 Q4 / USD 200: median 5.000%, 23/23; component discrepancy caution and readable semantic detail show service 1220163480, published 7.82%, components 5.32%, difference 2.5 pp, USD 5.00, conditional rounding bound 0.0125 pp. Unresolved publisher conventions/cause explicitly retained.
- Brazil / 2025 Q3 / USD 200: median 4.890%, 32/32; no negative-cost, above-100%, identical-profile or component-discrepancy caution observed. This is the checked normal case, not a claim about every selection.
- Mexico companion opened by keyboard Space: semantic Provider evidence caption and 18 scoped column headers; explicitly readable cells (including -2.44 and currency decimals). Pages of 25 and 21 records cover 46 distinct IDs without overlap. Sorting Total cost (%) across both pages is numeric ascending from -2.44 to 17.5, preserving 46 distinct row identities. Existing interactive table remains available. No actual screen reader used.
- Empty country and quarter selections / USD 500 / default cost-and-disclosure weights: saved all 42 countries, 37 observed quarters (2016 Q2–2025 Q3), 29,542 quotes / 28,976 eligible. Provider view reports all 29,542 records and explicit blank/dash = Unavailable (never zero), plus non-transparent explanation; companion reports bounded pages of 25 (1,182 pages). Duplicate caution 36 records/18 groups and component caution two records present; no above-100% caution. Completion observed, but no trustworthy end-to-end latency benchmark or broad HTML download performed here.
- Detailed provenance UI reports prepared SHA-256 fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910 and original-copy SHA-256 f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8. These are UI-reported fingerprints, not independently read hosted files. Existing course-reference fingerprint warning is not newly classified as a regression.

### Actual live HTML downloads and comparison

Files captured by browser download events into C:/Users/nr_pr/Downloads (UTC filenames fall on December 3; local observation date December 2). Read UTF-8 bytes and parsed with existing `verification/r7/verify_repair_outputs.py:Tables` via runpy. Compared provider IDs/order, each published total_cost_pct float and Recipient payout method with DashboardSession analyses of committed prepared data, using exact case settings/default COST_MODE weights/empty relevance. All assertions passed. This is release-output consistency, not a new independent R5 source verification.

| Live file | Bytes | SHA-256 | Verified complete rows |
|---|---:|---|---:|
| remitright_briefing_20261203_014134_a84411b981e8.html | 135734 | c96e6f62f160d40f747ac9c39ac09ab99197533d30c0c74cc2efd15ce1418b70 | Mexico 46, despite search showing 3 |
| remitright_briefing_20261203_014309_8e78a64c660d.html | 125770 | 09c5fea5eeb47504b5c624198c09dc24401b6325eaf49cd8105f69e861dac9a7 | Nepal 31; above-100% caution/detail |
| remitright_briefing_20261203_014538_65964bc3c4b8.html | 109097 | 0535b794ad12ad62807f07e440e236dc7cc33e9214ca5e32fbb6245a36c4812f | Cuba 4; ranking and quarterly cautions |

Comparison commands used `.venv/Scripts/python.exe -B` with `PYTHONUTF8=1`; load_preparation_metadata/load_data, DashboardSession.analyze and Tables parser; all comparison processes exit 0. No full suite, mutation experiment or original-workbook verification rerun was needed for this read-only public check.

### Missing versus uncertain

No missing release feature reproduced in the cases above. Native provider-grid `Download as CSV` was clicked with `waitForEvent('download', timeout=15000)` registered first; the event timed out. No new CSV found in Downloads (latest matching export predates this attempt), so this check does not confirm a saved CSV. This remains a verification/tool-or-download uncertainty, not proof the feature is broken. HTML downloads succeeded. Exact deployment source/SHA/runtime, exhaustive edge cases, long-duration performance, broad HTML latency and actual screen-reader behavior remain unverified. Historical screenshots/report/video are not refreshed by these observations. Known source accuracy, sampling-unit, component-convention and reference-rate questions remain open.

## Final submission documentation audit — December 4, 2026 (Pacific)

Isolated local docs/final-submission-7db worktree based on fetched7dbb343; original integration checkout and uncommitted December2 live notes preserved. No app/data/dependency/test/deployment edits, no restart/redeploy, no push/merge to a live branch. The authoritative supplied45page PDF differs from repository50page PDF. User confirmed matching editable source and runtime log unavailable and instructed separate proposed revisions; authoritative validation.pdf and original demo bytes are retained. Proposed-report-revisions.md/PDF contains exact insertion text, readable quarterly table, present (not invented historical) reasons, version qualification and two unedited current public screenshot panels. Original report not represented as corrected.

Fresh-context independent reviewers: A read all45report pages/sixrubric pages and sampled28video frames over4:44.47; B reconciled exact11points/nestedletters/O1–O9 with actual professor13page and peer48page feedback, authors/commits; C tested clean Git-free7dbb343 source extraction with isolated .venv. B's obsolete50page-report observations were not attributed to attached45page report. No authored response-letter draft found; new factual response-letter draft retains TODO optional decisions/unsupported historical rationale.

Fetched origin/feature/mvp-change-requests7dbb3432b7faeff3dd6fd1c89057fd39c1e3a491 adds22logging lines versus57465d4; calculation/data/dependency/tests unchanged. Exact deployed SHA remains REPORTED IN PDF, NOT independently verified (no runtime log available). Screenshot source baseline is earlier December2 public session; video visible features are consistent, not identity proof. Documentation remains local/uncommitted; no final submission SHA invented.

Fresh commands from clean extracted snapshot/prof-build-M2 (UV_CACHE_DIR writable workspace cache, PYTHONUTF8=1): uv sync --locked succeeds, Python3.14.7/118packages (populated cache, not empty-cache OS bootstrap). uv run streamlit run streamlit_app.py --server.address127.0.0.1 --browser.gatherUsageStats false --server.port8613 --server.headless true: healthok/HTTP200, server stopped. Plain uv run pytest -q:167passed/53fixture errors96.10s due Windows default temp WinError5. Unchanged code with uv run pytest -q --basetemp ../../pytest-temp:220passed91.30s. Not a confirmed app defect; exact environment qualifier in README.

Fresh R5 existing-workbook run24,149/0 and true --download run24,149/0. First sandbox download blocked socketWinError10013; network-authorized retry fetched50,780,339bytes at2026-12-04T17:06:37.674918+00:00, originalSHAf1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8, completion17:07:21Z. Historical retrieval date, actual current-copy retrieval and run timestamps kept separate; no source factual-accuracy claim. No Git or separately copied input required by fresh-download extraction. PreparedSHAfe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910. Elena relative and another-cwd absolute commands pass identically; Ana independent channel script gives29/4.010%,15/4.600%,2/4.730%, pooled4.485%,gap.590pp/USD1.18,excluded0; original-workbook ledger also agrees. The script's fixed live-MATCH text is not treated as new hosted observation.

Read-only public all42countries/2025Q3/USD200/defaultweights:1010eligible, Afghanistan8.875%/6 and Cuba4/Somalia5 cautions observed; current unedited header/caution frames saved separately. No fabricated screenshot composite or numeric edit. Audio not heard/transcribed: no claim of screen-reader testing or verified video narration. Historical R6 faults and earlier public exports reused with attribution, not relabeled fresh.

Created root README, response-letter.md/PDF, proposed-report-revisions.md/PDF, submission-audit.md/PDF, teammate-source-reconciliation.md, independent-rubric-review.txt, fresh-checks.txt, protection/link manifests and scoped submission-evidence. Root authoritative validation.pdf/demo.mp4 suppliedbytes retained. Existing validation.md is older historical source, explicitly not matching finalPDF. No fullcompliance/grade assertion. All generatedPDF pages rendered; contact sheets and affected fullpages inspected for clipping/tables/figures; original preserved. Eight new Markdown local links resolve; all60 suppliedPDF GitHub file targets resolve with exactcase at their namedrefs, linked commands-and-actual-test-results heading exists;114 originalPDF links inventoried, other external HTTPtargets not exhaustively fetched. Full final package Git-free extraction/protected-byte comparison recorded in package-verification.json.

Remaining consolidated blockers: recover/apply revisions to actual report source and rerender/updateletterpages; independently substantiate runtime7dbb343 or retain unverifiedstatus; address criterion3 single-varying-input rubric exposure honestly (no silent formula change); listen tovideo and reconcile explicitdecision/options/nextstep; approve team TODO optional dispositions and present-vs-historical rationale. Source accuracy/reference-rate units/duplicate samplingunits/component conventions remain unresolved, not silently corrected. Final report reconciliation and certification are not complete. Detailed checks and source tables in root submission-audit.md/fresh-checks.txt and submission-evidence/.

# Documentation continuation audit — December4,2026(Pacific)

This supersedes the earlier audit only on the named points. Original report/demo and all previous teammate/R5/R6/R7 evidence remain preserved. No required implementation was reopened for confirmation.

## Optional-letter reconciliation

Earlier draft had eight literal TODOs plus O5's untagged confirmation request. O3/O4/O5/O7 are completed from documented analytical scope, open CR-11/12/14 status and agreed negative-warning/reference-rate treatment. No historical rejection or future implementation promise is inferred from an open request. The working letter now has five explicit optional TODOs, for O1/O2/O6/O8/O9(encoding only). Proposed reasons in letter-decisions.md are labeled present proposals; no previous team rationale is invented. The final submission letter is not regenerated while these and revised-report pagination are pending.

## Combined-score check

Inspected the actual score formula/default weights, existing source ledger and fingerprint-checked prepared input. Existing R5 ledger directly verifies Mexico2017Q1's1/26 non-transparent share. Fresh read-only actual DashboardSession.analyze calls used periods['2025_3Q'],['2017_1Q'],['2021_1Q'],[]; destinations[] (all42),basket200,default_weights(COST_MODE),empty RELEVANCE frame. Independent csv/gzip counts verify each production share to absolute difference<1e-15 and actual scores equal2/3*cost_normalized+1/3*independent_share within1e-12. Cost-only diagnostic sort holds the reference/cost values fixed, sorts descending with the production country/code tie order and compares with actual saved combined order. No source/weight/UI mutation or export performed.

Actual command environment: PYTHONUTF8=1; existing project/prof-build-M2/.venv/Scripts/python.exe -B -, inline read-only Python in tool record. The first probe's output serialization used a nonexistent cost_observations attribute and exited with AttributeError. Source schema inspection identified the actual observations field; correcting this scratch-probe field name produced exit0 for allfour selections. This was a probe error, not an app calculation failure or weakened numerical assertion.

Results:2025Q3 all1010transparent/42corridors and combined=cost-only order;2017Q1 2/496flags (JAM1/13,MEX1/26), Jamaica7→6;2021Q1 5/620flags(CUB2/3,LBR3/12),Liberia36→19;allhistory22/29542flags across11corridors,12sharesincludingzero, some rank changes. These diagnostic ranks are prepared-data checks, not a new original-workbook verification or newly observed live ranking. They are not promoted into a new decision-driving case. Correct arithmetic with constant input does not remove criterion3's one-input-combined-score concern. Proposed report text uses the existing source-verified Mexico2017 example to bound the claim.

No full-suite, original-workbook or mutation rerun: no production calculations/dependencies/tests changed. Prior220-pass and24,149-source-check evidence remains attributed to its actual run, not this continuation.

## Video evidence update

User separately supplies earlier transcribed-narration/screen review identifying user/alternatives, chosen option3:49–3:57,nextaction4:03–4:11. Recorded as supplied review evidence, distinct from ReviewerA's independent28-frame visual review. Available tools were checked; no local audio-listening/transcription capability was established. Coordinator did not hear audio, upload the video externally, install a transcription model or alter demo bytes. Prior blanket implication of no decision-passage review evidence is superseded. Only a full-action-list R8.1(a) claim remains dependent on that review's complete coverage if it was not already done; no reconfirmation of the supplied timestamps or new video requested.

## Author assets and deployment identity

New single unedited public capture live-ranking-complete.jpg includes all required controls, Afghanistan's row, ranking headers and both Cuba/Somalia cautions. Normal session controls: fresh default session; clear Destinations; Update; confirm saved42countries/2025Q3/USD200/Cost&disclosure and1010quotes; scroll main and sidebar independently. No viewport override, CSS/DOM edits, image-number edits, deployment/auth/write controls, restart/redeploy or persistent configuration change. Original two partial frames retained as secondary history. Exact running SHA still not inferred from visible features.

owner-log-request.md identifies the existing literal runtime line, complete40hex SHA, public-app identity, timestamp/timezone, source/entrypoint context and later-deployment chronology needed. No new process should be started to create missing evidence. If absent, retain reported-not-independently-established status.

Original report remains45pages/hash8f2132bafc945b6923c162145ac84c483d6dfc283f5f2dfc0ccc490a4bb51698. Video8,738,172bytes/hash650f8347f95a9fad671514c8dacc7d5b3d5c5e318f8b4a865b174a6050f65179 unchanged. handoff-protection-check.json records actual comparison. Existing README/response-letter.pdf remain previous drafts; response-letter-working.md and root response-letter.md contain updated working wording. No final page references or submission certification invented.

Final sequence: author returns revised authoritativePDF; genuinely missing optional dispositions resolved; reconcile exactpages/numberedclauses; incorporate concise supported response wording and updated video attribution; retain internal audit/debug provenance here; regenerate README/letterPDF only then; render/link/hash-check finaldocs. No unresolved TODO or unsupported completion claim may be silently promoted into the final submission.


## Current scope decisions incorporated — December 4, 2026

Supersedes earlier pending-optional-decision remarks in this audit: the user has adopted O1 deferral of additional payment/rates/proceeds teaching; O2 deferral of payout-currency classification pending defensible mapping; O6 constant-component explanation and deferral of scenario/ceiling UI with typed-weight behavior unverified; O8 retention of the coverage limitation and deferral of the app notice; O9 verified UTF-8 instructions while the explicit-encoding repair remains unmade. These are current decisions, not historical team reasons. O3/O4/O5/O7 are not reopened. No optional decision remains pending.

Root response-letter.md is now concise working submission wording, with all11numbered required points/nested clauses and O1–O9, no unresolved decision TODOs, no inherited old final page numbers, and explicit final-page-pending locators. README includes the exact recorded Windows UTF-8 command, the corresponding POSIX setting without claiming a POSIX run, the unmade-repair limitation, current scope and latest-quarter score qualification. Internal debug/provenance history stays in this audit and existing raw records. The letter PDF is intentionally not finalized/regenerated before the revised authoritative report arrives; README marks the previous PDF draft accordingly.

Latest-quarter arithmetic is correct but disclosure is zero across42corridors/1010quotes, so combined order adds no second signal. Existing diagnostic prepared-data checks in2017Q1/2021Q1 show disclosure varies and affects ranks; they are not new original-workbook verification or evidence eliminating the rubric risk. Original-source corroboration of Mexico2017Q1’s1/26share remains separately attributed. No formula, data, weights or defaults changed.

No full suite, workbook download or mutation replay repeated for these documentation-only edits. Prior220pass/24149comparison records are reused with their actual scope. The user-supplied video review remains distinct from independent frame inspection; the original demo bytes and authoritative original45-page report remain unchanged. Exact runtime evidence and any blanket all-narrated-actions claim remain subject to the already-recorded qualifications; no completed required fix is reopened.


# Final editable documentation reconciliation — December 4, 2026 (Pacific)

This entry supersedes previous pending-report/pagination and optional-decision remarks only. All earlier attribution, technical checks and qualifications remain historical records. The user explicitly authorized rebuilding the supplied authoritative report when its matching source could not be found; no older repository prose was substituted.

## Authoritative source, reconstruction and approved revisions

The supplied validation (1).pdf has 45 pages, 1,306,298 bytes and SHA-256 8f2132bafc945b6923c162145ac84c483d6dfc283f5f2dfc0ccc490a4bb51698. Relevant fetched branches/history and workspace searches did not identify its matching editable source. A byte-identical reference is preserved outside the submission root in the workspace work/reference/validation-authoritative-45-pages.pdf. Root validation.md was reconstructed from its actual spans, tables, eight embedded screenshots and 114 hyperlink annotations. Before revisions, page-by-page comparison found zero missing/extra body-text tokens; a 45-page baseline render also matched every original page's body-text tokens and retained every original URI target. Baseline Markdown, citation inventory and comparison records are in documentation/reconstruction/.

Approved revisions add present reasons for defaults/weights and the inclusive 1–5 caution threshold (not invented retrospective research or statistical validation); qualify the channel-gap inference; give the IFAD persona a concrete scenario next action; add complete, unedited ranking/quarterly-value captures; and distinguish source snapshot, reported deployed SHA and independently established identity. Correct score arithmetic with latest-quarter D=0 is separated from the single-varying-input rubric exposure; existing earlier-period disclosure diagnostics and original-source Mexico evidence are accurately bounded. No documentation explanation is claimed to guarantee compliance. Optional O1/O2/O6/O8/O9 decisions are current, with no remaining scope-decision TODO; O3/O4/O5/O7 were not reopened. Typed-weight behavior remains unverified and encoding repair remains unmade. The user-supplied video-review timestamps are separately attributed, not a new audio review. Original recording bytes are retained.

Reconstruction preserves case sections, attribution, evidence/citations and correct figures. Original screenshot assets remain preserved even when replaced in the final layout. One soft-wrapped Decimal score was joined as 0.2097319802237835024720270622, independently corroborated by the existing R5 ledger; this restores presentation, not a calculation. Original source-page markers and the revision log identify intentional changes. Continued code flows across source-page 14/15 rather than generating an almost-empty page.

## Final files and actual document checks

Root validation.md/validation.pdf, README.md and response-letter.md/response-letter.pdf are the final editable/rendered documentation. Supporting documentation/build_documents.py and reconcile_report_pages.py reproduce the build without importing app calculations or invoking Git/deployment. Documentation tooling is isolated from application dependencies. No final ZIP was built. Previous local draft/audit artifacts were preserved outside the submission root in workspace work/preserved-documentation-drafts/; their manifest records the filenames. Existing source-checkout work, including its uncommitted notes, was not reset or discarded.

Actual final commands from the documentation-worktree root (CPython 3.14.7, PYTHONUTF8=1, isolated document-tool PYTHONPATH):

```text
python -B documentation/build_documents.py --root . --validation-only
python -B documentation/reconcile_report_pages.py --root .
python -B documentation/build_documents.py --root . --letter-only
python -B documentation/check_documents.py --root .
```

Results: built 48-page report and 6-page letter; reconciled 20 locators; 45 local Markdown links resolve with exact filename case; all 11 required headings and O1–O9 are present in order; no unresolved TODO/draft placeholders in the three root Markdown documents. Both PDFs' rendered body alphanumeric characters exactly match their Markdown, numbering is correct and no horizontal text overflow was found. All original citation targets remain (123 final URI annotations after reflow). All 20 actual letter PDF relative-file links point to validation.pdf at the page specified by the corresponding Markdown locator and resolve within 48 pages. Local PDF-viewer security policy may still require allowing sibling-file links; files must stay together. External citation availability is not universally re-fetched by these local checks.

Every report page and all six letter pages were rendered and visually inspected, using page contacts plus individual critical pages for tables/code/images. Final repository re-render raster hashes match the reviewed copies on all 48/48 and 6/6 pages. The new quarterly image visibly retains the unavailable 2025 Q2 row, correct counts/costs and selections; the ranking image includes headers, applied settings and the first row/cautions. Existing screenshots/video remain historical capture evidence, not proof of the current running SHA. Initial QA used a portrait-only footer region and failed on landscape page 8; widening the read-only footer inspection to the bottom strip verified its existing visible page number. No content/assertion was weakened to hide a document defect.

No expensive application suite, source workbook verification or R6 mutation was repeated for document-only work. Prior 220-test and 24,149-comparison records remain attributed to their actual earlier runs, environment and scope. The supplied report's distinct historical timings are not represented as newly reproduced. The recorded 828-field CSV/HTML comparison is retained as supplied-report evidence; the exact named raw artifact pair was not located during this audit and has not been independently reopened here.

## Protection and publication decision

documentation/protected-artifacts.json records unchanged Git content for all tracked application, cases and verification files against 7dbb3432b7faeff3dd6fd1c89057fd39c1e3a491. Existing Windows CRLF checkout normalization is accounted for in Git-blob comparisons; application working bytes also match the pre-task SHA-256 record. All are unchanged; no production code, data, dependency, test or deployment setting was edited. Root demo.mp4 is the unchanged supplied recording, 8,738,172 bytes, SHA-256 650f8347f95a9fad671514c8dacc7d5b3d5c5e318f8b4a865b174a6050f65179. Adding that same supplied artifact to this documentation branch does not edit or re-encode it. No restart/redeploy or push/merge to a deployed branch was performed.

Read-only publication checks: documentation branch docs/final-submission-7db has no remote head; GitHub deployment API returns 0 records and Actions API returns 0 workflows; no custom hooks path or active non-sample hook was found. These do not reveal external Streamlit Cloud branch mapping. Safe publication is therefore not established and no push is authorized under the user's conditional safeguard. Finish with a local documentation commit only. Before any later push, obtain existing owner-visible repository/branch/entrypoint configuration showing this branch is not watched, without changing settings or restarting. This is distinct from verifying runtime SHA. documentation/push-safety.json records the specific uncertainty.

## Consolidated remaining evidence qualifications

- Exact deployed SHA needs the already-existing attributable Streamlit startup log: literal complete 40-hex running-commit line, app identity/URL, timestamp/timezone, repository/branch/entrypoint context, and enough subsequent log chronology to establish whether any later deployment superseded it. A source link/feature match is insufficient; do not create evidence by restarting/redeploying. Until available, 7dbb343 is reported in the supplied PDF, not independently established as running.
- Latest-quarter combined-score disclosure is constant, leaving the rubric concern despite correct arithmetic and verified variation elsewhere. No formula/weight change is hidden in this report.
- Complete narration-to-screen action coverage was not independently audio-reviewed; the supplied option/next-step review and independent frame inspection remain distinct. No video alteration is needed or performed here.
- Typed out-of-range weight behavior is unverified; explicit encoding repair is unmade; absent exact historical CSV/HTML raw pair limits reinspection of that reported comparison. Unresolved publisher rate meanings, retained-profile sampling units and component-rounding conventions remain source limitations, not fabricated corrections.
- Final deployment owner evidence and safe documentation-branch publication remain pending. No application fix, new optional feature, final ZIP, merge or deployment is included in this task.

Additional read-only citation audit: all 43 distinct GitHub repository file targets in the authoritative citation inventory resolve at their stated revisions (the feature/mvp-change-requests URL is explicitly mutable). The sole Markdown fragment matches the historical Commands and actual test results heading. This checks repository existence/anchor spelling, not arbitrary external web availability or deployed identity; see documentation/repository-citation-checks.json.

Final staged-diff review: only the named root documents, unchanged supplied video and supporting documentation/figure files are staged. The copied network stdout evidence has its trailing empty terminal line normalized; original raw output is preserved in the prior audit outside the submission tree. No evidence value changed. git diff --cached --check is rerun after this whitespace-only cleanup.


# Authorized test-only encoding repair and Markdown follow-up — December4,2026(Pacific)

Read AGENTS/currentnotes at clean00b1206; preserved original integration checkout/uncommittednotes. Applied exactly five UTF-8 read arguments in three audit-identified test files. AST comparison confirms all assertions/expected values/remaining syntax unchanged. Local test commit5c4543bdc11cc80377c315db71f5f327d80c5905 identifies the exact executable candidate; no push.

Fresh clean Git-free tar export, no submissionZIP/projectinputs borrowed. uv sync --locked created its own.venv:CPython3.14.7,118installed from existingpackagecache. Actual scopedtestresults:cp1252default5passed13.75s;UTF8mode5passed11.34s. Fullsuite ran once afterrepair:220passed92.36s usingREADMEuvcommand/dedicatedtemp. Commands/environment/actualstdout in documentation/evidence/encoding-repair/. Both case commands passed; Elena othercwdstdout matched after correcting scratchlog newline normalization (not result/calculationdifference). Localheadlessserverhealth200/ok,HTTP200,and actualbrowserdefault4.485%/46/existingnegativecaution verified; onlyownedlocalPIDtree stopped. No publicapp access/restart/deploy.

README/validation/letterMarkdown describe repair accurately and keep old220/91.30 and24149sourcecomparisonrecords historical. No new originalworkbookrun or R6mutation replay:sourcecalculations,data,cases,verificationhelpers and calculationassertions unchanged. Reference-rate/score risks unchanged. Updated explicitPDFpendingnotices; both existingPDFhashes preserved, no regeneration/page-reconciliation run. Their oldparity/page records remain historical; regenerateandvisuallycheckbothafterMarkdownfinal. NOTsubmissionready.

Exactmissing828artifactnames now introduced as suppliedhistoricalassertions ratherthan currentproof; otheractualexportrecords/sourceledgers supporttheir ownscope. ExistinghostedruntimeSHAlog notavailable in scopedcommittedevidence; runtime7dbbaseline unchanged whiletestsareseparatelyrepaired. Independentaudio review unavailableforall0:00–4:44.47; suppliedkeypassagereview credited, fullnarratedactionlog especially0:22–3:49,3:57–4:03,4:11–4:44.47stillunverified, notdefectivebyinference. See documentation/PDF-HANDOFF.md for consolidatedremainingrequirements/evidence/gradingrisks.

Final candidate self-containment check: an index-only clean tar export contained no Git metadata or borrowed project files. All20required document/build/input/checker paths present;48local Markdown links resolve with exactcase. RootREADME fenced commands equal those executed from test commit5c4543b. Executable prof-build-M2 tree eba9beb499ef0f4ecb0135579205c3c1293c14d8 is identical between tested code and documentation follow-up; cases/verification also unchanged. Only the three authorized tests differ from7dbsourcebaseline. Both PDFhashes, demo and preparedinputfingerprint match protectedvalues. See documentation/evidence/encoding-repair/self-contained-checks.json. No final-PDF/source-parity claim: generation/visualinspection explicitly deferred. This final note/manifest addition changes only internal records; expensive suite not repeated.


# Final evidence review / Markdown content freeze — December 4, 2026 (Pacific)

Started clean at6dbfcb72f444400e5010c67095105c704f483745 ondocs/final-submission-7db; readAGENTS/currentnotes. No application/test/dependency/data/demo/PDF change. No fullsuite/sourcecheck rerun, restart/deploy, merge,push or ZIP. Encoding evidence remains fiveUTF8reads/threefiles; cp1252fivepass13.75s/UTF8fivepass11.34s/full220pass92.36s at5c4543b; executabletreeunchanged. R6/R10/sourceverification evidence retained.

Read existingGit history release record1de41d6:verification/release/status.json:desiredbranchfeature/mvp-change-requests,observedhostingconfiguration/deployedSHAnull,ownerauthblocked. Do not substitute desiredbranch/branchtip/loggingcode for currentwatchedbranch/runningSHA. Scopedcommitted/localrecord searches found no attributable newerhostlog/configcapture. Ownerneeds currentread-onlyappURL/repo/actualbranch/entrypoint/timestampcapture plusexistingliteral40hexruntimecommitline/startupcontext/laterdeploymentchronology. No restart/redeploy/cacheclear to create evidence. Detailedrequirements in documentation/evidence/final-review/deployment-evidence.json.

Audioinput/transcription unavailable in enabledtools/existingenvironment; no packages/models installed. Reinspectedfour existingcontact sheets/28savedframesat5+10nseconds(n0..27),attributedtooriginalunchangeddemo. Checklist distinguishes actualsampledUI/numbers/limits and suppliednarrationreview(user/options0:00–0:22,answer3:49–3:57,next4:03–4:11). Noindependenthearingatanytimestamp,continuousactionalignment notcertified; unsampledstart0–5s,end275–284.47s andbetweenstills. Noentire-video failureinferred. Video-checklist/provenance record is compact,explicit andself-contained withoriginaldemo.

Exactmissingpair filenames searched inexistingtrackedhistory(99reachablelocalcommits) andtargetedhidden/no-ignorefilename searches ofDownloads/currentworkspace/dso576project-dashboard. No pairfound; oneunrelatedpytest_cachedirectory denied,dependency/Gitmetadatatreesexcluded;noentiredisk/allremotesclaim. OnlyclaimenteredreconstructedMarkdownhistory00b1206/6dbfcb7,notphysicalpair. Removedits828pairwiseequalityclaimfromsubmissionevidentiarytext; preservedexactprovenance internally. Separatelysupported46×18CSV-versus-saved828cells,3-rowMoneyGram54cells,andMexico46/Nepal31/Cuba4HTMLrecords/order/payouts/cautionsretained. Freshreadofallfivephysicalhashesmatchedprioraudit;notanewdownload/comparison/sourcecheck. SuccessfulUTF8exports arenotcalledbroken.

ReconciledsubmissionMarkdown: stablelogicalsections onall11requiredpointresponses;20numericpagelocators remainforautomaticreconciliation afterlayout. Removedvisibleworkingdraft/buildinstructionsfromreport/letter body sofuturePDFwon'tcallitselfa draft; procedure/status retained internally andREADMEaccuratelysayscurrentPDFsarestale. O1–O9currentdispositions unchanged exceptpreviouslyauthorizedO9repairalreadycomplete;scoreriskstillclear. ContentreadyfornextPDFbuild withstatedlimits,notfullcomplianceorsubmissionready. BothPDFsdeliberatelyunchanged: rebuildreport,reconcile20references,buildletter,visuallyinspecteverypage/links/figures/numberingonceMarkdownfinal.

Final content check:11requiredpoints/14letteredparts/9optionalresponses present;11stablelogicalsectionlocators and20numericlocatorcomments retained. Fixedtwodraftlocatortyposduringreviewbeforecommit;allnumberedsectionsnowexist.55localMarkdownlinks resolvewithexactfilenamecase. NoTODO/visibleworkingdraftstubs oroldmissingpairfilenames remaininthreerootsubmissionMarkdownfiles. BothPDFs/demoandallruntime/tests/cases/verificationfiles unchangedfrom6dbfcb7. Freshcp1252/UTF8/fulltestoutputs onlyread/reused,notrerun. documentation/evidence/final-review/content-checks.json recordsactualresults. NoPDFgeneration/parityclaim:pagebuild/reconciliation/visualinspectionremainthenextdocumenttask.


# Supplied deployment evidence / final document build — December4,2026(Pacific)

Started clean14961d1a0ea4419f74a9f4672f4031b342234f93. Inspected original240-lineStreamlitlog andownerconfigurationPNG directly. Preservedbyte-identicaloriginalsunder documentation/evidence/deployment-2026-12-04/. No credential/unrelatedsecret found. LogheaderidentifiesREADMEpublicapp/UTC;startup2026-12-04 05:32:50UTC (=December3 21:32:50PST),repositoryproject/branchfeature/mvp-change-requests/entrypointprof-build-M2/streamlit_app.py. Line210 printsfull7dbb343SHA,untimestampedafter05:33:08.564UTCserverstart/before17:54:09.412UTCwarning. No laterstartup/pull/alternateSHA/deploymentsupplied. Exportfilenametime19:36:45.424Z ismetadata,notruntimeevent/continuouscoverage. Screenshotcorroboratesowner/repo/branch/entrypointbutisundated/lacksURL. Recordedruntime/sourceidentitynowattributablysupported;noafter-export/perpetualstateclaim. Earlierunavailableassessments retainedashistory/supersededincurrentdocs.

Comparedsubmissionruntime/data/dependency/case/verifierGitcontentto recorded7dbb343:onlythreeauthorizedtestfilesdifferbyfiveUTF8readarguments. Rootrequirements/profuvlock/pyproject/prepareddata/ACSinputs unchanged. Logselectedprofuvlockviauvsync;exacthostPythonpatchnotprovenby3.14stackpaths. Originaldemounchanged. No applicationtest/sourceverification rerun,liveinteraction,restart/redeploy/settingschange,merge,pushorZIP. NewdocQAfilelinkhandling supportsTXT/PNGevidencewithoutweakeningPDFpagechecks. Finalrender/page/visual/parityresults follow afterbuild.


## Final build results

Report50pages/letter7pages. GeneratedfromupdatedrootMarkdown;reconciledall20numericlocators. All57finalpagesrendered/visuallychecked;report46/49reinspectedafterlastwordingpolish,remainingreportpixelsidenticaltoreviewedrender;all7letterpagesrechecked. Bodyalphanumericsequence(notjustcounts) matchesMarkdowninorder;QAalsofoundsequentialnumbering/nohorizontaloverflow,alloriginalURI targetsretained,62localMDlinksexactcase/existing,all20actualletterPDFreportdestinationscorrect. Required11/lettered14/optional9present,noTODO/staledraft/deploymentunknownstubinsubmissiondocs. Fullpagecheckscoveredcode/table/quarter/ranking/casefigures. PDFsarecurrent;priorpendingrecordslabelledhistorical.

No protectedruntime/test/data/dependency/demo/screenshotassetdifferencefrom14961d1. Sourcecomparisonagainstrecorded7dbstillonlythreepriorauthorizedtestreadfiles;118hostinstallversionentriesmatchlockaftercorrectinginterleavedtimestamp/whitespaceparser,notarealdependencymismatch. Bothoriginalattachmentsbyte-identical;PNG940x292/noembeddedmetadata;no credentialredactionneeded. Builddetails/sourcePDFhashes/pagerasterhashes in documentation/final-build-verification.json. Noappsuite/originalsourcecheck/mutationrerun. Remainingaudioactioncoverage/scorerisk/sourceconventionsexplicit;recordeddeployidentitynowresolvedwithtimingbounds,notperpetualstate. No publicinteraction/restart/redeploy/settingschange/merge/push/ZIP.


Final staged review:originalrawloghas7providertrailing-whitespacelines,preservedbyte-identicallyby scoped-textattribute. Fullgitdiffcheckreportsjustthoseoriginalinputlines; authored-documentformatcheckexcludesthatimmutableinputandpasses. No rawlogcleanupchangeditsfingerprint. StagedMarkdowncanonicaltext andPDFbinarybytes arecomparedwithbuiltworkingfilesbeforecommit;noPDF/sourcechangeafterfinalQA.


# Authorized local presentation remedies — December 4, 2026 (Pacific)

Baseline e3592d7eb10361d2e4456db2c66dfb3ccd88e953 remains preserved on docs/final-submission-7db. Created isolated local/presentation-remedies-e359. User authorized local code/tests/editable docs/evidence and local commit only, not live deployment, push, merge, PDF regeneration, original video modification or ZIP. Original integration checkout and its pre-existing notes remain untouched.

## Scope, implementation and attribution

Parallel score worker implemented the narrow saved Cost & disclosure publication predicate and shared summary/technical/HTML output policy; semantic worker reused existing semantic markup, raw-value sorting and paging as the standard shared table and added explicit complete current-view CSV. Coordinator owns shared streamlit_app.py integration. Five presentation runtime files changed; calculations/contracts/source/workflow/data/inputs/dependencies remain unchanged. Configured mode/weights and internal scores/order remain preserved. The rule does not use rank agreement or apply silently to other modes/nonzero constant disclosure/missing applicable components. Zero cost/disclosure weights and singleton conditions have explicit tests. Other composite states and weight validity remain bounded, not universally certified.

No numeric grid alternate is emitted for affected tables. Sorting uses raw numeric/date values, stable ties and missing last; saved/view order is the default. All rows remain accessible through 25-row pages. CSV downloads include all current-view pages in selected raw sort order, retain precision/UTF-8 BOM/IDs and clearly label raw disclosure shares as 0-to-1. Provider search scopes CSV only; complete HTML retains every saved provider record. Native grid header sorting/fullscreen/column menus are replaced, not misrepresented as preserved.

## Actual verification and correction

Worker scoped results: score 38 passed in 11.58s; semantic 37 passed in 21.04s before final CSV-button test; final six CSV tests passed in 3.88s. Coordinator saved-policy/export integration: six passed in 8.38s. These summaries retain worker attribution; no fabricated raw worker logs.

First full suite: 246 passed, one failed in 84.89s. Existing small-sample regression detected grouped quarterly cautions repeated four times because semantic tables are now standard. Production presentation fixed to retain one complete grouped warning by the chart, separate zero-quote information, and an explicit association from all quarterly tables. The original test_small_sample_cautions.py is unchanged. A scratch cwd error prevented the first attempted edit; the subsequent scoped failure was still unchanged code. Applied fix exposed an old optional-companion expectation of zero IDs in warnings; migrated it to required separate info and strengthened single-warning/no-zero-warning/association checks. Focused final correction: 20 passed in 5.92s. Final correct-code full suite: **247 passed in 87.33s**. The second full run was justified by that actual code correction. Exact coordinator outputs are retained under documentation/evidence/presentation-remedies/.

Six baseline/candidate selections compare all six exact SCHEMA frame digests (values/index/order/dtypes/columns) and full internal-score reprs against a disposable Git-free e3592d7 export: exact matches. Prepared SHA256 remains fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910. No source R5 or numerical R6 mutation rerun: numerical source/functions/inputs are unchanged. Final tested-code-blobs binds source/tests to the eventual local commit.

CUA actual local app checks: startup 4.485%/46 without Update; raw AX cells0.59/1.18/-2.44; semantic captions/scoped headers, no stDataFrame grids; keyboard numeric sort first IDs1212256148,1212255473,1212255598,1212255224,1212255897; 25+21 pages,46 unique/no overlap; MoneyGram2025Q3 search3/46; stale USD500 kept savedUSD200 and blocked briefing/download; keyboard Update applied3.040%/45of46 with Ria1212255415Unavailable and export restored. Focusable labeled table region and ArrowRight horizontal access checked in actual default narrow viewport. No screen reader or universal responsive audit claimed.

Actual local downloaded CSVs contain46/3 rows with exact original current-view order/costs/payouts; physically captured BEFORE sorting, so sorted CSV proof is from focused payload tests/independent probes, not mislabeled downloads. Local HTMLs contain46Mexico/4Cuba/31Nepal/496all2017Q1 provider rows with exact order/payouts/eligible costs; two2017unknown values stay unknown. Mexico negative -2.44%, Cuba thin-group and Nepal100.33%/service928234770 cautions remain. Varying2017 retains score/status; suppressed cases do not publish them, including exact fields. verify_downloads.py actual output: zero failures. Manifests preserve original download filenames/bytes/hashes.

Initial unprivileged local HTML creation hit worktree export-folder WinError5. Retried a permitted local-only server with write access; no functioning app code changed to satisfy that restriction. Browser pointer/autocomplete attempts occasionally did not yield intended settings; fresh state/clear controls/keyboard recovered them before evidence was accepted. Local server logged dirty-checkout baseline HEAD e3592d7, not a release identity; tested source blobs document actual code. Both owned local test servers were stopped. No public URL interaction/restart/deployment/settings change occurred.

## Independent review and material handoff

Fresh-context reviewer received requirements/repository evidence, not implementation conversation or other conclusions. It inspected final diff/new tests, independently probed five real selections/raw CSV sorts and checked physical files; no confirmed runtime defects. It separately reviewed the caution correction and confirmed the original R2 regression remained unchanged. Review involved no writes/full-suite repetition/live interaction.

README.md, validation.md and response-letter.md now explicitly distinguish local candidate from recorded hosted7dbb343 and baseline50/7 PDFs. Internal PDF handoff is marked superseded, not erased. Historical screenshots, original demo, both PDFs and their evidence remain byte-identical. Both PDFs are intentionally out of sync with edited Markdown and must not be represented as final candidate documents.

The exact report pages/figure assets, affected original-video segments, proposed Ana workshop narration/shot list and future deployment evidence are in documentation/PRESENTATION-REMEDIES-HANDOFF.md. No recording/transcription capability was used; original audio was not independently reviewed, supplied narration review remains attributed. New score policy alone does not require video change merely for SHA; standard-table replacement removes demonstrated checkbox/grid steps around1:25–1:35,2:05–2:15 and3:15–3:45. Relevant final-live captures/segments and subsequent PDF rebuild/page reconciliation/visual QA remain pending separate authorization. No full compliance claim.

## Deadline steering and go/no-go

User emphasized four hours remaining, a go/no-go decision while at least2.5hours remain, and a finished package30minutes before deadline. Both remedies stayed within assessed shared-presentation scope. No extra features/broad audit will be started. Local candidate is a GO for review:247passing, independent review clean, numerical parity and real downloads verified. Deployment remains NO-GO without explicit authorization; packaging is also pending the authorized final-live/video/PDF work. Fallback e3592d7 remains unchanged. Proposed steps in the handoff are unexecuted; no deployment permission is inferred from timing pressure.


# Approved publication and hosted verification gate — December4,2026(Pacific)

User explicitly approved publishing/deploying00645cea62f6966c673b7cd16c731cc201e62387, preservingfallback/concurrentwork, then boundedlivechecks and final-live figures/recording. Freshfetchfound521ce8c336c807e6fd2dd4286547dc546985ab94 byNichareeRatanajaratkul:AddedDevContainerFolder,only.devcontainer/devcontainer.json. Read/preservedit; didnotexecutethosecommandsorchangehostsettings. Mergedoriginwatchedbranchlocallywithoutconflicts, yielding e09b2d02bf877b47b347573e9a5191694d59f307. gitdiff00645ce..HEAD--prof-build-M2/requirements/cases/verification/demo exits0; runtimeandtestsbyte-equivalenttoreviewedcandidate,so247passingtestrecordremainsvalid,nobroadrepeat. Freshfetch+merge-baseancestorcheckbeforepush;non-forcepushHEAD:feature/mvp-change-requests succeeded521ce8c..e09b2d0. ls-remoteconfirmede09b2d0. Fallbackdocs/final-submission-7dbremainse3592d7.

Aschecked12:58:26PST(20:58:26UTC),freshpublicCUAsessionsstillshow4.485%/46butOLDScore/statusandShowaccessibletablecheckbox. Newpolicy/downloadpresentationnotyetobserved. ThisdoesnotestablishexactcurrentSHA;lastownerlogsupportsrecorded7db343onlywithinitsoldscope. Streamlitmanagementrequiresowner-signin;notloggedinhere. NoToSacceptance,credentialsreuse,hostingconfigurationchangeormanualrestartperformed. Requestedlatestexistingownerdeploymentmessagesandliteralruntimecommitline. Newreleaselivedownloads,final-livefiguresandfinalfootageremaingated; noold/localappcaptureclaimednewlive. Seedeployment-e09b2d0/status.json.

Videoworkdelegatedseparatelywithread-onlyrepositoryaccess/outputs-onlywrites. AgentconfirmedexistingWindowsrecorderpackagesbutnonativecontrolorusableaudio/videoAPI,ffmpeg/ffprobe/OBSnotfound,nomedia/transcriptionpackages;noinstallationattempt. OriginaldemoSHAunchanged. Itprepared608-wordscript(~4:12spokenat145wpmplusactions),shotlistand21PENDINGreviewchecks,usingexactAnadecision“Shouldthehistoricalchannelcomparisonoccupythewholeworkshoporonesection?”andchosenonesection. Filesunderworkspaceoutputs/final-live-video;noMP4orcompletednarrationreview. Onlycoordinatorcontrolsrootdemo/Git/deployment. Humanrecordingrequiredafteractualdeployment/livecheckconfirmation. NoPDFregenerationorZIP.


## Delayed hosted update investigation

Owner reports latest downloadedlogstill7dbb343/noe09deploymententry. Rechecked ls-remote:watchedbranchise09b2d0;diff521ce8c..e09contains5reviewedruntimepresentationfilesatcorrectprof-build-M2path. No root/app.streamlit configorfileWatcher overridefound. Exacthost-sidecauseisnotestablishedwithoutauthenticatedmanagementlogs. Important:log_runtime_commitis@st.cache_resource,soabsenceoflaterSHAlinealoneisnotconclusiveaboutcopiedcode;oldpublicUIcorroboratesthatnewpresentationisnotserved. OfficialStreamlitdocsconfirmrepochangesareautomaticallycopiedandgive same-appRebootrecovery. Ownerstep:share.streamlit.io workspace,existingproject/feature-mvp-change-requests appoverflow→Reboot→confirmReboot;orManageapp→Cloudlogsoverflow→Rebootapp→Reboot. Thisinterruptssessionsandmaytakeafewminutes,withoutchangingrepo/branch/entrypointconfiguration. No delete/recreate/settings/codechangeindicated. FreshfullruntimeSHA/startupchronologyrequiredafterward;finalcaptures/recordingheld.

## Fresh owner log and successful bounded public checks — December 4, 2026

The newly supplied original log (17,295 bytes, SHA-256 bedf9d3be9239ba7efe02a97d41e7cb6f0ea36feee3ccf1440cd80f599ab4b36) is retained byte-identically under documentation/evidence/deployment-e09b2d0/. It identifies the public app, watched feature/mvp-change-requests branch and prof-build-M2/streamlit_app.py entrypoint. A new startup occurs at 21:06:39 UTC (13:06:39 PST); server start is 21:07:02.493 UTC. The final, untimestamped runtime line identifies e09b2d02bf877b47b347573e9a5191694d59f307. Earlier 7dbb343 entries are historical; no later deployment entry follows e09 in this copy. This establishes the recorded startup, not an indefinite future state or the exact cause of the preceding hosting delay.

Public browser checks then confirmed automatic Mexico/Q3/2025/USD200 results 4.485%/46, standard semantic tables with formatted accessible cells, negative-cost caution, numeric sorting and 25+21 non-overlapping provider pages, MoneyGram 2025 Q3 search (3/46), and narrow score suppression. Changing the basket preserved saved USD200 results and blocked stale HTML creation/download; Update applied USD500 (3.040%,45 eligible of46) and restored export availability. Cuba displayed its four-quote ranking/quarterly cautions. Nepal/2023Q2/USD200 retained the 100.33% Western Union service928234770 caution. All-corridor 2017Q1 retained score publication with varying disclosure. No screen-reader testing is claimed.

Actual public downloads were captured: Mexico original/sorted/filtered CSVs (46/46/3 records,18 columns,UTF-8 BOM), and complete HTMLs Mexico46/Cuba4/Nepal31/all2017Q1 496 records. Running verify_live_downloads.py produced live-download-checks.json with zero failures for IDs/order, published cost values, payouts, CSV context and policy presence/absence. Full briefings were not truncated by provider search. Two unknown 2017 costs remained unavailable. These saved-analysis comparisons are not new original-publisher R5 verification. No application changes or repeated full suite were needed; the approved candidate's247-test evidence remains applicable.

Human recording can now proceed using outputs/final-live-video/script-and-shots.md in the coordinating workspace. No autonomous recording/audio-review capability is available; no new MP4 or completed video review is claimed. Original demo remains unchanged. Final-live report captures are in progress. PDFs must remain unregenerated until the recording and Markdown are settled; no final ZIP is authorized yet.


## Final-live documentation pass — December 4, 2026 (Pacific)

User assigned Edison the final script/recording and authorized documentation and affected public screenshots only. Preserved dirty notes/evidence and created docs/final-live-e09 from e09b2d0; no merge/push. Runtime/tests/data/dependencies/cases/verifiers/demo diff against e09 is empty. Five explicit UTF-8 test reads remain at test_integration.py22/80/91, test_acs_evidence.py90, test_mvp_requests.py153. This is retained test-reader repair, not a new export-generation fix. No suite/workbook replay.

Captured and visually inspected eleven unedited 1280x720 public figures with applied country/period/basket/mode context in saved settings, sidebars and/or result rows. Figure manifest under report-assets/final-live-e09b2d0 records exact selections/hashes. Elena4.610%/138 pooled; complete zero-based chart; standard quarterly4.62/4.715/4.485 each46 and Q2Unavailable; Ana channel29/15/2 and0.59pp/USD1.18; WesternUnion6rows fourCash/twoBank; Philippines3.960%58/58 and2.860%57/58; IFAD topcost rows and separate policy/thin warnings; opening4.485%46. UI rerun/popup timing required fresh observations before accepted settings; no wrong-selection capture is used. Original assets remain unchanged.

Reconciled root README.md/validation.md/response-letter.md to recorded live e09 identity/startup, narrow score policy, standard semantic sorting/pagination/full-precision CSV,247-pass record and actual public downloads. Historical R5/R6/R10 evidence retained with its original scope. No screen-reader success/universal rubric guarantee/new source verification asserted. Separate FINAL-LIVE-HANDOFF.md records exact Edison file/script/timestamps/continuous-sound-review/download requirements and existing build commands. Both PDFs and original demo remain unchanged; PDFs are explicitly out of sync, final video and final pagination pending. No PDF build, ZIP, restart or deployment in this documentation pass.

Final pre-PDF check: existing project Python with separate document-tools PYTHONPATH ran python -B documentation/evidence/deployment-e09b2d0/pre_pdf_preflight.py after final wording edits. PASS; exact counts and protected-file fingerprints in pre-pdf-checks.json. All11required/nineoptional headings,20locator source-marker sets and11figure hashes/dimensions passed. Build/reconciler/check scripts parsed without execution. Markdown diff review passed; PDFs intentionally remain unmatched to revised sources until the deferred build. No full app tests or original-workbook computations repeated. A scratch documentation helper initially used an invalid utf8-sig codec alias; corrected to utf-8-sig before the evidence write. This did not affect application files, exported artifacts, tests or their results.


## Authorized final document build without waiting for video — December4,2026(Pacific)

User clarified Austin records, Edison cross-checks/integrates/submits, and authorized PDF build now with accurate pending-video wording. Continued from53ff678 ondocs/final-live-e09; no protected file changes. Updated root three editable sources, linked README to rootdemo.mp4 explicitly historical/MUSTREPLACE, retained Ana case/results and full precision/source limitations. No new final-video duration/timestamps or playback success invented.

Ran existing documentation build→reconcile20locators→letterbuild→check_documents.py in separate existing document-library environment. First checker flagged three historical citations omitted by earlier version-paragraph rewrite; restored their exact existing references without changing source claims. Initial57/8-page render revealed sparse continuation pages and stale local-only table wording. Four source markers changed toflow; duplicate status/test-summary paragraphs removed only. Rebuilt53-page validation.pdf and seven-page response-letter.pdf; all20reportreferences now actual final destinations. Final checker PASS: source/PDF alphanumeric content exact, original citations retained, sequential numbering, no horizontal text overflow,110exact-case local links,11required/nineoptional headings, originaldemo hash unchanged.

Rendered every page with installedPoppler90dpi JPEG. Visually inspected all initial57report/eightletter pages as contact sheets; final53report/sevenletter coverage uses45pixel-identical reviewed report bodies plus full-page inspection ofchanged3/4/5/29/36/37/49/53, allsevenfinalletterpages and additional full-page final-livefigure12/17/30checks. No observed clipping,broken tables,missing content or new unreadable figures. Exact render comparison and source/PDF hashes, commands/environment in documentation/final-build-verification.json and evidence/final-live-doc-build/. No suite/workbook/R6replay.

Fetch/ls-remoteread-onlycheck: watchedfeature/mvp-change-requests still e09b2d0; docs/final-live-e09 absent remotely. Currenttree hasno.githubworkflows;GitHubActionsAPIreports0workflows. However read-only repositoryhooksAPIreturned404with missingadmin:repo_hookscope. No permission expansion attempted. Externaldeploymenthookabsence cannot be established,so userconditional push requirement is not met: finishlocally/no push,document precise blocker. Owner should inspect webhooks/integrations read-only; do not change appsettings. Final handoff lists intendedGitHubdestinations as unpublished, exact video replacement/cross-check and commit/push-before-ZIP order. No merge/restart/redeploy/settingschange/demo replacement/ZIP/submission performed.
