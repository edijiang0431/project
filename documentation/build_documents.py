"""Build repository documentation only. No application imports or deployment actions.

Requires reportlab, mistune and Pillow in a separate document-tools environment.
Run: python documentation/build_documents.py --root . --validation-only
Then reconcile the letter's report locators and run with --letter-only.
"""
from pathlib import Path
import argparse,html,json,re
import mistune
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,Table,TableStyle,Image,PageBreak,NextPageTemplate,Preformatted,Flowable,KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

class SourceMarker(Flowable):
    def __init__(self,key):super().__init__();self.key=key;self.width=self.height=0
    def draw(self):pass

class Document(BaseDocTemplate):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw);self.current_source=None;self.source_pages={};self.heading_pages={};self.page_sources={}
    def afterFlowable(self,f):
        if isinstance(f,SourceMarker):self.current_source=f.key
        if self.current_source is not None and isinstance(f,(Paragraph,Table,Image,Preformatted)):
            items=self.source_pages.setdefault(str(self.current_source),[])
            if self.page not in items:items.append(self.page)
        if getattr(f,'report_heading',None):self.heading_pages.setdefault(f.report_heading,[]).append(self.page)
    def afterPage(self):
        if self.current_source is not None:
            pages=self.source_pages.setdefault(str(self.current_source),[])
            if self.page not in pages:pages.append(self.page)
            self.page_sources[str(self.page)]=str(self.current_source)

def fonts():
    paths=[Path('C:/Windows/Fonts'),Path('/usr/share/fonts/truetype/dejavu')]
    candidates=[('Body','calibri.ttf','DejaVuSans.ttf'),('BodyBold','calibrib.ttf','DejaVuSans-Bold.ttf'),('BodyItalic','calibrii.ttf','DejaVuSans-Oblique.ttf'),('BodyBoldItalic','calibriz.ttf','DejaVuSans-BoldOblique.ttf'),('Code','consola.ttf','DejaVuSansMono.ttf')]
    found={}
    for name,*files in candidates:
        p=next((p/f for p in paths for f in files if (p/f).exists()),None)
        if p:pdfmetrics.registerFont(TTFont(name,str(p)));found[name]=str(p)
        else:
            from reportlab.pdfbase.pdfmetrics import Font
            base='Courier' if name=='Code' else 'Helvetica-BoldOblique' if name=='BodyBoldItalic' else 'Helvetica-Bold' if name=='BodyBold' else 'Helvetica-Oblique' if name=='BodyItalic' else 'Helvetica'
            pdfmetrics.registerFont(Font(name,base,'WinAnsiEncoding'));found[name]=base
    pdfmetrics.registerFontFamily('Body',normal='Body',bold='BodyBold',italic='BodyItalic',boldItalic='BodyBoldItalic')
    return found

STYLES={
 'body':ParagraphStyle('body',fontName='Body',fontSize=10.4,leading=14,spaceAfter=8,splitLongWords=True),
 'h1':ParagraphStyle('h1',fontName='BodyBold',fontSize=18,leading=22,spaceBefore=5,spaceAfter=11,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='BodyBold',fontSize=14,leading=18,spaceBefore=9,spaceAfter=9,keepWithNext=True),
 'h3':ParagraphStyle('h3',fontName='BodyBold',fontSize=11.5,leading=15,spaceBefore=8,spaceAfter=7,keepWithNext=True),
 'h4':ParagraphStyle('h4',fontName='BodyBold',fontSize=10.5,leading=14,spaceBefore=6,spaceAfter=6,keepWithNext=True),
 'cell':ParagraphStyle('cell',fontName='Body',fontSize=8.7,leading=11.2,splitLongWords=True),
 'cellhead':ParagraphStyle('cellhead',fontName='BodyBold',fontSize=8.7,leading=11.2,splitLongWords=True),
 'caption':ParagraphStyle('caption',fontName='BodyItalic',fontSize=9,leading=12,spaceAfter=7),
 'code':ParagraphStyle('code',fontName='Code',fontSize=8,leading=10.4,spaceBefore=4,spaceAfter=8),
 'quote':ParagraphStyle('quote',fontName='Body',fontSize=10.4,leading=14,leftIndent=12,spaceAfter=8),
}

def inline(nodes):
    out=[]
    for n in nodes:
        typ=n['type'];raw=n.get('raw','')
        if typ=='text':out.append(html.escape(html.unescape(raw)))
        elif typ in ['softbreak','linebreak']:out.append(' ')
        elif typ=='strong':out.append('<b>'+inline(n['children'])+'</b>')
        elif typ=='emphasis':out.append('<i>'+inline(n['children'])+'</i>')
        elif typ=='codespan':out.append('<font name="Code" size="8.8">'+html.escape(html.unescape(raw))+'</font>')
        elif typ=='link':out.append('<link href="'+html.escape(n['attrs']['url'],quote=True)+'" color="#075b9e">'+inline(n['children'])+'</link>')
        elif typ=='inline_html':
            if raw.lower().startswith('<br'):out.append('<br/>')
        elif 'children' in n:out.append(inline(n['children']))
    return ''.join(out)

