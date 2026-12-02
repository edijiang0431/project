"""Reproducible Streamlit AppTest hardening probes, not manual browser observations.

Run from repository root with the app .venv Python. No app/tests/data edits.
Synthetic uploaded bytes replace only file-chooser transport, not app validation.
"""
from pathlib import Path
from io import BytesIO
from unittest.mock import patch
from time import perf_counter
import hashlib
import json
import subprocess
import sys
import pandas as pd
from streamlit.testing.v1 import AppTest

ROOT=Path(__file__).resolve().parents[2]
APP=ROOT/'prof-build-M2'
sys.path.insert(0,str(APP))
from src.export_briefing import export_briefing
from src.dashboard_presentation import COST_MODE, COMMUNITY_MODE
from src.contracts import SCHEMAS

OUT=Path(__file__).resolve().parent
SCRATCH=ROOT.parent/'r7-runtime'
SCRATCH.mkdir(exist_ok=True)
records=[]
RUN_FILE='ui-boundary-results.json' if '--boundaries' in sys.argv else 'ui-results.json'
app=AppTest.from_file(str(APP/'streamlit_app.py'),default_timeout=120)
upload=None


def saved():
    return app.session_state['analysis_session'].last_successful_results


def run(label, expected='No exception; saved values/settings remain traceable'):
    started=perf_counter()
    with patch('streamlit.file_uploader', return_value=upload), patch('src.dashboard_workflow.export_briefing',
            side_effect=lambda result,output_dir:export_briefing(result,SCRATCH)):
        app.run(timeout=120)
    rec=dict(step=len(records)+1,label=label,seconds=round(perf_counter()-started,3),expected=expected,
             exceptions=[x.message for x in app.exception],errors=[x.value for x in app.error],
             warnings=[x.value for x in app.warning],export_disabled=app.button(key='export').disabled if len(app.button) else None)
    if not app.exception:
        r=saved()
        if r is not None:
            rec['saved']=dict(amount=r.metadata.transfer_amount_usd,periods=r.metadata.resolved_periods,
                countries=[d.destination_code for d in r.metadata.resolved_destinations],mode=r.metadata.scoring_mode,
                rows=r.metadata.matching_row_count)
    records.append(rec)
    print(rec['step'], label, rec['seconds'], 'exceptions=',rec['exceptions'],flush=True)
    (OUT/RUN_FILE).write_text(json.dumps(records,indent=2,default=str,ensure_ascii=False)+'\n',encoding='utf-8')
    assert not app.exception, rec


def update(label):
    app.button(key='update').click();run(label)
    assert not app.button(key='export').disabled


def set_upload(label,content):
    global upload
    upload=BytesIO(content);upload.name='r7-'+label+'.csv'
    app.radio(key='evidence_source').set_value('Upload CSV');run('Choose upload '+label)
    app.button(key='load_evidence').click();run('Load upload '+label, 'Load valid/header-only evidence without inventing ratings' if label in ('header-only','valid-synthetic') else 'Reject malformed evidence; block update/export without fabricating scores')


