"""Repeat this supplemental run in a NEW external store, without rebasing the app.
Run from repository root using its Python3.14 environment. Requires network only
for the same pinned publisher archive. This cannot verify October dump2731.
"""
import argparse,json,os,subprocess,sys
from pathlib import Path
H=Path(__file__).resolve().parent;R=H.parents[1]
p=argparse.ArgumentParser();p.add_argument('--store',type=Path,required=True);a=p.parse_args()
folder='listenbrainz-dump-2828-20261204-000003-incremental'
expected='8ef9e7880905c1cd2c3b8e45b67d02f18ef1c61f88850af238af28d90ad651b9'
assert not (a.store/'prepared/dump-2828-supplemental').exists(),'Choose a new store; immutable prepared version already exists.'
env=dict(os.environ);env['PYTHONPATH']=str(R)
def run(script,*args):subprocess.run([sys.executable,str(H/script),*args],cwd=R,env=env,check=True)
run('acquire.py','--store',str(a.store.resolve()),'--folder',folder)
acq=json.loads((H/'acquisition.json').read_text());assert acq['actual_sha256']==expected,'Exact original supplemental archive changed; stop.'
run('run_phase.py','prepare');run('run_phase.py','original-window');run('select_dates.py');run('run_phase.py','selected-window');run('run_phase.py','ui');run('compare.py')
print('Supplemental outputs regenerated. Rebuild the one-page PDF separately; original2731R7 remains incomplete.')
