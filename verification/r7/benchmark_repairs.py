"""Small, identical before/after AppTest workflows; not a soak or browser timing.

Use --app-dir to select a frozen baseline or current integration build. Timed
exports here are AppTest full-script runs; real fragment-event timing is separate.
"""
import argparse
from dataclasses import asdict
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import sys
from time import perf_counter


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--app-dir', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--label', required=True)
    args = parser.parse_args()
    build = args.app_dir.resolve()
    sys.path.insert(0, str(build))
    import pandas as pd
    from streamlit.testing.v1 import AppTest
    from src.contracts import SCHEMAS

    report = dict(label=args.label, app_dir=str(build), python=sys.version,
                  platform=platform.platform(), logical_cpus=os.cpu_count(),
                  versions={n: importlib.metadata.version(n) for n in ('streamlit', 'pandas', 'matplotlib', 'plotly', 'pyarrow')},
                  prepared_sha256=hashlib.sha256((build / 'data/rpw_usa_clean.csv.gz').read_bytes()).hexdigest(),
                  settings=dict(destinations='all42', periods='all37', basket=500, mode='Cost & disclosure',
                                weights='2/3,1/3,0', evidence='No community evidence',
                                provider_search='', companions='closed', chart='Start at zero'), runs=[])
    app = AppTest.from_file(str(build / 'streamlit_app.py'), default_timeout=180)

    def run(name):
        start = perf_counter()
        app.run(timeout=180)
        elapsed = perf_counter() - start
        assert not app.exception, [e.message for e in app.exception]
        result = app.session_state['analysis_session'].last_successful_results
        report['runs'].append(dict(name=name, seconds=round(elapsed, 6), rows=result.metadata.matching_row_count))
        print(name, round(elapsed, 3), flush=True)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
        return result

    run('cold-default-startup')
    app.radio(key='evidence_source').set_value('No community evidence')
    app.button(key='load_evidence').click()
    run('load-no-evidence')
    app.multiselect(key='destinations').set_value([])
    app.multiselect(key='periods').set_value([])
    app.selectbox(key='amount').set_value(500)
    app.button(key='update').click()
    first = run('first-broad-update')
    assert first.metadata.matching_row_count == 29542
    frozen = {name: getattr(first, name).copy(deep=True) for name in SCHEMAS}
    app.button(key='update').click()
    second = run('warm-broad-update')
    for name in SCHEMAS:
        pd.testing.assert_frame_equal(frozen[name], getattr(second, name))
    for name in ('first-broad-export-apptest-full-script', 'warm-broad-export-apptest-full-script'):
        app.button(key='export').click()
        result = run(name)
        raw = app.session_state['export_artifact'][1]
        assert b'Showing 29542 of 29542 service rows' in raw
        report['runs'][-1]['export_bytes'] = len(raw)
        for field in SCHEMAS:
            pd.testing.assert_frame_equal(frozen[field], getattr(result, field))
    report['frames'] = {}
    for name, frame in frozen.items():
        # JSON normalizes machine representation; retained source values/order
        # also get persisted in a scratch pickle for exact baseline equality.
        payload = frame.to_json(orient='split', date_format='iso', double_precision=15)
        report['frames'][name] = dict(rows=len(frame), columns=list(frame), sha256=hashlib.sha256(payload.encode()).hexdigest())
    snapshot = args.output.with_suffix('.frames.pkl')
    pd.to_pickle(dict(frames=frozen, metadata=asdict(first.metadata)), snapshot)
    report['exact_snapshot_scratch'] = str(snapshot)
    report['frames_unchanged_across_runs'] = True
    report['limitations'] = 'First calls in this process/session; no OS cache flush. AppTest executes full scripts even for fragment widgets; real browser fragment timings are separate. No browser/network latency inferred.'
    args.output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
