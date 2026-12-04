# ListenBrainz audience analysis - Team M6 final product

**Public app:** https://team-m6-listenbrainz.streamlit.app/

**Final package.** The five-minute demo opens with the public app and its real Chrome address bar (R6). Validation Part 3 includes a one-case independent workflow check on dump #2828. R7 verification of the October results still requires the original dump #2731. See [FINAL_STATUS.md](FINAL_STATUS.md).

An independent-label catalog analyst can use this app to decide which credit
scope belongs in a listening report, inspect heavy-account dependence and check
single-song activity before choosing what to investigate. For an analyst manually
reconciling ListenBrainz credit CSVs in Excel, the app provides an exact-credit
baseline and a reviewed account union without double counting. This is a proposed
switch for that task, not evidence of adoption or a replacement for authorized
platform reports, rights checks or campaign evaluation.

## Final deliverables and navigation

- [December 3 rubric audit and remaining actions](docs/FINAL_RUBRIC_AUDIT.md):
  all 12 criteria, required-feedback status and final hand-in sequence.

- [Validation PDF](validation.pdf): Design, Cases, Results, Tests and hardening.
  [Editable source](validation.md) and [Part 3 supplemental evidence](validation/supplemental/README.md).
- [Response letter](response-letter.pdf): R1-R11 and O1-O8, with point-level evidence.
  [Editable source](response-letter.md).
- [Five-minute AI-narrated demo](demo.mp4), newly recorded from the final public app.
  [Timed script](demo-final-script.md) and [media checks](evidence/demo-verification.json).
  The opening shows the real Chrome address bar and the loaded live app. The earlier [MVP YouTube video](https://youtu.be/GcXLDQwKaX4) is historical.
- [Independent review](evidence/independent-review.json),
  [final test run](evidence/final-tests.json),
  [public final checks](evidence/public-final-checks.json),
  [file map](docs/README.md), [team review](TEAM_REVIEW.md),
  [submission checklist](SUBMISSION_CHECKLIST.md).

## Run the app and tests on a laptop

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), open a terminal
in this repository and run these commands separately:

```sh
uv sync --locked --python 3.14
uv run streamlit run dashboard.py
```

Open the local URL printed in the terminal. Stop with Ctrl+C. The app uses only
committed prepared files; it needs no login, key, external database, sibling dataset
repository or raw download. Local verification used Python 3.14.7. The Streamlit
Community Cloud deployment uses `main`, `dashboard.py` and Python 3.14.

Run all tests with:

```sh
uv run pytest -q
```

The final serialized recorded run passed **85 tests**. Prior concurrent AppTest
controller timeouts are retained in the independent-review record; no test timeout
was increased to obtain the final passing result.

## Use the app

Search for an exact artist credit or choose a labelled example on the opening
screen. Select up to ten artists and inclusive UTC playback dates. Search returns
at most 50 ranked matches plus existing selections. Select all is explicitly
limited to ten shown options; it does not claim to select every search match.

| Workspace | What it supports |
|---|---|
| Overview | Original plays/accounts, plays per observed account, top-ten concentration, optional retained counts and original-account track detail. |
| Remaining listeners | Accounts after the original ten are removed once, readable column labels, pagination and a complete export. |
| Credit groups | Exact baseline versus explicitly reviewed union, ordered credit contributions, candidate preview before inclusion, one-credit-per-line scope and scope differences. |
| Compare periods | Both periods' counts/day lengths and differences. Percentage changes are undefined for zero baselines or unequal lengths; small counts and unknown coverage are explicit. |
| Exclusion sensitivity | Original top 1/3/5/10 removal and majority-removal warnings. |
| Daily activity | Weighted plays and distinct accounts per playback day; zero is no observation, not proof of no listening. |
| Audience patterns | Original-audience single-song/one-play/repeat split, repeat share and complete repeat cohort. Small-count context is conditional, not market uncertainty. |

Selected-result captions identify the actual dominant playback day. Heavy account-
days remain counted and are not classified as bots. Grouping changes only the
reviewed scope, not a global artist identity map. Reviewed selections persist
across workspaces; open listener detail follows its selector. CSV exports preserve
scope/dates/version; the Overview export includes selected zero rows and displayed
retained values with an explicit exclusion flag. Integer counts use separators on
screen; account identifiers and raw export values are preserved.

## Data used by the final app

The active version is **20261019-v2**, derived from the complete selected publisher
increment `listenbrainz-listens-dump-2731-20261019-000003-incremental`.
It contains **3,982,075 accepted listens**, **24,168 accounts** and **2,967,569
weighted rows**. A row aggregates plays for a UTC playback day, exact canonical
artist credit, account and track; sum `play_count`, not rows, for play totals.

