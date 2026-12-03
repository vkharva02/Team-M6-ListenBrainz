# Final-product submission checklist

**Due Friday, December 4, 2026, at 6:00 p.m. Pacific.** One teammate uploads the
team repository ZIP to Brightspace -> Hand In Work. Only the version handed in by
the deadline is graded. This checklist concerns the final product; the earlier
Module 11 individual-PDF submission was a separate assignment.

**Current readiness:** app fixes, fresh public case evidence and the final-code
test records are available. The new root `demo.mp4` is 300 seconds with AI
narration, but **R6 is still unmet** until the team supplies its real address-bar
opening. **R7 is still unmet** because the unchanged publisher source file is
missing. Do not describe the final as fully complete while these points remain open.
See [FINAL_STATUS.md](FINAL_STATUS.md) and the [response letter](response-letter.md).
The [December 3 rubric audit](docs/FINAL_RUBRIC_AUDIT.md) checks all 12 criteria;
[four fresh public-app checks](evidence/pre-submission-smoke.json) passed that day.

## Required root files

- [ ] `README.md`: purpose/users/decision, live app, exact data scope/version,
  laptop setup/run instructions and the test command. It must work by itself.
- [ ] `validation.pdf`: introduction, then exactly **1. Design, 2. Cases,
  3. Results, 4. Tests and hardening**, with final live-app captures and values.
- [ ] `response-letter.pdf`: R1-R11 and O1-O8 in feedback order, preserving each
  numbered point and lettered subcheck, with accurate evidence/status.
- [ ] `demo.mp4` or `demo.mov`: the actual new approximately five-minute video
  file, not merely the historical MVP YouTube link. Show the real browser address
  bar with the README's public URL at least once.

The files exist or are being finalized in the repository; boxes above mean the
team has reviewed their final submitted content, not merely that a file is present.

## Evidence already recorded

- [x] Runtime pointer selects `prepared/20261019-v2`; all required runtime Parquet
  and dependencies are committed. Running the app needs no raw download or secrets.
- [x] Final serialized suite: **85 passed in 5.77 seconds**, exit 0, recorded in
  `evidence/final-tests.json`.
- [x] Fourteen of fourteen intentional calculation errors caught in disposable
  copies: `evidence/mutation-checks.json`. The delivered app is not mutated.
- [x] Independent prepared-input checks: 15 MVP checks and 14 case checks in
  `evidence/number-checks.json` and `evidence/case-checks.json`. These are NOT R7.
- [x] Thirty-six real-data AppTest checks in `evidence/hardening-checks.json`,
  alongside independent adversarial review and repaired-bug regression tests.
- [x] Twenty-three checks on the final public app in a new unsigned-in Chromium
  context: `evidence/public-final-checks.json`. Includes all five cases, empty/tiny
  states, actual Select all, candidate preview, persistent scope, selector/detail
  agreement, canonical names and public CSV resources. No native save/load guarantee.
- [x] New direct public screenshots in `screenshots/final-*.png`; the refreshed
  final cases are in root validation, not old individual-PDF appendices.
- [x] Seven-column v1-to-v2 weighted-row encoding audit finds zero mismatches:
  `evidence/data-version-change.json`. Gaga's reviewed group is now 1,173/479,
  +68 plays/+38 accounts beyond exact scope. The encoding audit is NOT R7.

## Required team inputs before final approval

- [ ] **R6: record the real browser address bar.** The team chose to handle this.
  Record approximately six seconds of the real Chrome window showing the public
  URL and app; replace the prepared demo's first six visual seconds while keeping
  coherent narration, readable results and the 300-second timeline. A drawn URL
  banner, page screenshot or synthetic address bar does not meet the requirement.
  Watch the complete resulting video, then update the media evidence/response.
- [ ] **R7: recover the unchanged original data.** Locate dump2731's archive or
  `listens/2026/10.listens`, preserve it unchanged, record its real download
  metadata and provide a reproducible access route. Do not substitute a course
  sample, a newer dump or prepared Parquet. Run the ready independent checker
  and include its actual output/comparison in validation and the response letter.
  Missing input is not an inherent-data excuse or a completed verification.
- [ ] Each author reviews the refreshed final case, assumptions, metrics,
  conclusions and next action. The team must understand and defend the evaluation.
- [ ] Review optional-item choices: a declined feature must not be described as
  built. Ensure the response letter accurately reflects each final behavior.

## Reproduce checks and rebuild after changes

From a current clone, save/commit local work before pulling:

```sh
git pull --ff-only
uv sync --locked
uv run pytest -q
uv run python -m scripts.validate_mvp
uv run python -m scripts.validate_cases
uv run python -m scripts.run_mutation_checks
uv run python -m scripts.harden_final_app
uv run python -m scripts.collect_app_comparison
uv run --with reportlab --with pypdf --with markdown-it-py python scripts/build_validation.py
```

The last command builds both PDFs. Inspect every rendered page and confirm that
all case selections/results match the final live app. Automated checks are not a
substitute for the actual address-bar video segment or original-file verification.

After the source is recovered, use the actual known download date:

```sh
uv run python -m scripts.verify_original_data --raw /path/to/listens/2026/10.listens --downloaded-on YYYY-MM-DD --compare-prepared prepared/20261019-v2 --compare-app evidence/app-result-snapshot.json
```

If the download date is unknown, omit that option and disclose the provenance gap;
do not substitute the verification date. See `evidence/source-data-status.json`.

## Freeze, package and submit

- [ ] Designate the submitter and stop edits while packaging. Everyone commits
  and pushes final intended work; then pull and check the combined version.
- [ ] Open the README's public app in a private window and compare at least one
  main result with the laptop app/ZIP data. The deployment must use the same code
  and data as the submitted ZIP; do not change the deployed version after hand-in.
- [ ] Commit the completed root video if it is under 100 MB, then archive the
  final commit. The current prepared video is below that limit; recheck its size
  after adding the team's address-bar clip.

```sh
git archive --format=zip -o ../team-m6-final.zip HEAD
```

- [ ] Inspect the ZIP: four required root deliverables, code, current runtime
  data, dependencies, tests, independent checker and evidence are included. Retain
  v1 if the submitted encoding-audit command uses it. Exclude `.venv`, caches,
  credentials and raw downloads. Only committed files are archived.
- [ ] If the completed video exceeds 100 MB, add the file at ZIP root using the
  final handout's archive-update instructions rather than expecting git archive
  to include an uncommitted file. Test the resulting archive and video.
- [ ] One teammate uploads the ZIP to Brightspace by the deadline, then checks
  the uploaded archive opens, the video plays and the root files/public link work.
  GitHub storage and a local ZIP are not a Brightspace submission.

## After hand-in

Keep the public app anonymously accessible, running the submitted code/data
**unchanged until the grade email arrives, December 16 at the latest**. Recheck
and wake a hibernated app as needed. Do not substitute a later app/video revision
for the version that was handed in and graded.
