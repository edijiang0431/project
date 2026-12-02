"""Disposable presentation alternatives; NOT adopted production approaches.

Same numeric values/records; benchmark grid transport without Styler and HTML
cell serialization. Prototype grid formats do not certify all R9 visual details.
Only this evidence script is committed; production modules are never edited.
"""
import hashlib
from html import escape
import json
from numbers import Real,Integral
from pathlib import Path
import re
import runpy
import sys
from time import perf_counter
from unittest.mock import patch
from xml.etree import ElementTree as ET
import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT=Path(__file__).resolve().parents[2];APP=ROOT/'prof-build-M2';OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(APP));sys.path.insert(0,str(OUT))
from src.load_data import load_data,load_preparation_metadata
from src.contracts import RELEVANCE
from src.dashboard_workflow import DashboardSession
from src.dashboard_presentation import COST_MODE,default_weights,recent_provider_rows
from src.dashboard_display import display_table,LABELS,MONEY,COUNTS
from src import rendering


def fast_to_html(frame,index=False,escape=True,na_rep='Unavailable',float_format=str):
    """Experimental scalar encoder for exactly the renderer's current arguments."""
    assert index is False and escape is True
    def text(v):
        if pd.isna(v):return na_rep
        return float_format(v) if isinstance(v,Real) and not isinstance(v,Integral) else str(v)
    headers=''.join('<th>'+html_escape(str(c))+'</th>' for c in frame)
    rows=''.join('<tr>'+''.join('<td>'+html_escape(text(v))+'</td>' for v in row)+'</tr>' for row in frame.itertuples(index=False,name=None))
    return '<table><thead><tr>'+headers+'</tr></thead><tbody>'+rows+'</tbody></table>'


html_escape=lambda v:escape(v,quote=False)


def grid_main():
    import streamlit as st
    frame=st.session_state['frame'];mode=st.session_state['mode']
    start=perf_counter();styled=display_table(frame)
    with pd.option_context('styler.render.max_elements',max(262144,frame.size),'styler.render.max_rows',None,'styler.render.max_columns',None):
        if mode=='styler':st.dataframe(styled,hide_index=True,width='stretch')
        else:
            reverse={v:k for k,v in LABELS.items()}
            configs={}
            for col in styled.data:
                if pd.api.types.is_numeric_dtype(styled.data[col]):
                    raw=reverse.get(col,col)
                    configs[col]=st.column_config.NumberColumn(col,format='%d' if raw in COUNTS else '%.2f' if raw in MONEY else '%.3f')
            st.dataframe(styled.data,hide_index=True,width='stretch',column_config=configs)
    st.session_state['elapsed']=perf_counter()-start


