"""Standalone raw JSONL calculation. Standard library only; no app/prepared inputs.
Each accepted event is one play. Repeated submissions stay counted. Artist
identity is trimmed NFC text with HTML encoding/format-noise cleanup; exact
Taylor Swift/BTS only, no co-credits. Track text must be nonblank. Accounts are
positive int64 numeric IDs, not names. Dates are inclusive UTC playback dates.
"""
import argparse,collections,datetime,hashlib,html,json,unicodedata
from pathlib import Path
ARTISTS=('Taylor Swift','BTS')
NOISE=set('\u00ad\u200b\u200e\u202e\u2063\ufeff\U000e0020')

def text(value):
 if not isinstance(value,str) or not value.strip():raise ValueError('missing_name')
 return unicodedata.normalize('NFC',value.strip())
def credit(value):
 name=text(value)
 for i in range(5):
  new=html.unescape(name)
  if new==name:break
  name=new
 clean=''.join(c for c in name if c not in NOISE).strip()
 return text(clean or name)
def nonfinite(value):raise ValueError('malformed_json')
def calculate(source,first,last):
 users={a:collections.Counter() for a in ARTISTS};days={a:collections.Counter() for a in ARTISTS};account_days={a:collections.Counter() for a in ARTISTS}
 raw=accepted=0;global_first=global_last=None;rejects=collections.Counter();members=[]
 for file in sorted(source.rglob('*.listens')):
  h=hashlib.sha256();n=0
  with file.open('rb') as f:
   for line in f:
    h.update(line);raw+=1;n+=1
    try:
     try:e=json.loads(line,parse_constant=nonfinite)
     except (json.JSONDecodeError,UnicodeDecodeError):raise ValueError('malformed_json')
     if not isinstance(e,dict):raise ValueError('not_object')
     uid=e.get('user_id')
     if type(uid)!=int or not 0<uid<2**63:raise ValueError('invalid_user_id')
     timestamp=e.get('timestamp')
     if type(timestamp)!=int:raise ValueError('invalid_timestamp')
     try:day=datetime.datetime.fromtimestamp(timestamp,datetime.timezone.utc).date()
     except (ValueError,OverflowError,OSError):raise ValueError('invalid_timestamp')
     tm=e.get('track_metadata')
     if not isinstance(tm,dict):raise ValueError('missing_name')
     artist=credit(tm.get('artist_name'));text(tm.get('track_name'))
    except ValueError as error:rejects[str(error)]+=1;continue
    accepted+=1
    global_first=day if global_first is None else min(global_first,day)
    global_last=day if global_last is None else max(global_last,day)
    if artist in ARTISTS and first<=day<=last:
     users[artist][uid]+=1;days[artist][str(day)]+=1;account_days[artist][(uid,str(day))]+=1
    if raw%1000000==0:print(f'Raw scan: {raw:,} records',flush=True)
  members.append({'file':str(file.relative_to(source)),'raw_lines':n,'sha256':h.hexdigest()})
 assert members,'No original .listens members'
 results={}
 for artist in ARTISTS:
  ranked=sorted(users[artist].items(),key=lambda pair:(-pair[1],pair[0]));top=ranked[:10];plays=sum(users[artist].values());accounts=len(ranked);topplays=sum(v for _,v in top)
  peak=sorted(days[artist],key=lambda d:(-days[artist][d],d));peakday=peak[0] if peak else None
  heavy=[v for v in account_days[artist].values() if v>960]
  results[artist]={'total_plays':plays,'distinct_accounts':accounts,'top_account_plays':topplays,'top_account_count':len(top),'top_10_share':topplays/plays if plays else None,'equal_listening_top_10_share':len(top)/accounts if accounts else None,'original_plays_per_account':plays/accounts if accounts else None,'remaining_plays':plays-topplays,'remaining_accounts':accounts-len(top),'top_10_ranked_ids_plays':[[u,v] for u,v in top],'peak_day':peakday,'peak_day_plays':days[artist][peakday] if peak else 0,'peak_day_share':days[artist][peakday]/plays if peak else None,'observed_days':len(days[artist]),'heavy_account_days':len(heavy),'heavy_account_day_plays':sum(heavy),'plays_by_day':dict(sorted(days[artist].items()))}
 return {'method':'Independent raw JSONL; Python standard library only; no project functions, prepared files, or app answers read.','source':str(source.resolve()),'first_day':str(first),'last_day':str(last),'raw_events':raw,'accepted_events':accepted,'data_playback_bounds':[str(global_first),str(global_last)],'rejected_events':sum(rejects.values()),'rejection_reasons':dict(rejects),'members':members,'artists':results,'original_2731_R7_complete':False}
def main():
 p=argparse.ArgumentParser();p.add_argument('--source',type=Path,required=True);p.add_argument('--start',type=datetime.date.fromisoformat,required=True);p.add_argument('--end',type=datetime.date.fromisoformat,required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();assert a.start<=a.end
 result=calculate(a.source,a.start,a.end);a.output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='artists'},indent=2));print('ARTIST_TOTALS',json.dumps({k:[v['total_plays'],v['distinct_accounts']] for k,v in result['artists'].items()}))
if __name__=='__main__':main()
