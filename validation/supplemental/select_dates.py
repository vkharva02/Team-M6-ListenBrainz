"""Apply case-plan coverage rule using raw-only profile, before any app comparison."""
import datetime,json
from pathlib import Path
H=Path(__file__).resolve().parent
plan=json.loads((H/'case-plan.json').read_text());profile=json.loads((H/'original-window.json').read_text());acq=json.loads((H/'acquisition.json').read_text())
accounts={a:r['distinct_accounts'] for a,r in profile['artists'].items()};enough=all(n>=10 for n in accounts.values());end=datetime.datetime.fromisoformat(acq['submission_timestamps']['END_TIMESTAMP']).date()
dates=plan['original_playback_dates'] if enough else [str(end-datetime.timedelta(days=29)),str(end)]
record={'selected_before_app_run':datetime.datetime.now(datetime.timezone.utc).isoformat(),'artists':plan['artists'],'original_dates':plan['original_playback_dates'],'raw_original_window_counts':{a:{k:r[k] for k in ['total_plays','distinct_accounts']} for a,r in profile['artists'].items()},'selected_dates':dates,'changed_only_dates':not enough,'reason':'Both original-window artists have >=10 accounts; kept original dates.' if enough else 'Original window has fewer than10 accounts for at least one fixed artist. Apply pre-recorded30day window ending on publisher END_TIMESTAMP UTC date; no app values seen.','selection_rule':plan['date_selection_rule_before_comparison'],'no_case_cherry_picking':True,'original_2731_R7_complete':False}
manifest=json.loads((Path(acq['raw_storage_outside_git'])/'prepared'/f"dump-{acq['dump_id']}-supplemental"/'manifest.json').read_text())
upper=manifest['last_day_utc']
if dates[1]>upper:
 record['initial_requested_dates']=list(dates);dates=[dates[0],upper];record['selected_dates']=dates
 record['data_bound_adjustment']='Truncate only end to observed playback bound so the unchanged UI can select it; raw checker independently verifies bound.'
record['inclusive_days']=(datetime.date.fromisoformat(dates[1])-datetime.date.fromisoformat(dates[0])).days+1
(H/'selection.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
