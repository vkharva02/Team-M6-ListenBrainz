# Final-product status

Reviewed December 3, 2026; implementation/evidence completed November 30. This is an implementation/evidence tracker, not a claim
that the final is ready to submit. Required hand-in: Friday, December 4, 2026,
6:00 p.m. Pacific; one teammate submits the team ZIP to Brightspace.

## Implemented, locally checked and publicly exercised

- Integrated the teammates' R3 empty-state, R5.1 name-encoding/v2-data and R10
  small-audience work with Vishnu's R11 credit-contribution implementation.
- Added selected-result dominant-day/one-increment context (R2), plain Remaining
  listeners labels (R5.2), explicit ten-artist Select all behavior (R9), and
  candidate preview before credit inclusion (R11).
- Fixed independently reproduced lost reviewed-credit selections, stale open
  listener detail, Overview CSV/display mismatch and the conditional tiny-group
  range caption. Durable scope, selector-following detail and complete export
  columns have regression coverage.
- Implemented original plays per observed account/heavy-day context (O1), unequal
  interval percentage safeguards (O3), one-credit-per-line scope and explicit
  differences (O4), repeated-single-song share (O5), and example navigation (O8).
- Prepared v2 preserves 3,982,075 accepted plays/24,168 accounts. Independent
  all-seven-column v1-to-v2 encoding audit has zero weighted-row mismatches.
  Gaga's selected group is now 1,173 plays/479 accounts (+68/+38 from exact scope),
  explained by one decoded Bradley Cooper-credit play/account.
- Restored `cases/check_theo_credits.py` and CR-13 references for R1. Implemented
  features must be described as final code, not as missing/open MVP functionality.
- Independent prepared-data commands: `uv run python -m scripts.validate_mvp`
  and `uv run python -m scripts.validate_cases` (15 and 14 checks respectively).
- `evidence/hardening-checks.json` records 36 real-data in-process checks; this is
  Streamlit AppTest/export-byte evidence, not a hosted/native-browser guarantee.
- `evidence/mutation-checks.json` records 14/14 deliberate calculation errors caught
  by assertion failures in disposable copies, with exact commands and output.
- `scripts/collect_app_comparison.py` collects 294 actual app values across 19
  selection/result structures; this snapshot is not independent source evidence.
- Refreshed validation and response-letter sources are in root `validation.md`
  and `response-letter.md`. Original individual MVP PDFs remain in `cases/` as
  historical source material rather than final-live-app screenshots.

## Active finalization work

See the [December 3 rubric audit](docs/FINAL_RUBRIC_AUDIT.md) for all 12 criteria.
A fresh anonymous public-app check on December 3 passed: loaded after waking the
sleeping app; v2 source, visible caveat, Maya comparison counts and public CSV
matched the submitted prepared-data result. No app exception was shown in that
flow. [Four focused checks](evidence/pre-submission-smoke.json); not a rerun of
the earlier full suite or all 23 public checks. R6/R7 remain unmet.

- [x] Final serialized test run recorded in `evidence/final-tests.json`: 85 passed
  in 5.77 seconds, exit code 0. This replaces the MVP's old 37-test status.
- [x] Final PUBLIC app checked anonymously in a new Playwright Chromium context:
  23 passing checks, all five cases, empty/small states, native Select all, preview,
  durable reviewed scope, listener detail, canonical names and public CSV resources.
  Actual selections, v2 results and limits are in `evidence/public-final-checks.json`.
  Native file saving, browser address-bar recording and load capacity are not claimed.
- [x] Direct final-public-app captures exist and are used in the refreshed cases:
  `screenshots/final-maya-overview.png`, `final-nora-periods.png`,
  `final-lena-patterns.png`, `final-elena-credits.png`, `final-theo-credits.png`.
- [x] New 300-second AI-narrated final-app demo exported as root `demo.mp4`: all
  9,000 frames/audio decode, 19 non-overlapping narration cues, five parts with
  transitions. See `evidence/demo-verification.json` and `demo-final-script.md`.
  The old MVP YouTube recording is historical. R6 is still open below.
- [ ] **R6 unmet / team-owned:** the team chose to record the real Chrome address
  bar showing the README's public URL and app. Replace approximately the first
  six seconds of the prepared demo with that real-window recording, preserving
  coherent narration and roughly five-minute runtime. A drawn URL bar does not count.
  Watch the completed replacement and update its media verification/response.
- [x] Built root `validation.pdf` (19 pages) and `response-letter.pdf` (7 pages);
  reviewed all rendered pages. Validation has exactly the four required parts.
- [x] Updated README and final packaging checklist to the current data/code/video/evidence.

## R7: unresolved original-source dependency

**Not completed.** The independent checker is implemented, but the unchanged
publisher source member is missing:

`listenbrainz-listens-dump-2731-20261019-000003-incremental/listens/2026/10.listens`

Expected SHA256:
`6013599005137266cea9ddbfc92eb1d24106298c4a7744f1f695a983735a0085`

The course dataset repo holds download instructions/samples; its script chooses
newest available data, which would not validate this historical app. The original
folder/archive returned 404 during recovery checks. A saved original copy or
backup is still needed from whoever downloaded/prepared it. The original download
date and file size are not known and must not be invented. This is a recoverable
missing input, not an inherent limitation excusing R7.

After recovery, collect app values, then execute the independent source check:

```sh
uv run python -m scripts.collect_app_comparison
uv run python -m scripts.verify_original_data \
  --raw /path/to/listens/2026/10.listens \
  --downloaded-on YYYY-MM-DD \
  --compare-prepared prepared/20261019-v2 \
  --compare-app evidence/app-result-snapshot.json
```

Only use the actual known download date; omit it and disclose the provenance gap
if unknown. Source hash/identity/weight mismatches must fail, not be waived. The
current status is explicit in `evidence/source-data-status.json`. Synthetic
checker tests, prepared-data SQL and the v1-to-v2 bridge do NOT complete R7.

## Team decisions and hand-in actions

- [ ] Each author reviews the refreshed case's assumptions, counts, interpretation
  and next action. The team must understand and defend its own metrics/evaluation.
- [ ] Review all optional-item responses O1–O8. Do not call an omitted feature
  implemented. More days of data, a full song rollup, case-only-sibling notices
  and accent-insensitive search are not claimed in this release.
- [ ] Recover the original source or discuss a supported alternative with the
  professor; do not claim all required points complete while R7 is unmet.
- [ ] Watch the new root video, read both final PDFs, and test the app/video paths
  without signing in. Confirm the hosted deployment uses the submitted code/data.
- [ ] Everyone commits/pushes, then freeze changes while the final ZIP is made.
- [ ] One teammate uploads the verified ZIP to Brightspace by the deadline. Root
  must contain `README.md`, `validation.pdf`, `response-letter.pdf` and `demo.mp4`
  (or `demo.mov`), plus reproducible code, runtime data, dependency files and tests.
  Keep each committed video file below 100 MB or follow the handout's ZIP-addition
  route. Do not include `.venv`, caches, credentials or raw downloads in the ZIP.
- [ ] Keep the live app running unchanged and anonymously accessible until the
  grade email arrives, December 16 at the latest.
