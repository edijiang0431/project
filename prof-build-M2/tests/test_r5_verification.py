"""R5 input identity and copy-specific dates, without network or historical dates by fiat."""
from datetime import datetime, timezone
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path

import openpyxl
import pytest


ROOT = Path(__file__).resolve().parents[2]


@pytest.fixture
def reader():
    spec = importlib.util.spec_from_file_location('r5_source_test', ROOT / 'verification/r5_original_source.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.fixture
def original(tmp_path, reader, monkeypatch):
    # A real minimal workbook exercises the production reader, not a fake parser.
    path = tmp_path / 'original.xlsx'
    workbook = openpyxl.Workbook()
    sheet = workbook.active
    sheet.title = reader.SHEET
    columns = ['id', 'period', 'source_code', 'cc1_total_cost_pct', 'cc2_total_cost_pct', 'transparent']
    columns += ['unused_' + str(i) for i in range(36)]
    sheet.append(columns)
    sheet.append(['123', '2025_3Q', 'USA', 4.485, None, 'Yes'])
    workbook.save(path)
    monkeypatch.setattr(reader, 'SOURCE_SHA256', hashlib.sha256(path.read_bytes()).hexdigest())
    return path


def test_existing_copy_date_is_unknown_despite_old_mtime(reader, original):
    os.utime(original, (1000000000, 1000000000))
    rows, provenance, _ = reader.read_original(ROOT, ['--workbook', str(original)])
    assert rows[0]['cc1_total_cost_pct'] == '4.485'
    assert provenance['copy_retrieved_at_utc'] is None
    assert provenance['downloaded_at_utc'] is None
    assert provenance['documented_project_retrieval']['retrieved_at_utc'] == '2026-12-02T03:26:48+00:00'
    assert provenance['publisher_release_date_utc'] is None
    assert provenance['usa_data_periods'] == ['2025_3Q']


def test_fresh_download_records_this_copy_and_reuse_retains_it(reader, original, tmp_path, monkeypatch):
    data = original.read_bytes()
    destination = tmp_path / 'download' / original.name
    monkeypatch.setattr(reader.urllib.request, 'urlopen', lambda url, timeout: io.BytesIO(data))
    before = datetime.now(timezone.utc)
    _, first, _ = reader.read_original(ROOT, ['--download', '--workbook', str(destination)])
    after = datetime.now(timezone.utc)
    retrieved = datetime.fromisoformat(first['copy_retrieved_at_utc'])
    assert before <= retrieved <= after
    assert first['copy_retrieval_basis'] == 'fresh download in this run'
    assert first['sha256'] == hashlib.sha256(data).hexdigest()
    assert destination.read_bytes() == data
    _, reused, _ = reader.read_original(ROOT, ['--workbook', str(destination)])
    assert reused['copy_retrieved_at_utc'] == first['copy_retrieved_at_utc']
    assert reused['copy_retrieval_basis'] == 'matching retrieval sidecar'
    assert reused['verification_started_at_utc'] != first['verification_started_at_utc']


@pytest.mark.parametrize('field,value', [('sha256', 'wrong'), ('filename', 'other.xlsx'), ('bytes', 0),
                                       ('source_url', 'https://example.invalid'),
                                       ('retrieved_at_utc', '2026-12-02'), ('retrieved_at_utc', 'unknown')])
def test_unmatched_or_undated_metadata_never_dates_copy(reader, original, field, value):
    record = dict(filename=original.name, bytes=original.stat().st_size, sha256=reader.SOURCE_SHA256,
                  source_url=reader.SOURCE_URL, retrieved_at_utc='2026-12-02T01:02:03+00:00')
    record[field] = value
    reader.retrieval_sidecar(original).write_text(json.dumps(record), encoding='utf-8')
    _, provenance, _ = reader.read_original(ROOT, ['--workbook', str(original)])
    assert provenance['copy_retrieved_at_utc'] is None
    assert 'invalid or mismatched' in provenance['copy_retrieval_basis']


def test_input_fingerprint_rejected_without_modification(reader, original):
    original.write_bytes(original.read_bytes() + b'changed')
    before = original.read_bytes()
    with pytest.raises(SystemExit, match='2'):
        reader.read_original(ROOT, ['--workbook', str(original)])
    assert original.read_bytes() == before


def test_missing_original_explains_download_step(reader, tmp_path, capsys):
    with pytest.raises(SystemExit, match='2'):
        reader.read_original(ROOT, ['--workbook', str(tmp_path / 'absent.xlsx')])
    assert 'Rerun with --download' in capsys.readouterr().err


@pytest.fixture
def coverage():
    spec = importlib.util.spec_from_file_location('r5_gap_test', ROOT / 'verification/r5_case_coverage.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_original_profile_numeric_equivalence_and_ambiguity(coverage):
    rows = [dict(firm=' Western   Union ', cc1_lcu_amount='200.0', id='one')]
    match = [dict(firm='western union', cc1_lcu_amount='200', id='two')]
    fields = ('firm', 'cc1_lcu_amount')
    assert set(coverage.original_profiles(rows, fields)) == set(coverage.original_profiles(match, fields))
    with pytest.raises(ValueError, match='Ambiguous original service profile'):
        coverage.original_profiles(rows + match, fields)


def test_original_median_is_skew_resistant_and_preserves_missing(coverage):
    from decimal import Decimal
    assert coverage.middle(map(Decimal, ['1', '2', '99'])) == Decimal('2')
    assert coverage.middle(map(Decimal, ['1', '2', '4', '99'])) == Decimal('3')
    assert coverage.middle([]) is None


def test_original_search_crosses_fields_and_preserves_date_order_and_ineligible_rows(coverage):
    base = dict(firm='MoneyGram', destination_name='Mexico', period='2025_3Q',
                transparent='no', cc1_total_cost_pct='')
    rows = [dict(base, id='10', date='2025-08-01'), dict(base, id='2', date='2025-08-03'),
            dict(base, id='3', date='2025-08-03'), dict(base, id='wrong-quarter', period='2025_1Q', date='2025-08-04'),
            dict(base, id='wrong-provider', firm='Other', date='2025-08-04')]
    assert [r['id'] for r in coverage.source_search(rows, 'moneygram 2025 Q3')] == ['2', '3', '10']
    assert coverage.source_search(rows, 'no-match') == []
