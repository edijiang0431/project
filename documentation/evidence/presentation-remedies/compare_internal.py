from pathlib import Path
import hashlib,json,sys
import pandas as pd
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'prof-build-M2'))
from src.load_data import load_data,load_preparation_metadata
from src.dashboard_workflow import DashboardSession
from src.dashboard_presentation import COST_MODE,default_weights
from src.contracts import RELEVANCE,SCHEMAS
p=root/'prof-build-M2/data/rpw_usa_clean.csv.gz'
prep=load_preparation_metadata(str(p)+'.validation.json',p)
quotes=load_data(p,prep)
output={'prepared_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'selections':[]}
for periods,countries,amount in [(['2025_3Q'],['MEX'],200),(['2025_3Q'],['CUB'],200),(['2023_2Q'],['NPL'],200),(['2017_1Q'],[],200),(['2025_3Q'],[],200),(['2025_3Q'],['PHL'],500)]:
 r=DashboardSession(quotes,prep).analyze(periods,countries,amount,default_weights(COST_MODE),pd.DataFrame(columns=RELEVANCE),scoring_mode=COST_MODE)
 item={'periods':periods,'countries':countries,'amount':amount,'frames':{},'scores':[(row.destination_code,repr(row.campaign_priority_score)) for row in r.corridor_summary.itertuples()]}
 for name in SCHEMAS:
  frame=getattr(r,name)
  item['frames'][name]={'rows':len(frame),'columns':list(frame.columns),'dtypes':[str(t) for t in frame.dtypes],'values_and_index_sha256':hashlib.sha256(pd.util.hash_pandas_object(frame,index=True).values.tobytes()).hexdigest()}
 output['selections'].append(item)
print(json.dumps(output,indent=2))
