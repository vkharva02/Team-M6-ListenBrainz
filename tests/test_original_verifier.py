"""Synthetic verifier tests; none is a run against original publisher dump2731."""
from datetime import date, datetime, timezone
import hashlib
import json
from pathlib import Path
import sys

import duckdb
import pytest

from scripts.verify_original_data import (canonical_credit, credit_contributions,
    metrics, original_record, read_original, compare_prepared, track_result,
    missing_status, ORIGINAL_SHA256, compare_app_snapshot)

DAY=date(2026,10,18)


def fixture_file(tmp_path):
    stamp=int(datetime(2026,10,18,tzinfo=timezone.utc).timestamp())
    def event(a,u,t):return {'timestamp':stamp,'user_id':u,'track_metadata':{'artist_name':a,'track_name':t}}
    values=[event('Mitski',1,'A Pearl'),event('Mitski',1,'A Pearl'),event('Mitski',2,'A Pearl'),
            event('Mitski',3,'Track B'),event('Mitski',3,'Track C'),
            event('Lady Gaga &amp; Bruno Mars',4,'Duet'),event('Lady Gaga',4,'Solo'),
            event('Lady Gaga & Bruno Mars',5,'Duet')]
    path=tmp_path/'synthetic.listens';path.write_text('\n'.join(json.dumps(x) for x in values)+'\n')
    return path


def test_independent_canonical_credit_is_encoding_only():
    assert canonical_credit(' Mumford &amp; Sons ')=='Mumford & Sons'
    assert canonical_credit('\ufeffEric Clapton')=='Eric Clapton'
    assert canonical_credit('LiSA')!='LISA'  # no speculative case merge.
    assert canonical_credit('Name\u200dOther')=='Name\u200dOther'  # preserve meaningful joiners.


def test_original_recomputation_and_synthetic_status(tmp_path):
    path=fixture_file(tmp_path);digest=hashlib.sha256(path.read_bytes()).hexdigest()
    answer,counts=read_original(path,expected_sha256=digest,synthetic=True)
    assert answer['status']=='synthetic_fixture_only_NOT_R7' and not answer['is_R7_original_run']
    assert answer['source']['downloaded_on'] is None and not answer['download_provenance_complete']
    assert answer['input_totals']=={'original_lines':8,'accepted_events':8,'rejected_events':0,'rejection_reasons':{},'distinct_accounts':5}
    result=answer['results']['Mitski/default']
    assert [result['plays'],result['accounts'],result['single_song_accounts'],result['repeat_single_song_accounts']]==[5,3,2,1]
    assert result['repeat_cohort']==[[1,'A Pearl',2]]
    assert result['top_accounts']==[[1,2],[3,2],[2,1]]
    assert result['peak_day']==str(DAY) and result['peak_day_share']==1
    assert answer['results']['Lady Gaga/group/default']['accounts']==2
    assert answer['results']['Lady Gaga/group/default']['plays']==3
    assert path.read_bytes().startswith(b'{')  # source remains unchanged.


def test_wrong_file_course_sample_or_new_dump_is_refused(tmp_path):
    path=fixture_file(tmp_path)
    with pytest.raises(ValueError,match='Wrong source SHA256'):
        read_original(path)
    with pytest.raises(ValueError,match='explicitly synthetic'):
        read_original(path,expected_sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def test_invalid_records_and_named_publisher_hash(tmp_path):
    path=tmp_path/'invalid.listens';path.write_text('[]\n{"user_id":true}\n{invalid\n')
    report,_=read_original(path,expected_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),synthetic=True)
    assert report['input_totals']['accepted_events']==0 and report['input_totals']['rejected_events']==3
    assert len(ORIGINAL_SHA256)==64
    with pytest.raises(ValueError,match='invalid_timestamp'):
        original_record({'user_id':1,'timestamp':True})


def test_weighted_metrics_fixed_exclusion_daily_and_heavy_threshold():
    counts={(DAY,'A',u,'track'):13-u for u in range(1,13)}
    answer=metrics(counts,['A'],DAY,DAY)
    assert [answer['plays'],answer['accounts'],answer['top_account_plays'],answer['remaining_plays'],answer['remaining_accounts']]==[78,12,75,3,2]
    assert answer['daily']==[[str(DAY),78,12]]
    assert answer['sensitivity']==[[1,11,66],[3,9,45],[5,7,28],[10,2,3]]
    counts[(DAY,'A',1,'another')]=949
    assert metrics(counts,['A'],DAY,DAY)['heavy_account_days']==1


def test_added_credits_use_union_and_in_order_new_accounts():
    counts={(DAY,'A',1,'x'):2,(DAY,'A & B',1,'y'):3,(DAY,'A & B',2,'y'):1,
            (DAY,'A & C',2,'z'):2,(DAY,'A & C',3,'z'):1}
    rows=credit_contributions(counts,'A',['A & B','A & C'],DAY,DAY)
    assert [r['new_accounts'] for r in rows]==[1,1]
    assert rows[0]['top_account_share']==pytest.approx(3/4)
    assert metrics(counts,['A','A & B','A & C'],DAY,DAY)['accounts']==3
    tracks=track_result(counts,'A & B',1,DAY,DAY)
    assert tracks['plays']==3 and tracks['distribution']==[['y',3,1.0]]


