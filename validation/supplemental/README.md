# One-case supplemental publisher-to-app check

**This is supplemental evidence, not completion of the original R7 requirement.**
No live app, deployment, October prepared data/pointer, original case results,
root validation/report PDFs, or video was changed. Everything added to the team
repository is confined to this folder. Large input/output data are retained
outside the Git repository.

## Page to include

Include **page 1 of `r7-supplemental-dump-2828.pdf`** as **Part 3 addendum S1**.
In the current 19-page `validation.pdf`, insert it **after page 15**, immediately
before page 16's `4. Tests and hardening`. The original PDF has not been merged,
rewritten, or renumbered. Do not remove its explicit missing-2731 limitation or
mark R7 complete. Include this folder's scripts and actual outputs in the ZIP too.

## Preselected case and date changes

`case-plan.json` was recorded before download/comparison, based on R7.1a-d,
Validation Part 3, `prepared/20261019-v1/manifest.json` (3,982,075 raw events),
`validation.md`2.1/Part3 and case/video documentation. We chose **Maya**, the first
lookup case, rather than finding a case whose numbers happened to agree. Maya
compares Taylor Swift/BTS account breadth, plays, intensity, top-ten dependence
and retained activity before deciding what editorial research to do. The data do
not measure campus demand. The final video uses a separate Gaga case; it is not
recomputed or changed here.

- Original inclusive UTC dates: September20-October19,2026. On the later dump,
  raw-only profiling found Taylor283plays/27accounts and BTS18plays/6accounts.
- Before inspecting app answers, our rule was to keep those dates if both fixed
  artists had at least10accounts, otherwise use30dates ending on the publisher's
  END_TIMESTAMP date. This is a workflow-coverage rule, not statistical reliability.
- Planned replacement: November5-December4. The unchanged app only allows dates
  through its last observed playback date, December3. We therefore **truncated
  only the end to December3**: final scope **November5-December3,2026 inclusive,
  29days**. Raw calculation independently confirms the global maximum playback
  date is December3. No artist, account rule, metric definition or exclusion rule
  changed. These dates remain observations in one increment, not complete coverage.

### Initial mismatch retained

The initial AppTest date request included out-of-bounds December4. Its widget
reverted to default **November4-December3**, while the first harness incorrectly
recorded the requested November5-December4 dates. The first comparison consequently
reported **27 passed /11 failed**; Taylor's raw2,218 versus UI2,227 (+9plays), and
related counts/shares differed. This was not a same-filter comparison.

All initial raw/UI tables, dates, run logs, comparison output and the explanation
are retained as `initial-*`. We did not label them as passing or tune calculation
rules to make them agree. The corrected harness **asserts actual widget dates and
the rendered date caption**, and both paths were rerun on the same final scope.

## Actual outcome

- **Passed:** 40/40 corrected comparisons; all20,806,693raw events accepted by both
  paths; same original source-member SHA256; plays, period-unique accounts,
  original top-ten numerator/list/order/share, equal-listening share, intensity,
  top-ten exclusion, dominant day and BTS heavy-day context agree. Zero events
  were rejected. Original metrics remain unchanged when exclusion is enabled.
- **Failed/could not check:** zero corrected comparisons failed. The initial11
  mismatches above remain recorded. Requested#2796 was404. A checksum-verified
  #2829 archive contained metadata only and no listens; it was not used. Taylor
  has no numeric zero-heavy-day UI caption, so we do not claim a displayed zero
  was checked. AppTest is a local Streamlit UI harness, not a browser screenshot
  or evidence that the public app ran the supplemental data.
- **Remains unverified:** original#2731 and the original video's numbers; other
  cases, every artist/normalization edge case, other dumps, truth/completeness of
  publisher submissions, and population/campus interpretation. The original R7
  requirement remains explicitly incomplete.

The unchanged app displayed Taylor **2,218plays/555accounts**, top-ten34.7%,
retained1,449/545; BTS **110,427/763**, top-ten11.5%, retained97,771/753.
These are supplemental values on#2828, not replacements for the submission's
October results. Every scalar/list comparison is in `comparison.json` and the
actual run output is `comparison.txt` / `comparison-run.log`.

## Publisher input and retention

- Dump **2828**; exact archive:
  `listenbrainz-listens-dump-2828-20261204-000003-incremental.tar.zst`
