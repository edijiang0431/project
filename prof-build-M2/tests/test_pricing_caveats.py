"""Decision-facing cautions for unusual published quote values."""
from pathlib import Path

import pandas as pd
from streamlit.testing.v1 import AppTest

from src.contracts import RELEVANCE, ScoringWeights
from src.dashboard_presentation import pricing_caveats
from src.dashboard_workflow import DashboardSession
from src.load_data import load_data, load_preparation_metadata


def test_real_mexico_negative_quote_and_bangladesh_reference_gap():
    path = Path(__file__).resolve().parents[1] / 'data' / 'rpw_usa_clean.csv.gz'
    preparation = load_preparation_metadata(str(path) + '.validation.json', path)
    quotes = load_data(path, preparation)
    results = DashboardSession(quotes, preparation).analyze(
        ['2025_3Q'], ['MEX', 'BGD'], 200, ScoringWeights(),
        pd.DataFrame(columns=RELEVANCE),
    )

    messages = pricing_caveats(results, quotes)

    assert any('Mexico' in message and '-2.44%' in message and '1212256148' in message for message in messages)
    assert any('Bangladesh' in message and '127' in message and '121.6' in message for message in messages)


def test_dashboard_displays_caveats_with_selected_results():
    root = Path(__file__).resolve().parents[1]
    path = root / 'data' / 'rpw_usa_clean.csv.gz'
    preparation = load_preparation_metadata(str(path) + '.validation.json', path)
    quotes = load_data(path, preparation)
    app = AppTest.from_file(str(root / 'streamlit_app.py'), default_timeout=60)
    app.session_state['analysis_session'] = DashboardSession(quotes, preparation)
    app.run()
    app.multiselect(key='destinations').set_value(['MEX', 'BGD'])
    app.button(key='update').click().run()

    assert not app.exception
    warning_text = ' '.join(item.value for item in app.warning)
    assert 'Mexico' in warning_text and '-2.44%' in warning_text
    assert 'Bangladesh' in warning_text and '121.6' in warning_text
