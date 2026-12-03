"""Saved-selection disclosure boundaries and known prepared-record examples."""
from dataclasses import replace
from pathlib import Path

import pandas as pd
import pytest

from src.contracts import RELEVANCE, SCHEMAS
from src.dashboard_presentation import COST_MODE, default_weights
from src.dashboard_workflow import DashboardSession
from src.data_cautions import data_cautions, published_cost_exceeds_principal
from src.load_data import load_data, load_preparation_metadata


def analyze(quotes, prep, amount=200, periods=(), countries=()):
    return DashboardSession(quotes, prep).analyze(list(periods), list(countries), amount,
        default_weights(COST_MODE), pd.DataFrame(columns=RELEVANCE), scoring_mode=COST_MODE)


@pytest.fixture(scope='module')
def real_source():
    path = Path(__file__).resolve().parents[1] / 'data/rpw_usa_clean.csv.gz'
    prep = load_preparation_metadata(str(path) + '.validation.json', path)
    return load_data(path, prep), prep


@pytest.mark.parametrize('amount,prefix', [(200, 'cc1'), (500, 'cc2')])
def test_exceeds_boundary_missing_transparency_and_multiple_rows(quotes, prep, amount, prefix):
    costs = [100, 100.01, 125, None, 200, -4]
    quotes[prefix + '_total_cost_pct'] = costs
    quotes.loc[4, 'transparent'] = 'no'
    quotes[prefix + '_lcu_amount'] = amount
    result = analyze(quotes, prep, amount)
    before = {name: getattr(result, name).copy(deep=True) for name in SCHEMAS}
    source_before = quotes.copy(deep=True)
    report = data_cautions(result, quotes, prep)
    flagged = report.exceeds_principal.set_index('service_id')
    assert set(flagged.index) == {'1', '2'}
    assert flagged.loc['1', 'total_cost_pct'] == 100.01
    assert flagged.loc['2', 'published_total_usd'] == amount * 1.25
    assert '2 selected quotes' in report.sections()[0][0]
    assert 'accuracy has not been independently established' in report.sections()[0][1]
    assert 'before citation' in report.sections()[0][1]
    for name, frame in before.items():
        pd.testing.assert_frame_equal(frame, getattr(result, name))
    pd.testing.assert_frame_equal(quotes, source_before)


def test_nepal_saved_selection_basket_and_unaffected_selections(real_source):
    quotes, prep = real_source
    result = analyze(quotes, prep, periods=['2023_2Q'], countries=['NPL'])
    report = data_cautions(result, quotes, prep)
    assert len(report.exceeds_principal) == 1
    row = report.exceeds_principal.iloc[0]
    assert (row.receiving_country, row.reporting_period, row.provider, row.service_id) == (
        'Nepal', '2023_2Q', 'Western Union', '928234770')
    assert row.total_cost_pct == pytest.approx(100.33)
    assert row.published_total_usd == pytest.approx(200.66)
    assert report.component_residuals.empty  # Nepal components agree, despite >100%.
    for amount, periods, countries in [(500, ['2023_2Q'], ['NPL']),
            (200, ['2025_3Q'], ['NPL']), (200, ['2023_2Q'], ['MEX'])]:
        unaffected = data_cautions(analyze(quotes, prep, amount, periods, countries), quotes, prep)
        assert unaffected.exceeds_principal.empty


def test_identical_profiles_require_every_retained_field_and_keep_all_rows(quotes, prep):
    # Same selected-basket provider display is insufficient: an unshown note or
    # an OTHER basket's value distinguishes retained profiles.
    rows = pd.concat([quotes.iloc[[0]].copy() for _ in range(4)], ignore_index=True)
    rows.id = ['a', 'b', 'c', 'd']
    rows.loc[2, 'note2'] = 'Different note'
    rows.loc[3, 'cc2_total_cost_pct'] = 99
    result = analyze(rows, prep)
    report = data_cautions(result, rows, prep)
    assert set(report.identical_profiles.service_id) == {'a', 'b'}
    assert report.identical_profiles.matching_record_count.tolist() == [2, 2]
    assert len(result.provider_details) == 4
    assert 'may not represent distinct sampling units' in report.sections()[0][1]


