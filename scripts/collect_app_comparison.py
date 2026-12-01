"""Collect actual current-app values for later comparison with original source.

Run: uv run python -m scripts.collect_app_comparison
This producer intentionally imports the app. It is NOT independent verification;
verify_original_data reads its JSON only after recomputing from original bytes.
"""
from datetime import date, datetime, timezone
import hashlib
import json
import math
from pathlib import Path
import subprocess

import pandas as pd
from src.analysis import compare_artists, listener_detail, remaining_activity
from src.contracts import LoadRequest
from src.explore import (account_profiles, credit_review, daily_activity,
                         exclusion_sensitivity, observation_summary,
                         period_comparison, repeated_single_song,
                         single_song_summary, track_distribution, combine_credits)
from src.load_data import resolve_source, load_rows

ROOT=Path(__file__).resolve().parents[1]
FIRST,LAST,ALL_FIRST=date(2026,9,20),date(2026,10,19),date(2005,2,13)
ARCADE=['Arcade Fire','The Arcade Fire','Arcade Fire, Owen Pallett','Arcade Fire & Owen Pallett']
GAGA=['Lady Gaga','Lady Gaga, Bruno Mars','Lady Gaga / Bradley Cooper','Lady Gaga & Bruno Mars','Lady Gaga & Bradley Cooper','Lady Gaga, Bradley Cooper']
FOCUS=['Taylor Swift','BTS','Mitski','Waxahatchee',*ARCADE,*GAGA]


def scalar(value):
    if value is None or value is pd.NA or value is pd.NaT:return None
    if isinstance(value,(date,datetime)):return value.isoformat()
    if hasattr(value,'item'):return scalar(value.item())
    if isinstance(value,float) and not math.isfinite(value):return None
    return value


def app_exact_metrics(rows,artist,first,last):
    selected=rows[(rows.artist_key==artist)&(rows.playback_day_utc>=first)&(rows.playback_day_utc<=last)]
    comparison=compare_artists(selected)
    result={'first_day_utc':str(first),'last_day_utc':str(last)}
    if comparison.empty:
        result.update(plays=0,accounts=0,top_account_plays=0,top_account_count=0,top_10_share=None,
                      remaining_plays=0,remaining_accounts=0,plays_per_account=None,top_accounts=[])
    else:
        row=comparison.iloc[0];remaining=remaining_activity(selected).iloc[0]
        result.update(plays=int(row.total_plays),accounts=int(row.distinct_accounts),
                      top_account_plays=int(row.top_account_plays),top_account_count=int(row.top_account_count),
                      top_10_share=float(row.top_10_share),remaining_plays=int(remaining.remaining_plays),
                      remaining_accounts=int(remaining.remaining_accounts),plays_per_account=float(row.total_plays/row.distinct_accounts),
                      top_accounts=[[int(r.user_id),int(r.plays)] for r in listener_detail(selected,artist).itertuples()])
    summary=single_song_summary(selected,[artist]).iloc[0]
    for field in ['single_song_accounts','one_play_accounts','repeat_single_song_accounts','single_song_share','repeat_single_song_share']:
        result[field]=scalar(summary[field])
    result['repeat_cohort']=[[int(r.user_id),r.most_played_track_label,int(r.plays)] for r in repeated_single_song(selected,artist).itertuples()]
    result['daily']=[[str(r.playback_day_utc),int(r.plays),int(r.accounts)] for r in daily_activity(selected,artist,first,last).itertuples()]
    cover=observation_summary(selected,[artist]).iloc[0]
    for field in ['peak_day','peak_day_plays','peak_day_share','observed_days','heavy_account_days','heavy_account_day_plays']:
        result[field]=scalar(cover[field])
    result['sensitivity']=[[int(r.cutoff),int(r.remaining_accounts),int(r.remaining_plays)] for r in exclusion_sensitivity(selected,artist).itertuples()]
    return result


def app_group_metrics(rows,credits,first,last):
    selected=rows[(rows.playback_day_utc>=first)&(rows.playback_day_utc<=last)]
    group=combine_credits(selected,credits[0],credits[1:]);result=compare_artists(group)
    if result.empty:return {'plays':0,'accounts':0}
    cover=observation_summary(group,[credits[0]]).iloc[0]
    return {'plays':int(result.iloc[0].total_plays),'accounts':int(result.iloc[0].distinct_accounts),
            **{field:scalar(cover[field]) for field in ['peak_day','peak_day_plays','peak_day_share','observed_days','heavy_account_days','heavy_account_day_plays']}}