def test_prepared_comparison_is_after_raw_and_detects_weight_changes(tmp_path):
    path=fixture_file(tmp_path);report,counts=read_original(path,expected_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),synthetic=True)
    folder=tmp_path/'prepared';(folder/'counts').mkdir(parents=True)
    with duckdb.connect() as db:
        db.execute('CREATE TABLE r(playback_day_utc DATE, artist_key VARCHAR,artist_label VARCHAR,user_id BIGINT,track_key VARCHAR,track_label VARCHAR,play_count BIGINT)')
        db.executemany('INSERT INTO r VALUES (?,?,?,?,?,?,?)',[(d,a,a,u,json.dumps([a,t],ensure_ascii=False,separators=(',',':')),t,n) for (d,a,u,t),n in counts.items()])
        db.execute('COPY r TO ? (FORMAT PARQUET)',[str(folder/'counts/part.parquet')])
    compare_prepared(report,counts,folder)
    assert report['comparison']['all_main_result_structures_equal']
    assert report['comparison']['weighted_row_mismatch_count']==0
    with duckdb.connect() as db:
        db.execute('CREATE TABLE r AS SELECT * FROM read_parquet(?)',[str(folder/'counts/part.parquet')])
        db.execute('UPDATE r SET play_count=play_count+1')
        db.execute('COPY r TO ? (FORMAT PARQUET)',[str(folder/'counts/part.parquet')])
    with pytest.raises(ValueError,match='original source and prepared values differ'):
        compare_prepared(report,counts,folder)


def test_module_has_no_app_import_and_missing_record_makes_no_claim(tmp_path):
    import ast
    module=Path(__file__).resolve().parents[1]/'scripts/verify_original_data.py'
    tree=ast.parse(module.read_text())
    for node in ast.walk(tree):
        if isinstance(node,ast.ImportFrom):assert not (node.module or '').startswith('src')
        if isinstance(node,ast.Import):assert not any(x.name.startswith('src') for x in node.names)
    status=missing_status(tmp_path/'status.json')
    assert status['status']=='blocked_missing_original_file'
    assert not status['is_R7_original_run'] and status['actual_original_file_check_output'] is None


def test_app_snapshot_is_read_after_independent_result_and_wrong_value_fails(tmp_path):
    path=fixture_file(tmp_path)
    report,_=read_original(path,expected_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),synthetic=True)
    snapshot=tmp_path/'app.json'
    payload={'prepared_version':'synthetic fixture only', 'checks':[{'label':'Mitski fixture accounts','result':'Mitski/default','field':'accounts','app_value':3}]}
    snapshot.write_text(json.dumps(payload));compare_app_snapshot(report,snapshot)
    assert report['app_comparison']['checks'][0]['independent_original']==3
    assert report['app_comparison']['all_listed_checks_passed']
    payload['checks'][0]['app_value']=4;snapshot.write_text(json.dumps(payload))
    with pytest.raises(ValueError,match='app snapshot value differs'):
        compare_app_snapshot(report,snapshot)
    payload['checks'][0].update(field='one_play_accounts',app_value=True)
    snapshot.write_text(json.dumps(payload))
    with pytest.raises(ValueError,match='app snapshot value differs'):
        compare_app_snapshot(report,snapshot)


@pytest.mark.parametrize('value',['&nbsp;','&#32;','&#x20;','&amp;nbsp;'])
def test_encoding_that_decodes_to_only_whitespace_is_rejected(value):
    with pytest.raises(ValueError,match='missing_name'):
        canonical_credit(value)


def test_prepared_inconsistent_track_key_is_refused_even_if_title_totals_match(tmp_path):
    path=fixture_file(tmp_path)
    report,counts=read_original(path,expected_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),synthetic=True)
    folder=tmp_path/'prepared';(folder/'counts').mkdir(parents=True)
    with duckdb.connect() as db:
        db.execute('CREATE TABLE r(playback_day_utc DATE,artist_key VARCHAR,artist_label VARCHAR,user_id BIGINT,track_key VARCHAR,track_label VARCHAR,play_count BIGINT)')
        values=[]
        for (d,a,u,t),n in counts.items():
            key=json.dumps([a,t],ensure_ascii=False,separators=(',',':'))
            if a=='Mitski' and u==1:
                values.extend([(d,a,a,u,key,t,1),(d,a,a,u,'bad-split-identity',t,n-1)])
            else:
                values.append((d,a,a,u,key,t,n))
        db.executemany('INSERT INTO r VALUES (?,?,?,?,?,?,?)',values)
        db.execute('COPY r TO ? (FORMAT PARQUET)',[str(folder/'counts/part.parquet')])
    with pytest.raises(ValueError,match='canonical identity'):
        compare_prepared(report,counts,folder)
