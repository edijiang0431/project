# Module 13 hand-in: my contribution to the final product

On your own, make one significant improvement to your team's final product, in your team's repo. This file
records how you made it. The professor does not see your team's repo, so this file is the whole record of your
work. Hand it in on Brightspace → Hand In Work before Quiz 13 (the deadline on /hw is the one that counts).
You can start when the feedback email arrives: you need no later class of the module.

- **Part A is the record.** The agent keeps it while you work, and you read and correct it.
- **Part B is the main part.** You write it yourself: the judgements you made, and why. An agent can write most
  of the code. Only you can explain why the fix is the way it is.

**Significant** means a change that your app's user would notice when making a decision. Examples: a corrected
definition or population, a number that now matches a check computed another way, an input that used to break
the app and that the app now handles, a misleading chart or table fixed or removed, a data-cleaning problem
fixed with a test. A new color or label is not enough.

## What to do

Work in Codex, started in your team's repo. Copy each prompt below into Codex, and replace the parts in
[brackets] with your own words.

1. **Choose one problem** from the feedback email, and tell your team which one before you start. A problem
   that a teammate took before you does not count for you.

2. **Start the work log.** Copy this prompt into Codex:

   > Copy ~/dso576/13-iterate/my-contribution.md into this repo as
   > my-contribution-[your name].md, and add that file name to .git/info/exclude, so that Git never commits
   > it. From now on, after each step of this chat, add a short entry to the work log (A2) of that file: the
   > date and time, the prompt I typed, copied exactly, what you did, and the key output. Where my prompt
   > states a decision or a reason, mark the entry "My decision" and keep my words unchanged. Never log a
   > choice that I did not state, and never write a reason for me: if a step needs a choice that I have not
   > made, stop and ask me. Write only what happened. Never write Part B.

   From now on, your file is this copy in your team's repo. Git ignores it, so it stays out of your team's
   product.

3. **Let the agent lay out the options.** Open `sample-prompts.md` (in the folder of this template), section
   *Your contribution: one fix*, and copy *Prompt: lay out the options*. The agent shows the evidence of the
   problem and two or three ways to solve it. It recommends none and changes no code.

4. **Choose, say why, then fix.** Copy prompt 1 of the same section. It starts with your decision: "I choose
   [the way], because [my reason]. Do it this way: ...". Then its `/goal` writes a failing test and fixes the
   code your way. Type the reason yourself, before the fix: one copied from the agent does not count. If you
   want a review, copy prompt 2, and tell the agent which reported problems you act on and why.

5. **Check the fix yourself.** Read the diff, and try the changed part of your app. When the fix is right,
   copy prompt 3 of the same section, which commits and pushes.

6. **Put the diff and one check into your file.** Under A4 of your file, write in one line the result you
   expect from one check. Then copy this prompt into Codex:

   > In my-contribution-[your name].md, put the diff of my fix into the box under A3, exactly as git prints
   > it (git show of my commit; for several commits, git diff from the commit before my fix). Then run [the
   > command or the test] again and put its whole output into the box under A4. Change nothing in the diff or
   > the output. Bring the work log up to date. Change no other file, and commit nothing.

7. **Read Part A and correct it.** Write the problem under A1. Correct any log entry that is wrong, and add
   what you tried yourself and what you rejected.

8. **Write Part B yourself.** Point each judgement to the log entry where you decided. Then upload your file
   to Brightspace.

## Part A: the record of what you did

### A1. The problem

Point to the problem in the feedback email, such as "feedback item 3, points 1-2". If it came from somewhere
else (the browser test of handout 13.6, your own audit), say what was wrong in a sentence or two.

**Feedback reference:** R1.1, professor feedback report, pages 2 and 7.

**The problem:** Currently, I expect it to not have a payout method for each quote causing ambiguity

### A2. Work log

The agent adds one short, dated entry for each step: the prompt you typed, what the agent did and the key
output. Your decisions are in the log in your own words, as you typed them: the agent never chooses or gives a
reason for you. When the fix is done, read the log. Correct an entry that is wrong. Add in your own words what the
agent cannot know: what you tried in the app yourself, and what you rejected. Keep the steps that failed.

<!-- An example of an entry (the form is free):

     **Entry 3. Nov 19, 4:10 pm. My decision**
     Prompt: "/goal Fix this problem: the average order is distorted by a few very large orders. I choose
     the median, because a store manager compares a typical order between stores, and a capped average is a
     number she cannot explain to her staff. Do it this way: ..."
     Done: wrote test_typical_order (failed: 412.50, expected 38.00); changed typical_order(); 14 tests pass.

     **Entry 5. Nov 19, 4:40 pm. My decision**
     Prompt: "Log my decisions on the reviewers' problems, in my words. Empty date range: I act on it,
     because the app showed nan when I tried it. Negative amounts: I leave it, because they are refunds
     and the manager wants them counted."
     Done: empty range now shows a message; 15 tests pass. -->

**Entry 1. My decision: feedback item — 2026-11-21 19:05:43 PST**

**Prompt/answer (copied exactly):**

````text
R1 — Show recipient payout methods for each quote
````

**Done:** Read the professor feedback (R1.1, pages 2 and 7), the related peer-review passages, Module 13 instructions and the app code. Laid out three approaches without recommending one: A, a payout column and complete exports; B, column plus view-only payout filter; C, a quote inspector and complete exports. Earlier preparation is recorded here at log-creation time; this is not an invented time for the earlier user answer.

**Key output:**