- [Official archive](https://data.metabrainz.org/pub/musicbrainz/listenbrainz/incremental/listenbrainz-dump-2828-20261204-000003-incremental/listenbrainz-listens-dump-2828-20261204-000003-incremental.tar.zst)
- [Official SHA256](https://data.metabrainz.org/pub/musicbrainz/listenbrainz/incremental/listenbrainz-dump-2828-20261204-000003-incremental/listenbrainz-listens-dump-2828-20261204-000003-incremental.tar.zst.sha256)
- Archive **938,843,768bytes**; publisher and downloaded SHA256 both:
  `8ef9e7880905c1cd2c3b8e45b67d02f18ef1c61f88850af238af28d90ad651b9`.
- Submission window **2026-12-03 00:00:03.522224+00:00 through
  2026-12-04 00:00:03.530789+00:00**, exactly as publisher metadata says. This is
  December3-4 UTC; the download/run took place December3 Pacific.
- Original member `listens/0.listens`: **9,563,615,298bytes**, SHA256
  `cd515102721363fc49b1b3b77f096ff9d32f2272e6eca71438eb768e14b31e6a`.
- Archive, checksum sidecar and unchanged extracted records are retained at
  `/Users/vishnukharva/dso576/supplemental-r7-data/` (outside any Git repository).
  **Do not delete this input or replace it with a sample.** Back it up before the
  publisher rotates it out. Supplemental prepared data are in that same external
  store under `prepared/dump-2828-supplemental`; its `current` pointer is isolated.
- Exact acquisition attempts, metadata and download timestamp: `acquisition.json`.
  The unused metadata-only archive is also retained; its record is
  `unusable-empty-archive.json`.

## Two paths and independence

1. `src/prepare_data.py` ran unchanged on the entire publisher source into the
   external store. The captured preparation manifest and log show20,806,693raw/
   accepted events, zero rejects, and validation passed. No raw subsetting.
2. `capture_app.py` redirects only `src.load_data.resolve_source` to this separate
   prepared version. It executes unchanged `dashboard.py` via Streamlit AppTest,
   uses actual search/select/date/toggle/detail widgets, and reads displayed
   tables/captions. It stubs no calculations or outputs. Counts shown globally in
   the addendum are labelled as preparation-manifest/backend values because the
   app does not display the raw input total. All case numbers are UI values.
3. `check_raw.py` is a small standalone standard-library JSONL calculation. It
   imports no project code, reads no Parquet or app answers, independently checks
   valid event identity/timestamps/names, converts UTC dates, counts one play per
   accepted event and distinct numeric accounts, ranks by plays desc/ID asc, and
   removes the original top ten once. It records input hashes and global bounds.
4. Only afterwards does `compare.py` read the two outputs. Counts and complete
   ordered lists match exactly. Shares are independently formatted to one decimal
   percent and intensity to two decimals, matching UI precision; percent
   differences are percentage points. Unrounded raw values remain in JSON.
5. SHA256 checks confirm all147pre-existing tracked files are unchanged, including
   both October versions, pointer, app source/settings, root PDFs, video and old
   evidence. `protected-files.json` records that baseline. The unrelated untracked
   `change-requests_app.md` draft was left untouched.

## Reproduce

From the same repository commit (recorded in `protected-files.json`), use Python
3.14 so the archive helper can use standard-library `compression.zstd`:

```sh
uv sync --locked --python 3.14
uv run python validation/supplemental/reproduce.py --store ../r7-repeat-data
uv run --with reportlab --with pypdf python validation/supplemental/build_addendum.py
```

Choose a **new external store** for a fresh run; preparation versions are immutable.
The runner pins#2828 and its recorded checksum; if that input is unavailable or
changed, it stops rather than silently substituting a new dump. It regenerates
supplemental outputs, so retain this completed evidence folder before repeating.
A retained verified archive can be copied to the new store under its exact name
to avoid a new download. The acquisition helper rechecks its checksum before use.
No raw downloads are committed. Full real subprocess argument vectors, exit codes,
timings and stdout/stderr are in `*-run.json` and corresponding `.log` files.

Individual commands (replace `RAW` and `PREP` with external paths):

```sh
RAW=/path/to/listenbrainz-listens-dump-2828-20261204-000003-incremental
PREP=/path/to/separate/prepared/dump-2828-supplemental
uv run python src/prepare_data.py --source "$RAW" --output "$PREP"
uv run python validation/supplemental/check_raw.py \
  --source "$RAW" --start 2026-11-05 --end 2026-12-03 \
  --output validation/supplemental/raw-result.json
PYTHONPATH=. uv run python validation/supplemental/capture_app.py \
  --prepared "$PREP" --start 2026-11-05 --end 2026-12-03 \
  --output validation/supplemental/app-ui.json
uv run python validation/supplemental/compare.py
```

For a new supplemental store, never put `PREP` under the live repository's
`prepared/` directory: preparation writes a sibling `current` pointer. The actual
completed commands used `run_phase.py` to save full outputs and exit codes. PDF
rendering dependencies are authoring-only and do not change app dependencies.

This run independently checks the preparation-to-app workflow for the documented case on dump #2828. It does not independently verify the original video's numerical results on dump #2731.
