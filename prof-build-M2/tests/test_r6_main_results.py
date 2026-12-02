"""R6 oracles for case-only analysis and missing dashboard result assertions."""
import ast
import csv
from decimal import Decimal
import gzip
from pathlib import Path
import runpy

import pandas as pd
import pytest

from src.contracts import RELEVANCE
from src.dashboard_presentation import COST_MODE, default_weights, pricing_caveats
from src.dashboard_workflow import DashboardSession
from tests.test_dashboard import real_data

ROOT = Path(__file__).resolve().parents[2]


def prepared_records():
    with gzip.open(ROOT / 'prof-build-M2/data/rpw_usa_clean.csv.gz', 'rt', encoding='utf-8-sig') as stream:
        return list(csv.DictReader(stream))


def test_elena_profile_and_start_sensitivity_output(monkeypatch, capsys):
    # Supply the same pinned prepared bytes through the script's I/O boundary.
    # Actual median/profile/main functions run unchanged; no Git history needed
    # by this test, and no claim to repair the script's R10 command is made.
    script = ROOT / 'cases/elena/verification/verify_elena_trends.py'
    namespace = runpy.run_path(str(script))
    module_globals = namespace['main'].__globals__
    blob = (ROOT / 'prof-build-M2/data/rpw_usa_clean.csv.gz').read_bytes()
    monkeypatch.setattr(module_globals['subprocess'], 'check_output', lambda *args, **kwargs: blob)
    namespace['main']()
    output = capsys.readouterr().out
    basic_count = int(output.split('Basic profiles common to all three: ')[1].splitlines()[0])
    assert basic_count == 43
    basic = output.split('COMMON BASIC MEDIANS: period profiles median_pct\n')[1].split('Unmatched Q1')[0]
    assert [line.split() for line in basic.strip().splitlines()] == [
        ['2024_4Q', '43', '4.610'], ['2025_1Q', '43', '4.700'], ['2025_3Q', '43', '4.600']]
    strict_count = int(output.split('Strict profiles common to all three: ')[1].splitlines()[0])
    assert strict_count == 31
    assert [line.split()[2:] for line in output.splitlines() if line.startswith('Strict median:')] == [
        ['2024_4Q', '4.610'], ['2025_1Q', '4.590'], ['2025_3Q', '4.370']]
    sensitivity = output.split('START SENSITIVITY: start median_pct endpoint_minus_start_percentage_points\n')[1]
    actual = [line.split() for line in sensitivity.strip().splitlines()[:4]]
    assert actual == [['2023_4Q', '4.300', '0.185'], ['2024_1Q', '4.700', '-0.215'],
                      ['2024_3Q', '4.485', '0.000'], ['2024_4Q', '4.620', '-0.135']]


def paired_case_namespace(records):
    # The existing checker is a top-level command with output side effects.
    # Compile its verbatim function/assignment AST nodes, not a rewritten formula,
    # to test the real paired calculation without running unrelated sweeps/writes.
    script = ROOT / 'verification/check_mvp_numbers.py'
    tree = ast.parse(script.read_text(encoding='utf-8'), filename=str(script))
    names = {'phl', 'paired', 'deltas', 'paired_summary'}
    nodes = [node for node in tree.body
             if isinstance(node, ast.FunctionDef) and node.name in {'number', 'median'}
             or isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id in names for t in node.targets)]
    assert len(nodes) == 6, 'Review changed checker structure; do not silently test different code'
    namespace = {'Decimal': Decimal, 'latest_rows': records}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(script), 'exec'), namespace)
    return namespace


@pytest.mark.parametrize('sample', ['skewed', 'philippines'])
def test_paired_schedule_case_calculation(sample):
    if sample == 'skewed':
        records = [dict(id=str(i), destination_code='PHL', transparent=flag,
                        cc1_total_cost_pct=a, cc2_total_cost_pct=b)
                   for i, (a, b, flag) in enumerate([
                       ('1', '0', 'yes'), ('2', '0', 'yes'), ('10', '0', 'yes'),
                       ('2', '2', 'yes'), ('1', '3', 'yes'), ('', '2', 'yes'), ('100', '0', 'no')])]
        records.append(dict(id='other', destination_code='MEX', transparent='yes',
                            cc1_total_cost_pct='100', cc2_total_cost_pct='0'))
        expected = dict(pairs=5, favors_two=3, ties=1, favors_five=1)
        expected_dollars = Decimal('10')  # [-20, 0, 10, 20, 100] median, not mean22.
    else:
        records = [r for r in prepared_records() if r['period'] == '2025_3Q']
        expected = dict(pairs=57, favors_two=50, ties=6, favors_five=1)
        expected_dollars = Decimal('13.10')
    result = paired_case_namespace(records)
    summary = result['paired_summary']
    for field, value in expected.items():
        assert summary[field] == value, field
    assert Decimal(summary['median_difference_usd']) == pytest.approx(expected_dollars)
    if sample == 'skewed':
        assert result['deltas'] == list(map(Decimal, ['10', '20', '100', '0', '-20']))
    else:
        by_id = {r['id']: delta for r, delta in zip(result['paired'], result['deltas'], strict=True)}
        assert by_id['1212255507'] == pytest.approx(Decimal('-19.00'))


