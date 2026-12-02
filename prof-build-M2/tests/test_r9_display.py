"""R9 startup state and presentation precision, independent of scoring formulas."""
from pathlib import Path

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest
import pyarrow as pa

from src.contracts import SCHEMAS
from src.dashboard_display import display_table, number
from src.dashboard_presentation import COST_MODE, default_weights
from src.dashboard_workflow import DashboardSession
from src.contracts import RELEVANCE

APP = Path(__file__).resolve().parents[1] / 'streamlit_app.py'


def test_startup_once_and_explicit_update(quotes, prep, monkeypatch):
    original = DashboardSession.analyze
    calls = []

    def tracked(self, *args, **kwargs):
        calls.append((args, kwargs))
        return original(self, *args, **kwargs)

    monkeypatch.setattr(DashboardSession, 'analyze', tracked)
    app = AppTest.from_file(str(APP), default_timeout=60)
    app.session_state['analysis_session'] = DashboardSession(quotes, prep)
    app.run()
    assert not app.exception
    assert len(calls) == 1
    saved = app.session_state['analysis_session'].last_successful_results
    assert saved.metadata.transfer_amount_usd == 200
    assert not app.button(key='export').disabled
    app.run()
    app.selectbox(key='amount').select(500).run()
    assert len(calls) == 1
    assert app.session_state['analysis_session'].last_successful_results is saved
    assert app.button(key='export').disabled
    assert any('differ from the displayed results' in w.value for w in app.warning)
    app.button(key='update').click().run()
    assert not app.exception
    assert len(calls) == 2
    assert not app.button(key='export').disabled
    assert app.session_state['analysis_session'].last_successful_results.metadata.transfer_amount_usd == 500


def test_initial_failure_requires_explicit_retry(quotes, prep, monkeypatch):
    original = DashboardSession.analyze
    calls = []

    def fail_once(self, *args, **kwargs):
        calls.append(True)
        if len(calls) == 1:
            raise ValueError('fixture loading problem')
        return original(self, *args, **kwargs)

    monkeypatch.setattr(DashboardSession, 'analyze', fail_once)
    app = AppTest.from_file(str(APP), default_timeout=60)
    app.session_state['analysis_session'] = DashboardSession(quotes, prep)
    app.run()
    assert not app.exception
    assert any('Initial analysis could not be created' in e.value and 'retry' in e.value for e in app.error)
    assert app.button(key='export').disabled
    app.run()
    assert len(calls) == 1
    assert app.button(key='export').disabled
    app.button(key='update').click().run()
    assert not app.exception
    assert len(calls) == 2
    assert not app.button(key='export').disabled


def test_startup_preserves_preexisting_saved_analysis(quotes, prep, monkeypatch):
    session = DashboardSession(quotes, prep)
    saved = session.analyze([], ['MEX'], 500, default_weights(COST_MODE),
                            pd.DataFrame(columns=RELEVANCE), scoring_mode=COST_MODE)

    def unexpected(*args, **kwargs):
        pytest.fail('A saved session must not be automatically analyzed again')

    monkeypatch.setattr(DashboardSession, 'analyze', unexpected)
    app = AppTest.from_file(str(APP), default_timeout=60)
    app.session_state['analysis_session'] = session
    app.run()
    assert not app.exception
    assert session.last_successful_results is saved
    assert app.button(key='export').disabled  # New control defaults differ from saved USD 500.
    assert any('differ from the displayed results' in w.value for w in app.warning)


def test_data_load_failure_has_actionable_message(monkeypatch):
    def fail(*args):
        raise OSError('fixture missing file')

    monkeypatch.setattr('src.load_data.load_preparation_metadata', fail)
    app = AppTest.from_file(str(APP)).run()
    assert not app.exception
    assert any('Historical data could not be loaded' in e.value and 'reload' in e.value for e in app.error)
    assert len(app.metric) == 0


