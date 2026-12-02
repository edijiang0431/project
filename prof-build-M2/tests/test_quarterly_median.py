"""R6: quarterly medians must resist skew and stay separate from pooled costs."""
import pandas as pd
import pytest

from src.contracts import RELEVANCE, period_start
from src.dashboard_presentation import COST_MODE, default_weights
from src.dashboard_workflow import DashboardSession


@pytest.mark.parametrize(
    'quarter, expected_median, eligible_count, total_count',
    [('2024_1Q', 1.0, 3, 5), ('2024_2Q', 15.0, 4, 6)],
)
def test_quarterly_median_uses_each_quarters_eligible_quotes(
    quotes, prep, quarter, expected_median, eligible_count, total_count,
):
    # Q1: sorted eligible costs [1, 1, 9], median 1, mean 11/3.
    # Q2: sorted eligible costs [10, 10, 20, 80], median 15, mean 30.
    # Pooling both quarters gives median 10, wrong for either quarterly point.
    # Each quarter also contains a transparent missing cost and an opaque cost.
    costs_by_quarter = {
        '2024_1Q': [(1.0, 'yes'), (1.0, 'yes'), (9.0, 'yes'),
                    (float('nan'), 'yes'), (1000.0, 'no')],
        '2024_2Q': [(10.0, 'yes'), (10.0, 'yes'), (20.0, 'yes'),
                    (80.0, 'yes'), (float('nan'), 'yes'), (1000.0, 'no')],
    }
    rows = []
    for period, costs in costs_by_quarter.items():
        for cost, transparent in costs:
            row = quotes.iloc[0].copy(deep=True)
            row['id'] = f'quarterly-{len(rows)}'
            row['period'] = period
            row['period_start'] = period_start(period)
            row['date'] = period_start(period) + pd.Timedelta(days=14)
            row['cc1_total_cost_pct'] = cost
            row['transparent'] = transparent
            rows.append(row)
    selected = pd.DataFrame(rows).sample(frac=1, random_state=13).reset_index(drop=True)

    # Exercise the same executed-results path as the Streamlit app, without UI.
    results = DashboardSession(selected, prep).analyze(
        ['2024_1Q', '2024_2Q'], ['MEX'], 200, default_weights(COST_MODE),
        pd.DataFrame(columns=RELEVANCE), scoring_mode=COST_MODE,
    )

    quarterly = results.period_summary.set_index('reporting_period')
    assert quarterly.index.is_unique
    assert set(quarterly.index) == {'2024_1Q', '2024_2Q'}
    assert set(quarterly.destination_code) == {'MEX'}
    assert results.metadata.matching_row_count == 11
    point = quarterly.loc[quarter]
    assert point.observations == eligible_count
    assert point.total_quotes == total_count
    assert point.non_transparent_quotes == 1
    assert point.non_transparent_quote_share == pytest.approx(1 / total_count)
    assert point.median_total_cost == pytest.approx(expected_median)
