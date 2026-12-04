"""Check bundled PUBLIC LIVE browser downloads against saved analyses; not R5 verification."""
from pathlib import Path
from html.parser import HTMLParser
import csv, io, json, hashlib, sys
import pandas as pd
ROOT = Path(__file__).resolve().parents[3]
# Optional root supports running this probe from a scratch directory.
if len(sys.argv) > 1: ROOT = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(ROOT / 'prof-build-M2'))
from src.load_data import load_data, load_preparation_metadata
from src.dashboard_workflow import DashboardSession
from src.dashboard_presentation import COST_MODE, default_weights, recent_provider_rows, score_publication_suppressed
from src.contracts import RELEVANCE

class Tables(HTMLParser):
    def __init__(self, text):
        super().__init__(); self.tables=[]; self.table=None; self.row=None; self.cell=None; self.feed(text)
    def handle_starttag(self, tag, attrs):
        if tag=='table': self.table=[]
        elif tag=='tr' and self.table is not None: self.row=[]
        elif tag in ('th','td') and self.row is not None: self.cell=''
    def handle_data(self, data):
        if self.cell is not None: self.cell+=data
    def handle_endtag(self, tag):
        if tag in ('th','td') and self.cell is not None: self.row.append(self.cell.strip()); self.cell=None
        elif tag=='tr' and self.row is not None: self.table.append(self.row); self.row=None
        elif tag=='table' and self.table is not None: self.tables.append(self.table); self.table=None

p=ROOT/'prof-build-M2/data/rpw_usa_clean.csv.gz'
prep=load_preparation_metadata(str(p)+'.validation.json',p); quotes=load_data(p,prep)
folder=ROOT/'documentation/evidence/deployment-e09b2d0/downloads'
records=[]; saved={}
for name,period,countries,count,suppressed in [('mexico','2025_3Q',['MEX'],46,True),('cuba','2025_3Q',['CUB'],4,True),('nepal','2023_2Q',['NPL'],31,True),('varying-2017','2017_1Q',[],496,False)]:
    result=DashboardSession(quotes,prep).analyze([period],countries,200,default_weights(COST_MODE),pd.DataFrame(columns=RELEVANCE),scoring_mode=COST_MODE)
    saved[name]=result; raw=(folder/(name+'.html')).read_bytes(); text=raw.decode('utf-8')
    tables=Tables(text).tables
    provider=next(t for t in tables if t and {'service_id','provider','Recipient payout method','total_cost_pct'}.issubset(t[0]))
    h=provider[0]; rows=[dict(zip(h,r)) for r in provider[1:]]
    assert len(rows)==count==len(result.provider_details)
    assert [r['service_id'] for r in rows]==result.provider_details.service_id.astype(str).tolist()
    numeric=0
    for r,expect in zip(rows,result.provider_details.itertuples()):
        assert r['Recipient payout method']==expect.pickup_method
        if pd.isna(expect.total_cost_pct): assert r['total_cost_pct'] in ('Unknown—non-transparent','Unknown—missing value')
        else: assert float(r['total_cost_pct'])==expect.total_cost_pct; numeric+=1
    assert score_publication_suppressed(result)==suppressed
    assert ('campaign_priority_score' not in text)==suppressed
    assert ('unscored_reasons' not in text)==suppressed
    assert ('Combined score withheld' in text)==suppressed
    if name=='mexico': assert '2 of 46' in text and '-2.44%' in text
    if name=='cuba': assert 'Cuba: 4 eligible cost quotes' in text and '2025 Q3 (4)' in text
    if name=='nepal': assert '100.33%' in text and '928234770' in text
    records.append({'file':name+'.html','provider_rows':len(rows),'exact_numeric_costs':numeric,'ids_order_payouts_match':True,'score_publication_suppressed':suppressed,'sha256':hashlib.sha256(raw).hexdigest()})
for filename,query,count in [('mexico-all.csv','',46),('mexico-sorted.csv','',46),('mexico-moneygram.csv','MoneyGram 2025 Q3',3)]:
    raw=(folder/filename).read_bytes(); assert raw.startswith(bytes.fromhex('efbbbf'))
    rows=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    expected=recent_provider_rows(saved['mexico'],query)
    if filename != 'mexico-all.csv': expected=expected.sort_values('total_cost_pct',kind='stable',na_position='last')
    assert len(rows)==count
    assert [r['Service ID'] for r in rows]==expected.service_id.astype(str).tolist()
    for r,x in zip(rows,expected.itertuples()):
        assert float(r['Total cost (%)'])==x.total_cost_pct
        assert r['Recipient payout method']==x.pickup_method
        assert r['Receiving country']=='Mexico' and r['Survey quarter']=='2025 Q3'
    records.append({'file':filename,'rows':len(rows),'columns':len(rows[0]),'exact_order_numeric_costs_payouts_match':True,'capture_order':'Original saved-view order for mexico-all.csv; raw Total cost ascending across all pages for sorted and MoneyGram CSV','utf8_bom':True,'sha256':hashlib.sha256(raw).hexdigest()})
print(json.dumps({'scope':'Actual PUBLIC LIVE browser files at recorded e09b2d0 compared to saved results; not new publisher verification','prepared_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'records':records,'failures':0},indent=2))
