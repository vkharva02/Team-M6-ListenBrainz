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
| Automated verification | `tests/`, `scripts/validate_mvp.py` | Calculation, loader, preparation and app workflow checks. |
| Recorded local evidence | `evidence/number-checks.json`, `evidence/browser-checks.json` | Independently checked values and local browser results. |
| Team feedback | [change-requests.md](../change-requests.md) | Original findings, implementation references and follow-up requests. |
| Submission work | [validation.md](../validation.md), [SUBMISSION_CHECKLIST.md](../SUBMISSION_CHECKLIST.md), [demo-script.md](../demo-script.md) | Working validation, remaining requirements and recording plan. |
| Required final files | Root `README.md` and `validation.pdf` | README exists; final PDF is pending live screenshots and member cases. |
| Vision and background | `project-vision.md`, `00-vision.md`, `objectives.md`, `data-fit.md`, `alternatives.md`, `auxiliary.md`, `technical.md` | Earlier vision, research and design inputs. |
| Original component specifications | `01-design.md` through `06-dashboard.md`, `one-shot-prompt.md` | Historical design/build specifications; current code and tests describe implemented behavior. |
| Professor baseline reference | `BUILD_REPORT.md`, `PROF_BUILD_README.md` | Starting build evidence and preparation instructions, not new-feature verification. |

Generated environment and cache folders stay local and are excluded from git.
Public screenshots should go in `screenshots/` when taken from the deployed URL;
they have not been created yet. Each member should use a distinct case filename,
for example under `cases/`, and combine final cases into validation Section 2.
