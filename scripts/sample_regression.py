"""Turn the independent CSV sample into raw-format events for regression only."""
import csv
import json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from src.prepare_data import prepare
from src.load_data import resolve_source,load_rows
from src.contracts import LoadRequest
from datetime import date

def run(csv_path,raw_path,output):
    raw_path=Path(raw_path); raw_path.mkdir(parents=True,exist_ok=True)
    with open(csv_path,newline='') as source,(raw_path/'sample.listens').open('w') as dest:
        for row in csv.DictReader(source):
            dest.write(json.dumps(dict(user_id=int(row['user_id']),user_name=row['user_name'],timestamp=int(row['timestamp']),track_metadata=dict(artist_name=row['artist_name'],track_name=row['track_name'])),ensure_ascii=False)+'\n')
    m=prepare(raw_path,output)
    assert m['accepted_events']==21276
    source=resolve_source(output)
    bts=load_rows(source,LoadRequest(('BTS',),date(2026,9,3),date(2026,9,3)))
    assert int(bts[(bts.user_id==171560)&(bts.track_label=='Come Over')].play_count.sum())==9
    history=load_rows(source,LoadRequest(('Trevor Sewell & Janis Ian',),date(2022,12,8),date(2022,12,8)))
    assert history.play_count.sum()>0
    submission=load_rows(source,LoadRequest(('Trevor Sewell & Janis Ian',),date(2026,9,3),date(2026,9,3)))
    assert submission.empty
    print(json.dumps({'accepted_plays':m['accepted_events'],'grouped_rows':m['grouped_rows'],'BTS_Come_Over_account_171560_plays':9,'historical_plays':int(history.play_count.sum()),'submission_day_plays':0},indent=2))

if __name__=='__main__': run(*sys.argv[1:])