````text
Prepared CSV, Mexico 2025 Q3: 46 rows; Cash 31; Bank account 14; Own/partner Bank account 1. Provider-result schema omits pickup_method. Initial git fetch failed: Could not resolve host: github.com. Retried with approved network access: succeeded, updating the remote branch from 3e589b7 to d3d737b; R1 was not implemented there.
````

**Entry 2. My decision: implementation approach — 2026-11-21 19:05:43 PST**

**Prompt/answer (copied exactly):**

````text
I choose A as it will help the user make a more informed decision by giving him all the data needed in a single table rather than at later steps
````

**Done:** Accepted A: expose recorded recipient payout beside each quote and in complete exports. No implementation code or new test had been written before this decision. Part B is left for the student.

**Entry 3. My decision: team claim confirmation — 2026-11-21 19:05:43 PST**

**Prompt/answer (copied exactly):**

````text
I sent it; nobody has already claimed R1
````

**Done:** Accepted the student's confirmation. The agent created fix/r1-recipient-payout from d3d737b to isolate this work; that branch choice is an agent operation, not a stated student judgement. Copied this template and added its filename to the repository's Git exclude file. Asked for the student's A1 statement and A4 expected result.

**Key output:**

````text
First log-setup attempt failed with NotADirectoryError: .git is a worktree pointer file, not a directory. Resolved the shared exclusion path with git rev-parse --git-path info/exclude and retried successfully. No app implementation changed during setup.
````

**Entry 4. My decision: problem statement and baseline expectation — 2026-11-21 19:07:43 PST**

**Prompt/answer (copied exactly):**

````text
Currently, I expect it to not have a payout method for each quote causing ambiguity
````

**Done:** Recorded the student's sentence unchanged under A1. Explained that it describes the current problem, and asked the student separately for the expected post-fix result under A4. Continued preparing the regression tests; no implementation has changed.

**Entry 5. My decision: expected post-fix check result — 2026-11-21 19:08:08 PST**

**Prompt/answer (copied exactly):**

````text
After the fix, each quote should show the payout method in the quote table
````

**Done:** Recorded this sentence unchanged under A4 before running the post-fix check. The new regression tests had been written and their baseline run started, but no implementation changes have been made. The expected result covers the visible quote table; A also includes complete exports.

**Entry 6. Regression tests before the fix — 2026-11-21 19:09:03 PST**

**Prompt/answer (copied exactly):**

````text
I choose A as it will help the user make a more informed decision by giving him all the data needed in a single table rather than at later steps
````

**Done:** As the next action under Entry 2, wrote tests/test_recipient_payout.py before changing implementation. Ran .venv/bin/python -m pytest tests/test_recipient_payout.py -q --tb=short in prof-build-M2. The tests cover Mexico at both baskets, Liberia mobile-wallet payout, preserving missing/unusual payout values independently of sender channel and transparency, complete HTML export despite view-only search, HTML escaping, and the visible Streamlit table. Repeated student prompt above identifies the still-active instruction; it was not a new user message.

**Key output:**

````text
FFFFFFF                                                                  [100%]
=================================== FAILURES ===================================
___________ test_results_preserve_each_source_payout_method[MEX-200] ___________
tests/test_recipient_payout.py:54: in test_results_preserve_each_source_payout_method
    assert 'pickup_method' in result.provider_details, 'Recipient payout method is dropped from quote results'
E   AssertionError: Recipient payout method is dropped from quote results
E   assert 'pickup_method' in       source_code destination_code  ... exchange_rate_margin total_cost_pct\n29456         USA              MEX  ...   ...0.24           2.72\n28977         USA              MEX  ...                -0.24           0.39\n\n[46 rows x 16 columns]
E    +  where       source_code destination_code  ... exchange_rate_margin total_cost_pct\n29456         USA              MEX  ...   ...0.24           2.72\n28977         USA              MEX  ...                -0.24           0.39\n\n[46 rows x 16 columns] = AnalysisResults(corridor_summary=  source_code destination_code  ... campaign_priority_score unscored_reasons\n0       ...s=('2025_3Q',), transfer_amount_usd=200, valid_corridors=42, minimum_pct=2.47, maximum_pct=8.875), calendar_window=())).provider_details
___________ test_results_preserve_each_source_payout_method[MEX-500] ___________
tests/test_recipient_payout.py:54: in test_results_preserve_each_source_payout_method
    assert 'pickup_method' in result.provider_details, 'Recipient payout method is dropped from quote results'
E   AssertionError: Recipient payout method is dropped from quote results
E   assert 'pickup_method' in       source_code destination_code  ... exchange_rate_margin total_cost_pct\n29456         USA              MEX  ...   ...0.33           4.61\n28977         USA              MEX  ...                -0.33           0.59\n\n[46 rows x 16 columns]
E    +  where       source_code destination_code  ... exchange_rate_margin total_cost_pct\n29456         USA              MEX  ...   ...0.33           4.61\n28977         USA              MEX  ...                -0.33           0.59\n\n[46 rows x 16 columns] = AnalysisResults(corridor_summary=  source_code destination_code  ... campaign_priority_score unscored_reasons\n0       ...ds=('2025_3Q',), transfer_amount_usd=500, valid_corridors=42, minimum_pct=1.36, maximum_pct=6.66), calendar_window=())).provider_details
___________ test_results_preserve_each_source_payout_method[LBR-200] ___________
tests/test_recipient_payout.py:54: in test_results_preserve_each_source_payout_method
    assert 'pickup_method' in result.provider_details, 'Recipient payout method is dropped from quote results'
