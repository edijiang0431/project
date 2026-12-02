"""Instrument unchanged production functions in AppTest; no production edits/cache.

Run from root with app .venv Python, -B. Full run: two ordinary broad Updates,
two ordinary exports, then one cProfile sample of each. Cold means first call
in this process/session, NOT a cold OS disk cache. Output is evidence here;
large generated HTML stays in sibling scratch. Only execution is instrumented.
"""
from collections import defaultdict
from contextlib import ExitStack
import cProfile
from functools import wraps
import hashlib
import json
import os
from pathlib import Path
import platform
import pstats
import runpy
import subprocess
import sys
from time import perf_counter
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
APP=ROOT/'prof-build-M2'
OUT=Path(__file__).resolve().parent
SCRATCH=ROOT.parent/'r7-profile-runtime'
sys.path.insert(0,str(APP))
sys.path.insert(0,str(OUT))


def profiled_main():
    """Called IN Streamlit's script thread, so cProfile includes real work."""
    import pandas as pd
    import streamlit as st
    import src.dashboard_workflow as workflow
    import src.rendering as rendering
    from pandas.io.formats.style import Styler
    namespace=runpy.run_path(str(APP/'streamlit_app.py'),run_name='r7_instrumented')
    g=namespace['main'].__globals__
    totals=defaultdict(lambda:dict(calls=0,inclusive_seconds=0.,self_seconds=0.))
    stack=[];frames=[]
    def timed(name,fn):
        @wraps(fn)
        def call(*args,**kwargs):
            start=perf_counter();slot=[0.];stack.append(slot)
            try:return fn(*args,**kwargs)
            finally:
                elapsed=perf_counter()-start;stack.pop()
                if stack:stack[-1][0]+=elapsed
                t=totals[name];t['calls']+=1;t['inclusive_seconds']+=elapsed;t['self_seconds']+=elapsed-slot[0]
                if name=='app.table':
                    frames.append(dict(name=args[1] if len(args)>1 else kwargs.get('name'),rows=len(args[0]),columns=len(args[0].columns),seconds=elapsed))
        return call
    label=st.session_state.get('r7_label','cold-default')
    profiling=st.session_state.get('r7_cprofile',False)
    profile=cProfile.Profile() if profiling else None
    original_export=workflow.export_briefing
    SCRATCH.mkdir(exist_ok=True)
    with ExitStack() as contexts:
        for name in ['load_data','load_preparation_metadata','show_results','table','raw_table','provider_table','display_table','companion','trend_figure','fee_distribution_figures']:
            g[name]=timed('app.'+name,g[name])
        for obj,names,prefix in [(workflow.DashboardSession,['analyze','matches','validate_inputs'],'workflow'),
            (rendering,['body_sections','formatted_table','make_figures','fee_distribution_figures','figure_html','header_html'],'html'),
            (st,['dataframe','plotly_chart','pyplot','html'],'streamlit'),(pd.DataFrame,['to_html'],'pandas'),
            (Styler,['_translate'],'styler')]:
            for name in names:contexts.enter_context(patch.object(obj,name,timed(prefix+'.'+name,getattr(obj,name))))
        contexts.enter_context(patch.object(workflow,'export_briefing',timed('html.export_briefing',lambda result,output_dir:original_export(result,SCRATCH))))
        started=perf_counter()
        if profile:profile.enable()
        try:g['main']()
        finally:
            if profile:profile.disable()
            elapsed=perf_counter()-started
            record=dict(label=label,profiled=profiling,main_seconds=elapsed,timers=dict(totals),tables=frames)
            if profile:
                rows=[]
                for (filename,line,name),(primitive,calls,own,cumulative,callers) in pstats.Stats(profile).stats.items():
                    try:filename=str(Path(filename).relative_to(ROOT))
                    except ValueError:filename=Path(filename).name
                    rows.append(dict(file=filename,line=line,function=name,calls=calls,self_seconds=own,cumulative_seconds=cumulative))
                record['profile_top_cumulative']=sorted(rows,key=lambda r:r['cumulative_seconds'],reverse=True)[:55]
                record['profile_top_self']=sorted(rows,key=lambda r:r['self_seconds'],reverse=True)[:35]
            st.session_state['r7_last_profile']=record


