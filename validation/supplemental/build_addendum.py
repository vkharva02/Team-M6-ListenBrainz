"""Build one standalone page; never edits the existing validation PDF."""
import json,hashlib
from pathlib import Path
from html import escape
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate,Paragraph,Table,TableStyle,Spacer
from pypdf import PdfReader
H=Path(__file__).resolve().parent
load=lambda n:json.loads((H/n).read_text())
A=load('acquisition.json');C=load('comparison.json');S=load('selection.json');RAW=load('raw-result.json');UI=load('app-ui.json')
INK=colors.HexColor('#163b36');BODY=ParagraphStyle('body',fontName='Helvetica',fontSize=8.2,leading=10.3,spaceAfter=5)
SMALL=ParagraphStyle('small',parent=BODY,fontSize=7.5,leading=9.4,spaceAfter=4)
CELL=ParagraphStyle('cell',parent=BODY,fontSize=7.7,leading=9.2,spaceAfter=0)
HEAD=ParagraphStyle('head',parent=BODY,fontName='Helvetica-Bold',fontSize=17,leading=21,textColor=INK,spaceAfter=5)
CODE=ParagraphStyle('code',parent=SMALL,fontName='Courier',fontSize=7.1,leading=9)
def p(t,style=BODY):return Paragraph(t,style)
def pair(k,field):
 vals=[next(x for x in C['checks'] if x['metric']==a+':'+k)[field] for a in ['Taylor Swift','BTS']]
 return ' / '.join(f'{v:,}' if type(v)==int else str(v) for v in vals)
def metric_row(label,key):
 checks=[next(x for x in C['checks'] if x['metric']==a+':'+key) for a in ['Taylor Swift','BTS']]
 return [label,pair(key,'independent'),pair(key,'app'),pair(key,'difference'),'PASS' if all(c['pass'] for c in checks) else 'FAIL']
rows=[['Metric','Independent result\nfrom raw records','App result on\nthe same dump','Difference\n(app - raw)','Pass/Fail']]
for key,label in [('raw_events','Raw events*'),('accepted_events','Accepted / weighted plays*')]:
 c=next(x for x in C['checks'] if x['metric']==key);rows.append([label,f"{c['independent']:,}",f"{c['app']:,}",str(c['difference']),'PASS' if c['pass'] else 'FAIL'])