No accepted event in the selected increment was sampled out. Runtime v2 Parquet
is approximately 56.7 MB. Raw JSON, unused attributes and the separate reference
archive are not needed at runtime. Previous prepared v1 remains committed to
reproduce the encoding-change audit; the app reads the `prepared/current` pointer,
which selects v2.

V2 decodes HTML entities and removes specified invisible formatting noise from
artist credits, regrouping identical canonical rows. It preserves accepted plays
and accounts; it does not automatically merge case-only names or collaborators.
A full independent v1-to-v2 weighted-row audit found zero differences after the
specified transformation. This is **not** proof that v1 equals the original file.

Lady Gaga's six-credit example changed from 1,172 plays/478 accounts to
**1,173/479**, because `Lady Gaga &amp; Bradley Cooper` contributes one play/account
after decoding. Its exact baseline is unchanged at 1,105/441, so added scope is
**68 plays and 38 accounts**. See [data change evidence](evidence/data-version-change.json).

**One submission increment is not complete ListenBrainz history.** Submissions
span October 18-19, 2026 UTC; observed playback bounds are February 13, 2005 through
October 19, 2026 because histories may be imported. A 30-day playback selection does
not establish 30 days of observation. Accounts are not verified people or a sample
of the whole music market. No market reach, campus demand, bots, campaign impact,
contactability or ownership is established by the counts.

## Reproduce the evidence

```sh
uv run python -m scripts.validate_mvp
uv run python -m scripts.validate_cases
uv run python -m scripts.run_mutation_checks
uv run python -m scripts.harden_final_app
uv run python -m scripts.collect_app_comparison
uv run python -m scripts.collect_final_evidence
```

The first two commands pass 15 and 14 independent prepared-data SQL/arithmetic
checks. Mutation checks catch 14 deliberate errors in disposable copies; they do
not edit the live app. The hardening command exercises 36 real-data AppTest checks,
not a native/hosted browser. The app-comparison snapshot contains 294 actual app
values across 19 result structures and is an input for comparison, not independent
verification by itself.

### R7: original file still needed

The course dataset repository has download scripts and samples, not the saved
original increment. Its downloader chooses the newest dump. Recover the unchanged
`listens/2026/10.listens` member from the team's saved October 19 dump2731 archive.
[Source status](evidence/source-data-status.json) records the pinned member hash
and unknown download metadata. The exact publisher URL returned 404 during the
recovery check; a newer dump would require changing and revalidating the app.

Once the original file is available, record its true download date if known, then
run the standalone independent verifier:

```sh
uv run python -m scripts.collect_app_comparison
uv run python -m scripts.verify_original_data \
  --raw /path/to/listens/2026/10.listens \
  --downloaded-on YYYY-MM-DD \
  --compare-prepared prepared/20261019-v2 \
  --compare-app evidence/app-result-snapshot.json
```

Replace the path/date with actual provenance. If the download date cannot be
recovered, omit that flag and report it unknown. The checker computes from
original bytes without importing app code, checks source identity and only then
compares prepared rows/app results. Synthetic tests, samples and the prepared
encoding audit are explicitly not R7 completion. Do not claim a source check until
the actual output is recorded and differences are resolved.

### Rebuild the two PDFs

```sh
uv run --with reportlab --with pypdf --with markdown-it-py python scripts/build_validation.py
```

Review the rendered pages. Final live screenshots are under `screenshots/final-*`;
original individual MVP PDFs remain under `cases/` as historical sources. Authoring
intermediates are ignored under `tmp/`. `change-requests.md` preserves the request
history and distinguishes built final features from old case wording.

## Submit and keep available

Before Friday, December 4, 2026 at **6:00 p.m. Pacific**, complete the remaining
team review in FINAL_STATUS, then archive the agreed submission commit. The remaining original-source limitation is disclosed in both PDFs.
One teammate creates a ZIP from the final agreed commit:

```sh
git pull --ff-only
git archive --format=zip -o team-final.zip HEAD
```

The ZIP must contain root `README.md`, `validation.pdf`, `response-letter.pdf` and
`demo.mp4` (or `.mov`) plus runnable code/data/dependencies/evidence. Aim to keep the
video below 100 MB and commit it before archiving; the handout gives an append-to-
ZIP method for a larger video. Inspect the ZIP; exclude environments, caches,
credentials and unused raw downloads. A working handoff ZIP with unmet items is
not a completed submission.

Check both deployed app and local ZIP results without signing in. Keep the public
app running **unchanged until the grade arrives, December 16 at the latest**. Do
not publish updates after the submitted final state while grading is pending.
