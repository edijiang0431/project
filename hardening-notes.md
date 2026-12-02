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
