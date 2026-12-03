"""Instrument actual local-browser events without editing app calculation code.

Run with Streamlit, not Python directly. R7_TRACE_PATH names a scratch JSONL;
R7_APP_DIR optionally selects a frozen baseline. No data is written except the
trace and the app's normal local exports. Trace distinguishes full-app renders
from fragment-only export-control events; timings exclude browser/network.
"""
from functools import wraps
import inspect
import json
import os
from pathlib import Path
import runpy
from time import perf_counter

import streamlit as st

ROOT = Path(__file__).resolve().parents[2]
BUILD = Path(os.environ.get('R7_APP_DIR', ROOT / 'prof-build-M2'))
TRACE = Path(os.environ.get('R7_TRACE_PATH', ROOT.parent / 'r7-browser-runtime.jsonl'))
import sys
sys.path.insert(0, str(BUILD))
namespace = runpy.run_path(str(BUILD / 'streamlit_app.py'))
globals_ = namespace['main'].__globals__


def timed(label, function):
    @wraps(function)
    def call(*args, **kwargs):
        started = perf_counter()
        count = st.session_state.get('_r7_saved_render_count', 0)
        if label == 'saved-results-render':
            st.session_state['_r7_saved_render_count'] = count + 1
        try:
            return function(*args, **kwargs)
        finally:
            session = st.session_state.get('analysis_session')
            result = session.last_successful_results if session is not None else None
            record = dict(event=label, seconds=perf_counter()-started,
                          result_render_count=st.session_state.get('_r7_saved_render_count', 0),
                          rows=result.metadata.matching_row_count if result is not None else None,
                          artifact=st.session_state.get('export_artifact', (None,))[0])
            TRACE.parent.mkdir(parents=True, exist_ok=True)
            with TRACE.open('a', encoding='utf-8') as stream:
                stream.write(json.dumps(record) + '\n')
    return call


globals_['show_results'] = timed('saved-results-render', globals_['show_results'])
if 'export_controls' in globals_:
    globals_['export_controls'] = st.fragment(timed('export-controls', inspect.unwrap(globals_['export_controls'])))
timed('full-app', globals_['main'])()
