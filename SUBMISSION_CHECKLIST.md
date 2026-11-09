# MVP submission checklist

Prepared November 8, 2026. Due before Quiz 11; the course calendar / Brightspace
is authoritative for the exact deadline. One member submits the repository ZIP
for the whole team. Each member separately submits their Module 11 case PDF.

## Completed in the repository

- [x] Root [README.md](README.md) gives the intended user/decision, public app,
  published demo, data coverage/reduction and laptop run instructions.
- [x] Root [validation.pdf](validation.pdf) combines the introduction and exactly
  four main sections: 1. Design, 2. Cases, 3. Numbers, 4. Tests.
- [x] All five individual cases are included: Vishnu/Maya, Zimeng/Nora,
  Amyle/Lena, Tara/Elena and Derek/Theo. Originals remain in [cases/](cases/README.md).
- [x] Public-app screenshots, selections and author interpretations are included;
  original evidence and provenance remain in `screenshots/`, `evidence/` and `cases/`.
- [x] November 8 verification passed: 37 automated tests, 15 independent MVP
  checks and 14 supplementary case checks. See `evidence/number-checks.json`,
  `evidence/case-checks.json` and `evidence/final-validation-review.json`.
- [x] Published [five-minute demo](https://youtu.be/GcXLDQwKaX4) is linked in README;
  unlisted access and initial playback were checked without signing in.
- [x] Runtime data and dependency files are committed; no external database,
  viewer login, raw-data download or secrets are required by the app.
- [x] CR-11 through CR-14 are recorded as open improvements. Elena's proposed
  duplicate CR-11 is logged as CR-14; no new feature implementation is claimed.

## Team actions before hand-in

- [ ] Everyone reads their reproduced case and the shared metric definitions,
  results and verdicts, and confirms they understand and can defend the reasoning.
- [ ] Watch the full uploaded demo, including the AI narration and displayed results.
- [ ] Open both public links in a private/incognito window. Check important controls
  and downloads; wake the Streamlit app if necessary. Current checks do not prove
  concurrent-user performance or future uptime.
- [ ] Confirm the exact deadline and select the teammate who will submit the ZIP.
- [ ] Stop editing while the final ZIP is being prepared. If anything changes,
  commit/push, pull the latest version, rerun relevant checks and rebuild the PDF/ZIP.
- [ ] One member uploads the final repository ZIP (under 2 GB) to
  Brightspace -> Hand In Work, then verifies the uploaded file opens and contains
  root `README.md`, root `validation.pdf` and the functioning public links.
- [ ] Each member uploads their own individual case PDF separately to Brightspace.

## Rebuild and package if the repository changes

From the team repository root:

```sh
git pull --ff-only
uv run pytest -q
uv run python -m scripts.validate_mvp
uv run python -m scripts.validate_cases
uv run --with reportlab --with pypdf --with markdown-it-py python scripts/build_validation.py
```

Review the PDF visually. Commit and push all intended final files, then create the
ZIP from that commit:

```sh
git archive --format=zip -o team-repo.zip HEAD
```

Inspect the ZIP: required root files, all five case PDFs, prepared runtime data,
dependencies, application code and evidence must be included. Exclude `.venv`,
`__pycache__`, other caches, raw downloads and credentials. Only committed files
are archived. The generated ZIP is an upload artifact and should not be committed.
GitHub's Code -> Download ZIP is another option after all work has been pushed.

## After submission

- [ ] Keep the public app accessible without login through December 16, 2026;
  check/wake it before reviews. Keep the unlisted video available.
- [ ] Only the code, app and video state handed in by the deadline counts for grading.
  Open change requests remain follow-up work unless the team implements, tests and
  submits them before the deadline.
