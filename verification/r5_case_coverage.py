"""R5 gap checks: original dictionaries supply expectations; existing code supplies observations.

Case-only profile/composition/schedule analyses remain distinct from dashboard outputs.
No application function is used to calculate an independent expected value.
"""
from collections import Counter
import csv
from datetime import datetime
from decimal import Decimal
import gzip
import io
import json
import runpy


BASIC = ('firm', 'payment_instrument', 'access_point', 'pickup_method',
         'cc1_lcu_code', 'cc1_lcu_amount', 'cc1_denomination_amount')
STRICT = BASIC + ('firm_type', 'pickup_location', 'speed_actual', 'receiving_network_coverage')
PERIODS = ('2024_4Q', '2025_1Q', '2025_3Q')
STARTS = ('2023_4Q', '2024_1Q', '2024_3Q', '2024_4Q')


def eligible(row, field='cc1_total_cost_pct'):
    return row['transparent'] == 'yes' and bool(row[field].strip())


def middle(values):
    ordered = sorted(values)
    count = len(ordered)
    return (ordered[(count - 1) // 2] + ordered[count // 2]) / 2 if count else None


def original_profiles(rows, fields):
    """Published numeric cells can be 200 or 200.0; equal amounts match.

    Other fields follow the recorded comma-token/whitespace/case rule, without
    provider aliases. IDs, not numeric spelling, are compared with the case code.
    """
    result = {}
    for row in rows:
        key = tuple(format(Decimal(row[f]).normalize(), 'f')
                    if f in ('cc1_lcu_amount', 'cc1_denomination_amount') and row[f]
                    else '|'.join(sorted(' '.join(t.casefold().split()) for t in row[f].split(',')))
                    for f in fields)
        if key in result:
            raise ValueError('Ambiguous original service profile; cannot invent a match')
        result[key] = row
    return result


def source_search(rows, query):
    """Literal AND across evidence fields, then documented recent-record order."""
    def matches(row):
        fields = (row['firm'], row['destination_name'], row['id'], row['period'],
                  row['period'][:4] + ' Q' + row['period'][5])
        return all(any(term.casefold() in value.casefold() for value in fields)
                   for term in query.split())

    found = [r for r in rows if matches(r)]
    # Stable sorts implement ascending tie-breaks and descending dates/quarters.
    found.sort(key=lambda r: (r['firm'], r['destination_name'], r['id']))
    found.sort(key=lambda r: datetime.fromisoformat(r['date']).timestamp(), reverse=True)
    found.sort(key=lambda r: r['period'], reverse=True)
    return found


def verify_gaps(root, source, latest200, latest500, analyze, check):
    """Append independently derived expected/observed rows to the combined ledger."""
    # Imports on the observed side only. Expected values above/below use source.
    from src.dashboard_presentation import pricing_caveats, recent_provider_rows
    import re

    case = runpy.run_path(str(root / 'cases/elena/verification/verify_elena_trends.py'))
    blob, _ = case['load_prepared_input']()
    prepared = list(csv.DictReader(io.StringIO(gzip.decompress(blob).decode('utf-8-sig'))))
    original_mex = [r for r in source if r['destination_code'] == 'MEX']
    prepared_mex = [r for r in prepared if r['destination_code'] == 'MEX']
    check('E2 case definition', 'basic fields', repr(BASIC), repr(case['FIELDS']))
    check('E2 case definition', 'strict fields', repr(STRICT), repr(case['STRICT_FIELDS']))
    for label, fields in [('basic', BASIC), ('strict', STRICT)]:
        expected = {p: original_profiles([r for r in original_mex if r['period'] == p], fields) for p in PERIODS}
        observed = {p: case['profiles']([r for r in prepared_mex if r['period'] == p], fields) for p in PERIODS}
        common = set.intersection(*(set(m) for m in expected.values()))
        actual_common = set.intersection(*(set(m) for m in observed.values()))
        tag = 'E2 case-only ' + label + ' profiles'
        check(tag, 'common_count', len(common), len(actual_common))
        for p in PERIODS:
            rows = [expected[p][k] for k in common]
            actual = [observed[p][k] for k in actual_common]
            check(tag, p + '.distinct_profiles', len(expected[p]), len(observed[p]))
            check(tag, p + '.common_IDs', ','.join(sorted(r['id'] for r in rows)), ','.join(sorted(r['id'] for r in actual)))
            check(tag, p + '.median_pct', middle(Decimal(r['cc1_total_cost_pct']) for r in rows if eligible(r)), case['median'](actual))
        for a, b in zip(PERIODS, PERIODS[1:]):
            check(tag, a + '/' + b + '.pair_matches', len(set(expected[a]) & set(expected[b])), len(set(observed[a]) & set(observed[b])))
        check(tag, 'endpoint_minus_start_pp',
              middle(Decimal(expected[PERIODS[-1]][k]['cc1_total_cost_pct']) for k in common)
              - middle(Decimal(expected[PERIODS[0]][k]['cc1_total_cost_pct']) for k in common),
              case['median']([observed[PERIODS[-1]][k] for k in actual_common])
              - case['median']([observed[PERIODS[0]][k] for k in actual_common]))
        for a, b in [('2025_1Q', '2025_3Q'), ('2025_3Q', '2025_1Q')]:
            missing = [expected[a][k]['id'] for k in set(expected[a]) - set(expected[b])]
            actual_missing = [observed[a][k]['id'] for k in set(observed[a]) - set(observed[b])]
            check(tag, a + '.unmatched_count', len(missing), len(actual_missing))
            check(tag, a + '.unmatched_IDs', ','.join(sorted(missing)), ','.join(sorted(actual_missing)))

    # Check full historical case series as well as all four published starts.
    history = {}
    for p in sorted({r['period'] for r in original_mex}):
        rows = [r for r in original_mex if r['period'] == p]
        observed = [r for r in prepared_mex if r['period'] == p]
        history[p] = middle(Decimal(r['cc1_total_cost_pct']) for r in rows if eligible(r))
        check('E3 case-only full history', p + '.total', len(rows), len(observed))
        check('E3 case-only full history', p + '.eligible', sum(eligible(r) for r in rows), sum(case['eligible'](r) for r in observed))
        check('E3 case-only full history', p + '.median_pct', history[p], case['median'](observed))
    trend = analyze([*STARTS, '2025_3Q'], destinations=['MEX'])
    app_quarters = trend.period_summary.set_index('reporting_period')
    for p in (*STARTS, '2025_3Q'):
        check('E3 dashboard start sensitivity', p + '.median_pct', history[p], app_quarters.loc[p, 'median_total_cost'])
        check('E3 dashboard start sensitivity', p + '.eligible', sum(eligible(r) for r in original_mex if r['period'] == p), app_quarters.loc[p, 'observations'])
    for p in STARTS:
        check('E3 dashboard start sensitivity', p + '.endpoint_minus_start_pp', history['2025_3Q'] - history[p],
              app_quarters.loc['2025_3Q', 'median_total_cost'] - app_quarters.loc[p, 'median_total_cost'])

    composition = runpy.run_path(str(root / 'verification/r6/check_provider_composition.py'))['provider_composition']
    for country in ('AFG', 'CUB', 'BGD', 'GUY', 'ARM'):
        rows = [r for r in source if r['destination_code'] == country and r['period'] == '2025_3Q' and eligible(r)]
        names = Counter(r['firm'] for r in rows)
        expected = dict(quote_count=len(rows), provider_count=len(names), provider_names=sorted(names),
                        provider_quote_counts=dict(names), cash_payout_quotes=sum(r['pickup_method'] == 'Cash' for r in rows),
                        missing_pickup_locations=sum(not r['pickup_location'].strip() for r in rows))
        actual = composition(prepared, country)
        for field, value in expected.items():
            if isinstance(value, (dict, list)):
                value, observed = json.dumps(value, sort_keys=True), json.dumps(actual[field], sort_keys=True)
            else:
                observed = actual[field]
            check('I2 case-only ' + country, field, value, observed)

    schedules = runpy.run_path(str(root / 'verification/r6/check_schedule_benchmarks.py'))['schedule_benchmarks'](prepared)
    phl = [r for r in source if r['destination_code'] == 'PHL' and r['period'] == '2025_3Q']
    costs = [[Decimal(r[f]) for r in phl if eligible(r, f)] for f in ('cc1_total_cost_pct', 'cc2_total_cost_pct')]
    exception = next(r for r in phl if r['id'] == '1212255507')
    expected = dict(eligible_200=len(costs[0]), eligible_500=len(costs[1]),
                    five_transfer_benchmark_usd=middle(costs[0]) * 10, two_transfer_benchmark_usd=middle(costs[1]) * 10,
                    pooled_gap_usd=(middle(costs[0]) - middle(costs[1])) * 10,
                    exception_five_usd=Decimal(exception['cc1_total_cost_pct']) * 10,
                    exception_two_usd=Decimal(exception['cc2_total_cost_pct']) * 10)
    for field, value in expected.items():
        check('L1/L2 case-only schedule illustration', field, value, schedules[field])
    check('L2 named exception', 'provider', exception['firm'], latest200.provider_details.set_index('service_id').loc[exception['id'], 'provider'])
    for amount, result, multiplier in [(200, latest200, 5), (500, latest500, 2)]:
        actual = result.provider_details.set_index('service_id').loc[exception['id'], 'total_cost_pct'] * amount / 100 * multiplier
        check('L2 named exception', str(amount) + '.schedule_usd', expected['exception_five_usd' if amount == 200 else 'exception_two_usd'], actual)
    check('L2 named exception', 'five_minus_two_usd', expected['exception_five_usd'] - expected['exception_two_usd'], schedules['exception_five_usd'] - schedules['exception_two_usd'])

    mexico = analyze(['2025_3Q'], destinations=['MEX'])
    selected = [r for r in original_mex if r['period'] == '2025_3Q']
    negative = [r for r in selected if eligible(r) and Decimal(r['cc1_total_cost_pct']) < 0]
    lowest = min(negative, key=lambda r: Decimal(r['cc1_total_cost_pct']))
    messages = pricing_caveats(mexico)
    check('N1 negative warning', 'message_count', 1, len(messages))
    match = re.search(r': (\d+) of (\d+) selected.*Lowest: ([\-\d.]+)% \(service (\d+), (\d{4} Q\d)\)', ' '.join(messages))
    fields = (len(negative), len(selected), Decimal(lowest['cc1_total_cost_pct']), lowest['id'], lowest['period'][:4] + ' Q' + lowest['period'][5])
    for index, (field, value) in enumerate(zip(('negative_count', 'total_count', 'lowest_pct', 'service_id', 'quarter'), fields), 1):
        check('N1 negative warning', field, value, match.group(index) if match else None)
    check('N1 negative warning', 'negative_IDs', ','.join(sorted(r['id'] for r in negative)),
          ','.join(sorted(mexico.provider_details.loc[mexico.provider_details.total_cost_pct.lt(0), 'service_id'])))
    check('N1 negative warning', 'lowest_provider', lowest['firm'],
          mexico.provider_details.set_index('service_id').loc[lowest['id'], 'provider'])

    for tag, rows, result in [('Mexico latest', selected, mexico), ('All USA history', source, analyze([]))]:
        expected = source_search(rows, 'MoneyGram 2025 Q3')
        actual = recent_provider_rows(result, 'MoneyGram 2025 Q3')
        check('N1 search ' + tag, 'count', len(expected), len(actual))
        check('N1 search ' + tag, 'ordered_IDs', ','.join(r['id'] for r in expected), ','.join(actual.service_id))
    return dict(closed_gaps=['E2 strict/pair/unmatched', 'E3 starts/history', 'L2 named exception',
                             'I2 provider/location breadth', 'N1 negative warning and combined search'],
                case_only='E2 profiles, I2 composition and L1/L2 schedules are supporting analyses, not built-in app metrics')
