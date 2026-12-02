"""Executable evidence for Jiayi's case-only recorded-name/location counts.

Reads the existing prepared input; this is not R5 original-workbook verification.
Run from the repository root: python verification/r6/check_provider_composition.py
"""
from collections import Counter
import csv
import gzip
import json
from pathlib import Path


def provider_composition(records, country):
    eligible = [r for r in records if r['source_code'] == 'USA'
                and r['destination_code'] == country and r['period'] == '2025_3Q'
                and r['transparent'] == 'yes' and r['cc1_total_cost_pct'].strip()]
    names = sorted({r['firm'] for r in eligible})
    return dict(quote_count=len(eligible), provider_count=len(names),
                provider_names=names, provider_quote_counts=dict(Counter(r['firm'] for r in eligible)),
                cash_payout_quotes=sum(r['pickup_method'] == 'Cash' for r in eligible),
                missing_pickup_locations=sum(not r['pickup_location'].strip() for r in eligible))


def main():
    root = Path(__file__).resolve().parents[2]
    with gzip.open(root / 'prof-build-M2/data/rpw_usa_clean.csv.gz', 'rt', encoding='utf-8-sig') as stream:
        records = list(csv.DictReader(stream))
    print(json.dumps({code: provider_composition(records, code)
                      for code in ['AFG', 'CUB', 'BGD', 'GUY', 'ARM']}, indent=2))


if __name__ == '__main__':
    main()