E   AssertionError: Recipient payout method is dropped from quote results
E   assert 'pickup_method' in       source_code destination_code  ... exchange_rate_margin total_cost_pct\n28850         USA              LBR  ...   ...0.00           8.50\n29191         USA              LBR  ...                 0.00           7.50\n\n[20 rows x 16 columns]
E    +  where       source_code destination_code  ... exchange_rate_margin total_cost_pct\n28850         USA              LBR  ...   ...0.00           8.50\n29191         USA              LBR  ...                 0.00           7.50\n\n[20 rows x 16 columns] = AnalysisResults(corridor_summary=  source_code destination_code  ... campaign_priority_score unscored_reasons\n0       ...s=('2025_3Q',), transfer_amount_usd=200, valid_corridors=42, minimum_pct=2.47, maximum_pct=8.875), calendar_window=())).provider_details
______ test_missing_or_unusual_payout_is_not_inferred_from_sender_channel ______
tests/test_recipient_payout.py:70: in test_missing_or_unusual_payout_is_not_inferred_from_sender_channel
    assert 'pickup_method' in result.provider_details, 'Missing payout contract'
E   AssertionError: Missing payout contract
E   assert 'pickup_method' in   source_code destination_code  ... exchange_rate_margin total_cost_pct\n3         USA              IND  ...           ...      NaN            NaN\n2         USA              MEX  ...                  1.0            8.0\n\n[6 rows x 16 columns]
E    +  where   source_code destination_code  ... exchange_rate_margin total_cost_pct\n3         USA              IND  ...           ...      NaN            NaN\n2         USA              MEX  ...                  1.0            8.0\n\n[6 rows x 16 columns] = AnalysisResults(corridor_summary=  source_code destination_code  ... campaign_priority_score unscored_reasons\n0       ...24_1Q', '2024_2Q'), transfer_amount_usd=200, valid_corridors=2, minimum_pct=4.0, maximum_pct=6.0), calendar_window=())).provider_details
_______ test_complete_briefing_keeps_all_payouts_after_view_only_search ________
tests/test_recipient_payout.py:90: in test_complete_briefing_keeps_all_payouts_after_view_only_search
    assert tables, 'Complete export has no recipient payout column'
E   AssertionError: Complete export has no recipient payout column
E   assert []
___________ test_briefing_escapes_payout_text_and_preserves_missing ____________
tests/test_recipient_payout.py:105: in test_briefing_escapes_payout_text_and_preserves_missing
    assert tables, 'Briefing omits payout information'
E   AssertionError: Briefing omits payout information
E   assert []
____________ test_dashboard_shows_payout_beside_each_matching_quote ____________
tests/test_recipient_payout.py:119: in test_dashboard_shows_payout_beside_each_matching_quote
    assert tables, 'Provider evidence has no payout column beside the 46 Mexico quotes'
E   AssertionError: Provider evidence has no payout column beside the 46 Mexico quotes
E   assert []
----------------------------- Captured stderr call -----------------------------
2026-11-21 19:08:15.199 WARNING streamlit.runtime.scriptrunner_utils.script_run_context: Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
------------------------------ Captured log call -------------------------------
WARNING  streamlit.runtime.scriptrunner_utils.script_run_context:script_run_context.py:508 Thread 'MainThread': missing ScriptRunContext! This warning can be ignored when running in bare mode.
=========================== short test summary info ============================
FAILED tests/test_recipient_payout.py::test_results_preserve_each_source_payout_method[MEX-200]
FAILED tests/test_recipient_payout.py::test_results_preserve_each_source_payout_method[MEX-500]
FAILED tests/test_recipient_payout.py::test_results_preserve_each_source_payout_method[LBR-200]
FAILED tests/test_recipient_payout.py::test_missing_or_unusual_payout_is_not_inferred_from_sender_channel
FAILED tests/test_recipient_payout.py::test_complete_briefing_keeps_all_payouts_after_view_only_search
FAILED tests/test_recipient_payout.py::test_briefing_escapes_payout_text_and_preserves_missing
FAILED tests/test_recipient_payout.py::test_dashboard_shows_payout_beside_each_matching_quote
7 failed in 31.74s
````

**Entry 7. Implementation of approach A — 2026-11-21 19:09:41 PST**

**Prompt/answer (copied exactly):**

````text
I choose A as it will help the user make a more informed decision by giving him all the data needed in a single table rather than at later steps
````

**Done:** Continued the instruction from Entry 2 (not a new student prompt). Added pickup_method to the provider-result contract; the existing calculation already carries the source column, so no arithmetic or grouping code needed to change. Added the column beside the sender-channel field in the visible provider table and retained it in complete HTML exports. The agent used the display label Recipient payout method and a note explaining the recorded survey method is not the sender access channel and needs current confirmation. These display choices are agent implementation details, not reasons supplied by the student. Preserved raw payout strings, missing values, all matching rows and existing costs. Did not add a filter or change the tests after their failing baseline run. Started the unchanged regression suite again.

**Entry 8. First post-fix test run found a remaining missing-value display problem — 2026-11-21 19:10:02 PST**

**Prompt/answer (copied exactly):**

````text
I choose A as it will help the user make a more informed decision by giving him all the data needed in a single table rather than at later steps
````

**Done:** Continued the instruction from Entry 2. Ran the unchanged new tests after the first implementation. Six passed. The remaining test showed that the HTML formatter displayed a missing pandas string value as <NA> instead of Unavailable. The source/result still held a missing value; no payout was inferred. Kept the failed step and proceeded to correct only the presentation copy, without weakening the assertion.

**Key output:**

````text
.....F.                                                                  [100%]
=================================== FAILURES ===================================
___________ test_briefing_escapes_payout_text_and_preserves_missing ____________
tests/test_recipient_payout.py:108: in test_briefing_escapes_payout_text_and_preserves_missing
    assert cells['2'] == 'Unavailable'
E   AssertionError: assert '<NA>' == 'Unavailable'
E     
E     - Unavailable
E     + <NA>
=========================== short test summary info ============================
FAILED tests/test_recipient_payout.py::test_briefing_escapes_payout_text_and_preserves_missing
1 failed, 6 passed in 36.35s
````

**Entry 9. Missing payout display and local verification setup — 2026-11-21 19:16:58 PST**

**Prompt/answer (copied exactly):**

````text
I choose A as it will help the user make a more informed decision by giving him all the data needed in a single table rather than at later steps
````

**Done:** Continued Entry 2. Changed only the HTML presentation copy to display missing pickup_method as Unavailable. Kept source/results missing and kept all tests unchanged. Ran the seven regressions again. Attempted to start the local Streamlit app at 127.0.0.1:8503 in its own environment; the first attempt could not bind its socket and failed with PermissionError. Requested the required local-server permission and retried the same command.

**Key output:**

````text
Local first attempt: PermissionError: [Errno 1] Operation not permitted
Git diff whitespace check: no output, exit code 0.
````

**Entry 10. Passing regression suite and full test suite — 2026-11-21 19:30:10 PST**

**Prompt/answer (copied exactly):**

````text
I choose A as it will help the user make a more informed decision by giving him all the data needed in a single table rather than at later steps
````

**Done:** Continued Entry 2. Reran the unchanged seven R1 regressions after correcting the display-only missing value. Then ran .venv/bin/python -m pytest -q from prof-build-M2. Read the implementation diff and checked its whitespace. Added the new test with intent-to-add so git diff includes its full contents; no commit was made. Inserted that exact current, uncommitted git diff under A3. The contribution record is ignored and excluded from the diff.

**Key output:**

````text
.......                                                                  [100%]
7 passed in 34.03s

........................................................................ [ 53%]
..............................................................           [100%]
134 passed in 63.14s (0:01:03)
````

**Entry 11. Browser verification connection and local view — 2026-11-21 19:30:10 PST**

**Prompt/answer (copied exactly):**

````text
I choose A as it will help the user make a more informed decision by giving him all the data needed in a single table rather than at later steps
````

**Done:** Continued Entry 2. The approved local server started on 127.0.0.1:8503. Opening the in-app browser timed out while attaching. Browser inventory showed no attached in-app tab; opened a new Chrome tab for the local app instead. The native connection was delayed. Selected the existing Mexico / 2025 Q3 / USD 200 defaults, clicked Update analysis, then Provider evidence. The running app shows 46 quotes and a median of 4.485%, with Recipient payout method beside Channel category. Examples observed: Walmart2World 1212256148, Internet-only / Cash; Wells Fargo 1212256111, Counter-only / Bank account; Wells Fargo 1212256112, Counter-only / Cash. Clicked Create HTML briefing; completion still being checked. This is the agent's browser check, not a claim that the student has tried it personally.

**Entry 12. Running-app export check and Part A evidence — 2026-11-21 19:31:05 PST**

**Prompt/answer (copied exactly):**

````text
After the fix, each quote should show the payout method in the quote table
````

**Done:** Continued the check expected in Entry 5 (not a new student message). Chrome confirmed the local briefing was created and the Download HTML briefing button appeared. App output: remitright_briefing_20261122_032937_82bbccbddf75.html. A4 now includes the complete unchanged output of the seven-test passing check. Added the factual feedback reference R1.1 under A1 while retaining the student's problem wording. The student has not yet reported personally trying the app or reading the diff. No commit or push has occurred, and Part B has not been drafted.

**Entry 13. Final local evidence consistency check — 2026-11-21 19:32:13 PST**

**Prompt/answer (copied exactly):**

````text
After the fix, each quote should show the payout method in the quote table
````

**Done:** Continued Entry 5. Parsed the actual HTML created through the browser. Confirmed that it includes all 46 Mexico provider rows and the recorded payout values, not just the visible table viewport. Verified that the A3 code block equals the current git diff exactly and that A4 contains the unchanged passing regression output. git check-ignore confirms the contribution file is excluded. Saved a local screenshot of the created briefing. Awaiting the student's own app/diff review before the commit-and-push step.

**Key output:**

````text
Browser-created HTML: 46 provider rows; payout counts {'Own/partner Bank account': 1, 'Bank account': 14, 'Cash': 31}
PASS: A3 equals git diff byte for byte; A4 includes unchanged passing output.
my-contribution-kanishk.md: ignored
Git diff whitespace check: no output, exit code 0.
````

**Entry 14. My decision: ready to commit and push — 2026-11-21 19:34:45 PST**

**Prompt/answer (copied exactly):**

````text
Its ready
````

**Done:** The student answered this after being asked to try the local dashboard, read A3 and say whether the fix was ready to commit and push. Treat this as approval to commit and push the tested fix. The student did not describe specific personal test steps or observations, so none are invented here. Will commit only the three changed implementation files and the new regression-test file; keep this contribution file excluded.

**Entry 15. Committed fix and refreshed exact evidence — 2026-11-21 19:35:35 PST**

**Prompt/answer (copied exactly):**

````text
Its ready
````

**Done:** Continued Entry 14. Committed only the four R1 files as c72a01375beeca0ce89009ab372826b031933c5a. Replaced A3 with git show --format=fuller --no-ext-diff of this commit, unchanged. Reran the A4 command in the app environment after the commit and replaced A4 with its whole output. Part B and the student's expected-result sentence remain unchanged. The contribution file is not committed.

**Key output:**

````text
.......                                                                  [100%]
7 passed in 30.78s
````

**Entry 16. Push and final record verification — 2026-11-21 19:37:25 PST**

**Prompt/answer (copied exactly):**

````text
Its ready
````

**Done:** Continued Entry 14. The first push failed because the host could not be resolved. Retried with approved network access. The fix branch now tracks origin/fix/r1-recipient-payout, with local HEAD and the remote-tracking ref both at c72a01375beeca0ce89009ab372826b031933c5a. The working tree is clean. No merge or deployment was performed. Part B remains for the student to write.

**Key output:**

````text
git status -sb
## fix/r1-recipient-payout...origin/fix/r1-recipient-payout

git rev-parse HEAD origin/fix/r1-recipient-payout
c72a01375beeca0ce89009ab372826b031933c5a
c72a01375beeca0ce89009ab372826b031933c5a
````

**Entry 17. Student explanations and personal check, reported after the fix — 2026-11-22 10:14:19 PST**

**Prompt/answer (copied exactly):**

````text
Put my answers into Part B in the contribution file using my exact words and add the references to Part A.
````

**Done:** Transcribed the four student answers below verbatim into Part B at the student’s explicit request and added factual Part A references separately. These explanations and the personal-check description were supplied after the fix and approval; they are recorded now, not backdated. Entry 2 retains the original pre-fix choice and reason. No new reasoning was drafted and no application code changed.

**Key output:**

````text
Having everything in one table helps the user compare the quotes easily and make an informed decision without having to go through extra steps.

The recipient might not have a bank account and may need to collect cash. So even if the sender uses the internet, they need to know how the recipient will receive the money.

I checked that the payout method appeared next to each quote in the table. It made it clear how the recipient would receive the money, so I felt the fix was ready.

Matching the payout methods to the source data mattered most to me because showing a method is only useful if it is correct. The visual check alone would not confirm that.
````

**Entry 18. Student opening statement for Part B — 2026-11-22 10:27:35 PST**

**Prompt/answer (copied exactly):**

````text
The agent added the payout methods and ran the tests. I chose to show them in the same table and checked that they appeared next to each quote. Put this at the start of Part B.
````

**Done:** Inserted the student’s opening statement verbatim at the beginning of the Part B response. No other Part B wording, application code, diff or check output changed.

### A3. The diff of the change

The diff shows every line that your fix removed (`-`) and added (`+`). The prompt of step 6 puts it in the box,
exactly as Git prints it. To do it by hand: after the commit, run `git --no-pager show` in a terminal in your
team's repo, and paste what it prints. If the diff is very long, keep the parts that matter most and list the
files you left out.

```diff
commit c72a01375beeca0ce89009ab372826b031933c5a
Author:     Kanishk Balasubramaniae <kanishkb@usc.edum>
AuthorDate: Sat Nov 21 19:34:46 2026 -0800
Commit:     Kanishk Balasubramaniae <kanishkb@usc.edum>
CommitDate: Sat Nov 21 19:34:46 2026 -0800

    Show recipient payout methods beside historical quotes and in exports

diff --git a/prof-build-M2/src/contracts.py b/prof-build-M2/src/contracts.py
index cc59fea..4c7c2a9 100644
--- a/prof-build-M2/src/contracts.py
+++ b/prof-build-M2/src/contracts.py
@@ -15,7 +15,7 @@ SCHEMAS = {
  'corridor_summary': IDENTITY + MEASURES + ['relevance_rating', 'relevance_rationale', 'relevance_evidence_source', 'relevance_evidence_date', 'cost_normalized', 'transparency_normalized', 'relevance_normalized', 'cost_weight', 'transparency_weight', 'relevance_weight', 'campaign_priority_score', 'unscored_reasons'],
  'period_summary': IDENTITY + ['reporting_period', 'period_start'] + MEASURES,
  'channel_summary': IDENTITY + ['channel_category'] + MEASURES,
- 'provider_details': IDENTITY + ['service_id', 'provider', 'reporting_period', 'collection_date', 'access_point', 'channel_category', 'transparent', 'transfer_amount_usd', 'transfer_fee', 'fee_currency', 'exchange_rate_margin', 'total_cost_pct'],
+ 'provider_details': IDENTITY + ['service_id', 'provider', 'reporting_period', 'collection_date', 'access_point', 'channel_category', 'pickup_method', 'transparent', 'transfer_amount_usd', 'transfer_fee', 'fee_currency', 'exchange_rate_margin', 'total_cost_pct'],
  'fee_summary': IDENTITY + ['fee_currency', 'median_transfer_fee', 'fee_observations'],
  'fx_margin_summary': IDENTITY + ['fee_currency', 'median_exchange_margin', 'fx_margin_observations'],
 }
diff --git a/prof-build-M2/src/rendering.py b/prof-build-M2/src/rendering.py
index 2ac064b..acec028 100644
--- a/prof-build-M2/src/rendering.py
+++ b/prof-build-M2/src/rendering.py
@@ -21,6 +21,9 @@ ACCESS_CHECKLIST = (
     'Can the sender meet the chosen service\'s payment, identification and recipient-access requirements?',
 )
 
+PAYOUT_NOTE = ('Recipient payout is the method recorded at the survey, not the sender\'s access channel. '
+               'Confirm current payout availability and recipient requirements with the provider.')
+
 def access_checklist_html():
     return '<h3>Internet-access discussion checklist</h3><p>Ask the sender before encouraging a channel switch. These are community-validation questions, not facts inferred from price quotes; record no personal answers in this app.</p><ul>' + ''.join('<li>' + escape(item) + '</li>' for item in ACCESS_CHECKLIST) + '</ul>'
 
@@ -120,6 +123,9 @@ def formatted_table(df, provider=False, exact=False):
     for c in out:
         if pd.api.types.is_datetime64_any_dtype(out[c]):
             out[c] = out[c].dt.strftime('%Y-%m-%d')
+    if provider:
+        out['pickup_method'] = out.pickup_method.fillna('Unavailable')
+        out = out.rename(columns={'pickup_method': 'Recipient payout method'})
     # pandas escape=True protects all researcher/provider/source text.
     return '<div class="table-wrap">'+out.to_html(index=False,escape=True,na_rep='Unavailable',float_format=lambda v:format(v, '.17g' if exact else '.6g'))+'</div>'
 
@@ -174,5 +180,5 @@ def body_sections(results,preview=None):
     sections.insert(-1, '<h3>Channel median difference in dollars</h3><p>Counter-only minus Internet-only, for the selected USD-equivalent basket. Positive means counter services have the higher median. Different historical quote groups are not guaranteed individual savings.</p>' + formatted_table(channel_cost_comparison(results)))
     n=m.matching_row_count if preview is None else min(preview,m.matching_row_count)
     details = service_cost_breakdown(results.provider_details)
-    sections += [f'<p>Showing {n} of {m.matching_row_count} service rows. The HTML export contains the complete table. Unknown—non-transparent means the rate was undisclosed, not free.</p>', '<p>Service dollar breakdown: margin percentage times the selected USD-equivalent basket / 100, plus the fee only when its currency is USD. Component-derived and published totals remain separate; source rounding can explain small differences. Unknown or non-USD fee components are not converted or filled with zero.</p>', formatted_table(details if preview is None else details.iloc[:preview],provider=True,exact=True),'<h2>Limitations & attribution</h2><p>'+escape(LIMITATIONS)+'</p><p>Remittance Prices Worldwide, World Bank Group · <a href="https://datacatalog.worldbank.org/search/dataset/0037898/Remittance-Prices-Worldwide">Source</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Adaptation: cleaned USA quotes and derived summaries. Outputs stay local.</p>']
+    sections += [f'<p>Showing {n} of {m.matching_row_count} service rows. The HTML export contains the complete table. Unknown—non-transparent means the rate was undisclosed, not free.</p>', '<p>' + escape(PAYOUT_NOTE) + '</p>', '<p>Service dollar breakdown: margin percentage times the selected USD-equivalent basket / 100, plus the fee only when its currency is USD. Component-derived and published totals remain separate; source rounding can explain small differences. Unknown or non-USD fee components are not converted or filled with zero.</p>', formatted_table(details if preview is None else details.iloc[:preview],provider=True,exact=True),'<h2>Limitations & attribution</h2><p>'+escape(LIMITATIONS)+'</p><p>Remittance Prices Worldwide, World Bank Group · <a href="https://datacatalog.worldbank.org/search/dataset/0037898/Remittance-Prices-Worldwide">Source</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>. Adaptation: cleaned USA quotes and derived summaries. Outputs stay local.</p>']
     return sections
diff --git a/prof-build-M2/streamlit_app.py b/prof-build-M2/streamlit_app.py
index 1cfd108..027f91a 100644
--- a/prof-build-M2/streamlit_app.py
+++ b/prof-build-M2/streamlit_app.py
@@ -16,7 +16,7 @@ from src.dashboard_presentation import (
 from src.load_data import load_data, load_preparation_metadata
 from src.load_relevance import load_relevance, validate_relevance
 from src.acs_evidence import ACS_SOURCE, SOURCE_URL, LIMITATION as ACS_LIMITATION, acs_relevance
-from src.rendering import LIMITATIONS, ACCESS_CHECKLIST, fee_distribution_figures
+from src.rendering import LIMITATIONS, ACCESS_CHECKLIST, PAYOUT_NOTE, fee_distribution_figures
 from src.evidence_summaries import channel_cost_comparison, cost_coverage, key_findings, fee_distribution, service_cost_breakdown
 import matplotlib.pyplot as plt
 from src.period_presets import latest_four_calendar_quarters
@@ -55,6 +55,7 @@ def table(data, provider=False):
         'total_cost_pct': 'Total cost (%)',
         'exchange_rate_margin': 'FX margin (%)',
         'transfer_fee': 'Transfer fee (currency units)',
+        'pickup_method': 'Recipient payout method',
     }
     out = out.rename(columns={c: labels.get(c, c.replace('_', ' ').capitalize()) for c in out})
     st.dataframe(out, hide_index=True, width='stretch')
@@ -177,12 +178,13 @@ def provider_table(rows):
     out['reporting_period'] = out.reporting_period.map(quarter_label)
     out['collection_date'] = out.collection_date.dt.strftime('%Y-%m-%d')
     out['disclosure_status'] = out.transparent.map({'yes': 'Transparent', 'no': 'Flagged non-transparent'})
-    visible = ['service_id', 'provider', 'receiving_country', 'reporting_period', 'collection_date', 'channel_category', 'total_cost_pct', 'disclosure_status', 'transfer_fee', 'fee_currency', 'exchange_rate_margin', 'transfer_fee_usd', 'fx_margin_usd', 'component_total_usd', 'published_total_usd', 'component_minus_published_usd', 'breakdown_status']
+    visible = ['service_id', 'provider', 'receiving_country', 'reporting_period', 'collection_date', 'channel_category', 'pickup_method', 'total_cost_pct', 'disclosure_status', 'transfer_fee', 'fee_currency', 'exchange_rate_margin', 'transfer_fee_usd', 'fx_margin_usd', 'component_total_usd', 'published_total_usd', 'component_minus_published_usd', 'breakdown_status']
     # Formatting helper preserves original eligibility and labels undisclosed cost/margin.
     display = out[visible + ['transparent', 'access_point']].copy()
     for col in ['total_cost_pct', 'exchange_rate_margin']:
         display[col] = display[col].astype(object)
         display.loc[display.transparent.eq('no'), col] = 'Unknown: non-transparent'
+    st.caption(PAYOUT_NOTE)
     table(display.drop(columns=['transparent', 'access_point']))
     with st.expander('Technical identifiers and exact provider values'):
         raw_table(rows)
diff --git a/prof-build-M2/tests/test_recipient_payout.py b/prof-build-M2/tests/test_recipient_payout.py
new file mode 100644
index 0000000..f2afc23
--- /dev/null
+++ b/prof-build-M2/tests/test_recipient_payout.py
@@ -0,0 +1,123 @@
+"""R1: retain each historical quote's recipient payout in results, table and export."""
+from html.parser import HTMLParser
+
+import pandas as pd
+import pytest
+from streamlit.testing.v1 import AppTest
+
+from src.contracts import RELEVANCE, ScoringWeights
+from src.dashboard_presentation import COST_MODE, recent_provider_rows
+from src.dashboard_workflow import DashboardSession
+from src.export_briefing import export_briefing
+from tests.test_dashboard import APP, real_data
+
+
+class Tables(HTMLParser):
+    def __init__(self, text):
+        super().__init__()
+        self.tables, self.rows, self.row, self.cell = [], None, None, None
+        self.feed(text)
+
+    def handle_starttag(self, tag, attrs):
+        if tag == 'table':
+            self.rows = []
+        elif tag == 'tr':
+            self.row = []
+        elif tag in ('th', 'td'):
+            self.cell = []
+
+    def handle_data(self, data):
+        if self.cell is not None:
+            self.cell.append(data)
+
+    def handle_endtag(self, tag):
+        if tag in ('th', 'td'):
+            self.row.append(''.join(self.cell).strip())
+            self.cell = None
+        elif tag == 'tr':
+            self.rows.append(self.row)
+        elif tag == 'table':
+            self.tables.append(self.rows)
+            self.rows = None
+
+
+def analyze(quotes, prep, periods, destinations, amount):
+    return DashboardSession(quotes, prep).analyze(
+        periods, destinations, amount, ScoringWeights(2/3, 1/3, 0),
+        pd.DataFrame(columns=RELEVANCE), scoring_mode=COST_MODE)
+
+
+@pytest.mark.parametrize('destination,amount', [('MEX', 200), ('MEX', 500), ('LBR', 200)])
+def test_results_preserve_each_source_payout_method(real_data, destination, amount):
+    quotes, prep, _ = real_data
+    result = analyze(quotes, prep, ['2025_3Q'], [destination], amount)
+    assert 'pickup_method' in result.provider_details, 'Recipient payout method is dropped from quote results'
+    source = quotes.loc[quotes.period.eq('2025_3Q') & quotes.destination_code.eq(destination)]
+    expected = source.set_index('id').pickup_method.sort_index()
+    actual = result.provider_details.set_index('service_id').pickup_method.sort_index()
+    pd.testing.assert_series_equal(actual, expected, check_names=False)
+    if destination == 'MEX':
+        assert actual.value_counts().to_dict() == {'Cash': 31, 'Bank account': 14, 'Own/partner Bank account': 1}
+
+
+def test_missing_or_unusual_payout_is_not_inferred_from_sender_channel(quotes, prep):
+    quotes = quotes.copy(deep=True)
+    quotes['pickup_method'] = ['Cash', 'Bank account', pd.NA, 'Mobile wallet',
+                               'Own/partner Bank account', 'Other <recorded>']
+    quotes.loc[1, 'transparent'] = 'no'
+    before = quotes.copy(deep=True)
+    result = analyze(quotes, prep, [], [], 200)
+    assert 'pickup_method' in result.provider_details, 'Missing payout contract'
+    actual = result.provider_details.set_index('service_id')
+    assert actual.loc['0', 'channel_category'] == 'Internet-only'
+    assert actual.loc['0', 'pickup_method'] == 'Cash'
+    assert actual.loc['1', 'pickup_method'] == 'Bank account'
+    assert pd.isna(actual.loc['1', 'total_cost_pct'])
+    assert pd.isna(actual.loc['2', 'pickup_method'])
+    assert actual.loc['3', 'pickup_method'] == 'Mobile wallet'
+    assert actual.loc['4', 'pickup_method'] == 'Own/partner Bank account'
+    assert actual.loc['5', 'pickup_method'] == 'Other <recorded>'
+    pd.testing.assert_frame_equal(quotes, before)
+
+
+def test_complete_briefing_keeps_all_payouts_after_view_only_search(real_data, tmp_path):
+    quotes, prep, _ = real_data
+    result = analyze(quotes, prep, ['2025_3Q'], ['MEX'], 200)
+    shown = recent_provider_rows(result, query='MoneyGram')
+    assert 0 < len(shown) < 46
+    text = export_briefing(result, tmp_path).read_text(encoding='utf-8')
+    tables = [t for t in Tables(text).tables if t and 'Recipient payout method' in t[0]]
+    assert tables, 'Complete export has no recipient payout column'
+    header, *rows = tables[-1]
+    exported = {r[header.index('service_id')]: r[header.index('Recipient payout method')] for r in rows}
+    expected = result.provider_details.set_index('service_id').pickup_method.to_dict()
+    assert len(rows) == 46
+    assert exported == expected
+
+
+def test_briefing_escapes_payout_text_and_preserves_missing(quotes, prep, tmp_path):
+    quotes = quotes.copy(deep=True)
+    quotes['pickup_method'] = ['Cash', 'Bank account', pd.NA, 'Mobile wallet',
+                               'Own/partner Bank account', '<script>unsafe</script>']
+    result = analyze(quotes, prep, [], [], 200)
+    text = export_briefing(result, tmp_path).read_text(encoding='utf-8')
+    tables = [t for t in Tables(text).tables if t and 'Recipient payout method' in t[0]]
+    assert tables, 'Briefing omits payout information'
+    header, *rows = tables[-1]
+    cells = {r[header.index('service_id')]: r[header.index('Recipient payout method')] for r in rows}
+    assert cells['2'] == 'Unavailable'
+    assert cells['5'] == '<script>unsafe</script>'
+    assert '<script>unsafe</script>' not in text
+
+
+def test_dashboard_shows_payout_beside_each_matching_quote():
+    app = AppTest.from_file(str(APP), default_timeout=90).run()
+    app.button(key='update').click().run()
+    assert not app.exception
+    tables = [item.value for item in app.dataframe
+              if 'Recipient payout method' in item.value.columns and len(item.value) == 46]
+    assert tables, 'Provider evidence has no payout column beside the 46 Mexico quotes'
+    expected = {'Cash': 31, 'Bank account': 14, 'Own/partner Bank account': 1}
+    assert tables[-1]['Recipient payout method'].value_counts().to_dict() == expected
+    result = app.session_state['analysis_session'].last_successful_results
+    assert result.corridor_summary.iloc[0].median_total_cost == pytest.approx(4.485)
```

### A4. One check that the fix works

Before the check runs, write the result you expect in one line: for example, a number before and after the
change, or a test that failed before the change and passes now. The prompt of step 6 runs the check and puts
its output in the box. For a check in the browser, write what you selected and copy what the app showed.

**Expected:** After the fix, each quote should show the payout method in the quote table

**Command (from `prof-build-M2`, using its own environment):** `.venv/bin/python -m pytest tests/test_recipient_payout.py -q --tb=short`

```text
.......                                                                  [100%]
7 passed in 30.78s
```

## Part B: the judgements you made, and why

This is the main part. Write it in your own words: an agent must not write it.

- **Start with one or two sentences** on what the agents did and what you decided, corrected or rejected
  yourself.
- **Then write about the decisions that mattered most in this fix:** what you had to decide, what you chose,
  and why that choice is better than the others you could have made.
- **Back each judgement with Part A.** Point to the log entry where you decided ("log entry 3, my decision"),
  and to what shows the result, such as "the diff, the line with the new filter" or "the output in A4". A
  judgement that nothing in Part A supports counts for little, and so does one that you decided only after
  the fix was made.

No form is required for the reasoning: use the one that shows it best, such as a paragraph, a comparison or a
small example with numbers. Describing the change is not enough. Explain your reasons so well that a reader who
would have chosen differently is convinced.

<!-- Where to look for your decisions. A feedback point says when a problem counts as solved, not how to solve
     it, so the choices were yours. For example: a few very large orders distort an average, and you could
     remove them, cap them or show the median; each gives your app's user a different number, so why is yours
     the right one for the decision the user makes? Or: a reviewer agent reported five problems and you acted
     on two; or you removed a chart that you could have repaired. -->

**My judgements:**

The agent added the payout methods and ran the tests. I chose to show them in the same table and checked that they appeared next to each quote.

Having everything in one table helps the user compare the quotes easily and make an informed decision without having to go through extra steps.

**Part A references:** A2, Entry 2 (original choice of approach A and reason); A3, `streamlit_app.py` (payout column beside the channel).

The recipient might not have a bank account and may need to collect cash. So even if the sender uses the internet, they need to know how the recipient will receive the money.

**Part A references:** A2, Entry 17 (this explanation, supplied after the fix); A3, `PAYOUT_NOTE` in `src/rendering.py` (recipient payout distinguished from sender channel).

I checked that the payout method appeared next to each quote in the table. It made it clear how the recipient would receive the money, so I felt the fix was ready.

**Part A references:** A2, Entry 14 (approval to commit and push); Entry 17 (personal-check description, reported afterward); A3, `streamlit_app.py` (visible payout column).

Matching the payout methods to the source data mattered most to me because showing a method is only useful if it is correct. The visual check alone would not confirm that.

**Part A references:** A2, Entry 17 (reflection after testing); A3, `test_results_preserve_each_source_payout_method` (source matching by quote ID); A4 (passing check output).