def main():
    import importlib.metadata as metadata
    import pandas as pd
    from streamlit.testing.v1 import AppTest
    from src.contracts import SCHEMAS
    source=APP/'data/rpw_usa_clean.csv.gz'
    evidence=dict(commit=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip(),
        prepared_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),python=sys.version,platform=platform.platform(),cpu=platform.processor(),
        logical_cpus=os.cpu_count(),versions={m:metadata.version(m) for m in ['streamlit','pandas','matplotlib','plotly','pyarrow']},
        settings=dict(destinations='empty = all 42',periods='empty = all 37',amount=500,scoring_mode='Cost & disclosure',
            weights='2/3, 1/3, 0',evidence='No community evidence',provider_search='',provider_sort='Most recent selected records',
            provider_ascending=False,keep_unavailable=True,channel_country='Mexico',channel_category='Internet-only',
            chart_scale='Start at zero',companions='all closed'),runs=[])
    harness=f"import sys\nsys.path.insert(0,{str(OUT)!r})\nsys.path.insert(0,{str(APP)!r})\nfrom profile_broad import profiled_main\nprofiled_main()\n"
    app=AppTest.from_string(harness,default_timeout=240)
    def run(label,profiled=False):
        app.session_state['r7_label']=label;app.session_state['r7_cprofile']=profiled
        start=perf_counter();app.run(timeout=240);wall=perf_counter()-start
        assert not app.exception,[x.message for x in app.exception]
        rec=app.session_state['r7_last_profile'];rec['apptest_wall_seconds']=wall
        result=app.session_state['analysis_session'].last_successful_results
        if result is not None:rec['rows']=result.metadata.matching_row_count
        evidence['runs'].append(rec)
        (OUT/'performance-results.json').write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf-8')
        print(label,round(wall,3),'wall;',round(rec['main_seconds'],3),'main; rows',rec.get('rows'),flush=True)
        return result
    run('cold-default-session-load')
    app.radio(key='evidence_source').set_value('No community evidence');app.button(key='load_evidence').click()
    run('load-explicit-no-evidence')
    app.multiselect(key='destinations').set_value([]);app.multiselect(key='periods').set_value([])
    app.selectbox(key='amount').set_value(500);app.button(key='update').click()
    first=run('first-broad-update-unprofiled')
    assert first.metadata.matching_row_count==29542 and len(first.metadata.resolved_destinations)==42 and len(first.metadata.resolved_periods)==37
    frozen={name:getattr(first,name).copy(deep=True) for name in SCHEMAS}
    app.button(key='update').click();second=run('warm-broad-update-unprofiled')
    for name in SCHEMAS:pd.testing.assert_frame_equal(frozen[name],getattr(second,name))
    for label in ['first-broad-export-unprofiled','warm-broad-export-unprofiled']:
        app.button(key='export').click();run(label)
        raw=app.session_state['export_artifact'][1]
        evidence['runs'][-1]['export_bytes']=len(raw)
        evidence['runs'][-1]['export_sha256']=hashlib.sha256(raw).hexdigest()
        assert b'Showing 29542 of 29542 service rows' in raw
    app.button(key='update').click();run('warm-broad-update-cprofile',True)
    app.button(key='export').click();run('warm-broad-export-cprofile',True)
    result=app.session_state['analysis_session'].last_successful_results
    for name in SCHEMAS:pd.testing.assert_frame_equal(frozen[name],getattr(result,name))
    evidence['result_frames_unchanged']=True
    evidence['result_deep_bytes']={name:int(getattr(result,name).memory_usage(index=True,deep=True).sum()) for name in SCHEMAS}
    evidence['notes']='Timers are inclusive and must not be summed across nesting. cProfile adds overhead; ordinary runs supply latency. Cold session does not flush OS caches. No browser/network latency measurement.'
    (OUT/'performance-results.json').write_text(json.dumps(evidence,indent=2)+'\n',encoding='utf-8')


if __name__=='__main__':main()
