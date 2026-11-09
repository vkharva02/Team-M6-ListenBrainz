# Project file map

Use the root [README](../README.md) for the app link and run instructions, or
[Team review](../TEAM_REVIEW.md) for a guided walkthrough and editing instructions.
Existing planning documents retain their names so teammates' links keep working.

| Area | Files | Purpose |
|---|---|---|
| App entry point | `dashboard.py`, `settings.toml`, `.streamlit/config.toml` | Start the app, defaults and visual theme. |
| Application code | `src/` | Data loading, preparation, metrics and display modules. |
| Runtime data | `prepared/current`, `prepared/20261019-v1/` | Committed condensed real data; no raw download needed. |
| Dependencies | `pyproject.toml`, `uv.lock`, `requirements.txt` | Reproducible laptop and host dependencies. |
| Automated verification | `tests/`, `scripts/validate_mvp.py`, `scripts/validate_cases.py` | Calculation, loader, preparation and app workflow checks. |
| Recorded local evidence | `evidence/number-checks.json`, `evidence/browser-checks.json` | Independently checked values and local browser results. |
| Member cases | [cases/README.md](../cases/README.md), [cases/CLAIMS.md](../cases/CLAIMS.md), five individual PDFs | Authorship, person/decision and source PDFs used in validation Section 2. |
| PDF builder | `scripts/build_validation.py` | Rebuild root `validation.pdf`; authoring packages are separate from app dependencies. |
| Team feedback | [change-requests.md](../change-requests.md) | Original findings, implementation references and follow-up requests. |
| Submission work | [validation.md](../validation.md), [SUBMISSION_CHECKLIST.md](../SUBMISSION_CHECKLIST.md), [demo-script.md](../demo-script.md) | Editable validation, final submission actions and recording plan. |
| Required final files | Root `README.md` and `validation.pdf` | Both are present; the PDF includes all five member cases. |
| Vision and background | `project-vision.md`, `00-vision.md`, `objectives.md`, `data-fit.md`, `alternatives.md`, `auxiliary.md`, `technical.md` | Earlier vision, research and design inputs. |
| Original component specifications | `01-design.md` through `06-dashboard.md`, `one-shot-prompt.md` | Historical design/build specifications; current code and tests describe implemented behavior. |
| Professor baseline reference | `BUILD_REPORT.md`, `PROF_BUILD_README.md` | Starting build evidence and preparation instructions, not new-feature verification. |

Generated environment and cache folders stay local and are excluded from git.
Public screenshots are in `screenshots/`, `evidence/public-screenshots/` and
`cases/screenshots/`; the latter preserves Theo's case assets and their links.
Individual PDFs are in `cases/`; the builder incorporates them into validation
Section 2. Authoring intermediates under `tmp/` remain local and ignored.
