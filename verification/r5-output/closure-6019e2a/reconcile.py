"""Reconcile preserved R5 ledgers; no Git, network or application imports.

Run from any directory: python PATH/TO/closure-6019e2a/reconcile.py
This audits evidence files, not the publisher's factual accuracy.
"""
from collections import Counter
import csv
from decimal import Decimal, InvalidOperation
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    with path.open(encoding='utf-8', newline='') as stream:
        rows = list(csv.DictReader(stream))
    keyed = {(r['selection'], r['metric']): r for r in rows}
    assert len(keyed) == len(rows), 'Repeated comparison keys'
    assert all(r['result'] == 'PASS' for r in rows), 'Failing comparisons'
    return keyed


previous = read(HERE.parent / 'integration-e0ac14a/original-number-comparisons.csv')
current = read(HERE / 'archive/original-number-comparisons.csv')
assert previous.keys() <= current.keys(), 'Lost historical comparisons'
assert all(current[k]['independent'] == v['independent'] for k, v in previous.items()), 'Changed independent answers'
added = [row for key, row in current.items() if key not in previous]
assert len(previous) == 23935
assert len(added) == 214
largest = Decimal(0)
numeric_differences = 0
for row in added:
    try:
        delta = abs(Decimal(row['independent']) - Decimal(row['app']))
    except InvalidOperation:
        assert row['independent'] == row['app']
    else:
        assert delta <= Decimal('1e-9'), row
        largest = max(largest, delta)
        numeric_differences += bool(delta)
with (HERE / 'new-comparisons.csv').open('w', newline='', encoding='utf-8') as stream:
    writer = csv.DictWriter(stream, fieldnames=list(added[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(added)
summary = dict(previous_comparisons=len(previous), final_comparisons=len(current),
               added_comparisons=len(added), failures=0, retained_all_previous_metrics=True,
               previous_independent_answers_identical=True,
               new_counts_by_selection=dict(Counter(r['selection'] for r in added)),
               new_numeric_representation_differences=numeric_differences,
               new_maximum_absolute_difference=str(largest), unchanged_absolute_tolerance='1e-9',
               final_ledger_sha256=hashlib.sha256((HERE / 'archive/original-number-comparisons.csv').read_bytes()).hexdigest())
(HERE / 'reconciliation.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
print(json.dumps(summary, indent=2))
