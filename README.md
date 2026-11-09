# ListenBrainz audience analysis

**Public app (no sign-in): https://team-m6-listenbrainz.streamlit.app/**

The GitHub repository remains private. See the [public browser verification](evidence/public-verification.md) for hosted results and genuine screenshots.

Help an independent label's catalog analyst decide which audience patterns to
investigate before planning a campaign. Compare observed reach with heavy-account
concentration, then inspect whether accounts replay one track or explore a catalog.
Use this evidence alongside the label's own reports: it cannot establish market
reach, bot activity, campaign impact, or contactable audiences.

**Start here:** [Team review guide](TEAM_REVIEW.md) · [Project file map](docs/README.md) · [Submission checklist](SUBMISSION_CHECKLIST.md)

**Live app:** [Open the public Streamlit dashboard](https://team-m6-listenbrainz.streamlit.app/).
It uses `main`, `dashboard.py`, Python 3.14 and committed prepared data; no app
login, secrets or external database are required.

**Demo video:** [Watch the five-minute narrated demo on YouTube](https://youtu.be/GcXLDQwKaX4).
The demo uses AI narration over recordings of the public app and follows a catalog
analyst's research decision. Unlisted, five-minute playback was verified without
signing in on November 8, 2026; see [verification](evidence/video-verification.md).
See the [recording outline](demo-script.md).

**Validation:** [Read the complete PDF](validation.pdf) or edit
[validation.md](validation.md). Section 2 includes all five member cases: Maya,
Nora, Lena, Elena and Theo. [Case index](cases/README.md). Open interpretation
improvements CR-11 to CR-14 are documented without claiming they are implemented.

To rebuild the PDF without adding authoring dependencies to the live app:

```sh
uv run --with reportlab --with pypdf --with markdown-it-py python scripts/build_validation.py
```

**Submission status:** the app, published demo and combined validation are available.
November 8 checks passed: 37 tests, 15 independent MVP checks and 14 supplementary
case checks. Team members must review the final materials, confirm the course
submission deadline and upload the final repository ZIP. Each member separately
submits their individual case PDF. See [submission checklist](SUBMISSION_CHECKLIST.md).

Additional signed-out checks on November 7 confirmed all seven workspaces,
listener/track detail and Mitski's independently checked counts. See
[additional public checks](evidence/public-checks.json) and the
[public screenshot](screenshots/public-mitski-patterns.png). Initial hosted
interactions were slow; concurrent-user performance still needs review.

## Run on a laptop

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), open a terminal
in this repository, then run one command at a time:

```sh
uv sync --locked
uv run streamlit run dashboard.py
```

Open the local URL printed in the terminal. Stop with Ctrl+C. Commands work in
PowerShell and bash/zsh. Local verification used Python 3.14.7; select the same
Python minor version on the host and verify its results. No API key, login,
raw-data download, or sibling dataset repository is needed.

## Use the app

Start with a real-data example, or search for an artist in the sidebar. Search is
literal and case-insensitive; only 50 ranked matches plus current selections go to
the browser. Select up to ten artists and inclusive UTC playback dates.

| Workspace | Decision evidence |
|---|---|
| Overview | Plays, distinct accounts, concentration numerator/account count and formula, optional top-ten exclusion, original listener detail and track breakdown. |
| Remaining listeners | All retained accounts after removing the original ten once, ranked track detail, 50-account pages and a complete export. |
| Credit groups | Review suggested credit variants; compare exact-credit counts with the account union of selected credits. No automatic identity merge. |
| Compare periods | Two date ranges, inclusive interval lengths, counts, differences and percentage changes. Zero baselines have undefined percentage change. |
| Exclusion sensitivity | Remaining activity after removing the original top 1, 3, 5 and 10; majority-removal warnings. |
| Daily activity | Observed daily plays/accounts, including days with no observed events. Completeness is explicitly unknown. |
| Audience patterns | Single-song accounts split into one-play and repeat accounts; inspect/export the complete repeat cohort. |

Workspaces use original exact-credit activity unless explicitly labelled otherwise.
Exclusion adds remaining counts in Overview; it never changes original concentration,
audience patterns or period comparisons. Grouping is local to Credit groups.
CSV exports include dates, scope, source and data version and contain complete
bounded results, not only the visible page.

## Data used by this version

The committed runtime data condenses the **complete selected incremental dump**
`listenbrainz-listens-dump-2731-20261019-000003-incremental`: 3,982,075 accepted
events, zero rejected, 24,168 accounts, 2,967,629 grouped rows and approximately
56.7 MB of runtime Parquet. Each row counts plays for one UTC day, artist credit,
account and track. Measures sum `play_count`.

There is no event sampling or artist/year restriction in preparation. Raw JSON,
unused attributes and the separate reference archive are omitted from runtime
files; these omissions do not change the implemented count-based metrics.
See `prepared/20261019-v1/manifest.json` for checksums and coverage.

**This is one incremental submission dump, not all ListenBrainz history.** Its
submission window is October 18-19, 2026 UTC; playback bounds are February 13,
2005 through October 19, 2026. Imported histories mean those bounds do not establish
complete coverage. Zero means no observed events; differences do not establish
growth. Accounts are not verified people or representative of the whole market.

Credit-group accounts use a union and all reported plays are retained. Suggestions
may include unrelated artists; review them. Identical track titles within a reviewed
group share a track key and may conflate recordings. Exact-credit results remain available.

## Reproduce verification

```sh
uv run pytest -q
uv run python -m scripts.validate_mvp
uv run python -m scripts.validate_cases
```

The second command compares app calculations with independent DuckDB SQL over
committed Parquet, writing `evidence/number-checks.json`. This is local numerical
evidence, not verification of a public app.

The original build had 22 tests; the shared search fix added one. This MVP adds
edge-case/workflow checks and includes Vishnu's three existing local gap tests.
See `validation.md` for metric definitions, evidence and limitations.

Requests exceeding 500,000 prepared rows are refused before loading. Two-period
analysis also checks combined rows. Caches are bounded by entries and time.
Narrow artist/date selections are the intended workflow; public concurrent-user
capacity needs deployment testing.

## Deploy and submit

Follow `SUBMISSION_CHECKLIST.md` for deployment, cases, PDF/video and ZIP requirements.
The public app must work without login through December 16, 2026; the team should
recheck the URL and wake the app if Streamlit has hibernated. Both `README.md`
and `validation.pdf` are in the repository root. `validation.md` is the editable
source; `scripts/build_validation.py` combines it with the five case PDFs.

Adopted from the professor's build with the shared search fix retained.
`BUILD_REPORT.md` describes the starting build, not the new MVP features.
`PROF_BUILD_README.md` covers optional preparation; `change-requests.md` logs requests.
