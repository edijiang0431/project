"""Prepared-data repair-option evidence, not an original-workbook/R5 rerun.

No corrections/exclusions are installed. Duplicate removal is an explicitly
labelled sensitivity COPY. Existing Matplotlib boxplot rule is explored as an
option, never adopted as a new warning policy. Run with app .venv Python -B.
"""
from collections import Counter
import csv
from decimal import Decimal
from hashlib import sha256
from io import StringIO
import json
import inspect
import matplotlib
from pathlib import Path
import subprocess
import sys
import pandas as pd
from matplotlib.cbook import boxplot_stats

ROOT=Path(__file__).resolve().parents[2]
APP=ROOT/'prof-build-M2';OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(APP))
from src.load_data import load_data,load_preparation_metadata
from src.contracts import RELEVANCE,SCHEMAS,PUBLISHED
from src.dashboard_presentation import COST_MODE,default_weights
from src.dashboard_workflow import DashboardSession
from src.evidence_summaries import service_cost_breakdown


def git(*args):return subprocess.check_output(['git','-C',str(ROOT),*args],text=True,encoding='utf-8')


def main():
 p=APP/'data/rpw_usa_clean.csv.gz';prep=load_preparation_metadata(str(p)+'.validation.json',p);q=load_data(p,prep)
 rel=pd.DataFrame(columns=RELEVANCE)
 def analyze(rows,periods,codes=(),amount=200):
  return DashboardSession(rows,prep).analyze(list(periods),list(codes),amount,default_weights(COST_MODE),rel,scoring_mode=COST_MODE)
 report=dict(commit=git('rev-parse','HEAD').strip(),prepared_sha256=sha256(p.read_bytes()).hexdigest())
 nepal=q.loc[q.id.eq('928234770')].iloc[0]
 report['nepal_stored']=nepal.to_dict()
 report['nepal_results']={}
 for amount in [200,500]:
  r=analyze(q,['2023_2Q'],['NPL'],amount)
  report['nepal_results'][str(amount)]={name:getattr(r,name).to_dict('records') for name in ['corridor_summary','period_summary','channel_summary','fee_summary','fx_margin_summary']}
  report['nepal_results'][str(amount)]['quote_breakdown']=service_cost_breakdown(r.provider_details).loc[lambda x:x.service_id.eq('928234770')].to_dict('records')
 report['caution_option_counts']={}
 for amount,prefix in [(200,'cc1'),(500,'cc2')]:
  eligible=q.transparent.eq('yes')&q[prefix+'_total_cost_pct'].notna()
  structural=q.loc[eligible&q[prefix+'_total_cost_pct'].gt(100)]
  review=q.loc[eligible&q.id.eq('928234770')] if amount==200 else q.iloc[:0]
  report['caution_option_counts'][str(amount)]=dict(
   cost_exceeds_principal=structural[['id','period','destination_code',prefix+'_total_cost_pct']].to_dict('records'),
   reviewed_register=review[['id','period','destination_code',prefix+'_total_cost_pct']].to_dict('records'))
 # Same grouping and default 1.5*IQR as the existing fee distribution plots.
 all_flags=[]
 for label,codes,periods in [('nepal',['NPL'],['2023_2Q']),('mexico-normal-for-fee-probe',['MEX'],['2025_3Q']),('brazil',['BRA'],['2025_3Q']),('all',[],[])]:
  for amount in [200,500]:
   r=analyze(q,periods,codes,amount);rows=r.provider_details
   rows=rows.loc[rows.transparent.eq('yes')&rows.transfer_fee.notna()]
   flags=[];groups=[]
   for key,g in rows.groupby(['receiving_country','fee_currency'],dropna=False,sort=True):
    stat=boxplot_stats(g.transfer_fee.to_numpy())[0]
    marked=g.loc[(g.transfer_fee<stat['whislo'])|(g.transfer_fee>stat['whishi'])]
    groups.append(dict(group=key,count=len(g),q1=stat['q1'],q3=stat['q3'],iqr=stat['iqr'],whislo=stat['whislo'],whishi=stat['whishi']))
    flags+=marked[['service_id','receiving_country','reporting_period','transfer_fee','fee_currency','total_cost_pct']].to_dict('records')
   all_flags.append(dict(selection=label,amount=amount,count=len(flags),groups=groups,flags=flags))
 with (OUT/'boxplot-candidate-flags.csv').open('w',encoding='utf-8',newline='') as stream:
  writer=csv.DictWriter(stream,fieldnames=['selection','basket','service_id','receiving_country','reporting_period','transfer_fee','fee_currency','total_cost_pct']);writer.writeheader()
  for item in all_flags:
   for flag in item['flags']:writer.writerow(dict(selection=item['selection'],basket=item['amount'],**flag))
 for item in all_flags:
  if item['selection']=='all':
   del item['flags'];item['complete_flags_file']='boxplot-candidate-flags.csv (filter selection=all and basket)'
 report['existing_boxplot_rule_probe']=all_flags
 # Prove equality across every non-ID prepared column, not just numerical fields.
 columns=[c for c in q if c!='id'];duplicate=q.duplicated(columns,keep=False);extra=q.duplicated(columns)
 groups=[]
 for _,g in q.loc[duplicate].groupby(columns,dropna=False,sort=False):
  differing=[c for c in q if g[c].nunique(dropna=False)>1]
  assert differing==['id']
  first=g.iloc[0]
  groups.append(dict(ids=g.id.tolist(),differing_fields=differing,matching_published_fields=[c for c in PUBLISHED if c!='id'],
       matching_derived_fields=['period_start','corridor_label'],country=first.destination_code,period=first.period,provider=first.firm,
       payment_instrument=first.payment_instrument,pickup_method=first.pickup_method,collection_date=first.date,
       cc1_total_cost_pct=first.cc1_total_cost_pct,cc2_total_cost_pct=first.cc2_total_cost_pct))
 report['duplicate_groups']=groups
 clean=q.loc[~extra].copy()
 report['duplicate_main_result_sensitivities']=[]
 for name,periods,codes in [('opening-ana',['2025_3Q'],['MEX']),('elena',['2024_4Q','2025_1Q','2025_3Q'],['MEX']),
                           ('jiayi-all-latest',['2025_3Q'],[]),('lea-latest',['2025_3Q'],['PHL'])]:
  for amount in [200,500]:
   a,b=[analyze(rows,periods,codes,amount) for rows in [q,clean]]
   for table in SCHEMAS:pd.testing.assert_frame_equal(getattr(a,table),getattr(b,table))
   report['duplicate_main_result_sensitivities'].append(dict(scope=name,periods=periods,codes=codes,amount=amount,all_six_frames_equal=True))
 report['broad_duplicate_sensitivity']={}
 for amount in [200,500]:
  a,b=[analyze(rows,[],[],amount) for rows in [q,clean]]
  x,y=[r.corridor_summary.set_index('destination_code') for r in [a,b]]
  report['broad_duplicate_sensitivity'][str(amount)]=dict(
   changed_pooled_medians=int((x.median_total_cost!=y.median_total_cost).sum()),
   changed_pooled_scores=int((x.campaign_priority_score-y.campaign_priority_score).abs().gt(1e-12).sum()),
   before_reference=vars(a.metadata.cost_reference),after_reference=vars(b.metadata.cost_reference),
   before_order=a.corridor_summary.destination_code.tolist(),after_order=b.corridor_summary.destination_code.tolist())
 # Use the unchanged recorded R7 anomaly IDs; nearest-cent precision envelope is
 # conditional on three source fields independently rounded to two decimal places.
 raw=pd.read_csv(p,dtype=str,keep_default_na=False)
 residuals=[]
 for amount,prefix in [(200,'cc1'),(500,'cc2')]:
  prior=pd.read_csv(OUT/(prefix+'-component-residuals.csv'),dtype={'id':str})
  for record in prior.to_dict('records'):
   row=raw.loc[raw.id.eq(record['id'])].iloc[0]
   D=lambda suffix:Decimal(row[prefix+suffix])
   fee=D('_lcu_fee');margin=D('_fx_margin');total=D('_total_cost_pct');principal=D('_lcu_amount')
   reconstructed=fee/principal*100+margin;difference=total-reconstructed
   envelope=Decimal('.005')/principal*100+Decimal('.005')+Decimal('.005')
   residuals.append(dict(id=row.id,country=row.destination_name,period=row.period,firm=row.firm,basket=amount,fee_currency=row[prefix+'_lcu_code'],
       principal=str(principal),fee=str(fee),margin_pct=str(margin),published_pct=str(total),reconstructed_pct=str(reconstructed),
       published_minus_components_pp=str(difference),published_minus_components_usd=str(difference*principal/100),
       conditional_nearest_cent_bound_pp=str(envelope),outside_conditional_rounding_bound=abs(difference)>envelope))
 report['component_residual_analysis']=residuals
 ids_for_notes={r['id'] for r in residuals}|{'928234770'}
 report['anomaly_source_notes']=raw.loc[raw.id.isin(ids_for_notes),['id','standard_note','note2','payment_instrument','access_point','date']].to_dict('records')
 report['existing_boxplot_defaults']=dict(function_signature=str(inspect.signature(boxplot_stats)),rc_whiskers=matplotlib.rcParams['boxplot.whiskers'])
 # Read teammate artifacts from remote history; do not run or copy their verifier.
 r5='34455962fc2230beee08af89244ee06cf0500d4c'
 ledger=list(csv.DictReader(StringIO(git('show',r5+':verification/r5-output/original-number-comparisons.csv'))))
 ids=[g['ids'][0] for g in groups]+['928234770','620163864']+[r['id'] for r in residuals]
 fields=list(ledger[0]);report['r5_available']=dict(commit=r5,branches=git('branch','-r','--contains',r5).split(),
   provenance=json.loads(git('show',r5+':verification/r5-output/source-provenance.json')),
   recorded_comparisons=len(ledger),recorded_failures=sum(r['result']=='FAIL' for r in ledger),ledger_fields=fields,
   selection_labels=sorted({r['selection'] for r in ledger}),
   id_metric_hits={i:sum(i in r['metric'] for r in ledger) for i in sorted(set(ids))},
   scope='Read committed evidence only; no independent rerun and no merge. ID metric absence is not proof no original row exists.')
 (OUT/'record-investigation-results.json').write_text(json.dumps(report,indent=2,default=str,ensure_ascii=False)+'\n',encoding='utf-8')
 print('Duplicate groups',len(groups),'only ID differs; all eight case/basket frame comparisons equal.')
 print('Residuals:',json.dumps(residuals,indent=2));print('Caution counts:',report['caution_option_counts'])
 print('R5 labels:',report['r5_available']['selection_labels'])
 print('Boxplot flag counts:',[(r['selection'],r['amount'],r['count']) for r in all_flags])


if __name__=='__main__':main()
