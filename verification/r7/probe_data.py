"""Read-only prepared-data R7 investigation; NOT original-workbook/R5 verification.

Run: prof-build-M2/.venv/Scripts/python.exe -B verification/r7/probe_data.py
Writes only this directory. Published input is never changed.
"""
from pathlib import Path
from hashlib import sha256
import json
import subprocess
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
APP = ROOT / 'prof-build-M2'
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(APP))
from src.load_data import load_data, load_preparation_metadata
from src.contracts import NUMERIC, RELEVANCE
from src.dashboard_workflow import DashboardSession
from src.dashboard_presentation import COST_MODE, default_weights, pricing_caveats
from src.calculate_summaries import classify_channel
from src.load_relevance import validate_relevance


def run():
    path = APP / 'data/rpw_usa_clean.csv.gz'
    prep = load_preparation_metadata(str(path) + '.validation.json', path)
    q = load_data(path, prep)
    raw = pd.read_csv(path, dtype=str, keep_default_na=False)
    rel = pd.DataFrame(columns=RELEVANCE)
    def analysis(rows=q, codes=(), periods=(), amount=200):
        return DashboardSession(rows, prep).analyze(list(periods), list(codes), amount,
                    default_weights(COST_MODE), rel, scoring_mode=COST_MODE)
    report = dict(commit=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'], text=True).strip(),
                  prepared_sha256=sha256(path.read_bytes()).hexdigest(), rows=len(q),
                  countries=q.destination_code.nunique(), periods=q.period.nunique(),
                  min_date=str(q.date.min()), max_date=str(q.date.max()), missing_dates=int(q.date.isna().sum()))
    cols = [c for c in q if c != 'id']
    dup = q.duplicated(cols, keep=False)
    extra = q.duplicated(cols)
    q.loc[dup].to_csv(OUT/'duplicate-looking-rows.csv', index=False)
    report['duplicates'] = dict(duplicate_ids=int(q.id.duplicated().sum()), involved=int(dup.sum()),
                               excess=int(extra.sum()), groups=len(q.loc[dup,cols].drop_duplicates()))
    # Sensitivity only: do not assert the source rows should be removed.
    before, after = analysis(), analysis(q.loc[~extra].copy())
    comparisons=[]
    for name in ['corridor_summary','period_summary']:
        keys=['destination_code'] + (['reporting_period'] if name=='period_summary' else [])
        a,b=[getattr(r,name).set_index(keys) for r in (before,after)]
        for key in a.index:
            old,new=a.loc[key], b.loc[key]
            if old.observations != new.observations:
                comparisons.append(dict(table=name,key=str(key),old_count=int(old.observations),new_count=int(new.observations),
                                        old_median=old.median_total_cost,new_median=new.median_total_cost))
    pd.DataFrame(comparisons).to_csv(OUT/'duplicate-sensitivity.csv',index=False)
    report['duplicate_sensitivity'] = dict(affected_groups=len(comparisons),
        changed_medians=int(sum(x['old_median']!=x['new_median'] for x in comparisons)),
        meaning='Exploratory removal of exact non-ID duplicates, not a correction or firm deduplication.')
    report['category_variants']={}
    for col in ['firm','firm_type','access_point','payment_instrument','pickup_method','transparent','receiving_network_coverage','speed_actual','destination_region','destination_income','destination_lending']:
        values=q[col].dropna().astype(str)
        grouped={}
        for v in values.unique(): grouped.setdefault(' '.join(v.casefold().split()),[]).append(v)
        report['category_variants'][col]=[v for v in grouped.values() if len(v)>1]
    report['country_name_conflicts']={c:int(q.groupby(c)[n].nunique().gt(1).sum()) for c,n in
        [('source_code','source_name'),('destination_code','destination_name')]}
    report['sentinels']={c:{v:int(raw[c].eq(v).sum()) for v in ['','N/A','NA','..','0'] if raw[c].eq(v).any()}
                        for c in raw if raw[c].isin(['','N/A','NA','..','0']).any()}
    report['missing_numeric']={c:int(q[c].isna().sum()) for c in NUMERIC}
    report['numeric_ranges']={c:dict(min=q[c].min(),max=q[c].max()) for c in NUMERIC}
    report['transparent_counts']=q.transparent.value_counts().to_dict()
    report['channels']=q.access_point.fillna('').map(lambda v:classify_channel(v)[0]).value_counts().to_dict()
    report['missing_pickup']=dict(method=int(q.pickup_method.isna().sum()),location=int(q.pickup_location.isna().sum()),
            cash_without_location=int((q.pickup_method.eq('Cash') & q.pickup_location.isna()).sum()))
    residuals=[]
    for prefix in ['cc1','cc2']:
        eligible=q.transparent.eq('yes') & q.inter_lcu_bank_fx.gt(0) & q[prefix+'_lcu_fx_rate'].gt(0) & q[prefix+'_fx_margin'].notna()
        implied=100*(1-q[prefix+'_lcu_fx_rate']/q.inter_lcu_bank_fx)
        delta=q[prefix+'_fx_margin']-implied
        report[prefix+'_rate']=dict(eligible=int(eligible.sum()),over_002pp=int((eligible & delta.abs().gt(.02)).sum()),
                                   over_1pp=int((eligible & delta.abs().gt(1)).sum()))
        mask=eligible & delta.abs().gt(1)
        frame=q.loc[mask,['id','destination_name','period','firm','inter_lcu_bank_fx',prefix+'_lcu_fx_rate',prefix+'_fx_margin']].copy()
        frame['diagnostic_margin_pct']=implied.loc[mask]; frame['published_minus_diagnostic_pp']=delta.loc[mask]
        frame.to_csv(OUT/(prefix+'-rate-diagnostics.csv'),index=False)
        comp=q[prefix+'_lcu_fee']/q[prefix+'_lcu_amount']*100+q[prefix+'_fx_margin']
        valid=q.transparent.eq('yes') & q[prefix+'_lcu_amount'].gt(0)
        mask=valid & (q[prefix+'_total_cost_pct']-comp).abs().gt(.05)
        frame=q.loc[mask,['id','destination_name','period','firm',prefix+'_lcu_amount',prefix+'_lcu_fee',prefix+'_fx_margin',prefix+'_total_cost_pct']].copy()
        frame['component_cost_pct']=comp.loc[mask]
        frame.to_csv(OUT/(prefix+'-component-residuals.csv'),index=False)
        report[prefix+'_components_over_005pp']=int(mask.sum())
        report[prefix+'_costs']=dict(negative=int((valid & q[prefix+'_total_cost_pct'].lt(0)).sum()),
            zero=int((valid & q[prefix+'_total_cost_pct'].eq(0)).sum()),above100=int((valid & q[prefix+'_total_cost_pct'].gt(100)).sum()))
    report['extreme_nepal']=q.loc[q.id.eq('928234770')].to_dict('records')
    nepal=analysis(codes=['NPL'], periods=['2023_2Q'])
    reduced=analysis(q.loc[~q.id.eq('928234770')].copy(),codes=['NPL'],periods=['2023_2Q'])
    report['nepal_sensitivity']={label:r.corridor_summary[['observations','median_total_cost']].to_dict('records')
                                  for label,r in [('published',nepal),('without_extreme_sensitivity_only',reduced)]}
    report['nepal_current_pricing_cautions']=pricing_caveats(nepal)
    report['period_counts']=q.groupby('period').size().to_dict()
    report['country_period_grid']=dict(possible=q.destination_code.nunique()*q.period.nunique(),observed=len(q.groupby(['destination_code','period'])))
    latest=q.loc[q.period.eq('2025_3Q')]
    report['latest']=dict(rows=len(latest),countries=latest.destination_code.nunique(),dates=[str(latest.date.min()),str(latest.date.max())])
    rate_one=latest.cc1_lcu_fx_rate.eq(1)
    mix=latest.assign(rate_one=rate_one).groupby('destination_code').rate_one.agg(['sum','count'])
    nigeria=q.loc[q.destination_code.eq('NGA')].assign(rate_one=lambda x:x.cc1_lcu_fx_rate.eq(1)).groupby('period').rate_one.mean()
    ethiopia=q.loc[q.destination_code.eq('ETH')].groupby('period').inter_lcu_bank_fx.median()
    report['related_professor_examples']=dict(latest_rate_one_rows=int(rate_one.sum()),
        latest_negative_margin_rows=int(latest.cc1_fx_margin.lt(0).sum()),latest_negative_total_rows=int(latest.cc1_total_cost_pct.lt(0).sum()),
        mixed_rate_one_corridors=int(((mix['sum']>0)&(mix['sum']<mix['count'])).sum()),
        nigeria_rate_one_share_by_period=nigeria.to_dict(),
        ethiopia_benchmark_2024Q2=float(ethiopia['2024_2Q']),ethiopia_benchmark_2024Q3=float(ethiopia['2024_3Q']),
        caution='Rate=1 pattern is a diagnostic, not independent verification of payout currency or source quoting units.')

    # Application join cardinality: complete one-to-one valid relevance vs absent evidence.
    enriched=pd.DataFrame([dict(destination_code=c,relevance_rating=3,rationale='R7 synthetic join probe',evidence_source='Synthetic, not real campaign need',evidence_date='2026-12-02') for c in sorted(q.destination_code.unique())])
    r=DashboardSession(q,prep).analyze([],[],200,default_weights(COST_MODE),enriched,scoring_mode=COST_MODE)
    report['join_cardinality']=dict(provider_rows=len(r.provider_details),input_rows=len(q),provider_ids=r.provider_details.service_id.nunique(),
        corridor_rows=len(r.corridor_summary),unique_corridors=r.corridor_summary.destination_code.nunique(),
        period_rows=len(r.period_summary),expected_period_groups=len(q.groupby(['destination_code','period'])),
        channel_total=int(r.channel_summary.total_quotes.sum()),corridor_total=int(r.corridor_summary.total_quotes.sum()),
        period_total=int(r.period_summary.total_quotes.sum()))
    for name in ['period_summary','channel_summary','provider_details','fee_summary','fx_margin_summary']:
        pd.testing.assert_frame_equal(getattr(before,name),getattr(r,name))
    report['join_cardinality']['non_score_frames_unchanged_with_evidence']=True
    try:
        validate_relevance(pd.concat([enriched,enriched.iloc[[0]]],ignore_index=True),set(q.destination_code))
    except ValueError as exc:
        assert 'Duplicate destination_code' in str(exc)
        report['join_cardinality']['duplicate_evidence_key_rejected']=str(exc)
    else:
        raise AssertionError('Duplicate evidence key accepted')
    # Find actual boundary groups, including transparent exclusions producing zero usable costs.
    groups=q.assign(eligible=q.cc1_total_cost_pct.where(q.transparent.eq('yes'))).groupby(['destination_code','destination_name','period']).agg(count=('eligible','count'),total=('id','size')).reset_index()
    report['boundary_examples']={str(n):groups.loc[groups['count'].eq(n)].head(4).to_dict('records') for n in [0,1,5,6]}
    (OUT/'data-results.json').write_text(json.dumps(report,indent=2,default=str,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({k:report[k] for k in ['commit','rows','duplicates','duplicate_sensitivity','cc1_rate','cc2_rate','cc1_components_over_005pp','cc2_components_over_005pp','nepal_sensitivity','nepal_current_pricing_cautions','join_cardinality','boundary_examples']},indent=2,default=str))


if __name__=='__main__': run()
