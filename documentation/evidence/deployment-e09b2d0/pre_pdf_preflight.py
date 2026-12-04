"""Read-only pre-PDF Markdown/figure/protection checks; PDFs intentionally not rebuilt."""
from pathlib import Path
import ast,hashlib,json,re,subprocess,urllib.parse
import mistune
from PIL import Image
ROOT=Path(__file__).resolve().parents[3]
DEPLOYED='e09b2d02bf877b47b347573e9a5191694d59f307'
def git(*args):return subprocess.check_output(['git','-c','safe.directory='+ROOT.as_posix(),*args],cwd=ROOT,text=True).strip()
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def exact(p):
 p=p.resolve()
 return p.exists() and all(any(c.name==part for c in Path(*p.parts[:i]).iterdir()) for i,part in enumerate(p.parts[1:],1))
parser=mistune.create_markdown(renderer='ast',plugins=['table','url'])
files=[ROOT/n for n in ['README.md','validation.md','response-letter.md','documentation/FINAL-LIVE-HANDOFF.md','documentation/evidence/deployment-e09b2d0/README.md']]
links=[]
def walk(nodes,file):
 for n in nodes:
  if n['type'] in ['link','image']:
   u=n['attrs']['url'];s=urllib.parse.urlsplit(u)
   if not s.scheme and not s.netloc:
    p=file.parent/urllib.parse.unquote(s.path)
    assert exact(p),(file.name,u)
    if s.fragment and s.path.endswith('.md'):
     # Explicit/local Markdown anchors are checked against GitHub heading slugs.
     headings=re.findall(r'^#+\s+(.+)$',p.read_text(encoding='utf8'),re.M)
     slugs=[re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headings]
     assert s.fragment in slugs or 'id="'+s.fragment+'"' in p.read_text(encoding='utf8'),(p,s.fragment)
    links.append({'file':str(file.relative_to(ROOT)),'url':u})
  walk(n.get('children',[]),file)
for p in files:walk(parser(p.read_text(encoding='utf8')),p)
letter=(ROOT/'response-letter.md').read_text(encoding='utf8')
required=re.findall(r'^## (R[\d.]+) —',letter,re.M)
optional=re.findall(r'^## (O\d+) —',letter,re.M)
assert required==['R1.1','R2.1','R3.1','R3.2','R4.1','R5.1','R6.1','R7.1','R8.1','R9.1','R10.1'],required
assert optional==['O'+str(i) for i in range(1,10)],optional
report=(ROOT/'validation.md').read_text(encoding='utf8')
markers=set(re.findall(r'<!-- (?:source-page|extra-page): ([\w-]+)',report))
locators=re.findall(r'<!-- report-source-pages: ([^>]+) -->',letter)
assert len(locators)==20,len(locators)
for locator in locators:assert all(k.strip() in markers for k in locator.split(',')),locator
for f in files[:3]:
 text=f.read_text(encoding='utf8')
 assert not re.search(r'\bTODO\b',text),f
 for stale in ['not deployed','not yet deployed','final-live verification pending','This is not yet deployed']:
  assert stale not in text,(f,stale)
images=json.loads((ROOT/'report-assets/final-live-e09b2d0/manifest.json').read_text(encoding='utf8'))
for item in images['figures']:
 p=ROOT/'report-assets/final-live-e09b2d0'/item['file'];assert digest(p)==item['sha256']
 with Image.open(p) as im:assert im.size==(1280,720);im.verify()
 assert p.relative_to(ROOT).as_posix() in report,p
for name in ['build_documents.py','reconcile_report_pages.py','check_documents.py']:
 ast.parse((ROOT/'documentation'/name).read_text(encoding='utf8'))
paths=['prof-build-M2','cases','verification','requirements.txt','uv.lock','demo.mp4','validation.pdf','response-letter.pdf']
assert not git('diff',DEPLOYED,'--name-only','--',*paths),'Protected tracked files changed'
for f in ['validation.pdf','response-letter.pdf','demo.mp4']:
 expected=subprocess.check_output(['git','-c','safe.directory='+ROOT.as_posix(),'show',DEPLOYED+':'+f],cwd=ROOT)
 assert hashlib.sha256(expected).hexdigest()==digest(ROOT/f),f
assert digest(ROOT/'demo.mp4')=='650f8347f95a9fad671514c8dacc7d5b3d5c5e318f8b4a865b174a6050f65179'
assert digest(ROOT/'documentation/evidence/deployment-e09b2d0/streamlit-log-20261204T210733Z-original.txt')=='bedf9d3be9239ba7efe02a97d41e7cb6f0ea36feee3ccf1440cd80f599ab4b36'
result={'status':'PASS','candidate_runtime':DEPLOYED,'checked_markdown_files':[str(f.relative_to(ROOT)) for f in files],'local_links_exact_case':len(links),'required_points':required,'optional_points':optional,'report_locator_marker_sets':len(locators),'live_figures_validated':len(images['figures']),'protected_tracked_diff':[],'unchanged_pdf_demo_sha256':{f:digest(ROOT/f) for f in ['validation.pdf','response-letter.pdf','demo.mp4']},'pdfs_intentionally_out_of_sync':True,'pdf_build_executed':False,'video_pending':'Edison file and continuous audio/action review','limitations':'No application tests/source calculations repeated; no new screen-reader/audio review; final PDF pagination/layout parity deferred until authorized build.'}
print(json.dumps(result,indent=2))
