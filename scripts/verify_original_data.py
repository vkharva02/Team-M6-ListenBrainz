"""R7: independently recalculate the final app's main results from original JSONL.

Normal command (the original publisher file is currently missing):
  uv run python -m scripts.verify_original_data --raw /path/to/listens/2026/10.listens \
      --downloaded-on YYYY-MM-DD --compare-prepared prepared/20261019-v2

This module imports NO application code. It reads original bytes and computes its
own values before optionally comparing to weighted prepared rows. The original
file's SHA256 must match the hash recorded for dump2731; a new dump/course sample
is refused. Unit tests exercise synthetic bytes explicitly and are NOT an R7 run.
The separate --audit-prepared command checks only the v1-to-v2 encoding change;
it never establishes that either prepared version equals the publisher file.
"""
import argparse
from collections import Counter, defaultdict
from datetime import date, datetime, timezone
import hashlib
import html
import json
from pathlib import Path
import sys
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
ORIGINAL_SHA256 = '6013599005137266cea9ddbfc92eb1d24106298c4a7744f1f695a983735a0085'
ORIGINAL_NAME = 'listenbrainz-listens-dump-2731-20261019-000003-incremental/listens/2026/10.listens'
FIRST, LAST = date(2026, 9, 20), date(2026, 10, 19)
ALL_FIRST = date(2005, 2, 13)
ARCADE = ['Arcade Fire', 'The Arcade Fire', 'Arcade Fire, Owen Pallett', 'Arcade Fire & Owen Pallett']
GAGA = ['Lady Gaga', 'Lady Gaga, Bruno Mars', 'Lady Gaga / Bradley Cooper',
        'Lady Gaga & Bruno Mars', 'Lady Gaga & Bradley Cooper', 'Lady Gaga, Bradley Cooper']
FOCUS = set(['Taylor Swift', 'BTS', 'Mitski', 'Waxahatchee', *ARCADE, *GAGA])
FORMAT_NOISE = set('\u00ad\u200b\u200e\u202e\u2063\ufeff\U000e0020')


