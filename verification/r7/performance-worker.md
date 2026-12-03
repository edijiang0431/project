# R7 numeric transport worker — 2026-12-02

## Implemented scope

Changed only `prof-build-M2/src/dashboard_display.py` and added
`prof-build-M2/tests/test_r7_numeric_transport.py`, plus this evidence log.
Existing display_table/readable_frame behavior is preserved. New
`numeric_grid(data, undisclosed=None)` returns `(numeric_frame, column_config,
explanation)`. No calculations, source records, row caps, dependencies, exports
or semantic companions changed. No commit/push/deployment.

Supported NumberColumn formats retain numeric Arrow values, counts with grouping,
money precision, adaptive score precision and percentage scaling without changing
the stored 0..1 share. A column containing tiny nonzero values uses general
notation, with significant digits derived from the largest value and ordinary
decimal precision; this avoids both false negative zero and exposing ordinary
values' binary tails by increasing every fixed decimal count. Money in such a
column can omit trailing zeros. Ordinary fixed formats show trailing zeros.

NumberColumn cannot supply literal per-cell missing text. The nearby returned
caption and each numeric header's help explicitly define blank/dash as Unavailable
and explain undisclosed costs/margins as Unknown: non-transparent. Provider
disclosure status stays present; the unchanged optional companion retains exact
explicit cell wording. Parent accepted this implementation direction and owns
browser acceptance. Numeric transport is intended for grids over 262144 cells;
the threshold switches transport only and never limits rows.

## Focused verification

From prof-build-M2 with PYTHONUTF8=1:

```text
.venv/Scripts/python.exe -B -m pytest -q -p no:cacheprovider
  tests/test_r7_numeric_transport.py tests/test_r9_display.py
  tests/test_accessible_tables.py --basetemp ../../pytest-r7-numeric-worker2
27 passed in 17.05s
```

First run: 1 failed/26 passed because the new test read protobuf column config
from arrow_data.columns instead of the DataFrame's columns field. Confirmed the
installed protobuf schema and corrected that new test accessor; the assertions
on config, full rows and exact Arrow numeric values remain. No existing test
was edited. AppTest verifies 15001 rows without any Styler display_values payload,
exact stored numeric precision and the final service ID; other cases exercise
aligned undisclosed masks, IDs, close scores, percentage config, tiny negatives,
money/count formatting, explanations and unchanged source frames/companion text.

Inspected installed Streamlit1.66.1 NumberColumn documentation and bundled
formatNumber/sprintfjs implementations. Percent format uses Intl percentage
scaling, and step .00001 selects three decimals after scaling. Config printf
supports commas and general notation. This is local source inspection, not a
browser rendering claim. Parent owns broad before/after benchmarks and final
suite/browser acceptance.

## Main-owned grid integration

Import numeric_grid and replace only the table helper's emission:

```python
if data.size > 262144:
    frame, config, explanation = numeric_grid(data, undisclosed)
    st.caption(explanation)
    st.dataframe(frame, column_config=config, hide_index=True, width='stretch')
else:
    styled = display_table(data, undisclosed)
    with pd.option_context('styler.render.max_elements', max(262144, data.size),
                           'styler.render.max_rows', None, 'styler.render.max_columns', None):
        st.dataframe(styled, hide_index=True, width='stretch')
companion(data, name, scope, cautions, undisclosed)
```

## Main-owned export fragment integration

Suggested replacement for the bottom export section: module-level no-argument
fragment, called once from main. It reads widget inputs and hashes the selected
evidence on every invocation; no captured current=True or captured args.
Keep all existing startup, analyze, warnings and show_results code in main.
The existing update/load/mode callbacks keep clearing export_artifact.

```python
def export_inputs():
    state = st.session_state
    mode = state.scoring_mode
    weights = ScoringWeights(state.cost_weight, state.transparency_weight,
                             state.relevance_weight if mode == COMMUNITY_MODE else 0.0)
    args = (state.periods, state.destinations, state.amount, weights, state.relevance)
    source = state.evidence_source
    try:
        if source == ACS_SOURCE:
            token = (source, sha256(ACS_EVIDENCE.read_bytes()).hexdigest())
        elif source == 'Project CSV':
            token = (source, sha256(EVIDENCE.read_bytes()).hexdigest()
                     if EVIDENCE.exists() else 'missing')
        elif source == 'No community evidence':
            token = (source, sha256((','.join(RELEVANCE) + '\n').encode('utf-8')).hexdigest())
        else:
            upload = state.get('evidence_upload')
            token = (source, sha256(upload.getvalue()).hexdigest()) if upload is not None else None
    except OSError:
        token = None
    ready = (token is not None and token == state.get('evidence_token')
             and not state.get('evidence_error'))
    return args, mode, state.get('calendar_window', ()), ready


@st.fragment
def export_controls():
    session = st.session_state.analysis_session
    args, mode, window, evidence_ready = export_inputs()
    current = evidence_ready and session.matches(*args, scoring_mode=mode,
                                                calendar_window=window)
    if not current:
        st.session_state.pop('export_artifact', None)
    st.subheader('Offline HTML briefing')
    st.caption('Create and download the exact saved analysis, with mode, weights, applied evidence, complete provider rows and embedded static charts. View-only search, sort and chart scale do not change the export.')
    if st.button('Create HTML briefing', key='export', disabled=not current):
        try:
            path = session.export(*args, output_dir=ROOT / 'exports',
                                  scoring_mode=mode, calendar_window=window)
            st.session_state.export_artifact = (path.name, path.read_bytes())
            st.success(f'Briefing created locally: {path.name}')
        except (ValueError, OSError) as exc:
            st.session_state.pop('export_artifact', None)
            st.error(str(exc))
    if current and 'export_artifact' in st.session_state:
        name, content = st.session_state.export_artifact
        st.download_button('Download HTML briefing', content, file_name=name,
                           mime='text/html', key='download', on_click='ignore')
```

`session.export` independently rechecks matches before HTML construction. Main
must still call session.matches for its saved-result stale warning. No export
serializer changes are proposed. Fresh timestamps/UUIDs remain exporter-owned.
The fragment suggestion is not installed or worker-tested; main owns its tests,
including current widget args/evidence changes, invalid updates, preset callbacks,
and proving result rendering does not repeat on an export fragment invocation.