def test_ranked_corridor_shortlist(real_data):
    quotes, prep, _ = real_data
    result = DashboardSession(quotes, prep).analyze(
        ['2025_3Q'], [], 200, default_weights(COST_MODE), pd.DataFrame(columns=RELEVANCE), scoring_mode=COST_MODE)
    top = result.corridor_summary.head(5)
    assert top.destination_code.tolist() == ['AFG', 'CUB', 'BGD', 'GUY', 'ARM']
    assert top.median_total_cost.tolist() == pytest.approx([8.875, 7.750, 7.525, 7.350, 6.950])
    assert top.observations.tolist() == [6, 4, 24, 21, 16]
    assert len(result.corridor_summary) == 42
    assert result.metadata.matching_row_count == 1010
    fee = result.fee_summary.set_index('destination_code').loc['AFG']
    fx = result.fx_margin_summary.set_index('destination_code').loc['AFG']
    assert fee.median_transfer_fee == pytest.approx(7.745)
    assert fx.median_exchange_margin == pytest.approx(4.945)
    assert fee.fee_observations == fx.fx_margin_observations == 6


def test_fee_and_fx_medians_exclude_opaque_values(quotes, prep):
    rows = quotes.copy(deep=True)
    mex = rows.destination_code.eq('MEX')
    rows.loc[mex, 'cc1_lcu_fee'] = [1., 1., 10.]
    rows.loc[mex, 'cc1_fx_margin'] = [0., 0., 9.]
    extra = rows.iloc[:1].copy(deep=True)
    extra['id'] = 'opaque-component'
    extra['transparent'] = 'no'
    extra['cc1_lcu_fee'] = extra['cc1_fx_margin'] = 1000.
    rows = pd.concat([rows, extra], ignore_index=True)
    result = DashboardSession(rows, prep).analyze(
        [], [], 200, default_weights(COST_MODE), pd.DataFrame(columns=RELEVANCE), scoring_mode=COST_MODE)
    fee = result.fee_summary.set_index('destination_code').loc['MEX']
    fx = result.fx_margin_summary.set_index('destination_code').loc['MEX']
    assert fee.fee_observations == fx.fx_margin_observations == 3
    assert fee.median_transfer_fee == 1.
    assert fx.median_exchange_margin == 0.


def test_ifad_case_recorded_name_and_location_counts():
    namespace = runpy.run_path(str(ROOT / 'verification/r6/check_provider_composition.py'))
    records = prepared_records()
    for country, names in [('AFG', 3), ('CUB', 3), ('BGD', 9), ('GUY', 5), ('ARM', 5)]:
        actual = namespace['provider_composition'](records, country)
        assert actual['provider_count'] == names, country
    afg = namespace['provider_composition'](records, 'AFG')
    assert afg['quote_count'] == afg['cash_payout_quotes'] == 6
    assert afg['provider_quote_counts'] == {'MoneyGram': 3, 'Western Union': 2, 'Walmart2World': 1}
    assert afg['missing_pickup_locations'] == 5


def test_negative_cost_caveat_counts_and_lowest_quote():
    from types import SimpleNamespace
    results = SimpleNamespace(provider_details=pd.DataFrame({
        'receiving_country': ['Mexico'] * 4,
        'total_cost_pct': [-3., -1., 2., float('nan')],
        'service_id': ['lowest', 'other-negative', 'positive', 'missing'],
        'reporting_period': ['2024_1Q', '2024_2Q', '2024_2Q', '2024_2Q'],
    }))
    messages = pricing_caveats(results)
    assert len(messages) == 1
    assert '2 of 4 selected historical quotes' in messages[0]
    assert 'Lowest: -3.00% (service lowest, 2024 Q1)' in messages[0]


def test_schedule_benchmark_dollars_and_exception():
    namespace = runpy.run_path(str(ROOT / 'verification/r6/check_schedule_benchmarks.py'))
    result = namespace['schedule_benchmarks'](prepared_records())
    assert (result['eligible_200'], result['eligible_500']) == (58, 57)
    for field, expected in [('five_transfer_benchmark_usd', '39.60'), ('two_transfer_benchmark_usd', '28.60'),
                            ('pooled_gap_usd', '11.00'), ('exception_five_usd', '34.60'),
                            ('exception_two_usd', '53.60')]:
        assert result[field] == pytest.approx(Decimal(expected)), field
