"""Real and explicitly synthetic R7 boundary/app/export checks; no source edits."""
from pathlib import Path
from dataclasses import replace
import json
import sys
import hashlib
import subprocess
import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT=Path(__file__).resolve().parents[2]
APP=ROOT/'prof-build-M2'
sys.path.insert(0,str(APP))
from src.load_data import load_data,load_preparation_metadata
from src.contracts import RELEVANCE,SCHEMAS,period_start
from src.dashboard_workflow import DashboardSession
from src.dashboard_presentation import COST_MODE,default_weights,cost_sample_messages,quarterly_cost_sample_groups,small_sample_messages,period_grid
from src.accessible_tables import page_positions,semantic_table
from src.dashboard_display import comparison_display
from src.evidence_summaries import cost_coverage
from src.export_briefing import export_briefing

OUT=Path(__file__).resolve().parent
SCRATCH=ROOT.parent/'r7-runtime'
SCRATCH.mkdir(exist_ok=True)

def main():
    data=APP/'data/rpw_usa_clean.csv.gz'
    prep=load_preparation_metadata(str(data)+'.validation.json',data)
    q=load_data(data,prep)
    rel=pd.DataFrame(columns=RELEVANCE)
    report=dict(commit=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip(),real=[])
    for codes,ps in [(['CUB'],['2017_1Q']),(['SOM','AFG','ARM','EGY'],['2025_3Q']),(['CUB'],[])]:
        r=DashboardSession(q,prep).analyze(ps,codes,200,default_weights(COST_MODE),rel,scoring_mode=COST_MODE)
        p=export_briefing(r,SCRATCH);html=p.read_text(encoding='utf-8')
        small,zero=quarterly_cost_sample_groups(r)
        for message in cost_sample_messages(r,'ranking')+small+zero:
            assert message in html,message
        report['real'].append(dict(codes=codes,periods=ps,summary=r.corridor_summary[['destination_code','median_total_cost','observations','total_quotes']].to_dict('records'),
            pooled_cautions=cost_sample_messages(r,'ranking'),quarterly_small=small,quarterly_zero=zero,
            channel_cautions=small_sample_messages(r),channel_counts=r.channel_summary[['receiving_country','channel_category','observations']].to_dict('records'),
            html_sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    # Zero eligible observations are not present in any real country-quarter group.
    # Synthetic prepared-schema rows drive the unchanged actual app calculation.
    rows=[]
    for code,name,count in [('IND','India',0),('CUB','Cuba',1),('SOM','Somalia',5),('AFG','Afghanistan',6)]:
        for n in range(max(1,count)):
            row=q.loc[q.destination_code.eq(code)].iloc[0].copy()
            row['id']=f'r7-synthetic-{code}-{n}'
            row['period']='2025_1Q';row['period_start']=period_start('2025_1Q');row['date']=pd.Timestamp('2025-02-01')
            row['transparent']='yes';row['cc1_total_cost_pct']=float(n+1) if count else float('nan')
            rows.append(row)
        if code=='CUB':
            for n in range(5):
                row=rows[1].copy();row['id']=f'r7-synthetic-CUB-Q3-{n}'
                row['period']='2025_3Q';row['period_start']=period_start('2025_3Q');row['date']=pd.Timestamp('2025-08-01')
                row['cc1_total_cost_pct']=float(n+11);rows.append(row)
    default=q.loc[q.destination_code.eq('MEX')].iloc[0].copy()
    default['id']='r7-default-only'; default['period']='2025_3Q'; default['period_start']=period_start('2025_3Q'); rows.append(default)
    synthetic=pd.DataFrame(rows)
    app=AppTest.from_file(str(APP/'streamlit_app.py'),default_timeout=90)
    app.session_state['analysis_session']=DashboardSession(synthetic,prep)
    app.session_state['destinations']=[]
    app.run();app.multiselect(key='destinations').set_value(['IND','CUB','SOM','AFG']);app.multiselect(key='periods').set_value([])
    app.button(key='update').click().run()
    assert not app.exception
    r=app.session_state['analysis_session'].last_successful_results
    a=r.corridor_summary.set_index('destination_code')
    assert {c:int(a.loc[c,'observations']) for c in a.index}==dict(IND=0,CUB=6,SOM=5,AFG=6)
    assert pd.isna(a.loc['IND','median_total_cost'])
    assert a.loc['CUB','median_total_cost']==12.5
    # Independent known per-quarter values: Cuba Q1 [1], Q3 [11,12,13,14,15].
    cubes=r.period_summary.loc[r.period_summary.destination_code.eq('CUB')].sort_values('reporting_period')
    assert cubes.observations.tolist()==[1,5] and cubes.median_total_cost.tolist()==[1.,13.]
    rank=cost_sample_messages(r,'ranking');small,zero=quarterly_cost_sample_groups(r)
    assert not any('Cuba' in m for m in rank) and 'Cuba: 2025 Q1 (1), 2025 Q3 (5)' in small
    assert zero==['India: 2025 Q1 (0)']
    assert any('No eligible cost quotes' in m for m in rank)
    assert any('Somalia: 5 eligible' in m for m in rank)
    assert not any('Afghanistan' in m for m in rank+small+zero)
    assert any('No eligible cost quotes' in x.value for x in app.tabs[1].info)
    path=export_briefing(r,SCRATCH);html=path.read_text(encoding='utf-8')
    for message in rank+small+zero:assert message in html
    assert 'Treat quarterly medians based on 1–5 eligible cost quotes cautiously' in html
    grid=period_grid(r);coverage=cost_coverage(r)
    assert coverage.loc[coverage.receiving_country.eq('India') & coverage.reporting_period.eq('2025_1Q'),'coverage_pct'].iloc[0]==0
    absent=coverage.loc[coverage.receiving_country.eq('India') & coverage.reporting_period.eq('2025_3Q')]
    assert absent.status.iloc[0]=='No matching quotes' and pd.isna(absent.coverage_pct.iloc[0])
    # Incomplete calendar quarter is a real global gap, not a measured zero.
    assert grid.loc[grid.Period.eq('2025_2Q'),'Cost status'].eq('No survey data').all()
    assert grid.loc[grid.Period.eq('2025_2Q'),'Median total cost (%)'].isna().all()
    # Synthetic unmatched intersection: no real country-quarter intersection is empty.
    empty=AppTest.from_file(str(APP/'streamlit_app.py'),default_timeout=90)
    subset=synthetic.loc[~(synthetic.destination_code.eq('CUB') & synthetic.period.eq('2025_3Q'))].copy()
    empty.session_state['analysis_session']=DashboardSession(subset,prep)
    empty.session_state['destinations']=[]
    empty.run();empty.multiselect(key='destinations').set_value(['CUB']);empty.multiselect(key='periods').set_value(['2025_3Q']);empty.button(key='update').click().run()
    assert not empty.exception and empty.session_state['analysis_session'].last_successful_results.metadata.matching_row_count==0
    assert any('No matching quotes for these' in x.value for x in empty.info)
    empty.multiselect(key='periods').set_value(['2025_1Q']);empty.button(key='update').click().run()
    assert empty.session_state['analysis_session'].last_successful_results.metadata.matching_row_count==1
    # Page through actual complete saved providers with raw numerical order and no overlap.
    real=DashboardSession(q,prep).analyze(['2025_3Q'],['MEX'],200,default_weights(COST_MODE),rel,scoring_mode=COST_MODE)
    rows=real.provider_details;seen=[]
    for page in [1,2]:seen+=page_positions(rows,'total_cost_pct',False,page)
    assert len(seen)==46 and len(set(seen))==46
    assert rows.iloc[seen].service_id.iloc[0]=='1212256148'
    # Missing + lexical-sort trap remain covered by existing eefba24 tests, reused not repeated.
    report['synthetic']=dict(summary=r.corridor_summary[['destination_code','median_total_cost','observations','total_quotes']].to_dict('records'),
        pooled_cautions=rank,quarterly_small=small,quarterly_zero=zero,
        zero_cost_median_unavailable=True,zero_usable_coverage_pct=0,absent_coverage_unavailable=True,
        unmatched_empty_then_recovered=True,missing_survey_is_gap=True,html_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    report['pagination']=dict(real_rows=46,pages=2,no_overlap_or_omission=True,ascending_first_id='1212256148')
    (OUT/'tiny-consistency-results.json').write_text(json.dumps(report,indent=2,default=str,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps(report,indent=2,default=str))

if __name__=='__main__': main()
