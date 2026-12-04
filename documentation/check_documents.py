"""Read-only document-content/link/layout checks; never imports application code."""
from pathlib import Path
import argparse,collections,html,json,re,urllib.parse,hashlib
import mistune
import pymupdf as fitz

def ast_text(nodes,inline=False):
    out=[]
    for n in nodes:
        if n['type'] in ['image','block_html','inline_html']:continue
        if 'children' in n:out.append(ast_text(n['children'],n['type'] in ['paragraph','heading','strong','emphasis','link','table_cell','block_text']))
        elif n['type'] in ['text','block_code','codespan']:out.append(html.unescape(n.get('raw','')))
    return ('' if inline else ' ').join(out)

def chars(s):return collections.Counter(c for c in s if c.isalnum() or c=='_')
def exact_path(path):
    path=path.resolve()
    return path.exists() and all(any(c.name==part for c in Path(*path.parts[:i]).iterdir()) for i,part in enumerate(path.parts[1:],1))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args();root=a.root.resolve()
    parser=mistune.create_markdown(renderer='ast',plugins=['table','url']);result={'pdfs':{},'local_links':[],'required_sections':[],'optional_sections':[]}
    parsed={};documents={n:fitz.open(root/n) for n in ['validation.pdf','response-letter.pdf']}
    def links(nodes,file):
        for n in nodes:
            if n['type'] in ['link','image']:
                u=n['attrs']['url'];url=urllib.parse.urlsplit(u)
                if not url.scheme and not url.netloc:
                    target=file.parent/urllib.parse.unquote(url.path);ok=exact_path(target);assert ok,(file,u)
                    if target.suffix.lower()=='.pdf' and url.fragment.startswith('page='):
                        pg=int(url.fragment[5:]);assert 1<=pg<=len(fitz.open(target)),(file,u)
                    result['local_links'].append({'source':str(file.relative_to(root)),'target':u,'exact_case_and_exists':True})
            if 'children' in n:links(n['children'],file)
    files=[root/n for n in ['README.md','validation.md','response-letter.md']]+list((root/'documentation').rglob('*.md'))
    for file in files:
        nodes=parser(file.read_text(encoding='utf8'));parsed[file]=nodes;links(nodes,file)
    for pdf,doc in documents.items():
        text=[];bounds=[];footers=[];uris=[];file_links=[]
        for i,pg in enumerate(doc):
            words=[]
            for b in pg.get_text('dict')['blocks']:
                if b['type']!=0:continue
                for line in b['lines']:
                    for s in line['spans']:
                        x0,y0,x1,y1=s['bbox']
                        if y0<35 or y1>pg.rect.height-29:continue
                        words.append(s['text'])
                        if x0<38 or x1>pg.rect.width-38:bounds.append({'page':i+1,'text':s['text'],'bbox':s['bbox']})
            text.append(' '.join(words))
            footer=pg.get_text('text',clip=fitz.Rect(100,pg.rect.height-30,pg.rect.width-25,pg.rect.height-9)).strip()
            assert footer==str(i+1),(pdf,i+1,footer);footers.append(True)
            for link in pg.get_links():
                if 'file' in link:
                    target=root/link['file'];assert exact_path(target),(pdf,link)
                    entry={'file':link['file']}
                    if target.suffix.lower()=='.pdf':
                        assert 0<=link.get('page',-1)<len(fitz.open(target)),(pdf,link)
                        entry['page']=link['page']+1
                    file_links.append(entry)
                if 'uri' not in link:continue
                u=link['uri'];uris.append(u);url=urllib.parse.urlsplit(u)
                if not url.scheme and not url.netloc:
                    target=root/urllib.parse.unquote(url.path);assert exact_path(target),(pdf,u)
                    if target.suffix.lower()=='.pdf' and url.fragment.startswith('page='):assert 1<=int(url.fragment[5:])<=len(fitz.open(target)),(pdf,u)
        expected=chars(ast_text(parsed[root/pdf.replace('.pdf','.md')]));actual=chars(' '.join(text))
        assert expected==actual,{'pdf':pdf,'missing':dict(expected-actual),'extra':dict(actual-expected)}
        assert not bounds,bounds
        result['pdfs'][pdf]={'pages':len(doc),'sha256':hashlib.sha256((root/pdf).read_bytes()).hexdigest(),'source_render_alphanumeric_characters_exact':True,'numbering_correct':all(footers),'out_of_horizontal_bounds':bounds,'uri_annotations':len(uris),'file_links':file_links}
        if pdf=='response-letter.pdf':
            expected_pages=[int(x) for x in re.findall(r'\]\(validation\.pdf#page=(\d+)\)',(root/'response-letter.md').read_text(encoding='utf8'))]
            assert [x['page'] for x in file_links if x['file']=='validation.pdf']==expected_pages and sum(x['file']=='validation.pdf' for x in file_links)==20,(file_links,expected_pages)
        if pdf=='validation.pdf':
            original=json.loads((root/'documentation/reconstruction/original-citations.json').read_text(encoding='utf8'))
            missing={x['url'] for x in original}-set(uris);assert not missing,missing;result['all_original_citation_targets_retained']=True
    letter=(root/'response-letter.md').read_text(encoding='utf8')
    required=re.findall(r'^## (R\d+\.\d+) —',letter,re.M);optional=re.findall(r'^## (O\d+) —',letter,re.M)
    assert required==['R1.1','R2.1','R3.1','R3.2','R4.1','R5.1','R6.1','R7.1','R8.1','R9.1','R10.1'],required
    assert optional==[f'O{i}' for i in range(1,10)],optional
    for name in ['README.md','validation.md','response-letter.md']:
        source=(root/name).read_text(encoding='utf8');assert not re.search(r'\bTODO\b|final pages pending|awaits author incorporation|previous response-letter PDF draft',source,re.I),name
    result['required_sections']=required;result['optional_sections']=optional;result['report_locators']=len(re.findall(r'<!-- report-source-pages:',letter));assert result['report_locators']==20
    result['demo_sha256']=hashlib.sha256((root/'demo.mp4').read_bytes()).hexdigest();assert result['demo_sha256']=='5adbd3f89caffe3a5286b5c00d670e23d43a96488c6aa37258be12cd919b8490'
    result['root_required_files_present']=all((root/n).is_file() for n in ['README.md','validation.md','validation.pdf','response-letter.md','response-letter.pdf','demo.mp4'])
    (root/'documentation/final-document-checks.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    print(json.dumps({'pdfs':result['pdfs'],'local_links_checked':len(result['local_links']),'required':len(required),'optional':len(optional),'report_locators':result['report_locators'],'all_original_citations':True,'demo_matches_replacement':True},indent=2))
if __name__=='__main__':main()
