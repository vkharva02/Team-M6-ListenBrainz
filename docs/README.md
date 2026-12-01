# Project file map: final product

Start with the root [README](../README.md) for the public app, purpose, data scope,
laptop commands and tests. [Team review](../TEAM_REVIEW.md) gives the current
walkthrough; [FINAL_STATUS](../FINAL_STATUS.md) and the
[submission checklist](../SUBMISSION_CHECKLIST.md) identify unmet requirements.

The current app uses **20261019-v2**. Final test/public-check records supersede the
MVP's November 8 records. Historical planning and evidence retain their filenames
so earlier links and decisions remain traceable; they are not current acceptance
proof. R6's real address-bar opening and R7's original-source check remain unmet.

| Area | Files | Purpose/status |
|---|---|---|
| Required root deliverables | `README.md`, `validation.pdf`, `response-letter.pdf`, `demo.mp4` | Final hand-in files. Presence does not imply all requirements are complete: address-bar replacement and original-source verification remain outstanding. |
| Editable final documents | `validation.md`, `response-letter.md` | Four-part final validation and point-by-point R1-R11/O1-O8 responses; current cases use new public screenshots rather than appended MVP PDFs. |
| App entry point/configuration | `dashboard.py`, `settings.toml`, `.streamlit/config.toml` | Controls, selected scope, defaults and theme. |
| Application code | `src/` | Preparation/loading, weighted metrics, exploration and rendering. |
| Current runtime data | `prepared/current`, `prepared/20261019-v2/` | Committed encoding-normalized real data; no raw download is needed to launch the app. |
| Historical prepared data | `prepared/20261019-v1/` | Original MVP prepared version, retained for the reproducible v1-to-v2 encoding audit. It is not the original publisher JSONL. |
| Dependencies | `pyproject.toml`, `uv.lock`, `requirements.txt` | Laptop and deployment dependencies. |
| Tests and mutation demonstration | `tests/`, `scripts/run_mutation_checks.py` | Regression/fixture/runtime tests and isolated calculation-error detection. |
| Prepared-input checks and actual app snapshot | `scripts/validate_mvp.py`, `scripts/validate_cases.py`, `scripts/collect_app_comparison.py` | Independent prepared-data SQL comparisons and actual app values; these do not replace R7. |
| Original-source verifier | `scripts/verify_original_data.py` | Independent original JSONL checker, pinned to dump2731. Ready but blocked by the missing original file. |
| Current local evidence | `evidence/final-tests.json`, `mutation-checks.json`, `hardening-checks.json`, `final-code-results.json`, `data-version-change.json`, `source-data-status.json` | Actual tests/checks, code results, encoding audit and honest original-source status; distinguish each method's scope. |
| Current public evidence | `evidence/public-final-checks.json`, `screenshots/final-*.png` | Final unsigned-in browser checks and direct live-app captures. |
| Final demo | Root `demo.mp4` | New 300-second AI-narrated public-app demo. Team must replace its first six visual seconds with an actual browser URL/app segment for R6. |
| Historical demo/evidence | `demo-script.md`, `evidence/public-verification.md`, `public-checks.json`, `video-verification.md`, older screenshots | MVP recording outline and earlier deployment checks. Do not label them the final-app recording or acceptance run. |
| Historical member cases | [cases/README.md](../cases/README.md), [cases/CLAIMS.md](../cases/CLAIMS.md), five individual PDFs | Authorship/source judgments from Module 11, preserved unchanged. Refreshed final narratives are in validation Part 2. |
| Compatibility case check | `cases/check_theo_credits.py` | Restored command referenced by Theo's earlier PDF, now reading the current data. Maintained cross-check evidence is also in `scripts/validate_cases.py`. |
| PDF builder | `scripts/build_validation.py` | Builds both root PDFs from their Markdown sources; authoring dependencies remain separate from app dependencies. |
| Feedback and release tasks | `change-requests.md`, `FINAL_STATUS.md`, `SUBMISSION_CHECKLIST.md` | Request history/current implementation, unresolved R6/R7 and submission actions. |
| Earlier vision/design | `project-vision.md`, `00-vision.md`, `objectives.md`, `data-fit.md`, `alternatives.md`, `auxiliary.md`, `technical.md`, `01-design.md` through `06-dashboard.md`, `one-shot-prompt.md` | Historical research/specifications. Current code, final validation and evidence describe the delivered behavior. |
| Professor baseline | `BUILD_REPORT.md`, `PROF_BUILD_README.md` | Starting-build context, not evidence that final features were verified. |

Generated environments, caches and PDF/video intermediates stay local and are
excluded from git. Final public captures are in `screenshots/`; older public
captures remain in `evidence/public-screenshots/`. Deleted historical external case
assets are not claimed to exist; the preserved individual PDFs contain their own
screenshots. Do not commit raw data into the submission merely to satisfy R7:
preserve the original separately and provide a reproducible access/check route.
