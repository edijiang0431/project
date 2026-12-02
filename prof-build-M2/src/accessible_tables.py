"""Optional semantic tables; sorting/paging never changes the saved analysis/grid."""
from html import escape
import math

import pandas as pd
import streamlit as st

from .dashboard_display import column_label, readable_frame

PAGE_SIZE = 25
DATE_COLUMNS = {'collection_date', 'period_start', 'evidence_date', 'relevance_evidence_date'}


def page_positions(data, sort_by=None, descending=False, page=1, page_size=PAGE_SIZE):
    """Stable positional identities, raw-value sort, missing last in either direction."""
    if page_size < 1 or page < 1:
        raise ValueError('Page and page size must be positive')
    positions = data.reset_index(drop=True).index
    if sort_by is not None:
        values = data.reset_index(drop=True)[sort_by]
        # Provider/evidence previews can already carry ISO display dates. Compare
        # date values even there, never their formatted strings.
        if sort_by in DATE_COLUMNS:
            values = pd.to_datetime(values)
        positions = values.sort_values(
            ascending=not descending, kind='stable', na_position='last').index
    start = min((page - 1) * page_size, len(data))
    return list(positions[start:start + page_size])


def semantic_table(data, positions, name, undisclosed=None):
    """Escaped real cells, a caption-derived table name, and scoped column headers."""
    shown = readable_frame(data, positions, undisclosed)
    title = escape(name, quote=True)
    headers = ''.join(f'<th scope="col">{escape(str(c))}</th>' for c in shown)
    rows = ''.join('<tr>' + ''.join(f'<td>{escape(str(value))}</td>' for value in row) + '</tr>'
                   for row in shown.itertuples(index=False, name=None))
    return (f'<section role="region" aria-label="{title} readable table" tabindex="0" '
            'style="overflow-x:auto">'
            '<style>table.rr-readable{border-collapse:collapse;width:100%}'
            '.rr-readable th,.rr-readable td{padding:.4rem;border:1px solid #80808080;text-align:left}'
            '.rr-readable caption{text-align:left;font-weight:bold;padding:.4rem}</style>'
            f'<table class="rr-readable"><caption>{title}</caption>'
            f'<thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table></section>')


def companion(data, name, scope, cautions=(), undisclosed=None):
    """Lazily open a bounded readable view beside an unchanged interactive grid."""
    key = 'readable:' + name
    if not st.checkbox('Show accessible table — ' + name, key=key + ':show'):
        return
    st.caption(scope)
    st.caption('These cells use readable display values. Original table order preserves the saved ranking or provider view order. '
               'Grid header sorting is separate. Sorting and paging here affect only this companion. '
               'Use the interactive table CSV or saved briefing for machine-readable values; copying these cells copies rounded text.')
    if cautions:
        st.warning('\n\n'.join(cautions))
    if data.empty:
        st.info('Rows 0–0 of 0. No records for this view; no values have been substituted.')
        return

    def first_page():
        st.session_state[key + ':page'] = 1

    options = [None, *data.columns]
    if st.session_state.get(key + ':sort') not in options:
        st.session_state[key + ':sort'] = None
    sort_by = st.selectbox('Sort accessible table — ' + name, options,
                           format_func=lambda col: 'Original table order' if col is None else column_label(col),
                           key=key + ':sort', on_change=first_page)
    descending = st.checkbox('Descending order — ' + name, key=key + ':descending',
                             disabled=sort_by is None, on_change=first_page)
    st.caption('Missing values sort last in either direction. Equal values keep their original row order.')
    pages = math.ceil(len(data) / PAGE_SIZE)
    page_key = key + ':page'
    st.session_state[page_key] = min(max(st.session_state.get(page_key, 1), 1), pages)
    page = st.number_input('Accessible page — ' + name, min_value=1, max_value=pages,
                           step=1, key=page_key) if pages > 1 else 1
    try:
        positions = page_positions(data, sort_by, descending, page)
    except (TypeError, ValueError):
        st.error('This column has incompatible values or invalid dates. Choose another sort column or Original table order.')
        return
    start = (page - 1) * PAGE_SIZE + 1
    st.caption(f'Rows {start:,}–{start + len(positions) - 1:,} of {len(data):,}. '
               f'Page {page:,} of {pages:,}; at most {PAGE_SIZE} rows per page. All rows are available through these pages.')
    st.html(semantic_table(data, positions, name, undisclosed))
