"""Executable evidence for Lea's pooled-rate dollar illustrations, not paired savings.

Uses the prepared CSV, not the publisher workbook (R5 remains separate).
Run: python verification/r6/check_schedule_benchmarks.py
"""
import csv
from decimal import Decimal
import gzip
import json
from pathlib import Path
from statistics import median


def schedule_benchmarks(records):
    rows = [r for r in records if (r['source_code'], r['destination_code'], r['period'])
            == ('USA', 'PHL', '2025_3Q') and r['transparent'] == 'yes']
    costs = [[Decimal(r[field]) for r in rows if r[field].strip()]
             for field in ['cc1_total_cost_pct', 'cc2_total_cost_pct']]

    def dollars(percent):
        return Decimal('1000') * percent / 100

    five, two = [dollars(median(values)) for values in costs]
    exception = next(r for r in rows if r['id'] == '1212255507')
    exception_five = dollars(Decimal(exception['cc1_total_cost_pct']))
    exception_two = dollars(Decimal(exception['cc2_total_cost_pct']))
    return dict(eligible_200=len(costs[0]), eligible_500=len(costs[1]),
                five_transfer_benchmark_usd=five, two_transfer_benchmark_usd=two,
                pooled_gap_usd=five - two,
                exception_five_usd=exception_five, exception_two_usd=exception_two)


if __name__ == '__main__':
    path = Path(__file__).resolve().parents[2] / 'prof-build-M2/data/rpw_usa_clean.csv.gz'
    with gzip.open(path, 'rt', encoding='utf-8-sig') as stream:
        records = list(csv.DictReader(stream))
    print(json.dumps(schedule_benchmarks(records), default=str, indent=2))
