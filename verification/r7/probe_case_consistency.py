"""Prepared-data comparison to already documented case numbers, not R5."""
from pathlib import Path
import sys,json,subprocess,math
import pandas as pd
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'prof-build-M2'))
from src.load_data import load_data,load_preparation_metadata
from src.dashboard_workflow import DashboardSession
from src.dashboard_presentation import COST_MODE,default_weights
from src.contracts import RELEVANCE
from src.evidence_summaries import channel_cost_comparison
from src.dashboard_display import comparison_display,readable_frame
from src.rendering import body_sections

def main():
 p=ROOT/'prof-build-M2/data/rpw_usa_clean.csv.gz'
 prep=load_preparation_metadata(str(p)+'.validation.json',p);q=load_data(p,prep)
 rel=pd.DataFrame(columns=RELEVANCE)
 def get(codes,ps,amount=200):return DashboardSession(q,prep).analyze(ps,codes,amount,default_weights(COST_MODE),rel,scoring_mode=COST_MODE)
 records=[]
 def check(label,expected,observed,source):
  assert math.isclose(expected,float(observed),rel_tol=0,abs_tol=1e-10),(label,expected,observed)
  records.append(dict(label=label,expected=expected,observed=float(observed),document=source,status='match at documented precision'))
 mex=get(['MEX'],['2025_3Q']);row=mex.corridor_summary.iloc[0]
 check('Mexico 2025Q3 USD200 median',4.485,row.median_total_cost,'validation.md cases 2.2/2.3, Part3; cases/ana/ana-mexico-workshop-final.md')
 check('Mexico eligible/total',46,row.observations,'same');check('Mexico total',46,row.total_quotes,'same')
 delta=channel_cost_comparison(mex).iloc[0]
 check('Counter minus Internet pp',.59,delta.counter_minus_internet_percentage_points,'validation.md case2.2/Part3')
 check('Counter minus Internet USD',1.18,delta.counter_minus_internet_usd,'same')
 for category,count,median in [('Internet-only',29,4.01),('Counter-only',15,4.6),('Other/unknown',2,4.73)]:
  channel=mex.channel_summary.set_index('channel_category').loc[category]
  check(category+' count',count,channel.observations,'cases/ana/ana-mexico-workshop-final.md')
  check(category+' median',median,channel.median_total_cost,'same')
 trend=get(['MEX'],['2024_4Q','2025_1Q','2025_3Q'])
 check('Elena three-quarter pooled median',4.61,trend.corridor_summary.iloc[0].median_total_cost,'validation.md case2.1')
 for period,median in [('2024_4Q',4.62),('2025_1Q',4.715),('2025_3Q',4.485)]:
  row=trend.period_summary.set_index('reporting_period').loc[period]
  check('Elena '+period,median,row.median_total_cost,'validation.md case2.1')
  check('Elena '+period+' count',46,row.observations,'same')
 allq=get([],['2025_3Q'])
 medians=allq.corridor_summary.sort_values('median_total_cost',ascending=False,kind='stable')
 assert medians.destination_code.head(5).tolist()==['AFG','CUB','BGD','GUY','ARM']
 for code,expected,count in [('AFG',8.875,6),('CUB',7.75,4),('BGD',7.525,24),('GUY',7.35,21),('ARM',6.95,16)]:
  row=medians.set_index('destination_code').loc[code]
  check('Jiayi '+code+' median',expected,row.median_total_cost,'validation.md case2.5/Part3')
  check('Jiayi '+code+' count',count,row.observations,'same')
 # Whole saved metadata is in HTML; comparison companion uses identical formatter.
 display=comparison_display(mex);readable=readable_frame(display,range(len(display)))
 assert '4.485' in readable.to_numpy().ravel()
 html=''.join(body_sections(mex))
 assert '4.485' in html and '1212256148' in html
 assert sum(mex.channel_summary.total_quotes)==mex.metadata.matching_row_count
 # Recheck prior physically downloaded files without claiming a fresh download.
 csv_records=[]
 output=ROOT.parents[1]/'outputs'
 for filename,expected_count in [('r9-provider-evidence-MEX-2025-Q3-USD200.csv',46),('r9-provider-evidence-MEX-2025-Q3-USD200-MoneyGram.csv',3)]:
  path=output/filename
  if not path.exists():csv_records.append(dict(filename=filename,status='historical file unavailable'));continue
  df=pd.read_csv(path,encoding='utf-8-sig',dtype={'Service ID':str},float_precision='round_trip')
  ids=set(df['Service ID']);r=mex.provider_details.set_index('service_id')
  assert len(df)==expected_count and ids.issubset(set(r.index))
  for record in df.to_dict('records'):
   row=r.loc[record['Service ID']]
   assert record['Recipient payout method']==row.pickup_method
   assert record['Total cost (%)']==row.total_cost_pct
  csv_records.append(dict(filename=filename,status='existing historical downloaded file matches current saved payout/cost records',rows=len(df)))
 report=dict(commit=subprocess.check_output(['git','-C',str(ROOT),'rev-parse','HEAD'],text=True).strip(),checks=records,
             historical_csv_recomparison=csv_records,companion_html_median_match=True,channel_counts_add_up=True,
             limits='Prepared-data numerical comparison only. Historical screenshots/video not recaptured. Case-only calculations retain separate R6 evidence; final report updates pending.')
 (Path(__file__).parent/'case-consistency-results.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
 print(f'{len(records)} documented scalar values match; companion/HTML median and channel totals match.');print(csv_records)

if __name__=='__main__':main()
