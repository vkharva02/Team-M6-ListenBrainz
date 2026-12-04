"""Read actual Streamlit AppTest UI tables from unchanged dashboard.py.
Only resolve_source is redirected to an isolated prepared version. No calculation
is stubbed, no displayed value is replaced, and settings/live pointers are untouched.
"""
import argparse,datetime,hashlib,json
from pathlib import Path
from unittest.mock import patch
import pandas as pd
from streamlit.testing.v1 import AppTest
from src.load_data import resolve_source
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def main():
 p=argparse.ArgumentParser();p.add_argument('--prepared',type=Path,required=True);p.add_argument('--start',type=datetime.date.fromisoformat,required=True);p.add_argument('--end',type=datetime.date.fromisoformat,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args()
 source=resolve_source(a.prepared);appfile=REPO/'dashboard.py';source_before=sha(appfile)
 def healthy(app):
  assert not app.exception,[str(e.value) for e in app.exception]
  assert not app.error,[str(e.value) for e in app.error]
 def table(app):
  return json.loads(app.dataframe[0].value.to_json(orient='records'))
 with patch('src.load_data.resolve_source',return_value=source):
  app=AppTest.from_file(str(appfile),default_timeout=60).run();healthy(app)
  # Search then select using the actual widgets, so a top50 limit cannot hide a fixed artist.
  app.text_input(key='artist_search').set_value('Taylor Swift').run();healthy(app)
  app.multiselect(key='artist_keys').set_value(['Taylor Swift']).run();healthy(app)
  app.text_input(key='artist_search').set_value('BTS').run();healthy(app)
  app.multiselect(key='artist_keys').set_value(['Taylor Swift','BTS']).run();healthy(app)
  app.date_input(key='dates').set_value((a.start,a.end)).run();healthy(app)
  actual_dates=tuple(app.date_input(key='dates').value)
  assert actual_dates==(a.start,a.end),f'Requested dates do not match UI: {(a.start,a.end)} vs {actual_dates}'
  app.toggle(key='exclusion').set_value(False).run();healthy(app);original=table(app)
  captions=[str(x.value) for x in app.caption];warnings=[str(x.value) for x in app.warning]
  assert any(f'Playback dates (UTC): {a.start} through {a.end}, inclusive' in c for c in captions),'Displayed date caption differs from requested scope'
  app.toggle(key='exclusion').set_value(True).run();healthy(app);excluded=table(app)
  app.button(key='open_detail').click().run();healthy(app)
  detail={}
  for artist in ['Taylor Swift','BTS']:
   app.selectbox(key='detail_selector').set_value(artist).run();healthy(app)
   detail[artist]=json.loads(app.dataframe[1].value.to_json(orient='records'))
  assert app.session_state['data_version']==source.version
  result={'method':'Actual displayed Streamlit AppTest dataframe/caption values, not only backend output. Local isolated source injection only; no public app interaction.','dashboard_sha256':source_before,'source_redirection':'mock src.load_data.resolve_source to isolated PreparedSource; all loading/preparation/analysis/rendering real and unchanged','data_version':source.version,'dates':[str(x) for x in actual_dates],'requested_dates':[str(a.start),str(a.end)],'date_scope_asserted':True,'selected_artists':app.multiselect(key='artist_keys').value,'workspace':app.radio(key='workspace').value,'original_displayed_rows':original,'exclusion_on_displayed_rows':excluded,'top10_displayed_rows':detail,'displayed_captions':captions,'displayed_warnings':warnings,'preparation_manifest':json.loads((a.prepared/'manifest.json').read_text()),'app_exception_count':len(app.exception),'original_2731_R7_complete':False}
 assert sha(appfile)==source_before
 a.output.write_text(json.dumps(result,indent=2)+'\n');print('UI_CAPTURE_OK',json.dumps(original),flush=True)
if __name__=='__main__':main()
