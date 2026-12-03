"""Large-grid transport keeps Arrow numerics and explicit missing explanations."""
import json
import math

import pandas as pd
import pyarrow as pa
from streamlit.testing.v1 import AppTest

from src.dashboard_display import numeric_grid, readable_frame


def test_numeric_transport_preserves_rows_precision_ids_and_eligibility():
    data = pd.DataFrame({
        'service_id': ['A', 'B', 'C'],
        'total_cost_pct': [4.484999999999999, 8.0, -0.0004],
        'exchange_rate_margin': [1.1799999999999997, 2.0, None],
        'transfer_fee_usd': [7.5, None, 0.0],
        'observations': [29542, 0, 1],
        'unscored_reasons': [(), ('Missing evidence',), ()],
    }, index=[9, 3, 7])
    before = data.copy(deep=True)
    unknown = pd.Series([True, False, False], index=[3, 7, 9])
    frame, config, explanation = numeric_grid(data, unknown)
    assert len(frame) == len(data)
    assert frame['Service ID'].tolist() == ['A', 'B', 'C']
    assert frame['Total cost (%)'].iloc[0] == data.total_cost_pct.iloc[0]
    assert math.isnan(frame['Total cost (%)'].loc[3])
    assert math.isnan(frame['Exchange-rate margin (%)'].loc[3])
    assert frame['Total cost (%)'].loc[7] == -0.0004
    assert frame['Scoring status'].tolist() == ['Available', 'Missing evidence', 'Available']
    assert all(pd.api.types.is_numeric_dtype(frame[c]) for c in config)
    assert config['Eligible cost quotes']['type_config']['format'] == '%,d'
    assert config['Transfer fee (USD)']['type_config']['format'] == '%,.2f'
    tiny_format = config['Total cost (%)']['type_config']['format']
    assert tiny_format.endswith('g')
    assert tiny_format % -0.0004 == '-0.0004'
    assert tiny_format % data.total_cost_pct.iloc[0] == '4.485'
    assert 'Unavailable, never zero' in explanation
    assert 'Unknown: non-transparent' in explanation
    assert 'accessible table' in explanation
    assert all(c['help'] == explanation for c in config.values())
    assert readable_frame(data, [1], unknown)['Total cost (%)'].iloc[0] == 'Unknown: non-transparent'
    pd.testing.assert_frame_equal(data, before)


def test_adaptive_scores_share_units_and_tiny_money():
    data = pd.DataFrame({
        'campaign_priority_score': [.123456789011, .123456789012],
        'non_transparent_quote_share': [1 / 3, 0.0],
        'transfer_fee_usd': [-.00000001, 1.1799999999999997],
    })
    frame, config, _ = numeric_grid(data)
    assert config['Campaign priority score']['type_config']['format'] == '%,.12f'
    share = config['Quotes without disclosed exchange rate (%)']['type_config']
    assert share['format'] == 'percent'
    assert share['step'] == .00001
    assert frame['Quotes without disclosed exchange rate (%)'].iloc[0] == 1 / 3
    fmt = config['Transfer fee (USD)']['type_config']['format']
    assert float(fmt % -.00000001) < 0
    assert fmt % data.transfer_fee_usd.iloc[1] == '1.18'


def test_all_rows_use_arrow_without_styler_display_values():
    def render():
        import pandas as pd
        import streamlit as st
        from src.dashboard_display import numeric_grid
        source = pd.DataFrame({'service_id': [f'id-{i}' for i in range(15001)],
                               'total_cost_pct': [4.484999999999999] * 15001})
        frame, config, explanation = numeric_grid(source)
        st.caption(explanation)
        st.dataframe(frame, column_config=config, hide_index=True)

    app = AppTest.from_function(render).run(timeout=30)
    assert not app.exception
    grid = app.dataframe[0]
    assert not grid.proto.arrow_data.styler.display_values
    arrow = pa.ipc.open_stream(grid.proto.arrow_data.data).read_pandas()
    assert len(arrow) == 15001
    assert arrow['Service ID'].iloc[-1] == 'id-15000'
    assert arrow['Total cost (%)'].iloc[-1] == 4.484999999999999
    assert json.loads(grid.proto.columns)['Total cost (%)']['type_config']['format'] == '%,.3f'