def app_credit_review(rows,credits,first,last):
    selected=rows[(rows.playback_day_utc>=first)&(rows.playback_day_utc<=last)]
    answer=credit_review(selected,credits[0],credits[1:])
    return [{key:scalar(value) for key,value in row.items()} for row in answer.to_dict('records')]


def app_track_result(rows,artist,uid,first,last):
    selected=rows[(rows.playback_day_utc>=first)&(rows.playback_day_utc<=last)]
    tracks=track_distribution(selected,artist,uid)
    return {'artist':artist,'account_id':uid,'plays':int(tracks.play_count.sum()),'tracks':len(tracks),
            'distribution':[[r.track_label,int(r.play_count),float(r.share)] for r in tracks.itertuples()]}


def collect():
    source=resolve_source(ROOT/'prepared/current')
    rows=load_rows(source,LoadRequest(tuple(dict.fromkeys(FOCUS)),FIRST,LAST))
    historical=load_rows(source,LoadRequest(tuple(ARCADE),ALL_FIRST,LAST))
    results={artist+'/default':app_exact_metrics(rows,artist,FIRST,LAST)
             for artist in ['Taylor Swift','BTS','Mitski','Waxahatchee','Arcade Fire','Lady Gaga']}
    results['BTS/Oct18-19']=app_exact_metrics(rows,'BTS',date(2026,10,18),LAST)
    results['Waxahatchee/period1']=app_exact_metrics(rows,'Waxahatchee',FIRST,date(2026,10,4))
    results['Waxahatchee/period2']=app_exact_metrics(rows,'Waxahatchee',date(2026,10,5),LAST)
    first=rows[rows.playback_day_utc<=date(2026,10,4)];second=rows[rows.playback_day_utc>=date(2026,10,5)]
    periods=period_comparison(first,second,['Waxahatchee'],(FIRST,date(2026,10,4)),(date(2026,10,5),LAST)).iloc[0]
    results['Waxahatchee/period2']['plays_difference_from_period1']=int(periods.plays_difference)
    results['Waxahatchee/period2']['accounts_difference_from_period1']=int(periods.accounts_difference)
    results['Arcade Fire/group/default']=app_group_metrics(rows,ARCADE,FIRST,LAST)
    # The all-date case uses only exact counts/ranking plus coverage, not a single-song decision.
    results['Arcade Fire/exact/all']=app_exact_metrics(historical,'Arcade Fire',ALL_FIRST,LAST)
    results['Arcade Fire/group/all']=app_group_metrics(historical,ARCADE,ALL_FIRST,LAST)
    results['Lady Gaga/group/default']=app_group_metrics(rows,GAGA,FIRST,LAST)
    results['Arcade Fire/contributions/default']=app_credit_review(rows,ARCADE,FIRST,LAST)
    results['Arcade Fire/contributions/all']=app_credit_review(historical,ARCADE,ALL_FIRST,LAST)
    results['Lady Gaga/contributions/default']=app_credit_review(rows,GAGA,FIRST,LAST)
    results['BTS/account139798/Oct18-19']=app_track_result(rows,'BTS',139798,date(2026,10,18),LAST)
    results['Mitski/account15816']=app_track_result(rows,'Mitski',15816,FIRST,LAST)
    results['Mitski/account121130']=app_track_result(rows,'Mitski',121130,FIRST,LAST)
    checks=[]
    for name,value in results.items():
        if isinstance(value,dict):
            checks.extend({'label':name+'/'+field,'result':name,'field':field,'app_value':answer} for field,answer in value.items())
        else:
            checks.append({'label':name,'result':name,'field':'','app_value':value})
    try:commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
    except subprocess.SubprocessError:commit=None
    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((ROOT/'src').glob('*.py'))}
    return {'checked_at_utc':datetime.now(timezone.utc).isoformat(),'producer_scope':'Actual app functions over committed runtime data. This is an app snapshot, NOT original-source verification. Read by verifier only after raw computation.',
            'prepared_version':source.version,'source_commit':commit,'app_source_sha256':hashes,
            'credit_order':{'Arcade Fire':ARCADE,'Lady Gaga':GAGA},'result_structure_count':len(results),
            'checks':checks,'uncompared_independent_fields':'Only fields listed in checks are app values; raw verifier may calculate extra descriptive fields not shown by a given group screen.'}


if __name__=='__main__':
    answer=collect();path=ROOT/'evidence/app-result-snapshot.json'
    path.write_text(json.dumps(answer,indent=2,allow_nan=False)+'\n')
    print(f"Collected {len(answer['checks'])} app values across {answer['result_structure_count']} selection/result structures; NOT R7 until compared with original source. {path}")
