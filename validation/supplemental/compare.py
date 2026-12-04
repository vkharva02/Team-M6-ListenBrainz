"""Compare independent output with captured UI; never imported by raw checker."""
import datetime,hashlib,json,re
from pathlib import Path
HERE=Path(__file__).resolve().parent;REPO=HERE.parents[1]
def load(name):return json.loads((HERE/name).read_text())
def main():
 raw=load('raw-result.json');ui=load('app-ui.json');acq=load('acquisition.json');checks=[]
 def add(metric,expected,actual,kind='exact',surface='Streamlit AppTest displayed table'):
  passed=expected==actual
  if kind=='exact' and isinstance(expected,(int,float)) and isinstance(actual,(int,float)):difference=actual-expected
  elif kind=='percent':difference=round(float(actual.rstrip('%'))-float(expected.rstrip('%')),10)
  elif kind=='decimal':difference=round(float(actual.replace(',',''))-float(expected.replace(',','')),10)
  else:difference='none' if passed else 'different'
  checks.append({'metric':metric,'independent':expected,'app':actual,'difference':difference,'pass':passed,'kind':kind,'app_surface':surface})
 m=ui['preparation_manifest']
 for key in ['raw_events','accepted_events','rejected_events']:
  add(key,raw[key],m[key],surface='Preparation manifest; backend acceptance count, not a displayed UI number')
 add('rejection_reasons',raw['rejection_reasons'],m['rejection_reasons'],surface='Preparation manifest, backend')
 add('global_first_playback_day',raw['data_playback_bounds'][0],m['first_day_utc'],surface='Preparation manifest, backend')
 add('global_last_playback_day',raw['data_playback_bounds'][1],m['last_day_utc'],surface='Preparation manifest, backend')
 assert raw['first_day']==ui['dates'][0] and raw['last_day']==ui['dates'][1]
 original={r['Artist']:r for r in ui['original_displayed_rows']};excluded={r['Artist']:r for r in ui['exclusion_on_displayed_rows']}
 assert set(original)=={'Taylor Swift','BTS'} and set(excluded)==set(original)
 not_checked=[]
 for artist,result in raw['artists'].items():
  row=original[artist];after=excluded[artist]
  for key,label in [('total_plays','Total plays'),('distinct_accounts','Distinct accounts'),('top_account_plays','Top-account plays'),('top_account_count','Top-account count')]:add(artist+':'+key,result[key],row[label])
  for key,label in [('top_10_share','Original top-10 share'),('equal_listening_top_10_share','Equal-listening top-10 share')]:add(artist+':'+key,format(result[key],'.1%'),row[label],'percent')
  add(artist+':original_plays_per_account',format(result['original_plays_per_account'],',.2f'),row['Original plays per observed account'],'decimal')
  for key,label in [('remaining_plays','Remaining plays'),('remaining_accounts','Remaining accounts')]:add(artist+':'+key,result[key],after[label])
  invariant=all(row[k]==after[k] for k in row)
  add(artist+':original_metrics_preserved_with_exclusion',True,invariant)
  actual_ids=[]
  for d in ui['top10_displayed_rows'][artist]:
   account=d['Account'];match=re.search(r'\((\d+)\)$',account);uid=int(match[1] if match else account);actual_ids.append([uid,int(d['Plays'])])
  add(artist+':ordered_top10_IDs_and_plays',result['top_10_ranked_ids_plays'],actual_ids)
  pattern=r'^Selected dates — '+re.escape(artist)+r': ([\d,]+) of ([\d,]+) plays \(([\d.]+%)\) are dated (\d{4}-\d{2}-\d{2})\. Activity is observed on ([\d,]+) playback days;'
  found=next((re.search(pattern,c) for c in ui['displayed_captions'] if re.search(pattern,c)),None)
  assert found,'Missing displayed dominant-day caption for '+artist
  add(artist+':peak_day_plays',result['peak_day_plays'],int(found[1].replace(',','')),surface='Displayed caption')
  add(artist+':caption_original_plays',result['total_plays'],int(found[2].replace(',','')),surface='Displayed caption')
  add(artist+':peak_day_share',format(result['peak_day_share'],'.1%'),found[3],'percent','Displayed caption')
  add(artist+':peak_day',result['peak_day'],found[4],surface='Displayed caption')
  add(artist+':observed_days',result['observed_days'],int(found[5].replace(',','')),surface='Displayed caption')
  pattern=r'^'+re.escape(artist)+r': ([\d,]+) account-days with more than 960 reported plays contribute ([\d,]+) plays\.'
  found=next((re.search(pattern,c) for c in ui['displayed_captions'] if re.search(pattern,c)),None)
  if found:
   add(artist+':heavy_account_days',result['heavy_account_days'],int(found[1].replace(',','')),surface='Displayed caption')
   add(artist+':heavy_account_day_plays',result['heavy_account_day_plays'],int(found[2].replace(',','')),surface='Displayed caption')
  else:not_checked.append(artist+': no numeric heavy-day caption displayed; no UI zero asserted')
 # Input identity checked separately from numerical agreement.
 for member in raw['members']:
  original=next(x for x in acq['raw_files'] if x['file']==member['file']);assert member['sha256']==original['sha256']
  assert m['source_files'][member['file']]==member['sha256']
 # The original run recorded all 147 file hashes. On replay, verify the runtime
 # assets. Submission copies of the video and reports can change independently.
 baseline=load('protected-files.json')
 runtime_roots=('src/','prepared/','.streamlit/')
 runtime_files={'dashboard.py','settings.toml','requirements.txt','pyproject.toml','uv.lock'}
 protected={name:digest for name,digest in baseline['files'].items()
            if name.startswith(runtime_roots) or name in runtime_files}
 changed=[name for name,digest in protected.items()
          if hashlib.sha256((REPO/name).read_bytes()).hexdigest()!=digest]
 assert not changed,'Protected application/data files changed: '+str(changed)
 result={'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'dump_id':acq['dump_id'],'case':'Maya Chen, Taylor Swift/BTS','dates':ui['dates'],'date_scope_asserted':ui['date_scope_asserted'],'initial_mismatched_scope_attempt_retained':'initial-attempt.json','checks':checks,'comparison_count':len(checks),'passed':sum(x['pass'] for x in checks),'failed':sum(not x['pass'] for x in checks),'not_checked':not_checked,'source_member_hashes_match_both_paths':True,'protected_files_unchanged':True,'protected_file_count':len(protected),'rounding':'Counts exact. Independent shares formatted to1decimal percent; intensity to2decimals. Difference for displayed values uses equivalently rounded independent value; unrounded independent values are in raw-result.json.','statement':f"This run independently checks the preparation-to-app workflow for the documented case on dump #{acq['dump_id']}. It does not independently verify the original video's numerical results on dump #2731.",'original_2731_R7_complete':False}
 (HERE/'comparison.json').write_text(json.dumps(result,indent=2)+'\n')
 lines=['Metric | Independent result from raw records | App result on the same dump | Difference | Pass/Fail']
 for c in checks:lines.append(f"{c['metric']} | {c['independent']} | {c['app']} | {c['difference']} | {'PASS' if c['pass'] else 'FAIL'}")
 lines += ['',f"PASSED: {result['passed']}/{len(checks)} comparisons.",f"FAILED: {result['failed']} comparisons.",'COULD NOT CHECK: '+'; '.join(not_checked),result['statement']]
 (HERE/'comparison.txt').write_text('\n'.join(lines)+'\n');print('\n'.join(lines))
 raise SystemExit(bool(result['failed']))
if __name__=='__main__':main()
