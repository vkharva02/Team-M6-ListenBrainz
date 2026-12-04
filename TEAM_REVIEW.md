# Start here: review the final product

> Earlier review snapshot. The current package includes the R6 opening and the #2828 R7 addendum. See [final status](FINAL_STATUS.md).

**Public app:** https://team-m6-listenbrainz.streamlit.app/ (no sign-in required).
The latest public checks and case captures are in
[evidence/public-final-checks.json](evidence/public-final-checks.json). The current
runtime pointer selects **20261019-v2**. Older MVP verification files are retained
as history; they do not certify the final deployment.

The final app, refreshed cases, response letter and new video are in this
repository. Read [FINAL_STATUS.md](FINAL_STATUS.md) and the
[submission checklist](SUBMISSION_CHECKLIST.md) before hand-in: **R6's actual
address-bar segment and R7's original-source run remain unmet**. Do not interpret
file presence or passing unit tests as completion of those required points.

## Run from the repository

For an existing clone, save/commit your work before pulling. Run one command per line:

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

Open the local URL printed by Streamlit, usually `http://localhost:8501`.
It is your laptop session, not the public deployment. Stop it with Ctrl+C.
The runtime data is committed: launching the app needs no raw-data download,
external database, viewer login or application secrets. This does not remove
R7's separate requirement for the original publisher file and independent check.

## Review the actual final behavior

Use September 20-October 19, 2026 inclusive UTC and v2 unless another range is listed.

| Question | Selections/action | Expected recorded result |
|---|---|---|
| Are volume, breadth and date coverage distinguishable? | Taylor Swift/BTS, Overview | 3,397/570 versus 177,913/727 plays/accounts; intensity 5.96 versus 244.72. October 18 supplies 95.1% and 97.2% of plays, explicitly beside results. |
| Does exclusion preserve the original denominator? | Enable top-ten exclusion | Taylor retained 1,840/560; BTS retained 158,709/717. Original shares remain 45.8% and 10.8%; CSV includes retained columns and an exclusion flag. |
| Does open detail follow the selector? | Open Taylor's Top 10 listeners, then change selector to BTS | Open detail and exported original-detail scope change to BTS without an extra button press. |
| Does reviewed scope survive navigation? | Lady Gaga, Credit groups; select the case's five added labels, visit Overview and return | Exact 1,105/441; six-credit group 1,173/479 remains selected. Added scope is +68/+38, not newly acquired fans. |
| Can a credit be inspected before inclusion? | Arcade Fire, all observed dates; preview The Arcade Fire without adding it | Exact/group both stay 1,657/121. Candidate: 352 plays/4 accounts, 3 new accounts, top 326 plays (92.6%), observed credit dates 2007-01-09 to 2026-10-18. |
| Do included credits expose contributions? | Same all-date Arcade Fire range; add the three case variants | Reviewed group 2,014/127; contributions, dates, overlap and one-credit-per-line scope are visible. |
| Does period comparison avoid a growth claim? | Waxahatchee, Sep 20-Oct 4 versus Oct 5-19 | 0/0 versus 23/14; +23 plays/+14 accounts; zero-baseline percentage N/A. Unequal-length percentages are also N/A. |
| Are single encounters separated from repetition? | Mitski, Audience patterns | 195 accounts; 140 single-song=119 one-play+21 repeat; shares 71.8% and 10.8%. Complete repeat CSV contains 21 accounts. |
| Are tiny and empty audiences explained? | The Arcade Fire, default dates; then 2005-02-13 only | One-account top-ten share is 100% with arithmetic context. Empty Exclusion sensitivity/Audience patterns give a named artist/date message. |
| Is Select all honest about its cap? | Search a broad term with 50 matches, choose Select all | At most ten artists, adjacent explicit cap notice, ten selected/exported rows. It does not claim all 50 are selected. |

The final public record reports 23 passing checks including these exercised
cases and downloads. It does not guarantee simultaneous-user capacity, every
possible input, future uptime or native file saving. The full video still needs
the team's real browser address-bar segment; page screenshots do not supply it.

## Find the implementation and evidence

| Area | Where |
|---|---|
| Controls, navigation and durable scope | `dashboard.py` |
| Weighted comparison, ranking, exclusions and export alignment | `src/analysis.py` |
| Credit contributions, track/daily/period calculations and cohorts | `src/explore.py` |
| Visible context, plain tables, pagination and exports | `src/views.py`, `src/explore_views.py` |
| Bounded data access and normalization | `src/load_data.py`, `src/prepare_data.py` |
| Settings and current data | `settings.toml`, `prepared/current`, `prepared/20261019-v2/` |
| Final case narratives and evidence | Root `validation.md`/`validation.pdf`, `screenshots/final-*.png`, `evidence/` |
| Response to every feedback item | Root `response-letter.md`/`response-letter.pdf` |
| Historical individual cases | `cases/`; these MVP PDFs are preserved, not final screenshots |

The current final code implements CR-11 through CR-14. The original case PDFs may
say those requests are open because they describe the MVP. Use the final validation
and the change-request log for current status, not an old screenshot or statement.

## Check, share and freeze changes

Keep calculations separate from display code. Do not edit generated Parquet to
force a result. When changing a definition or fixing a bug, add a meaningful
hand-worked/regression test and rerun relevant independent checks.

```sh
uv run pytest -q
uv run python -m scripts.validate_mvp
uv run python -m scripts.validate_cases
uv run python -m scripts.run_mutation_checks
uv run python -m scripts.harden_final_app
```

Current recorded evidence: 85 tests pass, 14/14 deliberate errors are caught,
36 real-data AppTest checks pass and 23 final public-browser checks pass. The two
prepared-data numerical scripts have 15 and 14 checks. These are distinct evidence
sets, not a combined test count, and none establishes R7 from missing original data.

Use feature branches for further work and coordinate shared-file edits. Commit
and push intended final files; never commit `.venv`, raw downloads, caches,
credentials or `.streamlit/secrets.toml`. Describe findings in `change-requests.md`
with inputs, expected/actual behavior and evidence; preserve request history.

Before submitting, each author reviews their refreshed case judgments and the
team watches the completed video. R6 is team-owned: replace approximately the
first six visual seconds with a real Chrome URL/app recording, preserving narration
and the 300-second timeline. R7 requires the unchanged dump2731 member and an
actual independent run. See [FINAL_STATUS.md](FINAL_STATUS.md) for commands and
unmet requirements.

After the final push, freeze the app and data used in the submitted ZIP. Keep the
public app accessible without login and unchanged until the grade email arrives,
December 16 at the latest. A viewer may need to wake an idle Streamlit app.
