# Release readiness and deployment handoff — 2026-12-02

**Release branch published; deployment is blocked at Streamlit owner sign-in.**
This is release evidence, not the teammate's final validation/response report.
No report, PDF, screenshot or video was rewritten/generated in this task.

## Exact release

- Tested candidate and published release:
  `57465d4a53038c5163b19d8eb3793c6b37fafac8`.
- Source: `integration/module13-team`; target:
  `feature/mvp-change-requests`.
- Prior remote release: `34455962fc2230beee08af89244ee06cf0500d4c`.
- Fresh fetch before release: integration unchanged, release an ancestor,
  23 commits ahead / zero behind, no release-only or newer work to lose.
- Used `git merge --ff-only 57465d4...`, preserving the complete reviewed
  history/attribution and existing report content. Release HEAD equals the tested
  candidate exactly; `git diff --exit-code 57465d4 HEAD` passed. Normal push
  advanced remote3445596→57465d4; remote/HEAD0/0. No force push or main update.
- Release app subtree: `432fbf804a0d4a67be39eaa8966b936545f33bd5`;
  src `cad3548851a3895b5fea9fcd28764982acff0f1c`;
  data `ad364f56f51e4304b984c006e6f3d522fe756851`;
  tests `6519f4d7417897b4c6cd263aa00eed8836bb89d4`.
- Prepared SHA-256 remains
  `fe8d6f2921450494ca27ff9503e50e1d24f53934af1bc4bddb02566bac205910`.

Release evidence is committed on integration separately so the deployment branch
can stay on the exact tested candidate while authentication/live checks are
pending. The evidence commit changes no app/data/test/dependency content.

## Independent readiness checks

Three fresh-context/non-overlapping workers inspected repository ancestry, the
candidate app, and hosting respectively. None edited production files, committed,
pushed or deployed; main owns release and shared notes.

Repository audit confirmed R1/R2/R4/search/O4, R5's current13-group/24,149-check
coverage, R6 evidence, R9/accessible companions, portable R10, saved export cautions
and R7 repairs. Source contributions remain as actual ancestors or verified
equivalent patches; the full history and both notes sets are retained. Historical
screenshots remain historical. No release-only report additions were overwritten.

Independent app reviewer inspected actual diff/code and raw evidence without
implementation conversation or another reviewer's conclusions. No confirmed app
defect. Focused checks: **48 passed in59.60s**, covering startup/state/guards,
search/payout, accessible sorting/pagination, numeric transport and cautions.
Their independent real-data calculations found Cuba4rows, Brazil32rows,
Nepal31rows, India2016Q3/20rows with a two-record matching-profile disclosure,
and DominicanRepublic2016Q4/23rows with one component discrepancy. These are local
observations, not final-live passes.

Main's release run on57465d4:

```text
# prof-build-M2, existing Python3.14.7; UTF-8/no bytecode:
uv sync --locked --check --offline
Resolved126packages; checked118; would make no changes.

.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider --basetemp ../../pytest-release-final-candidate
220 passed in188.32s (0:03:08)
```

Full output: `candidate-57465d4-tests.txt`. Environment/fingerprints are in
`status.json`. No app repair was needed; R5 original-source runs and all mutation
experiments were not replayed. Existing regressions are included in220passes.

## Hosting: observed versus intended

**Observed, read-only:** `https://share.streamlit.io/` shows **Sign in · Streamlit**,
heading **Streamlit Community Cloud**, button **Continue to sign-in**. The known
public URL shows **Zzzz**, **This app has gone to sleep due to inactivity**, and
**Yes, get this app back up!**. No login, wake, settings change, reboot or deployment
was performed during this readiness phase.

**Not observed:** repository, configured branch, entrypoint, runtime, logs or
deployed SHA. The suspected `feature/provider-evidence-search` branch remains
unconfirmed. README text, successful Git push and UI behavior do not establish
hosting configuration or deployment success.

**Intended existing deployment:**

```text
URL: https://project-c2b8ykvnwmkqm8o59iqymy.streamlit.app/
Repository: edijiang0431/project
Branch: feature/mvp-change-requests
Entrypoint: prof-build-M2/streamlit_app.py
Verified local runtime: Python3.14.7; project README requests Python3.14
Dependencies: existing prof-build-M2/uv.lock and matching root requirements.txt
```

Next access step: sign into Streamlit Community Cloud using an existing account
with owner/collaborator access to this app, then return browser control. No
credentials should be pasted into chat. Main will inspect the settings/logs,
update only the existing deployment, and verify startup/deployed SHA where
exposed. Do not create another deployment or infer a branch from feature behavior.

## Required final-live checks — pending, not passing

After hosting source/deployment is verified, use a fresh public/unauthenticated
session where available and record any private-session/tool limitation:

1. Automatic default results and saved-versus-pending Update/export guards.
2. Mexico2025Q3/USD200:4.485%,46quotes; payout information,2negative costs,
   minimum−2.44% Walmart2World1212256148; combined MoneyGram query3records.
3. Cuba same quarter/basket:4eligible quotes and nearby ranking/quarterly cautions.
4. Nepal2023Q2/USD200:31records;928234770/WesternUnion100.33%=USD200.66;
   applicable India duplicate/Dominican component disclosures; normal Brazil
   without irrelevant warnings.
5. Semantic companions: actual accessible text, raw-value sorting, pagination
   and unavailable values; no screen-reader claim unless one is used.
6. One broad selection, all rows, observed responsiveness with no latency promise.
7. Actual live CSV/HTML saves: filtered MoneyGram CSV3 versus complete Mexico
   briefing46; saved settings, IDs/order, payout, numeric values and relevant
   cautions compared to tested/independent evidence. File-capture failure must
   remain distinct from a reproduced application defect.

No local check above substitutes for these live requirements. Previous R7 browser
events/download limitations remain historical; no new live download is claimed.

## Report teammate handoff

- Final intended URL is above; **deployed SHA unverified**, released SHA57465d4.
- Local release tests220pass; independent focused review48pass/no confirmed defect.
- App is **not yet certified ready for final screenshots/video**: owner access,
  deployment-source verification and final-live/download checks remain.
- Preserve report ownership. Reconcile historical R5 counts20,741/23,935 with
  current24,149; distinguish R6 numerical failures/guard evidence, implemented
  R7/R9/R10 from pending report wording; correct obsolete Elena Git/frozen-input
  wording. Prepared-data verification is not original-workbook verification.
- Keep historical screenshots labelled until final-live replacement. Record R3
  tool-comparison/scope rationale and optional-item dispositions accurately;
  do not invent retrospective decisions or mark every feedback point complete.
- Source accuracy, sampling-unit/duplicate causes, component charges/rounding
  and raw reference-rate units remain unresolved, not proven errors or inherent
  unfixable limits. Large HTML latency and grid AX precision/companion distinction
  remain explicit. Do not claim whole-team submission completion.
