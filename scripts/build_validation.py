"""Build root validation.pdf from editable Markdown and included case PDFs.

Authoring-only dependencies, separate from the deployed app:
uv run --with reportlab --with pypdf --with markdown-it-py python scripts/build_validation.py
The result is visibly marked as a draft until the team completes/reviews its cases.
"""
from html import escape
from io import BytesIO
from pathlib import Path
import re

from markdown_it import MarkdownIt
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (CondPageBreak, Image, KeepTogether, Paragraph,
                               SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parents[1]
TMP = ROOT / 'tmp/pdfs/validation'
WIDTH = 520
REPO = 'https://github.com/Zimeng-Yang/Team-M6-ListenBrainz/blob/main/'
INK = colors.HexColor('#24292f')
STYLES = {
    'body': ParagraphStyle('body', fontName='Helvetica', fontSize=10.5, leading=14.3, spaceAfter=8, textColor=INK, allowWidows=0, allowOrphans=0),
    'h1': ParagraphStyle('h1', fontName='Helvetica-Bold', fontSize=18, leading=23, spaceAfter=10, textColor=INK, keepWithNext=True),
    'h2': ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=15, leading=19, spaceBefore=14, spaceAfter=8, textColor=INK, keepWithNext=True),
    'h3': ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=11.5, leading=15, spaceBefore=10, spaceAfter=6, textColor=INK, keepWithNext=True),
    'cell': ParagraphStyle('cell', fontName='Helvetica', fontSize=9, leading=12, textColor=INK, spaceAfter=0),
    'caption': ParagraphStyle('caption', fontName='Helvetica-Oblique', fontSize=8.5, leading=11.2, textColor=INK, spaceAfter=12),
}


def inline(children):
    result=[]
    for child in children or []:
        kind=child.type
        if kind=='text': result.append(escape(child.content))
        elif kind=='code_inline': result.append('<font name="Courier" size="8.7">'+escape(child.content)+'</font>')
        elif kind=='strong_open': result.append('<b>')
        elif kind=='strong_close': result.append('</b>')
        elif kind=='em_open': result.append('<i>')
        elif kind=='em_close': result.append('</i>')
        elif kind=='link_open':
            href=child.attrGet('href')
            if not href.startswith(('https://','http://','#')): href=REPO+href
            result.append('<link href="'+escape(href,quote=True)+'" color="#24292f"><u>')
        elif kind=='link_close': result.append('</u></link>')
        elif kind in ('softbreak','hardbreak'): result.append(' ' if kind=='softbreak' else '<br/>')
    return ''.join(result)


def render_segment(markdown, path):
    tokens=MarkdownIt('default').parse(markdown)
    story=[];i=0
    while i<len(tokens):
        token=tokens[i]
        if token.type=='heading_open':
            level=token.tag
            if level=='h2': story.append(CondPageBreak(150))
            story.append(Paragraph(inline(tokens[i+1].children),STYLES.get(level,STYLES['h3'])))
            i+=3;continue
        if token.type=='paragraph_open':
            node=tokens[i+1]
            images=[c for c in node.children or [] if c.type=='image']
            if images:
                for img in images:
                    image=Image(str(ROOT/img.attrGet('src')))
                    ratio=WIDTH/image.imageWidth
                    image.drawWidth=WIDTH;image.drawHeight=image.imageHeight*ratio
                    caption=Paragraph(escape(img.content),STYLES['caption'])
                    story.append(KeepTogether([image,Spacer(1,5),caption]))
            else:
                story.append(Paragraph(inline(node.children),STYLES['body']))
            i+=3;continue
        if token.type=='table_open':
            rows=[];row=[];i+=1
            while tokens[i].type!='table_close':
                t=tokens[i]
                if t.type=='tr_open': row=[]
                if t.type in ('th_open','td_open'):
                    text=inline(tokens[i+1].children)
                    row.append(Paragraph('<b>'+text+'</b>' if t.type=='th_open' else text,STYLES['cell']))
                if t.type=='tr_close': rows.append(row)
                i+=1
            columns=len(rows[0])
            widths={2:[160,360],3:[118,230,172]}.get(columns,[WIDTH/columns]*columns)
            table=Table(rows,colWidths=widths,repeatRows=1,hAlign='LEFT')
            table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#f1f2f3')),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#83888d')),('LINEBELOW',(0,1),(-1,-1),.3,colors.HexColor('#d9dcdf')),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),7),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]))
            story.extend([table,Spacer(1,10)])
        i+=1
    if not story:return False
    doc=SimpleDocTemplate(str(path),pagesize=letter,leftMargin=46,rightMargin=46,topMargin=44,bottomMargin=46)
    doc.build(story)
    return True


def build():
    TMP.mkdir(parents=True,exist_ok=True)
    source=(ROOT/'validation.md').read_text(encoding='utf-8')
    parts=re.split(r'<!--\s*INCLUDE_PDF:\s*([^>]+?)\s*-->',source)
    writer=PdfWriter()
    for index,part in enumerate(parts):
        if index%2:
            writer.append(str(ROOT/part.strip()),import_outline=False)
        else:
            path=TMP/f'segment-{index}.pdf'
            if render_segment(part,path):writer.append(str(path),import_outline=False)
    labels=['1. Design','2. Cases','3. Numbers','4. Tests']
    for label in labels:
        matches=[n for n,p in enumerate(writer.pages) if label in p.extract_text()]
        if not matches:raise ValueError('Missing required section: '+label)
        writer.add_outline_item(label,matches[0])
    for index,page in enumerate(writer.pages):
        buf=BytesIO();c=Canvas(buf,pagesize=letter)
        c.setFillColor(colors.white);c.rect(0,0,612,38,fill=1,stroke=0)
        c.setFont('Helvetica',8);c.setFillColor(colors.HexColor('#656b71'))
        c.drawString(46,22,'WORKING DRAFT - member cases and team review pending')
        c.drawRightString(566,22,f'{index+1} / {len(writer.pages)}')
        c.save();buf.seek(0);page.merge_page(PdfReader(buf).pages[0])
    writer.add_metadata({'/Title':'ListenBrainz audience analysis - validation working draft','/Author':'Team M6','/Subject':'MVP validation draft; incomplete member case coverage'})
    target=ROOT/'validation.pdf'
    with target.open('wb') as stream:writer.write(stream)
    print(f'Built {target} ({len(writer.pages)} portrait pages; working draft)')


if __name__=='__main__':build()