@pytest.mark.parametrize('amount,expected', [
    (200, {'1220163480': (7.82, 5.32, 2.50, 5.00),
           '1220174030': (5.50, 5.00, .50, 1.00),
           '1220194555': (8.92, 7.415, 1.505, 3.01),
           '1220194556': (7.42, 6.42, 1.00, 2.00)}),
    (500, {'1220163480': (4.82, 3.82, 1.00, 5.00),
           '1220174030': (2.20, 2.00, .20, 1.00)}),
])
def test_real_broad_duplicates_residuals_and_rounding_envelope(real_source, amount, expected):
    quotes, prep = real_source
    result = analyze(quotes, prep, amount)
    report = data_cautions(result, quotes, prep)
    assert len(report.identical_profiles) == 36
    assert report.identical_profiles.profile_group.nunique() == 18
    assert {'920163598', '920163603'} <= set(report.identical_profiles.service_id)
    residuals = report.component_residuals.set_index('service_id')
    assert set(residuals.index) == set(expected)
    for service_id, values in expected.items():
        row = residuals.loc[service_id]
        assert [row.total_cost_pct, row.component_total_pct,
                row.published_minus_components_pp, row.published_minus_components_usd] == pytest.approx(values)
        assert row.conditional_rounding_bound_pp == pytest.approx(.0125 if amount == 200 else .011)
        assert abs(row.published_minus_components_pp) > row.conditional_rounding_bound_pp
    # Independent current-data comparison: the established .05pp diagnostic
    # does not conceal any additional observations outside the stated envelope.
    prefix = 'cc1' if amount == 200 else 'cc2'
    eligible = (quotes.transparent.eq('yes') & quotes[prefix + '_lcu_code'].eq('USD')
        & quotes[prefix + '_lcu_amount'].eq(amount))
    delta = (quotes[prefix + '_total_cost_pct']
        - quotes[prefix + '_lcu_fee'] / amount * 100 - quotes[prefix + '_fx_margin'])
    outside = quotes.loc[eligible & delta.abs().gt(.0125 if amount == 200 else .011), 'id']
    assert set(outside) == set(expected)


def test_component_comparison_boundary_missing_units_and_values(quotes, prep):
    # fee=2 USD / 200*100 + margin=1% -> components=2%.
    quotes.cc1_lcu_amount = 200
    quotes.cc1_total_cost_pct = [2.05, 2.051, 2.20, 2.30, 2.40, 2.50]
    quotes.loc[2, 'cc1_lcu_code'] = 'EUR'
    quotes.loc[3, 'cc1_lcu_amount'] = 0
    quotes.loc[4, 'cc1_lcu_fee'] = float('nan')
    quotes.loc[5, 'cc1_fx_margin'] = float('nan')
    report = data_cautions(analyze(quotes, prep), quotes, prep)
    assert report.component_residuals.service_id.tolist() == ['1']
    assert report.component_residuals.iloc[0].published_minus_components_pp == pytest.approx(.051)


def test_source_mismatch_missing_fields_fingerprint_and_saved_basket_refused(quotes, prep):
    result = analyze(quotes, prep)
    with pytest.raises(ValueError, match='fingerprint'):
        data_cautions(result, quotes, replace(prep, prepared_sha256='2' * 64))
    with pytest.raises(ValueError, match='Missing columns'):
        data_cautions(result, quotes.drop(columns='note2'), prep)
    with pytest.raises(ValueError, match='every saved service ID'):
        data_cautions(result, quotes.iloc[1:], prep)
    changed = quotes.copy(deep=True)
    changed.loc[0, 'cc1_total_cost_pct'] = 999
    with pytest.raises(ValueError, match='disagrees'):
        data_cautions(result, changed, prep)
    changed.loc[0, 'cc1_total_cost_pct'] = quotes.loc[0, 'cc1_total_cost_pct'] + 1e-12
    with pytest.raises(ValueError, match='disagrees'):
        data_cautions(result, changed, prep)
    with pytest.raises(ValueError, match='basket disagrees'):
        data_cautions(replace(result, metadata=replace(result.metadata, transfer_amount_usd=500)), quotes, prep)


def test_empty_saved_selection_and_duplicate_source_ids(quotes, prep):
    quotes.loc[quotes.destination_code.eq('IND'), 'period'] = '2024_3Q'
    result = analyze(quotes, prep, periods=['2024_1Q'], countries=['IND'])
    report = data_cautions(result, quotes, prep)
    assert report.sections() == ()
    assert report.exceeds_principal.empty
    assert report.identical_profiles.empty
    assert report.component_residuals.empty
    with pytest.raises(ValueError, match='unique service IDs'):
        data_cautions(result, pd.concat([quotes, quotes.iloc[[0]]]), prep)


def test_provider_only_e1_for_standalone_export_and_invalid_basket(quotes, prep):
    quotes.cc1_total_cost_pct = [100, 101, 102, None, 99, 0]
    result = analyze(quotes, prep)
    assert set(published_cost_exceeds_principal(result).service_id) == {'1', '2'}
    with pytest.raises(ValueError, match='selected USD'):
        published_cost_exceeds_principal(replace(result,
            metadata=replace(result.metadata, transfer_amount_usd=200.0)))
