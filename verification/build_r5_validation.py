"""Optional report renderer. Requires reportlab, pypdf and mistune; not needed to run the app or R5 check."""
from pathlib import Path
import sys
import html,re,textwrap
import mistune
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Preformatted
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from pypdf import PdfReader,PdfWriter
root=Path(__file__).resolve().parents[1]
source=root/'verification/r5-validation.md'
out=root/'verification/r5-validation.pdf'
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='R5Body',fontName='Helvetica',fontSize=10,leading=14,spaceAfter=8))
styles.add(ParagraphStyle(name='R5Cell',fontName='Helvetica',fontSize=8.6,leading=11,wordWrap='CJK'))
styles.add(ParagraphStyle(name='R5Code',fontName='Courier',fontSize=7.7,leading=10,spaceAfter=8))

def inline(tokens):
 result=''
 for t in tokens:
  kind=t['type']
  if kind=='text':result+=html.escape(t['raw'])
  elif kind in ['softbreak','linebreak']:result+=' '
  elif kind=='codespan':result+='<font name="Courier" size="8">'+html.escape(t['raw'])+'</font>'
  elif kind=='strong':result+='<b>'+inline(t['children'])+'</b>'
  elif kind=='emphasis':result+='<i>'+inline(t['children'])+'</i>'
  elif kind=='link':result+='<link color="#145787" href="'+html.escape(t['attrs']['url'],quote=True)+'">'+inline(t['children'])+'</link>'
  else:result+=inline(t.get('children',[]))
 return result
story=[]
for token in mistune.create_markdown(renderer='ast',plugins=['table'])(source.read_text()):
 kind=token['type']
 if kind in ['blank_line','block_html']:continue
 if kind=='heading':
  level=token['attrs']['level']
  story.append(Paragraph(inline(token['children']),styles['Heading1' if level<=2 else 'Heading2']))
 elif kind=='paragraph':story.append(Paragraph(inline(token['children']),styles['R5Body']))
 elif kind=='block_code':
  lines=[]
  for line in token['raw'].rstrip().splitlines():lines.extend(textwrap.wrap(line,width=101,replace_whitespace=False,drop_whitespace=False) or [''])
  story.append(Preformatted('\n'.join(lines),styles['R5Code']))
 elif kind=='list':
  for item in token['children']:
   for child in item['children']:
    story.append(Paragraph(inline(child.get('children',[])),styles['R5Body'],bulletText='-'))
 elif kind=='table':
  rows=[]
  for section in token['children']:
   groups=[section['children']] if section['type']=='table_head' else [row['children'] for row in section['children']]
   for cells in groups:rows.append([Paragraph(inline(c['children']),styles['R5Cell']) for c in cells])
  table=Table(rows,colWidths=[255,130,130],repeatRows=1,hAlign='LEFT')
  table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e8eff5')),('GRID',(0,0),(-1,-1),0.35,colors.HexColor('#bdc8d1')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
  story.extend([table,Spacer(1,10)])
 else:raise ValueError(kind)
marker='R5 ORIGINAL WORKBOOK VERIFICATION'
def page(canvas,doc):
 canvas.saveState();canvas.setFillColor(colors.HexColor('#334f65'));canvas.setFont('Helvetica',8)
 canvas.drawString(45,770,marker)
 canvas.drawString(45,22,'RemitRight LA | Validation Section 3.9')
 canvas.drawRightString(566,22,'R5-'+str(doc.page));canvas.restoreState()
SimpleDocTemplate(str(out),pagesize=(612,792),leftMargin=45,rightMargin=45,topMargin=42,bottomMargin=40,title='RemitRight LA - R5 original workbook verification').build(story,onFirstPage=page,onLaterPages=page)
original=PdfReader(root/'validation.pdf')
pages=[p for p in original.pages if marker not in (p.extract_text() or '')]
index=next(i for i,p in enumerate(pages) if re.search(r'\n4\.\s+Tests\b',p.extract_text() or ''))
writer=PdfWriter()
for p in pages[:index]:writer.add_page(p)
for p in PdfReader(out).pages:writer.add_page(p)
for p in pages[index:]:writer.add_page(p)
writer.add_metadata({'/Title':'RemitRight LA validation with original-workbook R5 verification','/Author':'RemitRight LA team'})
tmp=root/'validation.r5-tmp.pdf'
with tmp.open('wb') as f:writer.write(f)
tmp.replace(root/'validation.pdf')
print('R5 supplement:',len(PdfReader(out).pages),'pages; inserted before Part 4; existing pages preserved. Combined pages:',len(writer.pages))
