"""Render final validation and response letter with portable repository evidence links.

Authoring only:
uv run --with reportlab --with pypdf --with markdown-it-py python scripts/build_validation.py
"""
from html import escape
from io import BytesIO
from pathlib import Path
import re,textwrap
from markdown_it import MarkdownIt
from pypdf import PdfReader,PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (CondPageBreak,Image,KeepTogether,Paragraph,SimpleDocTemplate,
                               Spacer,Table,TableStyle,PageBreak,Preformatted)
ROOT=Path(__file__).resolve().parents[1]
TMP=ROOT/'tmp/pdfs/final';WIDTH=520;INK=colors.HexColor('#24292f')
STYLES={
 'body':ParagraphStyle('body',fontName='Helvetica',fontSize=10.3,leading=14,spaceAfter=8,textColor=INK,allowWidows=0,allowOrphans=0),
 'h1':ParagraphStyle('h1',fontName='Helvetica-Bold',fontSize=18,leading=23,spaceAfter=12,textColor=INK,keepWithNext=True),
 'h2':ParagraphStyle('h2',fontName='Helvetica-Bold',fontSize=14.5,leading=19,spaceBefore=14,spaceAfter=8,textColor=INK,keepWithNext=True),
 'h3':ParagraphStyle('h3',fontName='Helvetica-Bold',fontSize=11.5,leading=15,spaceBefore=10,spaceAfter=6,textColor=INK,keepWithNext=True),
 'cell':ParagraphStyle('cell',fontName='Helvetica',fontSize=8.8,leading=11.7,textColor=INK),
 'caption':ParagraphStyle('caption',fontName='Helvetica-Oblique',fontSize=8.5,leading=11.2,textColor=INK,spaceAfter=12),
 'code':ParagraphStyle('code',fontName='Courier',fontSize=7.7,leading=10.3,textColor=INK,spaceAfter=10),
}

def inline(children):
 result=[]
 for child in children or []:
  kind=child.type
  if kind=='text':result.append(escape(child.content))
  elif kind=='code_inline':result.append('<font name="Courier" size="8.5">'+escape(child.content)+'</font>')
  elif kind in ['strong_open','strong_close','em_open','em_close']:
   result.append({'strong_open':'<b>','strong_close':'</b>','em_open':'<i>','em_close':'</i>'}[kind])
  elif kind=='link_open':result.append('<link href="'+escape(child.attrGet('href'),quote=True)+'" color="#184e65"><u>')
  elif kind=='link_close':result.append('</u></link>')
  elif kind in ['softbreak','hardbreak']:result.append(' ' if kind=='softbreak' else '<br/>')
 return ''.join(result)

def render_segment(markdown,path,new_page_sections=True):
 tokens=MarkdownIt('default').parse(markdown);story=[];i=0;bullet=False
 while i<len(tokens):
  token=tokens[i]
  if token.type=='heading_open':
   level=token.tag
   if level=='h2' and story:story.append(PageBreak() if new_page_sections else CondPageBreak(120))
   story.append(Paragraph(inline(tokens[i+1].children),STYLES.get(level,STYLES['h3'])));i+=3;continue
  if token.type=='list_item_open':bullet=True
  if token.type=='paragraph_open':
   node=tokens[i+1];images=[c for c in node.children or [] if c.type=='image']
   if images:
    for img in images:
     filename=ROOT/img.attrGet('src')
     if not filename.exists():
      story.append(Paragraph('<b>Final live capture pending:</b> '+escape(img.content)+' ('+escape(img.attrGet('src'))+').',STYLES['caption']));continue
     picture=Image(str(filename));scale=min(WIDTH/picture.imageWidth,540/picture.imageHeight)
     picture.drawWidth=picture.imageWidth*scale;picture.drawHeight=picture.imageHeight*scale
     caption=Paragraph(escape(img.content),STYLES['caption'])
     story.append(KeepTogether([picture,Spacer(1,5),caption]))
   else:story.append(Paragraph(inline(node.children),STYLES['body'],bulletText='-' if bullet else None))
   bullet=False;i+=3;continue
  if token.type=='fence':
   lines=[]
   for line in token.content.rstrip().splitlines():
    lines.extend(textwrap.wrap(line,width=108,replace_whitespace=False,drop_whitespace=False,break_on_hyphens=False) or [''])
   story.append(Preformatted('\n'.join(lines),STYLES['code']));i+=1;continue
  if token.type=='table_open':
   rows=[];row=[];i+=1
   while tokens[i].type!='table_close':
    t=tokens[i]
    if t.type=='tr_open':row=[]
    if t.type in ['th_open','td_open']:
     text=inline(tokens[i+1].children);row.append(Paragraph('<b>'+text+'</b>' if t.type=='th_open' else text,STYLES['cell']))
    if t.type=='tr_close':rows.append(row)
    i+=1
   cols=len(rows[0]);widths={2:[155,365],3:[125,220,175],4:[75,145,155,145]}.get(cols,[WIDTH/cols]*cols)
   table=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
   table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#edf2f1')),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#83918c')),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#d9dcdf')),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
   story.extend([table,Spacer(1,10)])
  i+=1
 if not story:raise ValueError('Document is empty')
 SimpleDocTemplate(str(path),pagesize=letter,leftMargin=46,rightMargin=46,topMargin=44,bottomMargin=46).build(story)

def build_one(name,labels):
 source=(ROOT/(name+'.md')).read_text();part=TMP/(name+'-body.pdf')
 render_segment(source,part,new_page_sections=name=='validation')
 writer=PdfWriter();writer.append(str(part),import_outline=False)
 if name=='validation':
  next_section=next(i for i,page in enumerate(writer.pages)
                    if '4. Tests and hardening' in page.extract_text().splitlines())
  addendum=PdfReader(ROOT/'validation/supplemental/r7-supplemental-dump-2828.pdf')
  if len(addendum.pages)!=1:raise ValueError('The supplemental addendum must be one page')
  writer.insert_page(addendum.pages[0],next_section)
  writer.add_outline_item(title='Part 3 addendum S1: supplemental raw-to-app check',page_number=next_section)
 for label in labels:
  matches=[i for i,page in enumerate(writer.pages) if any(line.strip()==label for line in page.extract_text().splitlines())]
  if not matches:raise ValueError('Missing section: '+label)
  writer.add_outline_item(title=label,page_number=matches[0])
 for index,page in enumerate(writer.pages):
  buf=BytesIO();canvas=Canvas(buf,pagesize=letter);canvas.setFillColor(colors.white);canvas.rect(0,0,612,36,fill=1,stroke=0)
  canvas.setFillColor(colors.HexColor('#58645f'));canvas.setFont('Helvetica',8)
  canvas.drawString(46,21,'Team M6 | Final product | December 3, 2026')
  canvas.drawRightString(566,21,f'{index+1} / {len(writer.pages)}');canvas.save();buf.seek(0);page.merge_page(PdfReader(buf).pages[0])
 writer.add_metadata({'/Title':'Team M6 '+name.replace('-',' ')+' - final product','/Author':'Team M6','/Subject':'Final project evidence and supplemental original-data workflow check'})
 target=ROOT/(name+'.pdf')
 with target.open('wb') as stream:writer.write(stream)
 print(f'Built {target.name}: {len(writer.pages)} pages')

def build():
 TMP.mkdir(parents=True,exist_ok=True)
 build_one('validation',['1. Design','2. Cases','3. Results','4. Tests and hardening'])
 build_one('response-letter',[])

if __name__=='__main__':build()
