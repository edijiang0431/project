"""One fresh default-session timing, to investigate variable cold-start readings."""
import argparse
from contextlib import ExitStack
from functools import wraps
import json
from pathlib import Path
import runpy
import sys
from time import perf_counter
from unittest.mock import patch


def startup(build, output):
    begin = perf_counter()
    namespace = runpy.run_path(str(build / 'streamlit_app.py'))
    globals_ = namespace['main'].__globals__
    report = dict(app_import_seconds=perf_counter()-begin, timers={})
    def timed(name, function):
        @wraps(function)
        def call(*args, **kwargs):
            start = perf_counter()
            try:
                return function(*args, **kwargs)
            finally:
                entry = report['timers'].setdefault(name, dict(calls=0, inclusive_seconds=0.))
                entry['calls'] += 1
                entry['inclusive_seconds'] += perf_counter()-start
        return call
    with ExitStack() as stack:
        for name in ('load_preparation_metadata', 'load_data', 'show_results', 'table'):
            globals_[name] = timed(name, globals_[name])
        cls = globals_['DashboardSession']
        for name in ('analyze', 'matches', 'data_cautions'):
            if hasattr(cls, name):
                stack.enter_context(patch.object(cls, name, timed('session.'+name, getattr(cls, name))))
        start = perf_counter()
        globals_['main']()
        report['main_seconds'] = perf_counter()-start
    output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--app-dir', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    build, output = args.app_dir.resolve(), args.output.resolve()
    sys.path.insert(0, str(build))
    from streamlit.testing.v1 import AppTest
    harness = (f'import sys,runpy\nsys.path.insert(0,{str(build)!r})\n'
               f'n=runpy.run_path({str(Path(__file__).resolve())!r})\n'
               f'n["startup"](n["Path"]({str(build)!r}),n["Path"]({str(output)!r}))\n')
    app = AppTest.from_string(harness, default_timeout=60)
    start = perf_counter()
    app.run()
    elapsed = perf_counter()-start
    assert not app.exception, [e.message for e in app.exception]
    report = json.loads(output.read_text())
    report['apptest_wall_seconds'] = elapsed
    report['notes'] = 'One fresh process/session; inclusive nested timers must not be summed; OS caches not flushed.'
    output.write_text(json.dumps(report, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
