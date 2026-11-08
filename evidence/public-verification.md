# Public Streamlit verification — November 7, 2026 (PST)

**App:** https://team-m6-listenbrainz.streamlit.app/

This records observations from the deployed app in a new Safari Private Browsing
window and a separate Chrome Guest profile. Neither browser was signed in to
Streamlit or GitHub. Both loaded the real `20261019-v1` data without a viewer
login. These checks are distinct from the local function/SQL checks in
[`number-checks.json`](number-checks.json) and the local browser record in
[`browser-checks.json`](browser-checks.json).

Deployment configuration: private `Zimeng-Yang/Team-M6-ListenBrainz` repository,
`main`, `dashboard.py`, Python 3.14 selected in Streamlit Community Cloud, and
**This app is public and searchable** for viewing. The local locked environment
used Python 3.14.7. The cloud log showed installation from `uv.lock` with `uv`
and Streamlit 1.66.0, then a running server; no startup error appeared. The
platform's exact Python 3.14 patch version was not displayed. No application
secrets or external database were configured.

## Hosted checks

Unless stated otherwise, the inclusive UTC playback dates were September 20
through October 19, 2026.

| Public-session action | Observed result | Screenshot |
|---|---|---|
| Open app as a new unsigned-in viewer; clear all artists | App loaded `20261019-v1`; empty selection prompted for an artist, without a login screen. | [Empty date and search](public-screenshots/empty-date-and-search.jpg) shows a separate empty-data case. |
| Search/select Taylor Swift and BTS; Overview, exclusion on | Taylor Swift: 3,397 plays, 570 accounts, top-ten 1,557 plays from ten accounts (45.8%); remaining 1,840 plays and 560 accounts. Original listener detail remained accessible with exclusion on. | [Overview](public-screenshots/taylor-overview.jpg) |
| Taylor Swift Remaining listeners | 1,840 plays and 560 accounts; page 12 of 12 displayed ranks 551–560. The complete CSV had 560 rows totaling 1,840 plays. | See the public CSV check below. |
| Mitski Audience patterns | 517 plays, 195 accounts; 140 single-song accounts split into 119 one-play and 21 repeat accounts. The complete repeat-cohort CSV had 21 rows. | [Audience patterns](public-screenshots/mitski-audience-patterns.jpg) |
| Search/select Arcade Fire; Credit groups | Exact credit: 237 plays / 106 accounts. Explicitly adding `The Arcade Fire`, `Arcade Fire, Owen Pallett`, and `Arcade Fire & Owen Pallett` gave 243 plays / 110 distinct accounts. | [Credit group](public-screenshots/arcade-fire-credit-group.jpg) |
| Arcade Fire Compare periods | Full range versus October 18–19: 237 versus 201 plays; 106 versus 97 accounts. The app showed the 30-day and two-day inclusive lengths and differences. | [Period comparison](public-screenshots/compare-periods.jpg) |
| Arcade Fire Exclusion sensitivity | Cutoffs 1, 3, 5, 10 showed 105, 103, 101, 96 remaining accounts. | [Sensitivity](public-screenshots/exclusion-sensitivity.jpg) |
| Waxahatchee small-audience example; Exclusion sensitivity | Original 23 plays / 14 accounts. Cutoffs 1, 3, 5, 10 left 13, 11, 9, 4 accounts and 17, 13, 9, 4 plays. The ten-account cutoff warned that a majority was removed. | [Small audience](public-screenshots/waxahatchee-small-audience.jpg) |
| Arcade Fire Daily activity | 237 observed plays over the full interval; activity on 13 of 30 days. The daily CSV had all 30 days, including zero-observation days. | [Daily activity](public-screenshots/daily-activity.jpg) |
| BTS Daily activity, then October 18–19 date filter | Full range: 177,913 plays; two-day range: 172,979 plays. | See BTS detail screenshot. |
| BTS Overview → original Top 10 listeners → account 139798 → tracks, October 18–19 | Original account 139798 had 37 distinct tracks and 6,056 plays. Top track `Into the Sun` had 736 plays (12.2%). Original detail remained visible with top-ten exclusion on. | [Original account and track breakdown](public-screenshots/bts-original-account-tracks.jpg) |
| Search `no-such-artist-576`; Waxahatchee dates September 20–October 4 | Search said “No matching artists” while preserving the selected artist. Overview showed zero plays/accounts and “No observed activity in selected dates,” without treating it as proof of no listening. | [Empty date and search](public-screenshots/empty-date-and-search.jpg) |

The downloaded CSVs were inspected after using the public app's download
buttons. `original_top_accounts.csv` had ten Taylor rows;
`remaining_listeners.csv` had all 560 Taylor rows;
`reviewed_credit_group.csv` contained both Arcade Fire scopes at 237/106 and
243/110; `period_comparison.csv` contained the two Arcade Fire periods;
`exclusion_sensitivity.csv` had four cutoff rows;
`daily_activity.csv` had 30 Arcade Fire dates;
`repeat_single_song_accounts.csv` had all 21 Mitski repeat accounts; and the
BTS `account_tracks` export had 37 rows totaling 6,056 plays with a 736-play
top row. The inspected exports included selected dates, `20261019-v1`, source
dump and scope. Downloaded copies are not committed; screenshots are direct
captures of the hosted app with selections visible.

No numerical discrepancy with the relevant local checks in
[`number-checks.json`](number-checks.json) was found. Public checks do not
establish every possible concurrent-user load or future uptime. Streamlit can
hibernate an idle app; the team should recheck the anonymous link through
December 16, 2026 and wake it if needed.
