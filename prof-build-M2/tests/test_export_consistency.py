"""Verify that a standalone briefing carries the saved analysis and its cautions."""
from xml.etree import ElementTree

import pandas as pd
import pytest

from src.contracts import RELEVANCE, SCHEMAS
from src.dashboard_presentation import COST_MODE, default_weights
from src.dashboard_workflow import DashboardSession
from src.export_briefing import export_briefing
from tests.test_dashboard_improvements import analyze


def test_briefing_cautions_and_numbers_match_saved_analysis(quotes, prep, tmp_path):
    quotes.loc[0, 'cc1_total_cost_pct'] = -2.44
    quotes.loc[0, 'firm'] = 'Provider <A> & Co.'
    quotes.loc[0, 'pickup_method'] = 'Cash'
    result = analyze(quotes, prep)
    saved = {name: getattr(result, name).copy(deep=True) for name in SCHEMAS}
    html = export_briefing(result, tmp_path).read_text(encoding='utf-8')

    assert 'Mexico: 1 of 3 selected historical quotes have a negative total cost.' in html
    assert 'Lowest: -2.44% (service 0, 2024 Q1)' in html
    ranking = html.split('<h2>Corridor comparison</h2>', 1)[1].split('<details>', 1)[0]
    assert 'Mexico: 3 eligible cost quotes' in ranking
    assert 'India: 2 eligible cost quotes' in ranking
    # Zero disclosure contribution: publish costs and evidence, withhold score/status.
    assert '<th>Score</th>' not in ranking
    assert '<th>Scoring status</th>' not in ranking
    assert 'Combined score withheld' in ranking
    assert result.corridor_summary.campaign_priority_score.max() == pytest.approx(2 / 3)
    assert '<td>0 / 3 (0%)</td>' in ranking
    quarterly = html.split('<h2>Quarter-specific evidence</h2>', 1)[1].split('<img', 1)[0]
    assert 'Mexico: 2024 Q1 (2), 2024 Q2 (1)' in quarterly
    assert 'India: 2024 Q1 (2)' in quarterly
    assert 'India: 2024 Q2 (0)' in quarterly.split('No eligible cost quotes; no median is available for', 1)[1]
    assert 'Showing 6 of 6 service rows' in html
    evidence = html.split('<h2>Service-level provider evidence</h2>', 1)[1]
    table = ElementTree.fromstring('<table' + evidence.split('<table', 1)[1].split('</table>', 1)[0] + '</table>')
    headers = [cell.text for cell in table.findall('thead/tr/th')]
    columns = ['service_id', 'provider', 'reporting_period', 'Recipient payout method', 'total_cost_pct']
    indices = [headers.index(column) for column in columns]
    exported = [tuple(row[index].text for index in indices) for row in table.findall('tbody/tr')]
    expected = [
        (row.service_id, row.provider, row.reporting_period,
         row.pickup_method if pd.notna(row.pickup_method) else 'Unavailable',
         format(row.total_cost_pct, '.17g') if pd.notna(row.total_cost_pct) else 'Unknown—missing value')
        for row in saved['provider_details'].itertuples()
    ]
    assert exported == expected
    for name, frame in saved.items():
        pd.testing.assert_frame_equal(getattr(result, name), frame)


@pytest.mark.parametrize(('amount', 'provider_rate_field'), [(200, 'cc1_lcu_fx_rate'), (500, 'cc2_lcu_fx_rate')])
def test_rate_fields_do_not_replace_published_margins_and_costs(quotes, prep, amount, provider_rate_field):
    args = ([], [], amount, default_weights(COST_MODE), pd.DataFrame(columns=RELEVANCE))
    before = DashboardSession(quotes, prep).analyze(*args, scoring_mode=COST_MODE)
    # Deliberately inconsistent inputs distinguish published values from derived values.
    quotes['inter_lcu_bank_fx'] = 20.0
    quotes[provider_rate_field] = 15.0
    after = DashboardSession(quotes, prep).analyze(*args, scoring_mode=COST_MODE)

    for name in SCHEMAS:
        pd.testing.assert_frame_equal(getattr(after, name), getattr(before, name))
