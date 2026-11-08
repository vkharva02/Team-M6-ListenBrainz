# ListenBrainz audience analysis: validation working draft

**Not ready to submit:** member cases, their live screenshots, team review
and final PDF export remain pending. Local checks below are labelled as local.

This app supports an independent label's catalog analyst preparing a campaign
discussion: investigate broad observed reach, dependence on heavy accounts, or
repeated single-track listening? Wrong readings could misdirect limited campaign
resources. Data covers one incremental ListenBrainz submission dump, not the whole
market: 3,982,075 accepted listens and 24,168 accounts, stored as weighted rows.
Public app: [team-m6-listenbrainz.streamlit.app](https://team-m6-listenbrainz.streamlit.app/).

## 1. Design

The target user and meeting context come from the team's vision, not interviews
with actual Merge Records staff. Employee workflow claims remain hypotheses for
the team to assess in its cases.

Spotify's [Audience segments](https://support.spotify.com/us/artists/article/audience-segments-on-spotify/)
documentation distinguishes engagement levels and provides audience and stream
shares. This supports investigating concentration and catalog engagement. Our
accounts and track patterns are different measures; we cannot recreate Spotify's
intentional-listening segments from this dataset.

ListenBrainz's [Data Dumps](https://listenbrainz.readthedocs.io/en/latest/users/listenbrainz-dumps.html)
documentation explains that incremental exports follow submission time. One
incremental dump cannot establish a complete historical playback series. We show
submission dates separately and mark daily/period coverage unknown. These sources
support design choices; each member's case still needs two sources about its context.

| Feature | Why it serves the decision | Limits |
|---|---|---|
| Plays/accounts/concentration with supporting counts | Distinguish activity from reach and expose the share's numerator. | Account is not a verified person; concentration does not prove manipulation. |
| Remaining listeners and sensitivity | Investigate dependence on heavy accounts and inspect retained activity. | Removal is a sensitivity check, not proof those listeners are invalid. |
| Reviewed credit groups beside exact results | Inspect fragmented credit strings without adding duplicate account counts. | Name similarity is not identity; no silent global merge. |
| Periods and daily activity | Keep date patterns and comparison evidence visible. | Unknown coverage prevents growth or causal interpretations. |
| Account track breakdown | Reveal the distribution behind one top-track headline. | Client-supplied titles are not verified recordings. |
| Whole-audience single-song summary/cohort | Avoid generalizing from only the ten heaviest accounts; inspect supporting rows. | Observed patterns do not establish taste or contactability. |
| Bounded search and provenance-aware exports | Keep 226,711 credit strings usable and selections reproducible. | Oversized requests are refused rather than silently sampled. |

Alternatives: platform reports provide platform-specific audiences; SQL/spreadsheets
offer flexible checks but require repeated manual work. This app supports transparent
exploration alongside them. We deliberately omit campaign-return forecasts, bot
classification, contact lists, automatic artist merging and market-growth estimates:
these data do not establish those answers. No user input persists on the host.

**Pending:** public-interface screenshots, team confirmation of user needs and
interpretations, deployed performance evidence.

## 2. Cases

**Pending: every member claims a distinct person AND decision and authors a case.**
Use the Module 11 template. Possible feature-based cases to discuss, not assigned
personas or final judgments:

- Heavy-account dependence: Taylor Swift, September 20-October 19, 2026.
- Small audience and cutoff sensitivity: Waxahatchee, same dates.
- Fragmented credits: exact Arcade Fire versus four reviewed credit strings.
- Unknown coverage and misleading spikes: BTS daily/period observations.
- Catalog exploration: Mitski's whole audience versus an original top account.

Each finished case needs the person/decision, at least two freely accessible sources
about their situation and alternatives, public app link, selections, readable LIVE
screenshots, and interpretation of the measure, exclusions, outside factors and
possible misreadings. Conclude whether they are better off than with alternatives
and what they must not use the app for. The member owns that judgment. Substantiate
the positive verdict or include a generalizable change request. Cover difficult
cases in the team set. Each member separately submits their own case PDF.

Section 3's local checks are not substitutes for cases or public-app screenshots.

## 3. Numbers

Dates are inclusive UTC playback dates. One row is a weighted count for day / exact
artist credit / account / track, not necessarily one play. Sum `play_count`; retain repeats.

| Measure | Definition and correctness check |
|---|---|
| Plays | Sum positive `play_count` after artist/date filters; compare with independent SQL. |
| Accounts | Unique positive `user_id`; credit groups use a union, not summed per-credit counts. |
| Original concentration | Up to ten accounts ranked by plays descending, numeric ID ascending; their plays divided by all original plays. Empty: N/A. |
| Remaining | Remove the original ten once per artist/selection. Removed plus retained counts reconcile. |
| Track breadth/share | Unique track keys per account/artist; top-track plays divided by that account's artist plays. Track ties use ascending key. |
| Single-song | Exactly one distinct observed track; partition into one play versus at least two. Denominator: all original accounts. |
| Daily | Sum plays and count accounts per day. Plays reconcile; daily accounts do not sum to period-unique accounts. |
| Period comparison | Period 2 minus period 1. Percent change divides by period 1; undefined for zero. Show inclusive interval lengths. |
| Sensitivity | Repeat original rank/remove at 1, 3, 5 and 10, capped at available accounts. |

Run `uv run python -m scripts.validate_mvp`. It queries Parquet independently with
DuckDB SQL and compares against the app's pandas functions. A mismatch stops the
script. See [number-checks.json](evidence/number-checks.json). For `20261019-v1`:

| Selection | Independently confirmed local result |
|---|---|
| Taylor Swift, Sep 20-Oct 19 | 3,397 plays; 570 accounts; original ten contribute 1,557 plays (45.8%); retained: 1,840 plays, 560 accounts. |
| Arcade Fire, Sep 20-Oct 19, four recorded strings | Union: 243 plays and 110 accounts; exact-credit result stays separate. |
| Waxahatchee, Sep 20-Oct 19 | 23 plays, 14 accounts; retained accounts at cutoffs 1/3/5/10: 13/11/9/4. |
| Waxahatchee, Sep 20-Oct 4 versus Oct 5-19 | 0 versus 23 plays; 0 versus 14 accounts. Undefined percent change. |
| BTS, Sep 20-Oct 19 | Daily plays sum to 177,913; Oct 18-19 contributes 172,979. Coverage comparability is unknown. |
| BTS account 139798, Oct 18-19 | 37 tracks, 6,056 plays; top track contributes 736 (12.2%). |
| Mitski, Sep 20-Oct 19 | 517 plays, 195 accounts; 140 single-song accounts = 119 one-play + 21 repeat. Complete repeat cohort IDs/counts match SQL. |

No discrepancies appeared in these local checks. After deployment, repeat the
selections at the public URL and capture live results. Confirm hosted data matches
the README disclosure.

## 4. Tests

The professor build had 22 tests; shared search work brought it to 23. This MVP adds
`tests/test_explore.py`, a workspace workflow in `tests/test_dashboard.py`, and three
existing Vishnu gap tests copied into `tests/test_vishnu_gaps.py`. Run
`uv run pytest -q` for current count/result.

Checks cover preparation reconciliation/publication; input validation; inclusive
dates; bounded loading; weighted metrics; numeric tie breaking; empty/small audiences;
fixed original exclusion; retained-account reconciliation; cross-day tracks;
single-song partitions and complete cohorts; track shares; daily totals and
coverage labels; zero-baseline comparisons; credit unions; input immutability;
search, selection retention and workspace interactions.

Expected values come from hand-worked examples, not current app outputs. Example:
12 accounts contributing 12 through 1 plays total 78; original top ten contribute
75, leaving accounts 11/12 with 3 plays. A separate real-data test reconciles each
artist's index with direct SQL. Independent metric checks run separately.

These checks target plausible decision errors: counting rows instead of plays,
double-counting credit-group accounts, reranking exclusion, extrapolating from top
accounts, and division by zero. Streamlit headless tests do not guarantee browser
rendering or public access. Record real-browser checks, deployed incognito access,
local/live agreement, download inspection and deployed performance evidence.

Local verification on November 6, 2026: `uv run pytest -q` passed **37 tests**;
`uv run python -m scripts.validate_mvp` passed **15 independent checks**. A temporary
headless Chrome session rendered all seven workspaces, original detail and the
track selector with no runtime exceptions. Its downloaded Mitski repeat cohort
contained all 21 expected rows with the selected dates and version. See
[browser-checks.json](evidence/browser-checks.json). The landing layout was also
inspected at 390 pixels wide with no page-level horizontal overflow. Additional
real-data Streamlit walkthroughs confirmed Taylor Swift's final retained-account
page, Arcade Fire's 106-versus-110 account comparison, and BTS's 37-track drill-down.
These local checks are separate from the public verification below. Concurrent
hosted-user capacity remains unverified.

Public verification on November 7, 2026 used a fresh Chrome profile without signing
in. The app loaded version `20261019-v1` and rendered all seven workspaces, original
listener detail and the account track drill-down. Its public Mitski comparison CSV
confirmed 517 plays and 195 accounts for September 20-October 19 inclusive. The
single-song summary confirmed 140 accounts = 119 one-play + 21 repeat accounts;
the complete repeated-account CSV resource contained 21 rows, including account
15816 with 43 plays. Dates and version were checked in every cohort row. See
[public-checks.json](evidence/public-checks.json).

The CSV resources exposed by the live buttons were retrieved without credentials;
native file saving through the temporary headless browser was not confirmed.
Initial hosted interactions were slow during this check; this is not a load or
concurrency guarantee. A genuine public-app screenshot is available below. It is
calculation evidence, not a substitute for a member's researched case or verdict.

![Public Mitski single-song summary with selected artist and inclusive playback dates visible](screenshots/public-mitski-patterns.png)
