"""Reproducible isolated invocations; all generated data lives outside Git."""
import argparse,datetime,json,os,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
p=argparse.ArgumentParser();p.add_argument('phase',choices=['prepare','original-window','selected-window','ui']);a=p.parse_args()
acq=json.loads((HERE/'acquisition.json').read_text());source=Path(acq['source_root']);store=Path(acq['raw_storage_outside_git']);prepared=store/'prepared'/f"dump-{acq['dump_id']}-supplemental";plan=json.loads((HERE/'case-plan.json').read_text());dates=plan['original_playback_dates'] if a.phase=='original-window' else (json.loads((HERE/'selection.json').read_text())['selected_dates'] if a.phase in ['selected-window','ui'] else None)
if a.phase=='prepare':cmd=[sys.executable,'src/prepare_data.py','--source',str(source),'--output',str(prepared)]
elif a.phase=='ui':cmd=[sys.executable,str(HERE/'capture_app.py'),'--prepared',str(prepared),'--start',dates[0],'--end',dates[1],'--output',str(HERE/'app-ui.json')]
else:cmd=[sys.executable,str(HERE/'check_raw.py'),'--source',str(source),'--start',dates[0],'--end',dates[1],'--output',str(HERE/('original-window.json' if a.phase=='original-window' else 'raw-result.json'))]
start=datetime.datetime.now(datetime.timezone.utc).isoformat();t=time.perf_counter();env=dict(os.environ);env['PYTHONPATH']=str(REPO)
with (HERE/(a.phase+'.log')).open('w') as log:result=subprocess.run(cmd,cwd=REPO,env=env,stdout=log,stderr=subprocess.STDOUT)
record={'phase':a.phase,'started_at_utc':start,'command_argv':cmd,'returncode':result.returncode,'elapsed_seconds':round(time.perf_counter()-t,3),'prepared_path':str(prepared),'log':a.phase+'.log'}
(HERE/(a.phase+'-run.json')).write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2),flush=True)
if result.returncode:print((HERE/(a.phase+'.log')).read_text()[-5000:]);raise SystemExit(result.returncode)
