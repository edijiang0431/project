"""Run isolated R6 fault demonstrations; never edits the working production tree.

From prof-build-M2:
  uv run python ../verification/r6/run_mutations.py --run-id matrix-01
Outputs commands, pytest output and machine-readable evidence under verification/r6.
Existing quarterly evidence at 2e40f10 is intentionally not repeated.
"""
import argparse
import hashlib
import io
import json
import os
import re
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[2]
CAL = 'prof-build-M2/src/calculate_summaries.py'
EV = 'prof-build-M2/src/evidence_summaries.py'
PRES = 'prof-build-M2/src/dashboard_presentation.py'
ELENA = 'cases/elena/verification/verify_elena_trends.py'
CHECK = 'verification/check_mvp_numbers.py'


def specifications():
    specs = []

    def add(ident, groups, file, old, new, test):
        specs.append(dict(id=ident, groups=groups.split(), file=file, old=old, new=new, test=test))

    add('M01-pooled-mean', 'D1 L1 I1', CAL,
        "median_total_cost=('_eligible_cost','median')", "median_total_cost=('_eligible_cost','mean')",
        'test_calculation.py::test_pooled_and_order')
    add('M02-cost-eligibility', 'D1 E1 L1 I1', CAL,
        "df[prefix+'_total_cost_pct'].where(df.transparent.eq('yes'))", "df[prefix+'_total_cost_pct']",
        'test_calculation.py::test_three_corridor_normalization_and_transparency')
    add('M03-disclosure-denominator', 'D1 D2 E1 L1 I1', CAL,
        'out.non_transparent_quotes/out.total_quotes', 'out.non_transparent_quotes/out.observations',
        'test_calculation.py::test_three_corridor_normalization_and_transparency')
    add('M04-wrong-basket', 'D1 L1 I1 I2', CAL,
        "prefix='cc1' if transfer_amount_usd==200 else 'cc2'", "prefix='cc1'",
        'test_amount_consistency.py::test_amount_selection_is_consistent_across_result_tables')
    add('M05-ignored-period-filter', 'D1 E1 L1 I1', 'prof-build-M2/src/filter_data.py',
        'mask &= quotes.period.isin(ps)', 'mask |= quotes.period.isin(ps)',
        'test_part4_dashboard_claims.py::test_display_filters_and_shared_reference_use_their_respective_scopes')
    add('M06-displayed-only-reference', 'D2 A1', 'prof-build-M2/src/dashboard_workflow.py',
        'build_cost_reference(self.quotes, rp, amount)', 'build_cost_reference(filtered, rp, amount)',
        'test_mvp_requests.py::test_cr04_shared_reference_is_display_selection_invariant')
    add('M07-wrong-normalization', 'D2 A1', CAL,
        '(cor.median_total_cost-low)/(high-low)', 'cor.median_total_cost/(high-low)',
        'test_mvp_requests.py::test_cr04_shared_reference_is_display_selection_invariant')
    add('M08-ignored-score-weights', 'D2 A1 I1', CAL,
        'else: score+=w*v', 'else: score+=v',
        'test_dashboard_improvements.py::test_two_component_weights_and_hand_calculated_scores')
    add('M09-reversed-ranking', 'I1', CAL,
        'ascending=[False,True,True]', 'ascending=[True,True,True]',
        'test_r6_main_results.py::test_ranked_corridor_shortlist')
    add('M10-channel-dollar-scale', 'W1', EV,
        'counter_minus_internet_usd=delta * results.metadata.transfer_amount_usd / 100',
        'counter_minus_internet_usd=delta * results.metadata.transfer_amount_usd / 10',
        'test_mvp_requests.py::test_cr02_channel_dollar_difference')
    add('M11-fee-mean', 'I2', CAL,
        "median_transfer_fee=('_fee','median')", "median_transfer_fee=('_fee','mean')",
        'test_r6_main_results.py::test_fee_and_fx_medians_exclude_opaque_values')
    add('M12-fx-mean', 'I2', CAL,
        "median_exchange_margin=('_margin','median')", "median_exchange_margin=('_margin','mean')",
        'test_r6_main_results.py::test_fee_and_fx_medians_exclude_opaque_values')
    add('M13-service-dollar-scale', 'I2', EV,
        'out.exchange_rate_margin * out.transfer_amount_usd / 100',
        'out.exchange_rate_margin * out.transfer_amount_usd / 10',
        'test_mvp_requests.py::test_cr10_service_components_preserve_published_cost')
    add('M14-acs-denominator', 'A1', 'prof-build-M2/src/acs_evidence.py',
        'return 5 * estimate / total', 'return 5 * estimate / (total - estimate)',
        'test_acs_evidence.py::test_population_share_uses_all_county_foreign_born_residents')
    add('M15-relevance-scale', 'A1 D2', CAL,
        '(cor.relevance_rating/5).where(complete)', '(cor.relevance_rating/10).where(complete)',
        'test_calculation.py::test_fixture')
    add('M16-payout-misassignment', 'C1', CAL,
        "details['provider']=details.firm", "details['provider']=details.firm\n    details['pickup_method']=details.channel_category",
        'test_recipient_payout.py::test_results_preserve_each_source_payout_method')
    add('M17-wrong-negative-minimum', 'N1', PRES,
        'negative.total_cost_pct.idxmin()', 'negative.total_cost_pct.idxmax()',
        'test_pricing_caveats.py::test_real_mexico_negative_quote_without_reference_rate_warning')
    add('M18-negative-count', 'N1', PRES,
        '{len(negative)} of {len(rows)}', '{len(rows)} of {len(rows)}',
        'test_r6_main_results.py::test_negative_cost_caveat_counts_and_lowest_quote')
    add('M19-search-term-union', 'N1 C1', PRES,
        'matches &= term_matches.any(axis=1)', 'matches |= term_matches.any(axis=1)',
        'test_part4_provider_search_sort.py::test_provider_search_matches_terms_across_fields')
    add('M20-profile-uses-quote-id', 'E2', ELENA,
        "'firm', 'payment_instrument', 'access_point', 'pickup_method',",
        "'id', 'firm', 'payment_instrument', 'access_point', 'pickup_method',",
        'test_r6_main_results.py::test_elena_profile_and_start_sensitivity_output')
    add('M21-profile-mean', 'E2 E3', ELENA,
        '(values[(n - 1) // 2] + values[n // 2]) / 2 if n else None',
        'sum(values) / n if n else None',
        'test_r6_main_results.py::test_elena_profile_and_start_sensitivity_output')
    add('M22-strict-profile-rule', 'E2', ELENA,
        'profiles(selected[period], STRICT_FIELDS)', 'profiles(selected[period], FIELDS)',
        'test_r6_main_results.py::test_elena_profile_and_start_sensitivity_output')
    add('M23-start-difference-sign', 'E3', ELENA,
        'shown(end - history[period])', 'shown(history[period] - end)',
        'test_r6_main_results.py::test_elena_profile_and_start_sensitivity_output')
    add('M24-paired-dollar-scale', 'L2', CHECK,
        "(number(r['cc1_total_cost_pct']) - number(r['cc2_total_cost_pct'])) * 10",
        "(number(r['cc1_total_cost_pct']) - number(r['cc2_total_cost_pct'])) * 1",
        'test_r6_main_results.py::test_paired_schedule_case_calculation')
    add('M25-paired-drops-ties', 'L2', CHECK,
        "and number(r['cc2_total_cost_pct']) is not None]",
        "and number(r['cc2_total_cost_pct']) is not None and number(r['cc1_total_cost_pct']) != number(r['cc2_total_cost_pct'])]",
        'test_r6_main_results.py::test_paired_schedule_case_calculation')
    add('M26-paired-mean', 'L2', CHECK,
        'median_difference_usd=str(median(deltas))', 'median_difference_usd=str(sum(deltas) / len(deltas))',
        'test_r6_main_results.py::test_paired_schedule_case_calculation')
    add('M27-firms-counted-as-quotes', 'I2', 'verification/r6/check_provider_composition.py',
        'provider_count=len(names)', 'provider_count=len(eligible)',
        'test_r6_main_results.py::test_ifad_case_recorded_name_and_location_counts')
    add('M28-coverage-denominator', 'E1 L1', EV,
        'eligible / total * 100', 'eligible / eligible * 100',
        'test_mvp_requests.py::test_cr06_cost_coverage_and_missing_surveys')
    add('M29-provider-lexical-sort', 'N1 C1', PRES,
        "        return df.sort_values([fields[sort], 'reporting_period'",
        "        df[fields[sort]] = df[fields[sort]].astype(str)\n        return df.sort_values([fields[sort], 'reporting_period'",
        'test_part4_provider_search_sort.py::test_provider_numeric_sorting_both_directions_missing_last')
    add('M30-negative-costs-clipped', 'D1 N1', CAL,
        "df[prefix+'_total_cost_pct'].where(df.transparent.eq('yes'))",
        "df[prefix+'_total_cost_pct'].where(df.transparent.eq('yes')).clip(lower=0)",
        'test_part4_calculation_claims.py::test_negative_costs_remain_in_medians_and_normalization')
    add('M31-provider-rows-truncated', 'C1', CAL,
        "    details['service_id']=details.id",
        "    details=details.iloc[:1].copy()\n    details['service_id']=details.id",
        'test_part4_calculation_claims.py::test_real_mexico_latest_quarter_independent_crosscheck')
    add('M32-location-completeness-inverted', 'I2', 'verification/r6/check_provider_composition.py',
        "sum(not r['pickup_location'].strip() for r in eligible)",
        "sum(bool(r['pickup_location'].strip()) for r in eligible)",
        'test_r6_main_results.py::test_ifad_case_recorded_name_and_location_counts')
    add('M33-cash-inferred-from-access', 'I2 C1', 'verification/r6/check_provider_composition.py',
        "sum(r['pickup_method'] == 'Cash' for r in eligible)",
        "sum(r['access_point'] == 'Internet' for r in eligible)",
        'test_r6_main_results.py::test_ifad_case_recorded_name_and_location_counts')
    add('M34-acs-mapping-row-dropped', 'A1', 'prof-build-M2/src/acs_evidence.py',
        'pd.DataFrame(records, columns=', 'pd.DataFrame(records[1:], columns=',
        'test_acs_evidence.py::test_country_mapping_and_unavailable_are_not_fabricated')
    add('M35-filter-drops-first-quote', 'D1 E1 L1 I1', 'prof-build-M2/src/filter_data.py',
        'return quotes.loc[mask].copy()', 'return quotes.loc[mask].iloc[1:].copy()',
        'test_part4_dashboard_claims.py::test_display_filters_and_shared_reference_use_their_respective_scopes')
    add('M36-schedule-dollar-scale', 'L1 L2', 'verification/r6/check_schedule_benchmarks.py',
        "Decimal('1000') * percent / 100", "Decimal('1000') * percent / 10",
        'test_r6_main_results.py::test_schedule_benchmark_dollars_and_exception')
    add('M37-published-dollar-scale', 'I2', EV,
        'out.total_cost_pct * out.transfer_amount_usd / 100',
        'out.total_cost_pct * out.transfer_amount_usd / 10',
        'test_mvp_requests.py::test_cr10_service_components_preserve_published_cost')
    add('M38-channel-mean', 'W1', CAL,
        "median_total_cost=('_eligible_cost','median')",
        "median_total_cost=('_eligible_cost','mean' if 'channel_category' in extra else 'median')",
        'test_kanishk_channel_costs.py::test_real_mexico_channel_medians_and_counts_match_independent_csv')
    return specs


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--run-id', required=True)
    parser.add_argument('--only', nargs='+', help='Mutation ID prefixes, for additional demonstrations only')
    parser.add_argument('--review-existing', action='store_true', help='Reclassify saved short traces without rerunning tests')
    args = parser.parse_args()
    if not args.run_id.replace('-', '').isalnum():
        parser.error('Use an alphanumeric run ID with optional hyphens')
    out = ROOT / 'verification/r6' / args.run_id
    if args.review_existing:
        report = json.loads((out / 'summary.json').read_text(encoding='utf-8'))
        original_summary = out / 'summary-initial.json'
        if not original_summary.exists():
            original_summary.write_bytes((out / 'summary.json').read_bytes())
        mappings = {s['id']: s for s in specifications()}
        for result in report['results']:
            text = (out / (result['id'] + '-mutant.txt')).read_text(encoding='utf-8')
            assertion = 'AssertionError' in text or re.search(r'^E\s+assert\s', text, re.MULTILINE)
            errors = ['ImportError', 'SyntaxError', 'ModuleNotFoundError', 'ERROR collecting']
            caught = result['mutant_exit'] == 1 and assertion and not any(error in text for error in errors)
            result['initial_status'] = result['status']
            result['status'] = 'caught' if caught else 'needs-inspection'
            if result['id'] == 'M05-ignored-period-filter' and 'Filtered rows disagree with resolved selections' in text:
                result['status'] = 'rejected-by-production-guard'
            result['groups'] = mappings[result['id']]['groups']
        report['classification_review'] = ('Short pytest traces may use E assert without the literal AssertionError. '
                                           'Reclassified saved output only; preserved summary-initial.json and all logs. '
                                           'Corrected M13 result mapping to service components I2 only.')
        (out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
        print('Saved traces reviewed:', sum(r['status'] == 'caught' for r in report['results']), '/', len(report['results']))
        return
    out.mkdir(exist_ok=False)
    git = ['git', '-c', f'safe.directory={ROOT.as_posix()}']
    head = subprocess.check_output(git + ['rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    specs = specifications()
    if args.only:
        specs = [s for s in specs if any(s['id'].startswith(prefix) for prefix in args.only)]
        assert specs, 'No matching mutations'
    environment = dict(os.environ, PYTHONUTF8='1', PYTHONDONTWRITEBYTECODE='1')
    work = ROOT.parent.resolve()
    report = dict(base_commit=head, python=sys.version, working_production_unchanged=True,
                  prepared_sha256=hashlib.sha256((ROOT / 'prof-build-M2/data/rpw_usa_clean.csv.gz').read_bytes()).hexdigest(),
                  results=[])
    # TemporaryDirectory owns this fresh, verified descendant; only it is cleaned.
    with tempfile.TemporaryDirectory(prefix='r6-matrix-', dir=work) as temporary:
        isolated = Path(temporary).resolve()
        assert isolated.is_relative_to(work) and isolated != work
        archive = subprocess.check_output(git + ['archive', '--format=zip', 'HEAD'], cwd=ROOT)
        with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
            for member in bundle.namelist():
                assert (isolated / member).resolve().is_relative_to(isolated)
            bundle.extractall(isolated)
        for name in ['prof-build-M2/tests/test_r6_main_results.py', 'verification/r6/check_provider_composition.py',
                     'verification/r6/check_schedule_benchmarks.py']:
            target = isolated / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / name).read_bytes())
        originals = {s['file']: (isolated / s['file']).read_bytes() for s in specs}
        working_hashes = {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in originals}
        report['source_sha256'] = working_hashes
        report['new_test_sha256'] = hashlib.sha256((ROOT / 'prof-build-M2/tests/test_r6_main_results.py').read_bytes()).hexdigest()

        def run(label, nodes):
            command = [sys.executable, '-B', '-m', 'pytest', '-q', '-p', 'no:cacheprovider', '--tb=short',
                       '--basetemp', str(isolated / ('tmp-' + label))] + ['tests/' + n for n in nodes]
            completed = subprocess.run(command, cwd=isolated / 'prof-build-M2', env=environment,
                                       capture_output=True, text=True, encoding='utf-8', timeout=120)
            text = completed.stdout + completed.stderr
            (out / (label + '.txt')).write_text('COMMAND: ' + json.dumps(command) + '\n' + text
                                               + f'\nPYTEST_EXIT={completed.returncode}\n', encoding='utf-8')
            return completed.returncode, text

        tests = list(dict.fromkeys(s['test'] for s in specs))
        code, baseline = run('correct-before', tests)
        assert code == 0, baseline
        print('Correct-code baseline:', baseline.strip().splitlines()[-1], flush=True)
        for spec in specs:
            target = isolated / spec['file']
            original = originals[spec['file']]
            source = original.decode('utf-8').replace('\r\n', '\n')
            assert source.count(spec['old']) == 1, spec['id']
            mutated = source.replace(spec['old'], spec['new'])
            compile(mutated, spec['file'], 'exec')
            try:
                target.write_text(mutated, encoding='utf-8')
                code, text = run(spec['id'] + '-mutant', [spec['test']])
            finally:
                target.write_bytes(original)
            restored_code, restored = run(spec['id'] + '-restored', [spec['test']])
            assert restored_code == 0, restored
            assert target.read_bytes() == original
            errors = ['ImportError', 'SyntaxError', 'ModuleNotFoundError', 'ERROR collecting']
            assertion = 'AssertionError' in text or re.search(r'^E\s+assert\s', text, re.MULTILINE)
            caught = code == 1 and assertion and not any(error in text for error in errors)
            result = dict(spec, status='caught' if caught else 'needs-inspection', mutant_exit=code,
                          restored_exit=restored_code,
                          failure_excerpt=[line for line in text.splitlines() if line.startswith('E ') or line.startswith('FAILED')])
            if spec['id'] == 'M05-ignored-period-filter' and 'Filtered rows disagree with resolved selections' in text:
                result['status'] = 'rejected-by-production-guard'
            report['results'].append(result)
            (out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
            print(spec['id'], result['status'], '|', text.strip().splitlines()[-1], flush=True)
        for name, original in originals.items():
            assert (isolated / name).read_bytes() == original
            assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == working_hashes[name]
    report['temporary_copy_removed'] = not isolated.exists()
    (out / 'summary.json').write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print('Caught:', sum(r['status'] == 'caught' for r in report['results']), '/', len(specs), flush=True)
    if any(r['status'] not in {'caught', 'rejected-by-production-guard'} for r in report['results']):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