def main():
 p=APP/'data/rpw_usa_clean.csv.gz';prep=load_preparation_metadata(str(p)+'.validation.json',p);q=load_data(p,prep)
 r=DashboardSession(q,prep).analyze([],[],500,default_weights(COST_MODE),pd.DataFrame(columns=RELEVANCE),scoring_mode=COST_MODE)
 # Capture the exact production provider display frame using its unchanged
 # provider_table producer, replacing only its final emission within this probe.
 namespace=runpy.run_path(str(APP/'streamlit_app.py'),run_name='r7_capture');g=namespace['provider_table'].__globals__
 captured=[];g['table']=lambda data,*args,**kwargs:captured.append(data.copy(deep=True));g['raw_table']=lambda *args,**kwargs:None
 g['provider_table'](recent_provider_rows(r),'Provider evidence')
 frame=captured[0]
 report=dict(basket=500,rows=len(frame),columns=len(frame.columns),grid=[],html=[])
 harness=f"import sys\nsys.path.insert(0,{str(OUT)!r})\nfrom experiment_presentation import grid_main\ngrid_main()\n"
 app=AppTest.from_string(harness,default_timeout=120);app.session_state['frame']=frame
 for mode in ['styler','number-columns','number-columns']:
  app.session_state['mode']=mode;start=perf_counter();app.run(timeout=120)
  assert not app.exception,[x.message for x in app.exception]
  observed=app.dataframe[0].value
  pd.testing.assert_frame_equal(observed,display_table(frame).data)
  report['grid'].append(dict(mode=mode,wall_seconds=perf_counter()-start,emit_seconds=app.session_state['elapsed'],
       raw_frame_exact_equal=True,rows=len(observed),columns=len(observed.columns)))
  (OUT/'presentation-experiment-results.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 def cells(html):
  tables=[]
  for chunk in re.findall(r'<table\b.*?</table>',html,re.S):
   t=ET.fromstring(chunk)
   tables.append(([c.text for c in t.findall('thead/tr/th')],[[c.text for c in row] for row in t.findall('tbody/tr')]))
  return tables
 before={name:getattr(r,name).copy(deep=True) for name in ['corridor_summary','period_summary','channel_summary','provider_details','fee_summary','fx_margin_summary']}
 # Existing formatted_table preprocessing is retained exactly; swap ONLY the
 # scalar-to-HTML encoder for the temporary experiment, including 29,542 rows.
 baseline=[];candidate=[]
 original=rendering.formatted_table
 # Exercise the complete body once per encoder to include exact/summary/provider
 # variants, chart bytes, warnings, metadata and all record tables.
 start=perf_counter();baseline_html=''.join(rendering.body_sections(r));baseline_time=perf_counter()-start
 start=perf_counter()
 with patch.object(pd.DataFrame,'to_html',fast_to_html):candidate_html=''.join(rendering.body_sections(r))
 candidate_time=perf_counter()-start
 a,b=cells(baseline_html),cells(candidate_html)
 mismatches=[]
 for ti,(old,new) in enumerate(zip(a,b)):
  if old[0]!=new[0]:mismatches.append(dict(table=ti,header_difference=True))
  for ri,(left,right) in enumerate(zip(old[1],new[1])):
   for ci,(v,w) in enumerate(zip(left,right)):
    if v!=w and len(mismatches)<12:mismatches.append(dict(table=ti,row=ri,column=old[0][ci],baseline=v,candidate=w))
 report['actual_mismatches']=mismatches
 assert re.findall(r'data:image/png;base64,([^\"]+)',baseline_html)==re.findall(r'data:image/png;base64,([^\"]+)',candidate_html)
 for name in before:pd.testing.assert_frame_equal(before[name],getattr(r,name))
 # Escaping, missing, signs, Unicode and sub-cent numbers; typed as object to
 # avoid silently coalescing integer/string identities in the security probe.
 sample=pd.DataFrame({'label':['<script>&"quoted"','México – เงินสด','line\nbreak',None],
                      'value':[-.0004,4.485,None,10.]})
 normal=original(sample,exact=True)
 with patch.object(pd.DataFrame,'to_html',fast_to_html):alternative=original(sample,exact=True)
 report['synthetic_semantic_equal']=cells(normal)==cells(alternative)
 report['html']=dict(baseline_seconds=baseline_time,candidate_seconds=candidate_time,all_table_cells_equal=a==b,
    tables=len(a),provider_rows=29542,embedded_pngs_identical=True,saved_frames_exact_equal=True,
    limitation='Prototype markup/classes/whitespace differ. Browser/assistive/style and full R9 format acceptance still required before any production choice.')
 report['synthetic_html_baseline']=normal;report['synthetic_html_candidate']=alternative
 (OUT/'presentation-experiment-results.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
 print(json.dumps({k:v for k,v in report.items() if not k.startswith('synthetic_html')},indent=2))
 assert a==b, 'Prototype failed semantic equivalence; see recorded actual_mismatches'
 assert report['synthetic_semantic_equal'], 'Prototype failed synthetic compatibility'


if __name__=='__main__':main()
