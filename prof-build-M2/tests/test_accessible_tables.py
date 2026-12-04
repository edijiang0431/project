"""Readable semantic cells plus raw-value sorting/pagination; no screen-reader claim."""
from html.parser import HTMLParser
from pathlib import Path

import pandas as pd
import pytest
from streamlit.testing.v1 import AppTest

from src.accessible_tables import PAGE_SIZE, page_positions, semantic_table
from src.dashboard_display import readable_frame
from src.contracts import SCHEMAS
from tests.test_dashboard import app_for

APP = Path(__file__).resolve().parents[1] / 'streamlit_app.py'


class Cells(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.headers, self.cells, self.caption = [], [], ''
        self.active = None
        self.feed(markup)

    def handle_starttag(self, tag, attrs):
        if tag in ('th', 'td', 'caption'):
            self.active = tag
            if tag == 'th':
                assert dict(attrs)['scope'] == 'col'

    def handle_data(self, data):
        if self.active == 'th': self.headers.append(data)
        if self.active == 'td': self.cells.append(data)
        if self.active == 'caption': self.caption += data

    def handle_endtag(self, tag):
        if tag == self.active: self.active = None


def markup(app, name):
    return next(item.proto.body for item in app.get('html') if '<caption>' + name + '</caption>' in item.proto.body)


def test_sort_uses_raw_values_missing_last_and_stable_positions():
    data = pd.DataFrame({'service_id': list('ABCDEF'), 'cost': [10., 2., 2., None, -.0004, 4.485],
                         'date': pd.to_datetime(['2025-03-01', '2024-12-01', '2025-01-01', None, '2023-01-01', '2025-02-01'])},
                        index=[8, 8, 2, 3, 4, 5])
    before = data.copy(deep=True)
    assert page_positions(data) == list(range(6))
    assert page_positions(data, 'cost') == [4, 1, 2, 5, 0, 3]
    assert page_positions(data, 'cost', descending=True) == [0, 5, 1, 2, 4, 3]
    assert page_positions(data, 'date') == [4, 1, 2, 5, 0, 3]
    pd.testing.assert_frame_equal(data, before)


def test_preformatted_dates_are_compared_as_dates():
    data = pd.DataFrame({'service_id': ['October', 'February', 'missing'],
                         'collection_date': ['10/1/2024', '2/1/2024', None]}, dtype=object)
    assert page_positions(data, 'collection_date') == [1, 0, 2]
    assert page_positions(data, 'collection_date', descending=True) == [0, 1, 2]
    assert data.collection_date.tolist() == ['10/1/2024', '2/1/2024', None]


@pytest.mark.parametrize('sort_by,descending', [(None, False), ('cost', False), ('cost', True)])
def test_pagination_covers_all_rows_once(sort_by, descending):
    data = pd.DataFrame({'service_id': [f'id-{n}' for n in range(103)],
                         'cost': [None if n % 11 == 0 else float(n % 17) for n in range(103)]})
    all_positions = []
    for page in range(1, 6):
        positions = page_positions(data, sort_by, descending, page)
        assert len(positions) == (PAGE_SIZE if page < 5 else 3)
        all_positions.extend(positions)
    assert len(set(all_positions)) == len(data)
    assert set(all_positions) == set(range(len(data)))
    known = list(range(len(data)))
    if sort_by:
        known = sorted(known, key=lambda i: (pd.isna(data.cost[i]),
                       0 if pd.isna(data.cost[i]) else data.cost[i] * (-1 if descending else 1)))
    assert all_positions == known
    assert data.iloc[all_positions].service_id.nunique() == 103


def test_semantic_cells_reuse_precision_labels_missing_and_escape_html():
    data = pd.DataFrame({'service_id': ['<script>alert(1)</script>', 'unknown'],
                         'total_cost_pct': [4.484999999999999, None],
                         'transfer_fee_usd': [1.1799999999999997, None],
                         'observations': [29542, 1], 'coverage_pct': [100 / 3, None]})
    before = data.copy(deep=True)
    html = semantic_table(data, [0, 1], 'Quotes <&>', undisclosed=pd.Series([False, True]))
    parsed = Cells(html)
    assert parsed.caption == 'Quotes <&>'
    assert parsed.headers == ['Service ID', 'Total cost (%)', 'Transfer fee (USD)', 'Eligible cost quotes', 'Quotes with eligible total cost (%)']
    assert parsed.cells == ['<script>alert(1)</script>', '4.485', '1.18', '29,542', '33.333',
                            'unknown', 'Unknown: non-transparent', 'Unavailable', '1', 'Unavailable']
    assert '<script>' not in html
    assert 'role="region"' in html and 'tabindex="0"' in html
    pd.testing.assert_frame_equal(data, before)


def test_precision_is_shared_across_pages_and_tiny_negatives_keep_sign():
    data = pd.DataFrame({'campaign_priority_score': [.123456789011] * 25 + [.123456789012],
                         'total_cost_pct': [-.0004] * 26})
    first = readable_frame(data, page_positions(data, page=1))
    last = readable_frame(data, page_positions(data, page=2))
    assert first['Campaign priority score'].iloc[0] == '0.123456789011'
    assert last['Campaign priority score'].iloc[0] == '0.123456789012'
    assert last['Total cost (%)'].iloc[0] == '-0.0004'


def test_provider_companion_scope_sort_pages_and_saved_guards():
    app = AppTest.from_file(str(APP), default_timeout=60).run()
    assert not app.exception
    saved = app.session_state['analysis_session'].last_successful_results
    before = {name: getattr(saved, name).copy(deep=True) for name in SCHEMAS}
    assert app.get('html')  # Standard semantic route is present without an opt-in.
    assert not any(item.key.endswith(':show') for item in app.checkbox if item.key)
    assert not app.exception
    assert Cells(markup(app, 'Provider evidence')).headers[0] == 'Service ID'
    assert len(Cells(markup(app, 'Provider evidence')).cells) == 25 * 18
    app.selectbox(key='readable:Provider evidence:sort').select('total_cost_pct').run()
    cells = Cells(markup(app, 'Provider evidence')).cells
    assert cells[:2] == ['1212256148', 'Walmart2World']
    assert cells[7] == '-2.44'
    assert any('negative total cost' in w.value for w in app.warning)
    app.number_input(key='readable:Provider evidence:page').set_value(2).run()
    assert len(Cells(markup(app, 'Provider evidence')).cells) == 21 * 18
    assert any('Rows 26–46 of 46' in c.value for c in app.caption)
    app.text_input(key='provider_search').set_value('MoneyGram 2025 Q3').run()
    assert not app.exception
    assert len(Cells(markup(app, 'Provider evidence')).cells) == 3 * 18
    assert any('Rows 1–3 of 3' in c.value for c in app.caption)
    assert any('Current view-only provider search/filter' in c.value for c in app.caption)
    assert not app.button(key='export').disabled
    assert app.session_state['analysis_session'].last_successful_results is saved
    for name in SCHEMAS:
        pd.testing.assert_frame_equal(getattr(saved, name), before[name])
    app.selectbox(key='amount').select(500).run()
    assert app.button(key='export').disabled
    assert app.session_state['analysis_session'].last_successful_results is saved
    assert any('differ from the displayed results' in w.value for w in app.warning)


def test_cautions_remain_near_open_pooled_and_quarterly_companions(quotes, prep):
    app = app_for(quotes, prep)
    app.multiselect(key='destinations').set_value([])
    app.multiselect(key='periods').set_value([])
    app.button(key='update').click().run()
    assert '<table' in markup(app, 'Corridor comparison')
    assert '<table' in markup(app, 'Usable-cost coverage')
    assert '<table' in markup(app, 'Quarterly values and gaps')
    assert not app.exception
    assert any('Mexico: 3 eligible cost quotes' in w.value for w in app.tabs[0].warning)
    assert any('Mexico: 2024 Q1 (2), 2024 Q2 (1)' in w.value for w in app.tabs[1].warning)
    assert any('No eligible cost quotes' in item.value and 'India: 2024 Q2 (0)' in item.value for item in app.tabs[1].info)
    # Standard views share one grouped warning and a separate zero-quote note.
    assert sum(w.value.count('Treat quarterly medians based on 1–5 eligible cost quotes cautiously') for w in app.tabs[1].warning) == 1
    assert not any('India: 2024 Q2 (0)' in w.value for w in app.tabs[1].warning)
    assert any('apply to all quarterly tables below' in w.value for w in app.tabs[1].warning)
    assert Cells(markup(app, 'Usable-cost coverage')).cells[8:16] == [
        'India', '2024_2Q', '0', '1', '0', '0', '1', 'No usable cost']
    assert 'Unavailable' in Cells(markup(app, 'Quarterly values and gaps')).cells