def render(source,target,root,letter=False):
    font_info=fonts();parser=mistune.create_markdown(renderer='ast',plugins=['table','url']);tokens=parser(source.read_text(encoding='utf8'))
    doc=Document(str(target),pagesize=(612,792),leftMargin=40,rightMargin=40,topMargin=40,bottomMargin=38,title='RemitRight LA — '+('Feedback response' if letter else 'Validation'),author='RemitRight LA team')
    def decorate(c,d):
        c.setFont('BodyBold',8);c.setFillColor(colors.HexColor('#884326'));c.drawString(40,d.pagesize[1]-20,'RemitRight LA | '+('Feedback response' if letter else 'Validation'))
        c.setFont('Body',8);c.setFillColor(colors.HexColor('#555555'));c.drawString(40,20,'RemitRight LA');c.drawRightString(d.pagesize[0]-40,20,str(d.page))
    for name,(w,h) in [('portrait',(612,792)),('landscape',(792,612))]:
        frame=Frame(40,38,w-80,h-78,leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0,id=name)
        doc.addPageTemplates(PageTemplate(id=name,frames=[frame],pagesize=(w,h),onPage=decorate))
    width=532;landscape=False;story=[];started=False
    def blocks(nodes,style='body'):
        nonlocal width,landscape,started
        out=[]
        for t in nodes:
            typ=t['type']
            if typ=='blank_line':continue
            if typ=='block_html':
                m=re.search(r'<!-- (?:source-page|extra-page): ([\w-]+)( landscape)?( flow)? -->',t['raw'])
                if m:
                    landscape=bool(m[2]);width=732 if landscape else 532
                    out.append(NextPageTemplate('landscape' if landscape else 'portrait'))
                    if started and not m[3]:out.append(PageBreak())
                    else:started=True
                    out.append(SourceMarker(m[1]))
                continue
            if typ in ['paragraph','block_text']:
                images=[n for n in t.get('children',[]) if n['type']=='image']
                if images:
                    for n in images:
                        path=source.parent/n['attrs']['url'];im=Image(str(path));scale=min(width/im.imageWidth,(430 if landscape else 625)/im.imageHeight)
                        im.drawWidth=im.imageWidth*scale;im.drawHeight=im.imageHeight*scale;im.hAlign='CENTER';out.extend([im,Spacer(1,7)])
                else:
                    txt=inline(t.get('children',[]));is_caption=bool(re.match(r'(Case\s+2\.|Figure\s|Quarterly values)',re.sub('<[^>]+>','',txt)))
                    actual_style='h3' if txt=='Appendix: independent calculation' else 'caption' if is_caption else style
                    paragraph_style=STYLES[actual_style]
                    if letter and txt.startswith('Report section:'):
                        paragraph_style=ParagraphStyle('report-section-locator',parent=paragraph_style,keepWithNext=True)
                    if letter and len(t.get('children',[]))==1 and t['children'][0]['type']=='strong' and len(txt)<180:
                        paragraph_style=ParagraphStyle('status-lead',parent=paragraph_style,keepWithNext=True)
                    out.append(Paragraph(txt,paragraph_style))
            elif typ=='heading':
                p=Paragraph(inline(t['children']),STYLES['h'+str(min(t['attrs']['level'],4))]);p.report_heading=re.sub('<[^>]+>','',inline(t['children']));out.append(p)
            elif typ=='block_quote':out.extend(blocks(t['children'],'quote'))
            elif typ=='list':
                for item in t['children']:
                    for child in item.get('children',[]):
                        if child['type'] in ['paragraph','block_text']:out.append(Paragraph('• '+inline(child.get('children',[])),STYLES[style]))
                        else:out.extend(blocks([child],style))
            elif typ=='block_code':
                maxchars=max((len(line) for line in t.get('raw','').splitlines()),default=1)
                fontsize=min(7.5,max(6.5,width/(maxchars*.61)))
                sty=ParagraphStyle('code-instance',parent=STYLES['code'],fontSize=fontsize,leading=fontsize*1.25)
                out.append(Preformatted(t.get('raw','').rstrip(),sty,maxLineLength=max(85,int(width/(fontsize*.61))),newLineChars=''))
            elif typ=='table':
                rows=[]
                for part in t['children']:
                    if part['type']=='table_head':rows.append([Paragraph(inline(c['children']),STYLES['cellhead']) for c in part['children']])
                    elif part['type']=='table_body':rows.extend([[Paragraph(inline(c['children']),STYLES['cell']) for c in row['children']] for row in part['children']])
                if not rows:continue
                cols=len(rows[0]);ratios=([.27,.39,.34] if cols==3 and any(len(c.getPlainText())>150 for row in rows for c in row) else [.5,.5] if cols==2 else [1/cols]*cols)
                table=Table(rows,colWidths=[width*r/sum(ratios) for r in ratios],repeatRows=1,hAlign='LEFT',splitByRow=1)
                table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#edf2f6')),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#b8c6cf')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]))
                out.extend([table,Spacer(1,8)])
        return out
    story=blocks(tokens);doc.build(story)
    return {'source_pages':doc.source_pages,'headings':doc.heading_pages,'actual_page_sources':doc.page_sources,'fonts':font_info}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]);parser.add_argument('--validation-only',action='store_true');parser.add_argument('--letter-only',action='store_true');parser.add_argument('--validation-source',type=Path);parser.add_argument('--validation-output',type=Path);args=parser.parse_args();root=args.root.resolve()
    if not args.letter_only:
        source=(root/args.validation_source) if args.validation_source else root/'validation.md';target=(root/args.validation_output) if args.validation_output else root/'validation.pdf'
        target.parent.mkdir(parents=True,exist_ok=True);meta=render(source,target,root);(root/'documentation').mkdir(exist_ok=True)
        meta_path=target.with_suffix('.pages.json') if args.validation_output else root/'documentation/page-map.json'
        meta_path.write_text(json.dumps(meta,indent=2,ensure_ascii=False)+'\n',encoding='utf8');print('Built '+str(target.name)+'; page map recorded.')
    if not args.validation_only:
        render(root/'response-letter.md',root/'response-letter.pdf',root,letter=True);print('Built response-letter.pdf.')
if __name__=='__main__':main()
