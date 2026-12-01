"""Collect reproducible final-code/committed-data evidence; NOT original-file verification."""
from datetime import date, datetime
from zoneinfo import ZoneInfo
import hashlib,json,time
from pathlib import Path
import duckdb,pandas as pd
from src.contracts import LoadRequest
from src.load_data import resolve_source,load_rows
from src.analysis import compare_artists,comparison_for_selection,remaining_activity,listener_detail
from src.explore import observation_summary,single_song_summary,credit_review,combine_credits,track_distribution

ROOT=Path(__file__).resolve().parents[1]
GAGA=['Lady Gaga','Lady Gaga, Bruno Mars','Lady Gaga / Bradley Cooper','Lady Gaga & Bruno Mars','Lady Gaga & Bradley Cooper','Lady Gaga, Bradley Cooper']
ARCADE=['Arcade Fire','The Arcade Fire','Arcade Fire, Owen Pallett','Arcade Fire & Owen Pallett']
FIRST,LAST=date(2026,9,20),date(2026,10,19)

def records(frame):
    return json.loads(frame.to_json(orient='records',date_format='iso'))

def collect():
    source=resolve_source(ROOT/'prepared/current');start=time.perf_counter()
    keys=tuple(dict.fromkeys(['Taylor Swift','BTS','Mitski','Waxahatchee',*GAGA,*ARCADE]))
    rows=load_rows(source,LoadRequest(keys,FIRST,LAST))
    overview=compare_artists(rows)
    selected={k:k for k in ['Taylor Swift','BTS','Mitski','Waxahatchee','Lady Gaga','Arcade Fire']}
    snapshot={'checked_on':str(datetime.now(ZoneInfo('America/Los_Angeles')).date()),'prepared_version':source.version,
              'source':'Committed weighted prepared Parquet, not the original publisher JSONL; R7 original-file run remains pending.',
              'app_commit':__import__('subprocess').check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
              'first_day_utc':str(FIRST),'last_day_utc':str(LAST),
              'overview':records(comparison_for_selection(overview,remaining_activity(rows),selected)),
              'observation_context':records(observation_summary(rows,selected)),
              'single_song':records(single_song_summary(rows,['Mitski'])),
              'gaga_reviewed_credits':GAGA,
              'gaga_group':records(compare_artists(combine_credits(rows,'Lady Gaga',GAGA[1:]))),
              'gaga_contributions':records(credit_review(rows,'Lady Gaga',GAGA[1:])),
              'arcade_30_day_group':records(compare_artists(combine_credits(rows,'Arcade Fire',ARCADE[1:]))),
              'opening_record_inspection':records(rows[(rows.artist_key=='BTS')&(rows.user_id==139798)].head(4)),
              'opening_record_interpretation':'Each shown row is a weighted day/credit/account/track aggregate. It is not one person, one real-time play, or an independently verified continuous listening session. 6,056 BTS plays on one day require caution about imported/repeated submissions, not a bot label.'}
    all_rows=load_rows(source,LoadRequest(tuple(ARCADE),date(2005,2,13),LAST))
    snapshot['arcade_all_dates_group']=records(compare_artists(combine_credits(all_rows,'Arcade Fire',ARCADE[1:])))
    snapshot['arcade_all_dates_contributions']=records(credit_review(all_rows,'Arcade Fire',ARCADE[1:]))
    with duckdb.connect() as db:
        snapshot['nora_daily']=records(db.execute("SELECT playback_day_utc,count(*) prepared_rows,sum(play_count) plays,count(DISTINCT user_id) accounts FROM read_parquet(?) WHERE artist_key='Waxahatchee' AND playback_day_utc BETWEEN ? AND ? GROUP BY 1 ORDER BY 1",[str(source.rows_path),FIRST,LAST]).df())
        snapshot['nora_all_artist_period_accounts']=list(db.execute("SELECT count(DISTINCT user_id) FILTER(WHERE playback_day_utc BETWEEN DATE '2026-09-20' AND DATE '2026-10-04'),count(DISTINCT user_id) FILTER(WHERE playback_day_utc BETWEEN DATE '2026-10-05' AND DATE '2026-10-19') FROM read_parquet(?)",[str(source.rows_path)]).fetchone())
        snapshot['arcade_nearby_credits']=records(db.execute("WITH a AS(SELECT artist_key,count(DISTINCT user_id) accounts FROM read_parquet(?) WHERE playback_day_utc BETWEEN ? AND ? GROUP BY 1) SELECT * FROM a WHERE accounts BETWEEN 106 AND 110 ORDER BY accounts DESC,artist_key",[str(source.rows_path),FIRST,LAST]).df())
    snapshot['uncached_selected_load_and_evidence_seconds']=round(time.perf_counter()-start,3)
    snapshot['scope_limits']=['No hosted browser verification in this run.','No original-source verification; no market or campaign inference.','Elapsed time is local, not a hosted latency guarantee.']
    (ROOT/'evidence/final-code-results.json').write_text(json.dumps(snapshot,indent=2)+'\n')
    print(f"Collected current {source.version} case/coverage/record evidence in {snapshot['uncached_selected_load_and_evidence_seconds']}s")

if __name__=='__main__':collect()
