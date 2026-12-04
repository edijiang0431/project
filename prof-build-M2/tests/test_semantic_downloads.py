"""Standard semantic output and lossless current-view CSV contracts."""
from io import BytesIO

import pandas as pd
import pytest

from src.accessible_tables import csv_bytes, page_positions, semantic_table
from tests.test_accessible_tables import Cells


def read_csv(payload):
    assert payload.startswith(b"\xef\xbb\xbf")
    return pd.read_csv(BytesIO(payload), dtype={'Service ID': str}, float_precision='round_trip')


def test_real_dom_text_and_csv_preserve_different_precision_contracts():
    data = pd.DataFrame({
        'service_id': ['0002', '0010', 'é-3', 'missing'],
        'counter_minus_internet_percentage_points': [0.5899999999999999, -0.0004, None, None],
        'counter_minus_internet_usd': [1.1799999999999997, -0.0004, None, None],
        'median_total_cost': [4.484999999999999, 2., 10., None],
        'campaign_priority_score': [.123456789011, .123456789012, .123456789011, None],
    })
    before = data.copy(deep=True)
    parsed = Cells(semantic_table(data, list(range(4)), 'Precision <&>'))
    assert parsed.cells[:5] == ['0002', '0.59', '1.18', '4.485', '0.123456789011']
    assert parsed.cells[5:10] == ['0010', '-0.0004', '-0.0004', '2', '0.123456789012']
    assert parsed.cells[-4:] == ['Unavailable'] * 4
    restored = read_csv(csv_bytes(data))
    assert restored['Service ID'].tolist() == data.service_id.tolist()
    for original, label in zip(data.columns[1:], parsed.headers[1:]):
        pd.testing.assert_series_equal(restored[label], data[original], check_names=False)
    # Stable close-score ordering uses raw values, including the equal first/third rows.
    assert read_csv(csv_bytes(data, 'campaign_priority_score'))['Service ID'].tolist() == ['0002', 'é-3', '0010', 'missing']
    assert read_csv(csv_bytes(data, 'median_total_cost'))['Service ID'].tolist() == ['0010', '0002', 'é-3', 'missing']
    pd.testing.assert_frame_equal(data, before)


@pytest.mark.parametrize('descending', [False, True])
def test_csv_matches_all_103_paged_rows_and_leaves_saved_view_unchanged(descending):
    data = pd.DataFrame({'service_id': [f'id-{n}' for n in range(103)],
                         'total_cost_pct': [None if n % 11 == 0 else float(n % 17) for n in range(103)]})
    before = data.copy(deep=True)
    positions = sum((page_positions(data, 'total_cost_pct', descending, page) for page in range(1, 6)), [])
    dom_ids = []
    for page in range(1, 6):
        parsed = Cells(semantic_table(data, page_positions(data, 'total_cost_pct', descending, page), 'All pages'))
        dom_ids.extend(parsed.cells[::2])
    restored = read_csv(csv_bytes(data, 'total_cost_pct', descending))
    assert restored['Service ID'].tolist() == dom_ids == data.iloc[positions].service_id.tolist()
    assert len(restored) == restored['Service ID'].nunique() == 103
    assert read_csv(csv_bytes(data))['Service ID'].tolist() == data.service_id.tolist()
    pd.testing.assert_frame_equal(data, before)


def test_csv_disclosure_mask_missing_dates_utf8_and_raw_share_units():
    data = pd.DataFrame({'service_id': ['001', '002', '003'],
                         'provider': ['Éxito', '銀行', 'Missing'],
                         'collection_date': ['10/1/2024', '2/1/2024', None],
                         'total_cost_pct': [4.485, .59, None],
                         'exchange_rate_margin': [.123456789012, -.0004, None],
                         'non_transparent_quote_share': [1 / 3, 0., None]}, index=[9, 3, 7])
    mask = pd.Series([True, False, False], index=data.index)
    before = data.copy(deep=True)
    restored = read_csv(csv_bytes(data, 'collection_date', undisclosed=mask))
    assert restored['Service ID'].tolist() == ['002', '001', '003']
    assert restored.Provider.tolist() == ['銀行', 'Éxito', 'Missing']
    assert restored['Quote collection date'].iloc[:2].tolist() == ['2/1/2024', '10/1/2024']
    assert restored['Total cost (%)'].iloc[0] == .59
    assert restored['Exchange-rate margin (%)'].iloc[0] == -.0004
    assert restored[['Total cost (%)', 'Exchange-rate margin (%)']].iloc[1:].isna().all().all()
    assert restored['Quotes without disclosed exchange rate (0 to 1)'].iloc[1] == 1 / 3
    assert read_csv(csv_bytes(data, 'collection_date', True))['Service ID'].tolist() == ['001', '002', '003']
    pd.testing.assert_frame_equal(data, before)


def test_empty_csv_retains_meaningful_headers():
    restored = read_csv(csv_bytes(pd.DataFrame(columns=['service_id', 'total_cost_pct'])))
    assert list(restored) == ['Service ID', 'Total cost (%)']
    assert restored.empty


def test_current_view_download_follows_sort_all_pages_filter_and_saved_state(monkeypatch):
    from pathlib import Path
    from streamlit.testing.v1 import AppTest
    import src.accessible_tables as tables
    from src.contracts import SCHEMAS
    captured = {}
    original = tables.st.download_button

    def capture(label, data, **kwargs):
        if kwargs.get('key') == 'readable:Provider evidence:csv':
            captured['csv'] = data
        return original(label, data, **kwargs)

    monkeypatch.setattr(tables.st, 'download_button', capture)
    app = AppTest.from_file(str(Path(__file__).resolve().parents[1] / 'streamlit_app.py'), default_timeout=60).run()
    assert not app.exception
    saved = app.session_state['analysis_session'].last_successful_results
    before = {name: getattr(saved, name).copy(deep=True) for name in SCHEMAS}
    initial = read_csv(captured['csv'])
    assert len(initial) == initial['Service ID'].nunique() == 46
    from src.dashboard_presentation import recent_provider_rows
    assert initial['Service ID'].tolist() == recent_provider_rows(saved).service_id.astype(str).tolist()
    app.selectbox(key='readable:Provider evidence:sort').select('total_cost_pct').run()
    ordered = read_csv(captured['csv'])
    pd.testing.assert_frame_equal(ordered, initial.sort_values('Total cost (%)', kind='stable', na_position='last').reset_index(drop=True))
    all_pages_payload = captured['csv']
    app.number_input(key='readable:Provider evidence:page').set_value(2).run()
    assert not app.exception
    assert captured['csv'] == all_pages_payload
    assert any('all 46 rows across all pages' in c.value and 'raw values, ascending' in c.value for c in app.caption)
    app.text_input(key='provider_search').set_value('MoneyGram 2025 Q3').run()
    filtered = read_csv(captured['csv'])
    assert len(filtered) == 3
    assert filtered.Provider.eq('MoneyGram').all()
    assert set(filtered['Service ID']) <= set(initial['Service ID'])
    app.selectbox(key='amount').select(500).run()
    assert app.button(key='export').disabled
    assert len(read_csv(captured['csv'])) == 3
    assert app.session_state['analysis_session'].last_successful_results is saved
    for name in SCHEMAS:
        pd.testing.assert_frame_equal(getattr(saved, name), before[name])