def canonical_credit(value):
    """Independent implementation of the documented v2 artist-encoding rule."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError('missing_name')
    name = unicodedata.normalize('NFC', value.strip())
    for _ in range(5):
        decoded = html.unescape(name)
        if decoded == name:
            break
        name = decoded
    cleaned = ''.join(c for c in name if c not in FORMAT_NOISE).strip()
    result = unicodedata.normalize('NFC', (cleaned or name).strip())
    if not result:
        raise ValueError('missing_name')
    return result


def original_record(event):
    if not isinstance(event, dict):
        raise ValueError('not_object')
    uid, stamp = event.get('user_id'), event.get('timestamp')
    if type(uid) is not int or not 0 < uid <= 2**63-1:
        raise ValueError('invalid_user_id')
    if type(stamp) is not int:
        raise ValueError('invalid_timestamp')
    try:
        day = datetime.fromtimestamp(stamp, timezone.utc).date()
    except (ValueError, OverflowError, OSError):
        raise ValueError('invalid_timestamp')
    metadata = event.get('track_metadata')
    if not isinstance(metadata, dict):
        raise ValueError('missing_name')
    artist = canonical_credit(metadata.get('artist_name'))
    title = metadata.get('track_name')
    if not isinstance(title, str) or not title.strip():
        raise ValueError('missing_name')
    return day, artist, uid, unicodedata.normalize('NFC', title.strip())


def metrics(counts, credits, first=FIRST, last=LAST):
    """Compute own weighted counts, rankings and distributions without pandas/app."""
    credits = set(credits)
    selected = {key: n for key, n in counts.items() if key[1] in credits and first <= key[0] <= last}
    account = Counter(); tracks = defaultdict(Counter); daily = Counter(); daily_accounts = defaultdict(set)
    account_days = Counter()
    for (day, artist, uid, track), n in selected.items():
        account[uid] += n; tracks[uid][track] += n; daily[day] += n
        daily_accounts[day].add(uid); account_days[(day, uid)] += n
    ranking = sorted(account.items(), key=lambda pair: (-pair[1], pair[0]))
    top = ranking[:10]; top_ids = {uid for uid, _ in top}; plays = sum(account.values())
    singles = [uid for uid in ranking if len(tracks[uid[0]]) == 1]
    repeat = [[uid, next(iter(tracks[uid])), n] for uid, n in singles if n >= 2]
    peak_day = min(daily, key=lambda d: (-daily[d], d)) if daily else None
    daily_rows = []
    from datetime import timedelta
    for i in range((last-first).days + 1):
        day = first + timedelta(days=i)
        daily_rows.append([str(day), daily[day], len(daily_accounts[day])])
    return {'first_day_utc': str(first), 'last_day_utc': str(last), 'plays': plays,
            'accounts': len(account), 'top_account_plays': sum(n for _, n in top),
            'top_account_count': len(top), 'top_10_share': sum(n for _, n in top)/plays if plays else None,
            'top_accounts': [[uid, n] for uid, n in top],
            'remaining_plays': sum(n for uid, n in ranking if uid not in top_ids),
            'remaining_accounts': max(0, len(account)-10),
            'plays_per_account': plays/len(account) if account else None,
            'single_song_accounts': len(singles), 'one_play_accounts': sum(n == 1 for _, n in singles),
            'repeat_single_song_accounts': len(repeat), 'repeat_cohort': repeat,
            'single_song_share': len(singles)/len(account) if account else None,
            'repeat_single_song_share': len(repeat)/len(account) if account else None,
            'peak_day': str(peak_day) if peak_day else None,
            'peak_day_plays': daily[peak_day] if peak_day else 0,
            'peak_day_share': daily[peak_day]/plays if plays else None,
            'observed_days': len(daily), 'daily': daily_rows,
            'heavy_account_days': sum(n > 960 for n in account_days.values()),
            'heavy_account_day_plays': sum(n for n in account_days.values() if n > 960),
            'sensitivity': [[cut, max(0, len(account)-cut), sum(n for _, n in ranking[cut:])]
                            for cut in [1, 3, 5, 10]]}


def credit_contributions(counts, original, added, first=FIRST, last=LAST):
    seen = {uid for (day, artist, uid, title), n in counts.items() if artist == original and first <= day <= last}
    rows = []
    for credit in dict.fromkeys(added):
        if credit == original:
            continue
        selected = {key: n for key, n in counts.items() if key[1] == credit and first <= key[0] <= last}
        users = {key[2] for key in selected}; per_user = Counter()
        for (day, artist, uid, title), n in selected.items():
            per_user[uid] += n
        plays = sum(selected.values()); top = max(per_user.values(), default=0)
        rows.append({'credit': credit, 'plays': plays, 'accounts': len(users), 'new_accounts': len(users-seen),
                     'top_account_plays': top, 'top_account_share': top/plays if plays else None,
                     'first_playback_day': str(min(key[0] for key in selected)) if selected else None,
                     'last_playback_day': str(max(key[0] for key in selected)) if selected else None})
        seen.update(users)
    return rows


def track_result(counts, artist, uid, first=FIRST, last=LAST):
    tracks = Counter()
    for (day, credit, account, title), n in counts.items():
        if credit == artist and account == uid and first <= day <= last:
            tracks[title] += n
    total = sum(tracks.values())
    ordered = sorted(tracks.items(), key=lambda item: (-item[1], json.dumps([artist, item[0]], ensure_ascii=False, separators=(',', ':'))))
    return {'artist': artist, 'account_id': uid, 'plays': total, 'tracks': len(tracks),
            'distribution': [[title, n, n/total] for title, n in ordered]}


def all_results(counts):
    result = {artist+'/default': metrics(counts, [artist])
              for artist in ['Taylor Swift', 'BTS', 'Mitski', 'Waxahatchee', 'Arcade Fire', 'Lady Gaga']}
    result['BTS/Oct18-19'] = metrics(counts, ['BTS'], date(2026,10,18), LAST)
    result['Waxahatchee/period1'] = metrics(counts, ['Waxahatchee'], FIRST, date(2026,10,4))
    result['Waxahatchee/period2'] = metrics(counts, ['Waxahatchee'], date(2026,10,5), LAST)
    result['Waxahatchee/period2']['plays_difference_from_period1'] = result['Waxahatchee/period2']['plays']-result['Waxahatchee/period1']['plays']
    result['Waxahatchee/period2']['accounts_difference_from_period1'] = result['Waxahatchee/period2']['accounts']-result['Waxahatchee/period1']['accounts']
    result['Arcade Fire/group/default'] = metrics(counts, ARCADE)
    result['Arcade Fire/exact/all'] = metrics(counts, ['Arcade Fire'], ALL_FIRST, LAST)
    result['Arcade Fire/group/all'] = metrics(counts, ARCADE, ALL_FIRST, LAST)
    result['Lady Gaga/group/default'] = metrics(counts, GAGA)
    result['Arcade Fire/contributions/default'] = credit_contributions(counts, ARCADE[0], ARCADE[1:])
    result['Arcade Fire/contributions/all'] = credit_contributions(counts, ARCADE[0], ARCADE[1:], ALL_FIRST, LAST)
    result['Lady Gaga/contributions/default'] = credit_contributions(counts, GAGA[0], GAGA[1:])
    result['BTS/account139798/Oct18-19'] = track_result(counts, 'BTS', 139798, date(2026,10,18), LAST)
    result['Mitski/account15816'] = track_result(counts, 'Mitski', 15816)
    result['Mitski/account121130'] = track_result(counts, 'Mitski', 121130)
    return result


def read_original(path, *, expected_sha256=ORIGINAL_SHA256, synthetic=False, downloaded_on=None):
    """Stream source bytes; do not create an app-derived input or modify the file."""
    if not synthetic and expected_sha256 != ORIGINAL_SHA256:
        raise ValueError('An alternate source hash is permitted only for explicitly synthetic unit tests, never R7.')
    path = Path(path); before = path.stat(); digest = hashlib.sha256()
    counts = Counter(); total = accepted = 0; rejected = Counter(); all_users = set(); examples = defaultdict(list)
    for_raw = path.open('rb')
    with for_raw as source:
        for raw in source:
            digest.update(raw); total += 1
            try:
                event = json.loads(raw, parse_constant=lambda value: (_ for _ in ()).throw(ValueError('nonfinite_json')))
                day, artist, uid, title = original_record(event)
            except (ValueError, UnicodeError, TypeError) as error:
                rejected[str(error) if str(error) in {'not_object','missing_name','invalid_user_id','invalid_timestamp'} else 'malformed_json'] += 1
                continue
            accepted += 1; all_users.add(uid)
            if artist in FOCUS and day <= LAST and (artist in ARCADE or day >= FIRST):
                counts[(day, artist, uid, title)] += 1
                if artist in {'Taylor Swift','BTS'} and len(examples[artist]) < 3:
                    examples[artist].append({'playback_day_utc': str(day), 'artist_credit': artist, 'account_id': uid,
                                             'track_title': title, 'unit': 'one original submitted listen; repeats retained'})
    actual_hash = digest.hexdigest()
    if actual_hash != expected_sha256:
        raise ValueError(f'Wrong source SHA256: {actual_hash}; expected {expected_sha256}. New dumps and course samples cannot verify this app.')
    after = path.stat()
    if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
        raise ValueError('Original file changed during verification')
    return {'checked_at_utc': datetime.now(timezone.utc).isoformat(),
            'status': 'synthetic_fixture_only_NOT_R7' if synthetic else 'original_file_recomputed',
            'is_R7_original_run': not synthetic, 'download_provenance_complete': downloaded_on is not None,
            'source': {'file_name': path.name, 'expected_dump_member': ORIGINAL_NAME, 'size_bytes': before.st_size,
                       'sha256': actual_hash, 'sha256_matches_expected': True,
                       'downloaded_on': downloaded_on, 'download_date_note': None if downloaded_on else 'Unknown; the verification date is not the download date.'},
            'input_totals': {'original_lines': total, 'accepted_events': accepted, 'rejected_events': sum(rejected.values()),
                             'rejection_reasons': dict(rejected), 'distinct_accounts': len(all_users)},
            'opening_record_examples': dict(examples), 'results': all_results(counts),
            'comparison': None}, counts


def compare_prepared(report, original_counts, prepared):
    """Only after raw recomputation, inspect prepared rows for matching selections."""
    import duckdb
    prepared = Path(prepared)
    with duckdb.connect() as db:
        rows = db.execute('SELECT playback_day_utc,artist_key,artist_label,user_id,track_key,track_label,play_count FROM read_parquet(?) WHERE artist_key IN (SELECT unnest(?)) AND playback_day_utc<=? AND (artist_key IN (SELECT unnest(?)) OR playback_day_utc>=?)', [str(prepared/'counts/*.parquet'), sorted(FOCUS), LAST, ARCADE, FIRST]).fetchall()
    counts = Counter()
    for day, artist, artist_label, uid, track_key, title, n in rows:
        if type(uid) is not int or uid <= 0 or type(n) is not int or n <= 0:
            raise ValueError('Prepared row contains invalid account identity or nonpositive play weight')
        canonical_key = json.dumps([artist,title],ensure_ascii=False,separators=(',',':'))
        if artist_label != artist or track_key != canonical_key:
            raise ValueError('Prepared artist label or track key differs from original-derived canonical identity')
        counts[(day, artist, uid, title)] += n
    mismatches = [{'key': [str(key[0]),*key[1:]], 'original': original_counts[key], 'prepared': counts[key]}
                  for key in set(original_counts)|set(counts) if original_counts[key] != counts[key]]
    prepared_result = all_results(counts)
    report['comparison'] = {'prepared_version': prepared.name, 'selected_weighted_rows_compared': len(set(original_counts)|set(counts)),
                            'weighted_row_mismatch_count': len(mismatches), 'first_mismatches': mismatches[:20],
                            'all_main_result_structures_equal': prepared_result == report['results'],
                            'note': 'Prepared comparison is performed after original-file computation; app calculation code is never imported.'}
    if mismatches or prepared_result != report['results']:
        raise ValueError('The original source and prepared values differ; do not claim verification passed.')


def compare_app_snapshot(report, snapshot_path):
    """Compare independently computed values with an app snapshot read afterwards.

    Snapshot schema: {"checks": [{"label": "...", "result": "Mitski/default",
    "field": "accounts", "app_value": 195}, ...]}. Each field names one complete
    value (a scalar or full list/dictionary), not a copied expected raw answer.
    The snapshot's producer must record its code/data version and actual app run.
    """
    import math
    snapshot = json.loads(Path(snapshot_path).read_text())
    checks = snapshot.get('checks', [])
    if not checks:
        raise ValueError('App snapshot must contain a nonempty checks list')
    def equal(a, b):
        if isinstance(a, bool) or isinstance(b, bool):
            return type(a) is type(b) and a == b
        if isinstance(a, dict) and isinstance(b, dict):
            return set(a) == set(b) and all(equal(a[k], b[k]) for k in a)
        if isinstance(a, list) and isinstance(b, list):
            return len(a) == len(b) and all(equal(x,y) for x,y in zip(a,b))
        if isinstance(a, (int,float)) and not isinstance(a,bool) and isinstance(b,(int,float)) and not isinstance(b,bool):
            return math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12)
        return a == b
    comparisons=[]
    for item in checks:
        if not isinstance(item,dict) or not {'result','field','app_value'}.issubset(item):
            raise ValueError('Each app snapshot check needs result, field and app_value')
        name, field = item['result'], item['field']
        if name not in report['results']:
            raise ValueError(f'Unknown independent result: {name}')
        if field in (None, ''):
            original = report['results'][name]
        elif isinstance(report['results'][name], dict) and field in report['results'][name]:
            original = report['results'][name][field]
        else:
            raise ValueError(f'Unknown independent-result field: {name} / {field}')
        app_value = item['app_value']
        comparisons.append({'label':item.get('label',name+'/'+field), 'result':name, 'field':field,
                            'independent_original':original, 'app':app_value, 'passed':equal(original,app_value)})
    report['app_comparison']={'snapshot_file':str(snapshot_path),
        'snapshot_metadata':{k:v for k,v in snapshot.items() if k != 'checks'},
        'checks':comparisons, 'all_listed_checks_passed':all(item['passed'] for item in comparisons),
        'scope':'Only the listed checks are compared; coverage of the final main-results list must be reviewed. App values are read after original-file computation.'}
    if not report['app_comparison']['all_listed_checks_passed']:
        raise ValueError('At least one app snapshot value differs from original-source recomputation')


def audit_prepared_versions(output):
    """Encoding-only bridge, not original-source verification; full weighted rows."""
    import duckdb
    import pyarrow as pa
    v1, v2 = ROOT/'prepared/20261019-v1', ROOT/'prepared/20261019-v2'
    with duckdb.connect() as db:
        db.execute("SET memory_limit='1GB'"); db.execute('SET threads=2')
        db.read_parquet(str(v1/'counts/*.parquet')).create_view('before')
        db.read_parquet(str(v2/'counts/*.parquet')).create_view('after')
        keys = [row[0] for row in db.execute('SELECT DISTINCT artist_key FROM before').fetchall()]
        db.register('credit_mapping', pa.table({'original': keys, 'canonical': [canonical_credit(key) for key in keys]}))
        db.execute('CREATE TEMP TABLE transformed AS SELECT playback_day_utc,canonical AS artist_key,canonical AS artist_label,user_id,to_json([canonical,track_label])::VARCHAR AS track_key,track_label,sum(play_count)::BIGINT AS play_count FROM before JOIN credit_mapping ON artist_key=original GROUP BY ALL')
        mismatch = db.execute('SELECT count(*) FROM ((SELECT * FROM transformed EXCEPT ALL SELECT playback_day_utc,artist_key,artist_label,user_id,track_key,track_label,play_count FROM after) UNION ALL (SELECT playback_day_utc,artist_key,artist_label,user_id,track_key,track_label,play_count FROM after EXCEPT ALL SELECT * FROM transformed))').fetchone()[0]
        if mismatch:
            raise ValueError(f'{mismatch} weighted rows differ after independent encoding normalization')
        totals = {}
        for view in ['before','after']:
            totals[view] = list(db.execute(f'SELECT count(*),sum(play_count),count(DISTINCT user_id) FROM {view}').fetchone())
        affected = db.execute('SELECT original,canonical,sum(play_count),count(DISTINCT user_id) FROM before JOIN credit_mapping ON artist_key=original WHERE original<>canonical AND canonical IN (SELECT unnest(?)) AND playback_day_utc BETWEEN ? AND ? GROUP BY original,canonical ORDER BY original', [GAGA, FIRST, LAST]).fetchall()
        gaga = {}
        for view in ['before','after']:
            gaga[view] = list(db.execute(f'SELECT sum(play_count),count(DISTINCT user_id) FROM {view} WHERE artist_key IN (SELECT unnest(?)) AND playback_day_utc BETWEEN ? AND ?', [GAGA,FIRST,LAST]).fetchone())
    result = {'checked_at_utc': datetime.now(timezone.utc).isoformat(), 'status': 'prepared_encoding_bridge_verified_NOT_R7',
              'is_R7_original_run': False, 'method': 'Independent standard-library HTML/Unicode normalization then DuckDB full two-way weighted-row EXCEPT ALL. No app modules imported.',
              'compared_versions': [v1.name,v2.name], 'weighted_row_mismatch_count': mismatch,
              'totals_columns': ['weighted_rows','summed_plays','distinct_accounts'], 'totals': totals,
              'gaga_six_credit_group': gaga, 'gaga_added_source_labels': [{'original': a,'canonical':b,'plays':int(n),'accounts':int(u)} for a,b,n,u in affected],
              'source_sha256_recorded_in_manifest_but_not_checked_against_missing_raw': ORIGINAL_SHA256,
              'limits': 'This checks only the encoding correction from prepared v1 to v2. Both remain derived inputs until the original publisher file is supplied.'}
    Path(output).write_text(json.dumps(result,indent=2)+'\n')
    return result


def missing_status(output):
    result = {'checked_at_utc': datetime.now(timezone.utc).isoformat(), 'status': 'blocked_missing_original_file',
              'is_R7_original_run': False, 'required_original_member': ORIGINAL_NAME, 'expected_sha256': ORIGINAL_SHA256,
              'download_date': None, 'raw_source_size_bytes': None, 'actual_original_file_check_output': None,
              'where_to_get': 'A saved unchanged copy of publisher dump2731 (2026-10-19), extracted to listens/2026/10.listens; ask the original downloader/team backup. The course downloader chooses newest available dump, which would not verify this app.',
              'command_when_recovered': 'uv run python -m scripts.verify_original_data --raw /path/to/listens/2026/10.listens --downloaded-on YYYY-MM-DD --compare-prepared prepared/20261019-v2 --compare-app evidence/app-result-snapshot.json',
              'collect_app_values_first': 'uv run python -m scripts.collect_app_comparison',
              'implemented': 'Independent streaming verifier plus tests. Synthetic fixture tests and prepared-data bridge audits do not satisfy R7.',
              'needed_from_team': 'Original file/archive path or link, and an honest record of its download date (if recoverable). Do not invent a date.'}
    Path(output).write_text(json.dumps(result,indent=2)+'\n'); return result


def main():
    parser = argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--raw',type=Path,help='Unchanged extracted original JSONL .listens file; hash must match dump2731.')
    group.add_argument('--audit-prepared',action='store_true',help='Only audit v1->v2 encoding migration; NOT R7.')
    group.add_argument('--record-missing',action='store_true',help='Record missing original source honestly; does not run verification.')
    parser.add_argument('--downloaded-on',type=date.fromisoformat,help='Actual download date, not today unless downloaded today.')
    parser.add_argument('--compare-prepared',type=Path,help='Optional prepared version directory, compared only after raw computation.')
    parser.add_argument('--compare-app',type=Path,help='JSON snapshot with checks [{result,field,app_value}], read only after original recomputation.')
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    output=args.output or ROOT/'evidence'/('data-version-change.json' if args.audit_prepared else 'source-data-status.json' if args.record_missing else 'original-data-checks.json')
    output.parent.mkdir(parents=True,exist_ok=True)
    try:
        if args.record_missing:
            report=missing_status(output); print('BLOCKED: original publisher dump2731 is missing. R7 has not been executed.'); return 0
        if args.audit_prepared:
            report=audit_prepared_versions(output)
            print(f"Prepared encoding bridge: {report['weighted_row_mismatch_count']} mismatched rows. NOT original-source verification / NOT R7."); return 0
        report, counts=read_original(args.raw,downloaded_on=str(args.downloaded_on) if args.downloaded_on else None)
        if args.compare_prepared:
            compare_prepared(report,counts,args.compare_prepared)
        if args.compare_app:
            compare_app_snapshot(report,args.compare_app)
        output.write_text(json.dumps(report,indent=2)+'\n')
        print(f"Original file SHA256 matched; {report['input_totals']['accepted_events']:,} accepted submitted listens; {len(report['results'])} main-result structures computed independently.")
        if not report['download_provenance_complete']:
            print('Download date unknown: provenance remains incomplete; do not substitute verification date.')
        print(output);return 0
    except (OSError,ValueError) as error:
        print(f'NOT VERIFIED: {error}',file=sys.stderr);return 2

if __name__ == '__main__':
    raise SystemExit(main())
