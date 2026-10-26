# ListenBrainz audience analysis

A local Streamlit dashboard for catalog analysts. Compare weighted plays, distinct
accounts, and original top-10 account share; exclude each artist’s heaviest
accounts and inspect their original listener detail.

## Run the committed prepared version

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run
these commands from the cloned repository. uv installs a compatible Python if
needed; no virtual-environment activation is required.

macOS (zsh):

```zsh
uv run pytest
uv run streamlit run dashboard.py
```

Windows (PowerShell):

```powershell
uv run pytest
uv run streamlit run dashboard.py
```

The first screen shows controls and coverage without querying selected rows.
Choose artists and inclusive **Playback dates (UTC)**. The exclusion toggle
removes the original top 10 accounts separately for each artist, retaining their
original concentration. Choose a selected artist and press **Top 10 listeners**
to see original ranked accounts, track breadth, and replay concentration.

The committed `prepared/current` UTF-8 pointer file points to an immutable condensed real
dump. Raw downloads and other generated versions are ignored. No selections are
saved between visits. If port 8501 is busy, add `--server.port 8517` with a free
port, and stop the server with Ctrl-C when finished.

## Prepare another explicit dump

The dataset checkout is the read-only sibling `../dataset_listenbrainz`.
Clone it separately if needed. The optional preparation examples below use zsh.
The documented downloader selects the newest published daily dump, so inspect the
log and freeze the resulting source path before preparation. To keep all raw
files under `data/raw/`, copy its two scripts there (their data directory is
relative to their own location):

```sh
mkdir -p data/raw
cp ../dataset_listenbrainz/download_data.py data/raw/
cp ../dataset_listenbrainz/unpack_data.py data/raw/
uv run python data/raw/download_data.py
uv run --with zstandard python data/raw/unpack_data.py
# Substitute the exact unpacked directory and an unused version name:
uv run python -m src.prepare_data \
  --source data/raw/data/<exact-unpacked-dump> \
  --output prepared/<new-data-version>
uv run streamlit run dashboard.py
```

Preparation never chooses a dump automatically. It validates one JSON event per
line, stages batches of 25,000 events, then uses DuckDB with two threads, a 1 GB
memory limit, and disk spill. It retains repeats and historical imports. It
publishes only after count, uniqueness, non-null, and index checks pass, then
atomically replaces `prepared/current`. Existing versions are retained and
cannot be overwritten. Preparation reports checksums, exact source submission
bounds, retained playback bounds, counts, output bytes, runtime, and process
peak RSS in its manifest. Reserve several GB of disk for raw files and staging.

Identity is trimmed NFC Unicode text with no fuzzy matching. Track keys are
compact JSON `[artist_key, track_label]`; user IDs identify accounts, optional
names only label them. An optional `--alias-map aliases.json` accepts
`{"version":"reviewed-v1","aliases":[{"alias":"...","target":"..."}]}`.
Conflicts and chains fail. Review alias changes before preparing a new version.

## Definitions and limits

All metrics sum `play_count`, never prepared row counts. Accounts rank by plays
descending then numeric user ID ascending. The first 10 are selected without
expanding ties. Track ties use ascending track key. Top-10 share divides those
accounts’ plays by the original artist total. Remaining activity removes those
same accounts without reranking. Track share divides the winning track’s plays
by that account’s artist plays. Display percentages are rounded only in views.
An inactive selected artist stays visible with zeros and an N/A share.

These are observed ListenBrainz accounts, not the whole market. One submission
dump may contain historical imports and does not establish complete historical
coverage. Client-supplied artist names may split or combine real entities. The
sample tables are independently sampled and are never joined for market totals.

`src/load_data.py` is the sole application-time data reader. It binds SQL values,
counts matches before loading, and refuses requests over 500,000 prepared rows.
Narrow and broad measurements and the rationale for that bound are in
`BUILD_REPORT.md`. Choose fewer artists or a shorter date range after a refusal;
no partial data is displayed. Startup metadata and selected-row caches each
hold at most four entries for 900 seconds. A row-cache key includes the captured
version, sorted unique artist keys and inclusive dates; exclusion/detail do not
change it. A prepared version must remain immutable after publication.

To use a mounted or DuckDB-readable object store later, adapt `PreparedSource`
and the loader while retaining the request and DataFrame contracts.

## Reproduce verification

```sh
uv run pytest
# Requires the dataset checkout; uses the sample only for regression:
uv run python scripts/sample_regression.py \
  ../dataset_listenbrainz/sample/listens_20260904.csv \
  data/raw/sample-check prepared/<unused-sample-version>
# Each command measures a separate process:
uv run python scripts/benchmark.py prepared/current narrow
uv run python scripts/benchmark.py prepared/current broad
uv run python scripts/benchmark.py prepared/current all
```

Tests cover preparation publication/reconciliation, parameterized slices and
preflight, deterministic pure metrics, and Streamlit interactions including
first-visit query avoidance, cache reuse, exclusion, detail, empty activity,
and loading errors. The sample regression verifies 21,276 plays, BTS/account
171560’s nine `Come Over` plays on 2026-09-03, and the historical 2022-12-08 listen.