for label,key in [('Original plays','total_plays'),('Distinct observed accounts','distinct_accounts'),('Top-10 account plays','top_account_plays'),('Top-10 account count','top_account_count'),('Original top-10 share','top_10_share'),('Equal-listening top-10 share','equal_listening_top_10_share'),('Original plays / account','original_plays_per_account'),('Plays after top-10 exclusion','remaining_plays'),('Accounts after exclusion','remaining_accounts'),('Dominant playback date','peak_day'),('Plays on dominant day','peak_day_plays'),('Dominant-day share','peak_day_share'),('Observed playback days','observed_days')]:rows.append(metric_row(label,key))
# Complete ordered ID/play lists remain in actual raw/UI JSON, not only a count.
checks=[x for x in C['checks'] if x['metric'].endswith(':ordered_top10_IDs_and_plays')]
rows.append(['Ordered top-10 IDs + plays','Two complete lists','Two displayed lists','Identical' if all(x['pass'] for x in checks) else 'Different','PASS' if all(x['pass'] for x in checks) else 'FAIL'])
checks=[x for x in C['checks'] if x['metric'].startswith('BTS:heavy_')]
if checks:rows.append(['BTS heavy account-days / plays',f"{checks[0]['independent']:,} / {checks[1]['independent']:,}",f"{checks[0]['app']:,} / {checks[1]['app']:,}",' / '.join(str(x['difference']) for x in checks),'PASS' if all(x['pass'] for x in checks) else 'FAIL'])
story=[p('Supplemental raw-to-app check',HEAD),p(f'<b>Validation Part 3 addendum S1 | Team M6 | dump #{A["dump_id"]} | December 3, 2026 Pacific</b>'),p('<b>Case fixed before comparison:</b> Maya\'s Taylor Swift/BTS radio-research case (validation 2.1): can plays alone justify a feature choice? Same exact artists, Overview, original top-10 ranking, then exclusion on. This tests the workflow; it does not replace the case or measure campus demand.'),p(f'<b>Settings:</b> inclusive UTC playback dates {C["dates"][0]} to {C["dates"][1]} ({S["inclusive_days"]} days). Original Sep 20-Oct 19 yielded Taylor 283 plays/27 accounts and BTS 18 plays/6 accounts; the pre-recorded minimum of 10 accounts for this workflow exercise prompted a recent-window check. The planned Nov 5-Dec 4 range was truncated only at the app\'s Dec 3 playback bound.'),p(f'<b>Publisher input:</b> {escape(A["filename"])}<br/>Submission window: {escape(A["submission_timestamps"]["START_TIMESTAMP"])} through {escape(A["submission_timestamps"]["END_TIMESTAMP"])}.<br/><link href="{escape(A["archive_url"],quote=True)}" color="#155c70"><u>Exact official archive URL</u></link> | <link href="{escape(A["checksum_url"],quote=True)}" color="#155c70"><u>Publisher SHA256</u></link> | {A["archive_bytes"]:,} bytes; downloaded/verified 2026-12-04 UTC (Dec 3 Pacific).<br/>SHA256 (publisher = downloaded): <font name="Courier" size="7.0">{A["actual_sha256"]}</font>',SMALL),p('<b>Two paths:</b> unchanged preparation to a separate external version, then real local Streamlit AppTest tables/captions; only its source resolver is redirected. Standalone <font name="Courier">check_raw.py</font> streams unchanged JSONL using only Python\'s standard library; no app functions, Parquet or app answers. Plays retain repeated valid events; accounts are distinct numeric IDs; rank by plays descending then ID ascending; exclude the original top 10 once. <b>Pairs below: Taylor Swift / BTS.</b>',SMALL)]
data=[[p(escape(str(c)).replace('\n','<br/>'),CELL) for c in row] for row in rows]
t=Table(data,colWidths=[160,117,117,64,48],repeatRows=1,hAlign='LEFT')
t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e9f1ee')),('TEXTCOLOR',(0,0),(-1,0),INK),('LINEBELOW',(0,0),(-1,0),.6,INK),('LINEBELOW',(0,1),(-1,-1),.25,colors.HexColor('#d7dfdc')),('LEFTPADDING',(0,0),(-1,-1),4),('RIGHTPADDING',(0,0),(-1,-1),4),('TOPPADDING',(0,0),(-1,-1),3),('BOTTOMPADDING',(0,0),(-1,-1),3)]));story += [t,Spacer(1,5),p('*Global counts compare the preparation manifest (backend), not a displayed UI total. All other results are actual displayed UI values. Counts compare exactly; raw shares round to one decimal percent and intensity to two decimals as in the UI. Percent differences are percentage points; all differences use the displayed precisions; raw unrounded values and all 40 checks/lists are retained in JSON.',SMALL),p('<b>Reproduce from repo root</b> (Python 3.14; run <font name="Courier">uv sync --locked --python 3.14</font> first):',SMALL),p('uv run python validation/supplemental/reproduce.py --store ../r7-repeat-data<br/>uv run --with reportlab --with pypdf python validation/supplemental/build_addendum.py',CODE),p('The runner pins this archive and SHA256, calls the existing preparation CLI, raw checker and UI harness. Exact individual commands/output: <font name="Courier">*-run.json</font>, logs, <font name="Courier">comparison.txt</font>; full commands and retained raw location: <font name="Courier">validation/supplemental/README.md</font>.',SMALL)]
passed=f'<b>Passed:</b> {C["passed"]}/{C["comparison_count"]} corrected same-scope comparisons; source hashes agree; {C["protected_file_count"]} pre-existing tracked files unchanged.'
failed=f'<b>Failed / could not check:</b> {C["failed"]} corrected comparisons failed. Initial date-mismatched attempt had 11 failures (Taylor 2,218 raw vs 2,227 UI, +9 plays); retained as <font name="Courier">initial-*</font>, not counted as passing. Requested #2796 was 404; #2829 had no listens. Taylor\'s UI has no numeric heavy-day zero, so it was not asserted.'
remaining='<b>Remains unverified:</b> original #2731 and its 3,982,075 events; all other cases/video results and other dumps. No live/deployment, October data, video, original reported results or R7-complete status changed.'
story += [p(passed,SMALL),p(failed,SMALL),p(remaining,SMALL),p(escape(C['statement']),ParagraphStyle('end',parent=BODY,fontName='Helvetica-Bold',fontSize=8.2,leading=10.2,textColor=INK))]
target=H/f'r7-supplemental-dump-{A["dump_id"]}.pdf'
def footer(canvas,doc):
 canvas.setFont('Helvetica',7);canvas.setFillColor(colors.HexColor('#53675e'));canvas.drawString(34,18,'SUPPLEMENTAL ONLY | Original R7 remains open');canvas.drawRightString(578,18,'Part 3 addendum S1 - page 1 of 1')
SimpleDocTemplate(str(target),pagesize=letter,leftMargin=34,rightMargin=34,topMargin=27,bottomMargin=31,title='Team M6 supplemental raw-to-app check - original R7 remains open',author='Team M6').build(story,onFirstPage=footer,onLaterPages=footer)
reader=PdfReader(target);assert len(reader.pages)==1,f'Expected one page; got{len(reader.pages)}'
print('BUILT',target.name,'one page',target.stat().st_size,'bytes')
