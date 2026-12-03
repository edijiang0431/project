"""Combined R7 wiring: saved scope, export guards, source binding and precision."""
from dataclasses import replace
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import runpy
from types import SimpleNamespace

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from src.contracts import RELEVANCE, SCHEMAS
from src.dashboard_display import readable_frame
from src.dashboard_presentation import COST_MODE, default_weights
from src.dashboard_workflow import DashboardSession
from src.rendering import body_sections, record_caution_messages
from tests.test_dashboard import real_data, APP


def arguments(periods=(), countries=(), amount=200):
    return (list(periods), list(countries), amount, default_weights(COST_MODE), pd.DataFrame(columns=RELEVANCE))


def test_cautions_cache_bound_to_saved_results_and_export_rejects_other_report(real_data, monkeypatch):
    import src.dashboard_workflow as workflow
    quotes, prep, _ = real_data
    session = DashboardSession(quotes, prep)
    args = arguments(['2023_2Q'], ['NPL'])
    result = session.analyze(*args, scoring_mode=COST_MODE)
    original = workflow.data_cautions
    calls = []
    def tracked(*args):
        calls.append(True)
        return original(*args)
    monkeypatch.setattr(workflow, 'data_cautions', tracked)
    report = session.data_cautions()
    assert session.data_cautions() is report and len(calls) == 1
    frozen = {name: getattr(result, name).copy(deep=True) for name in SCHEMAS}
    notices = record_caution_messages(report)
    assert all(text in notices[0] for text in ('Nepal', '2023 Q2', 'Western Union', '928234770', '100.33%', 'USD 200.66', 'before citation'))
    html = ''.join(body_sections(result, cautions=report))
    assert '100.33' in html and '200.66' in html
    assert 'not assessed for this standalone snapshot' not in html
    for name in SCHEMAS:
        pd.testing.assert_frame_equal(frozen[name], getattr(result, name))
    newer = session.analyze(*arguments(['2023_2Q'], ['NPL'], 500), scoring_mode=COST_MODE)
    assert session.data_cautions().exceeds_principal.empty
    assert len(calls) == 2
    with pytest.raises(ValueError, match='do not belong'):
        body_sections(newer, cautions=report)


def test_plain_caution_headers_money_and_conditional_bound_text():
    frame = pd.DataFrame(dict(fee_usd=[193.22], nominal_amount_usd=[200],
                              published_minus_components_usd=[5.0], conditional_rounding_bound_pp=[.0125],
                              matching_record_count=[1000]))
    readable = readable_frame(frame, [0])
    assert readable.iloc[0].tolist() == ['193.22', '200.00', '5.00', '0.0125', '1,000']
    assert 'Conditional rounding envelope (percentage points)' in readable


def test_fragment_inputs_recheck_changed_file_upload_weights_and_calendar(tmp_path):
    namespace = runpy.run_path(str(APP))
    function = namespace['export_inputs']
    globals_ = function.__globals__
    class State(dict):
        __getattr__ = dict.__getitem__
    state = State(scoring_mode=COST_MODE, cost_weight=2/3, transparency_weight=1/3,
                  periods=['2025_3Q'], destinations=['MEX'], amount=200,
                  relevance=pd.DataFrame(columns=RELEVANCE), evidence_source='Project CSV',
                  evidence_error=None, calendar_window=())
    source = tmp_path / 'project.csv'
    source.write_bytes(b'first')
    state['evidence_token'] = ('Project CSV', sha256(b'first').hexdigest())
    globals_['st'] = SimpleNamespace(session_state=state)
    globals_['EVIDENCE'] = source
    assert function()[-1]
    source.write_bytes(b'changed-without-load')
    assert not function()[-1]
    state.update(evidence_source='Upload CSV', evidence_upload=BytesIO(b'upload'),
                 evidence_token=('Upload CSV', sha256(b'upload').hexdigest()))
    assert function()[-1]
    state['evidence_upload'] = BytesIO(b'another upload')
    assert not function()[-1]
    state.update(scoring_mode=namespace['COMMUNITY_MODE'], relevance_weight=.25,
                 cost_weight=.5, transparency_weight=.25, calendar_window=('2024_4Q', '2025_3Q'))
    args, mode, window, ready = function()
    assert args[3].relevance == .25 and args[3].cost == .5
    assert window == ('2024_4Q', '2025_3Q') and not ready


def test_real_three_row_search_exports_complete_saved_result_and_preserves_stale_guard(real_data):
    quotes, prep, _ = real_data
    app = AppTest.from_file(str(APP), default_timeout=60)
    app.session_state['analysis_session'] = DashboardSession(quotes, prep)
    app.run()
    assert not app.exception
    saved = app.session_state['analysis_session'].last_successful_results
    app.text_input(key='provider_search').set_value('MoneyGram 2025 Q3').run()
    assert any('Showing 3 of 46 matching quotes' in str(c.value) for c in app.caption)
    app.button(key='export').click().run()
    assert not app.exception
    html = app.session_state['export_artifact'][1].decode('utf-8')
    assert 'Showing 46 of 46 service rows' in html
    assert '2 of 46 selected historical quotes' in html
    assert 'Recipient payout method' in html and 'Walmart2World' in html
    assert app.session_state['analysis_session'].last_successful_results is saved
    app.selectbox(key='amount').set_value(500).run()
    assert app.button(key='export').disabled
    assert not app.download_button or not any(b.key == 'download' for b in app.download_button)
    assert app.session_state['analysis_session'].last_successful_results is saved
    app.button(key='update').click().run()
    assert not app.exception and not app.button(key='export').disabled
    assert app.session_state['analysis_session'].last_successful_results.metadata.transfer_amount_usd == 500


def test_source_free_export_keeps_e1_but_does_not_claim_retained_field_audit(real_data):
    quotes, prep, _ = real_data
    session = DashboardSession(quotes, prep)
    result = session.analyze(*arguments(['2023_2Q'], ['NPL']), scoring_mode=COST_MODE)
    html = ''.join(body_sections(result))
    assert '100.33' in html and '200.66' in html
    assert 'not assessed for this standalone snapshot' in html
