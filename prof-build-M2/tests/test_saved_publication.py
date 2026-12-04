"""Public presentation follows saved results, not pending controls or provider search."""
from pathlib import Path
import pandas as pd
from streamlit.testing.v1 import AppTest
from src.contracts import SCHEMAS
from src.dashboard_presentation import score_publication_suppressed
from tests.test_dashboard import real_data

APP = Path(__file__).resolve().parents[1] / 'streamlit_app.py'

def table_html(app, title):
    return next(item.proto.body for item in app.get('html')
                if '<caption>' + title + '</caption>' in item.proto.body)

def test_policy_and_semantic_results_follow_saved_settings(real_data):
    app = AppTest.from_file(str(APP), default_timeout=60).run()
    assert not app.exception
    session = app.session_state['analysis_session']
    saved = session.last_successful_results
    frozen = {name: getattr(saved, name).copy(deep=True) for name in SCHEMAS}
    assert score_publication_suppressed(saved)
    assert saved.corridor_summary.iloc[0].campaign_priority_score == 0.20973198022378342
    assert not app.dataframe
    assert '<th scope="col">Score</th>' not in table_html(app, 'Corridor comparison')
    assert '<th scope="col">Scoring status</th>' not in table_html(app, 'Corridor comparison')
    assert 'Campaign priority score' not in table_html(app, 'Corridor calculated fields')
    assert not any('<caption>Score contributions</caption>' in item.proto.body for item in app.get('html'))
    app.multiselect(key='periods').set_value(['2017_1Q']).run()
    assert session.last_successful_results is saved
    assert app.button(key='export').disabled
    assert any('differ from the displayed results' in w.value for w in app.warning)
    assert '<th scope="col">Score</th>' not in table_html(app, 'Corridor comparison')
    for name in SCHEMAS:
        pd.testing.assert_frame_equal(getattr(saved, name), frozen[name])
    app.button(key='update').click().run()
    assert not app.exception
    newer = app.session_state['analysis_session'].last_successful_results
    assert newer.metadata.resolved_periods == ('2017_1Q',)
    assert not score_publication_suppressed(newer)
    assert '<th scope="col">Score</th>' in table_html(app, 'Corridor comparison')
    assert 'Campaign priority score' in table_html(app, 'Corridor calculated fields')
    assert any('<caption>Score contributions</caption>' in item.proto.body for item in app.get('html'))
    assert not app.button(key='export').disabled
    assert not app.dataframe
