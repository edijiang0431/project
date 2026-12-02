"""Read the untouched official RPW release, independently of application code."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import urllib.request
import openpyxl

SOURCE_URL = 'https://datacatalogfiles.worldbank.org/ddh-published/0037898/DR0095523/rpw_dataset_2011_2025_q3.xlsx'
SOURCE_SHA256 = 'f1d7265b1856d61812c158d3d03fae686dbff58735deabe016a6bfe23482d2a8'
SHEET = 'Dataset (from Q2 2016)'

def read_original(root):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workbook', type=Path, default=root / 'prof-build-M2/data/raw/rpw_dataset_2011_2025_q3.xlsx')
    parser.add_argument('--download', action='store_true', help='Download the fixed official release if the local copy is absent')
    parser.add_argument('--output-dir', type=Path, default=root / 'verification/r5-output')
    args = parser.parse_args()
    path = args.workbook
    downloaded = None
    if not path.exists():
        if not args.download:
            parser.error('Original workbook missing. Rerun with --download, or supply --workbook PATH to the untouched original.')
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_suffix('.download')
        with urllib.request.urlopen(SOURCE_URL, timeout=300) as incoming, temporary.open('wb') as out:
            import shutil
            shutil.copyfileobj(incoming, out)
        if hashlib.sha256(temporary.read_bytes()).hexdigest() != SOURCE_SHA256:
            parser.error('Publisher download differs from the recorded release; retained as .download. Obtain the pinned original; do not silently compare another release.')
        temporary.replace(path)
        downloaded = datetime.now(timezone.utc).isoformat()
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != SOURCE_SHA256:
        parser.error('Workbook fingerprint differs from the recorded source release; original file left unchanged.')
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        iterator = workbook[SHEET].iter_rows(max_col=42, values_only=True)
        header = next(iterator)
        columns = [re.sub('[^a-z0-9]+', '_', str(c).lower().replace('%', 'pct')).strip('_') for c in header]
        if len(set(columns)) != 42 or not {'id','period','source_code','cc1_total_cost_pct','cc2_total_cost_pct'} <= set(columns):
            raise ValueError('Original workbook header differs from the expected published sheet')
        records = []
        modern_rows = 0
        for values in iterator:
            if not any(value is not None for value in values):
                continue
            modern_rows += 1
            row = {key: '' if value is None else ' '.join(str(value).split()) for key,value in zip(columns,values)}
            if row['source_code'] == 'USA':
                row['transparent'] = row['transparent'].lower()
                records.append(row)
    finally:
        workbook.close()
    if len({r['id'] for r in records}) != len(records):
        raise ValueError('Repeated USA service IDs in original: no automatic deduplication permitted')
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError('Original workbook changed while being read')
    # First preserved download in this project was recorded in hardening-notes.md.
    provenance = dict(source_url=SOURCE_URL, filename=path.name, bytes=path.stat().st_size,
                      sha256=digest, downloaded_at_utc=downloaded or '2026-12-02T03:26:48+00:00',
                      read_at_utc=datetime.now(timezone.utc).isoformat(), sheet=SHEET,
                      published_columns=42, modern_rows_read=modern_rows, usa_rows=len(records),
                      original_modified=False)
    return records, provenance, args.output_dir