def main():
    run('Fresh default automatic analysis')
    assert saved().metadata.matching_row_count==46
    if '--boundaries' in sys.argv:
        app.selectbox(key='scoring_mode').set_value(COMMUNITY_MODE);run('Choose community mode for zero-weight boundary')
        app.number_input(key='cost_weight').set_value(.5)
        app.number_input(key='transparency_weight').set_value(.5)
        app.number_input(key='relevance_weight').set_value(0.)
        update('Explicit community weight zero with missing ratings is valid')
        assert saved().corridor_summary.campaign_priority_score.notna().all()
        app.number_input(key='cost_weight').set_value(0.)
        app.number_input(key='transparency_weight').set_value(0.)
        app.button(key='update').click();run('All three weights zero rejected')
        assert app.error and app.button(key='export').disabled
        app.selectbox(key='scoring_mode').set_value(COST_MODE)
        update('Mode defaults recover from invalid zero-sum weights')
        previous=saved()
        app.number_input(key='provider_min_total_cost_pct').set_value(1e300)
        app.checkbox(key='provider_keep_unknown').set_value(False);run('Huge finite view-only bound gives no matches')
        assert saved() is previous and not app.button(key='export').disabled
        assert any('Showing 0 of 46' in x.value for x in app.caption)
        app.number_input(key='provider_min_total_cost_pct').set_value(None)
        app.checkbox(key='provider_keep_unknown').set_value(True);run('Clear huge bound restores all rows')
        assert any('Showing 46 of 46' in x.value for x in app.caption)
        return
    if '--late' not in sys.argv:
        for cycle in range(1,1 if '--skip-cycles' in sys.argv else 4):
            for codes,ps,amount in [(['CUB'],['2025_3Q'],200),(['MEX'],['2024_3Q','2024_4Q','2025_1Q','2025_3Q'],500),(['MEX'],['2025_3Q'],200)]:
                previous=saved()
                app.multiselect(key='destinations').set_value(codes)
                app.multiselect(key='periods').set_value(ps)
                app.selectbox(key='amount').set_value(amount)
                run(f'Cycle {cycle} edit {codes}/{ps}/{amount}','Saved result unchanged; stale warning and blocked export')
                assert saved() is previous and app.button(key='export').disabled
                update(f'Cycle {cycle} Update {codes}/{amount}')
        app.button(key='latest_four').click();run('Latest-four preset auto-update')
        assert saved().metadata.calendar_window==('2024_4Q','2025_1Q','2025_2Q','2025_3Q')
        app.multiselect(key='periods').set_value(['2025_3Q']);update('Manual quarter clears preset')
        assert not saved().metadata.calendar_window
        baseline=saved()
        for query in ['MoneyGram 2025 Q3','zzzz','[','', '1212256148','  moneygram   2025 q3  ']:
            app.text_input(key='provider_search').set_value(query);run('Provider search '+repr(query))
            assert saved() is baseline and not app.button(key='export').disabled
        app.text_input(key='provider_search').set_value('')
        for sort in ['Most recent selected records','Total cost (%)','Transfer fee','FX margin (%)','Provider']:
            for ascending in [False,True]:
                app.selectbox(key='provider_sort').set_value(sort)
                app.checkbox(key='provider_ascending').set_value(ascending);run(f'Provider sort {sort} ascending={ascending}')
                assert saved() is baseline
        for field in ['total_cost_pct','transfer_fee','exchange_rate_margin']:
            app.number_input(key='provider_min_'+field).set_value(100.)
            app.number_input(key='provider_max_'+field).set_value(-100.);run('Contradictory bounds '+field)
            assert any('minimum cannot exceed maximum' in x.value for x in app.error)
            app.number_input(key='provider_min_'+field).set_value(None)
            app.number_input(key='provider_max_'+field).set_value(None)
            app.checkbox(key='provider_keep_unknown').set_value(False);run('Clear bounds '+field)
        app.checkbox(key='provider_keep_unknown').set_value(True)
        for country in ['Mexico']:
            app.selectbox(key='channel_country').set_value(country)
            for category in ['Internet-only','Counter-only','Mixed','Other/unknown']:
                app.selectbox(key='channel_category').set_value(category);run('Channel drilldown '+category)
        for scale in ['Focus on variation','Start at zero']:
            app.radio(key='cost_scale').set_value(scale);run('Chart scale '+scale)
    # Open each companion available at this state, including technical/evidence tables.
    companion_keys=[w.key for w in app.checkbox if str(w.key).endswith(':show')]
    for key in companion_keys:
        app.checkbox(key=key).set_value(True)
    run('Open every available companion',str(companion_keys))
    provider='readable:Provider evidence'
    for column in ['total_cost_pct','collection_date','provider']:
        app.selectbox(key=provider+':sort').set_value(column);run('Select companion column '+column)
        for descending in [False,True]:
            app.checkbox(key=provider+':descending').set_value(descending);run(f'Companion sort {column} descending={descending}')
    app.selectbox(key=provider+':sort').set_value(None);run('Companion restore original order')
    for page in [2,1,2,1]:
        app.number_input(key=provider+':page').set_value(page);run(f'Companion page {page}')
    app.text_input(key='provider_search').set_value('MoneyGram 2025 Q3');run('Narrow search clamps companion page')
    app.button(key='export').click();run('Create complete HTML while provider search has three rows')
    html=app.session_state['export_artifact'][1].decode('utf-8')
    assert 'Showing 46 of 46' in html and '1212256148' in html and 'negative total cost' in html
    (OUT/'export-check.json').write_text(json.dumps(dict(bytes=len(html.encode()),sha256=hashlib.sha256(html.encode()).hexdigest(),complete_rows=46,view_rows=3),indent=2)+'\n')
    # Bounds permitted by UI; no bypass of widgets for ordinary invalid-weight checks.
    app.number_input(key='cost_weight').set_value(1.)
    app.number_input(key='transparency_weight').set_value(1.);run('Invalid sum 2 blocks export')
    app.button(key='update').click();run('Invalid sum update rejected')
    assert app.error and app.button(key='export').disabled
    app.number_input(key='cost_weight').set_value(1.)
    app.number_input(key='transparency_weight').set_value(0.);update('Boundary weights 1 and 0 recover')
    app.selectbox(key='scoring_mode').set_value(COMMUNITY_MODE);update('Community mode without ratings keeps score unavailable')
    assert saved().corridor_summary.campaign_priority_score.isna().all()
    for source in ['No community evidence','Project CSV','ACS community-size proxy']:
        # Use actual radio option spelling for the ACS source.
        if source.startswith('ACS'): source=next(x for x in app.radio(key='evidence_source').options if 'ACS' in x)
        app.radio(key='evidence_source').set_value(source);run('Choose evidence '+source)
        app.button(key='load_evidence').click();run('Load evidence '+source)
        update('Apply evidence '+source)
    # Actual uploader validation, replacing only chooser transport with named in-memory bytes.
    app.radio(key='evidence_source').set_value('Upload CSV')
    run('Upload source with no file')
    app.button(key='load_evidence').click();run('Load without file')
    assert any('Choose a CSV file first' in x.value for x in app.error)
    for name,content in [('wrong-columns',b'country,rating\nMEX,4\n'),('bad-utf8',b'\xff\xfe\xff'),
        ('unclosed-quote',b'destination_code,relevance_rating,rationale,evidence_source,evidence_date\n"MEX,4,x,x,2026-12-02'),
        ('bad-rating-date',b'destination_code,relevance_rating,rationale,evidence_source,evidence_date\nMEX,99,synthetic,probe,12/02/2026\n'),
        ('unknown-country',b'destination_code,relevance_rating,rationale,evidence_source,evidence_date\nXXX,3,synthetic,probe,2026-12-02\n')]:
        set_upload(name,content)
        assert app.error and app.button(key='update').disabled and app.button(key='export').disabled
    set_upload('header-only',b'destination_code,relevance_rating,rationale,evidence_source,evidence_date\n')
    update('Apply header-only evidence: scores remain unavailable')
    assert saved().corridor_summary.campaign_priority_score.isna().all()
    set_upload('valid-synthetic',b'destination_code,relevance_rating,rationale,evidence_source,evidence_date\nMEX,3,Synthetic R7 probe,Not actual campaign evidence,2026-12-02\n')
    update('Apply valid synthetic rating')
    assert saved().corridor_summary.campaign_priority_score.notna().all()
    app.selectbox(key='scoring_mode').set_value(COST_MODE)
    app.radio(key='evidence_source').set_value('No community evidence');run('Choose no evidence for final all selection')
    app.button(key='load_evidence').click();run('Load explicit no evidence')
    app.multiselect(key='destinations').set_value([])
    app.multiselect(key='periods').set_value([])
    app.selectbox(key='amount').set_value(500)
    # Close companions so this scale check measures the ordinary app path.
    for w in app.checkbox:
        if str(w.key).endswith(':show'): w.set_value(False)
    app.text_input(key='provider_search').set_value('')
    update('Empty lists = all 42 countries x 37 periods, USD500')
    assert saved().metadata.matching_row_count==29542
    app.button(key='export').click();run('All-selection complete HTML export')
    name,content=app.session_state['export_artifact']
    records[-1]['export_bytes']=len(content)
    records[-1]['export_sha256']=hashlib.sha256(content).hexdigest()
    # Explicit all choices must match empty-list semantics numerically.
    old=saved()
    app.multiselect(key='destinations').set_value(sorted(app.session_state['analysis_session'].quotes.destination_code.unique()))
    app.multiselect(key='periods').set_value(sorted(app.session_state['analysis_session'].quotes.period.unique()))
    update('Explicit all countries/quarters equals empty-list calculation')
    for name in SCHEMAS: pd.testing.assert_frame_equal(getattr(old,name),getattr(saved(),name))
    records[-1]['all_frames_equal_to_empty_selection']=True
    summary=dict(commit=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip(),
        steps=len(records),total_rerun_seconds=round(sum(r['seconds'] for r in records),3),
        max_seconds=max(r['seconds'] for r in records),app_exceptions=sum(len(r['exceptions']) for r in records),
        companions_opened=companion_keys)
    (OUT/RUN_FILE).write_text(json.dumps(records,indent=2,default=str,ensure_ascii=False)+'\n',encoding='utf-8')
    (OUT/'ui-summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(summary)


if __name__=='__main__': main()
