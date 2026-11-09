# Start here: review and edit the MVP

**Public app:** https://team-m6-listenbrainz.streamlit.app/ (no sign-in required).
See [public verification and screenshots](evidence/public-verification.md).

The working app is in this repository. You do not need the professor-build folder
or a separate dataset download. The README also links to the public app at the top.

## Open the app

For an existing clone, first save/commit your own work before pulling. In a terminal
inside your team repository, run one command per line:

```sh
git pull --ff-only
uv sync --locked
uv run streamlit run dashboard.py
```

For a new clone, install [uv](https://docs.astral.sh/uv/getting-started/installation/),
then run:

```sh
git clone https://github.com/Zimeng-Yang/Team-M6-ListenBrainz.git
cd Team-M6-ListenBrainz
uv sync --locked
uv run streamlit run dashboard.py
```

Open the URL printed in your terminal, usually `http://localhost:8501`.
That address runs on YOUR computer; sending it to someone else does not share
your session. Stop the app with Ctrl+C. These commands work in PowerShell and bash/zsh.

## Suggested review walkthrough

Use September 20-October 19, 2026 inclusive unless stated otherwise.

| Review question | Where to look | Expected result from local checks |
|---|---|---|
| Can we explain concentration? | Taylor Swift -> Overview -> expand calculation | 3,397 plays; 570 accounts; top ten contribute 1,557 plays (45.8%). |
| Can we inspect the retained audience? | Taylor Swift -> Remaining listeners | 1,840 plays / 560 accounts; page 12 has 10 rows; CSV contains all 560 accounts. |
| How sensitive is a small audience to exclusion? | Waxahatchee -> Exclusion sensitivity | Remaining accounts: 13, 11, 9, 4 at cutoffs 1, 3, 5, 10. |
| Can we review fragmented credits? | Arcade Fire -> Credit groups; add `The Arcade Fire`, `Arcade Fire, Owen Pallett`, `Arcade Fire & Owen Pallett` | Exact 237 plays / 106 accounts; reviewed union 243 / 110. |
| Can we compare without claiming growth? | Waxahatchee -> Compare periods; first Sep 20-Oct 4, second Oct 5-19 | 0 versus 23 plays, 0 versus 14 accounts; undefined percentage change. |
| Do daily totals reconcile? | BTS -> Daily activity | 177,913 plays; October 18-19 contributes 172,979; completeness remains unknown. |
| Can we inspect more than one top track? | BTS, Oct 18-19 -> Overview -> Top 10 listeners -> inspect tracks -> account 139798 | 37 tracks / 6,056 plays; top track 736 plays. |
| Do patterns cover all accounts? | Mitski -> Audience patterns | 140 of 195 single-song accounts: 119 one-play and 21 repeat. Complete repeat CSV has 21 rows. |

Also try no artists, an artist/date range with no observed events, a small audience,
changing artists while detail is open, search with no matches, and CSV downloads.
Review credit identities carefully: a match containing "Spoon" may be a different
artist such as "Jam & Spoon". Suggestions are never verified identity mappings.

## Find the code you want to edit

| File | Responsibility |
|---|---|
| [dashboard.py](dashboard.py) | Search, selection state, navigation and coordination. |
| [src/analysis.py](src/analysis.py) | Original weighted comparison, ranking and top-ten metrics. |
| [src/explore.py](src/explore.py) | Remaining-account profiles, grouping, daily/period measures, sensitivity and single-song cohorts. |
| [src/views.py](src/views.py) | Original comparison/detail rendering and coverage information. |
| [src/explore_views.py](src/explore_views.py) | New workspace rendering, pagination, chart and CSVs. |
| [src/load_data.py](src/load_data.py) | Prepared-data boundary, query validation and row limits. |
| [settings.toml](settings.toml) | Defaults, data pointer and cache settings. |
| [.streamlit/config.toml](.streamlit/config.toml) | Visual theme and server/client settings. |

Keep calculations in analysis/exploration functions; keep display code separate.
Do not edit generated Parquet to change a result. Add a small independently worked
test when changing a definition or calculation.

## Share edits

Pull before starting, use a feature branch for larger changes, and coordinate if
two people are editing the same file. Run checks from the repository root:

```sh
uv run pytest -q
uv run python -m scripts.validate_mvp
```

Local MVP verification: 37 tests and 15 independent numerical checks passed.
Browser evidence in `evidence/browser-checks.json` describes local checks only.
Hosted checks and genuine public-session screenshots are recorded separately in
`evidence/public-verification.md`.
Commit the files you changed and push your branch for review. Never commit `.venv`,
raw downloads, caches, credentials or `.streamlit/secrets.toml`.

Report a problem in [change-requests.md](change-requests.md): include artist,
dates, workspace, what you selected, expected/actual behavior and evidence. Keep
existing requests and record follow-up fixes rather than deleting their history.

## Keep the public app available

The app is deployed from `Zimeng-Yang/Team-M6-ListenBrainz`, branch `main`, entry
point `dashboard.py`, with Python 3.14. Its viewing setting is public and searchable.
The repository stays private. [Official Streamlit guidance](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app)
explains app management. Recheck the public URL without signing in through
December 16, 2026; Streamlit may hibernate an idle app, which a viewer can wake.

The [submission checklist](SUBMISSION_CHECKLIST.md) tracks the final team review,
ZIP upload and separate individual PDF uploads. Root `validation.pdf` includes all
five cases, numerical cross-checks and the test summary. Read it before submission;
open CR-11 through CR-14 describe follow-up work, not current features. Existing
local screenshots must not be described as public-app evidence.