@pytest.mark.parametrize('value,decimals,trim,expected', [
    (29542, 0, True, '29,542'), (4.485, 3, True, '4.485'),
    (1.1799999999999997, 3, True, '1.18'), (7.5, 2, False, '7.50'),
    (100 / 3, 3, True, '33.333'), (-0.0004, 3, True, '-0.0004'),
    (-0.0, 2, False, '0.00'), (pd.NA, 3, True, 'Unavailable'),
])
def test_number(value, decimals, trim, expected):
    assert number(value, decimals, trim) == expected


def test_table_labels_values_and_underlying_precision():
    data = pd.DataFrame({
        'fx_margin_usd': [2.8999999999999995, float('nan')],
        'transfer_fee_usd': [7.5, 0.0], 'coverage_pct': [100 / 3, float('nan')],
        'non_transparent_exclusions': [1234, 0],
        'total_cost_pct': [4.485, -0.0004],
        'campaign_priority_score': [0.123456781, 0.123456789],
        'non_transparent_quote_share': [1 / 3, 0],
    })
    before = data.copy(deep=True)
    style = display_table(data)
    rows = style._translate(False, False)['body']
    rendered = [[cell['display_value'] for cell in row if cell['type'] == 'td'] for row in rows]
    assert rendered[0] == ['2.90', '7.50', '33.333', '1,234', '4.485', '0.123456781', '33.333']
    assert rendered[1][:5] == ['Unavailable', '0.00', 'Unavailable', '0', '-0.0004']
    assert rendered[0][5] != rendered[1][5]
    assert list(style.data.columns)[:4] == ['Exchange-rate margin (USD)', 'Transfer fee (USD)',
        'Quotes with eligible total cost (%)', 'Costs excluded: exchange rate undisclosed (quotes)']
    pd.testing.assert_frame_equal(data, before)
    assert style.data.iloc[0, 0] == data.iloc[0, 0]
    assert style.data.iloc[0, 2] == data.iloc[0, 2]


def test_real_startup_numerical_parity_and_serialized_display():
    app = AppTest.from_file(str(APP), default_timeout=60).run()
    assert not app.exception
    session = app.session_state['analysis_session']
    saved = session.last_successful_results
    assert saved.metadata.resolved_periods == ('2025_3Q',)
    assert saved.metadata.transfer_amount_usd == 200
    assert saved.corridor_summary.iloc[0].median_total_cost == pytest.approx(4.485, abs=1e-12)
    expected = DashboardSession(session.quotes, session.preparation).analyze(
        ['2025_3Q'], ['MEX'], 200, default_weights(COST_MODE),
        app.session_state['relevance'], scoring_mode=COST_MODE, calendar_window=())
    for name in SCHEMAS:
        pd.testing.assert_frame_equal(getattr(saved, name), getattr(expected, name))
    comparison = app.dataframe[0]
    assert comparison.value['Median total cost (%)'].iloc[0] == saved.corridor_summary.iloc[0].median_total_cost
    rendered = pa.ipc.open_stream(comparison.proto.arrow_data.styler.display_values).read_pandas()
    assert rendered['Median total cost (%)'].iloc[0] == '4.485'
    assert rendered['Flagged / total quotes (%)'].iloc[0] == '0 / 46 (0%)'
    assert any('-2.44%' in w.value for w in app.warning)
    providers = [d for d in app.dataframe if 'Recipient payout method' in d.value]
    assert providers and len(providers[-1].value) == 46
    assert 'Walmart2World' in providers[-1].value['Provider'].tolist()
    for table in app.dataframe:
        assert not any('_' in col for col in table.value.columns)


def test_undisclosed_and_close_scores_are_display_only():
    data = pd.DataFrame({'total_cost_pct': [float('nan'), 4.485],
                         'exchange_rate_margin': [float('nan'), -0.00001],
                         'campaign_priority_score': [0.123456789011, 0.123456789012]}, index=[9, 3])
    before = data.copy(deep=True)
    style = display_table(data, undisclosed=pd.Series([True, False], index=[9, 3]))
    rows = style._translate(False, False)['body']
    values = [[c['display_value'] for c in row if c['type'] == 'td'] for row in rows]
    assert values == [['Unknown: non-transparent', 'Unknown: non-transparent', '0.123456789011'],
                      ['4.485', '-1e-05', '0.123456789012']]
    pd.testing.assert_frame_equal(data, before)
