"""Evidence for Theo's case (Arcade Fire credit variants), part 4.
Run from the team repo root:  uv run python cases/check_theo_credits.py
Recomputes the live app's Credit groups numbers with DuckDB SQL (not the app's pandas code),
then checks who the extra plays come from, which dates they fall on, and what the app's
text-match suggestions would add for Arcade Fire and for Spoon."""
import sys; sys.path.insert(0, ".")
import duckdb, pandas as pd
from pathlib import Path
from src.explore import credit_candidates, combine_credits
from src.analysis import compare_artists
from src.load_data import resolve_source, load_startup, load_rows
from src.contracts import LoadRequest
from datetime import date
pd.set_option("display.width", 200)
ROWS = str(resolve_source("prepared/current").rows_path)
db = duckdb.connect()
EXACT = "Arcade Fire"
GROUP = ["Arcade Fire", "The Arcade Fire", "Arcade Fire, Owen Pallett", "Arcade Fire & Owen Pallett"]
WINDOWS = {"30 days": ("2026-09-20", "2026-10-19"), "all observed": ("2005-02-13", "2026-10-19")}

def sql(q, *p): return db.execute(q, list(p)).df()

def H(t): print("\n" + "=" * 6, t)

H("A. Exact credit vs reviewed group (SQL), compared with the app's own functions")
src = resolve_source("prepared/current"); meta = load_startup(src)
for name, (a, b) in WINDOWS.items():
    s = sql(f"""select sum(play_count) filter (where artist_key = ?) exact_plays,
                       count(distinct user_id) filter (where artist_key = ?) exact_accounts,
                       sum(play_count) group_plays, count(distinct user_id) group_accounts
                from read_parquet('{ROWS}') where artist_key in (select unnest(?))
                and playback_day_utc between ? and ?""", EXACT, EXACT, GROUP, a, b)
    rows = load_rows(src, LoadRequest(tuple(GROUP), date.fromisoformat(a), date.fromisoformat(b)))
    app = compare_artists(combine_credits(rows, EXACT, GROUP[1:])).iloc[0]
    print(name, "SQL:", s.iloc[0].astype(int).to_dict(),
          "| app group:", int(app.total_plays), "plays,", int(app.distinct_accounts), "accounts")

H("B. Each credit: plays, accounts, and accounts NOT already in the exact credit")
for name, (a, b) in WINDOWS.items():
    print(name); print(sql(f"""with r as (select * from read_parquet('{ROWS}')
            where artist_key in (select unnest(?)) and playback_day_utc between ? and ?),
          ex as (select distinct user_id from r where artist_key = ?)
          select artist_key, sum(play_count)::int plays, count(distinct user_id) accounts,
                 count(distinct user_id) filter (where user_id not in (select user_id from ex)) new_accounts
          from r group by 1 order by plays desc""", GROUP, a, b, EXACT).to_string(index=False))

H("C. 'The Arcade Fire', all observed dates: whose plays, and when were they played?")
print(sql(f"""select user_id, sum(play_count)::int plays, min(playback_day_utc) first_day,
              max(playback_day_utc) last_day, count(distinct playback_day_utc) n_days
       from read_parquet('{ROWS}') where artist_key = 'The Arcade Fire'
       group by 1 order by plays desc""").to_string(index=False))
print(sql(f"""select year(playback_day_utc) yr, sum(play_count)::int plays from read_parquet('{ROWS}')
       where artist_key = 'The Arcade Fire' group by 1 order by 1""").to_string(index=False))

H("D. Concentration: share of group plays from the top 10 accounts, exact vs group, all dates")
for keys, label in [([EXACT], "exact"), (GROUP, "group")]:
    t = sql(f"""select user_id, sum(play_count) p from read_parquet('{ROWS}')
           where artist_key in (select unnest(?)) group by 1 order by p desc, user_id""", keys)
    print(label, "plays", int(t.p.sum()), "accounts", len(t), "top-10 share", round(t.p.head(10).sum() / t.p.sum(), 3))

H("E. What the app suggests for Arcade Fire (blank search) and with search 'regine'")
print(credit_candidates(meta.artists, EXACT)[["artist_key", "total_plays"]].to_string(index=False))
reg = credit_candidates(meta.artists, EXACT, "regine")[["artist_key", "total_plays"]]
print(reg.head(5).to_string(index=False))
a, b = WINDOWS["30 days"]
print("if 'Regine Velasquez' were added, 30 days:", sql(f"""select sum(play_count)::int plays,
      count(distinct user_id) accounts from read_parquet('{ROWS}') where artist_key = 'Regine Velasquez'
      and playback_day_utc between ? and ?""", a, b).iloc[0].to_dict())

H("F. Same suggestion rule for another Merge artist, Spoon (blank search)")
sp = credit_candidates(meta.artists, "Spoon")[["artist_key", "total_plays"]]
print(len(sp), "suggested credits; first 12:"); print(sp.head(12).to_string(index=False))
