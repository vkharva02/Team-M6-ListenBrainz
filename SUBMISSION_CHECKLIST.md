# MVP completion and submission checklist

Due before Quiz 11; planned Monday November 9, 2026. Confirm exact calendar time.
One teammate submits the repository ZIP for the team.

## Deploy

- Review the app and definitions together. Review credit identities; matching words
  alone are insufficient.
- Commit and push reviewed code, data pointers, dependency files, tests and evidence
  to the TEAM repository. Local edits are not on the host until pushed.
- Deploy `dashboard.py` from `main`, matching the verified local Python minor
  version. Dependencies and prepared runtime data are included. No external database
  or secrets are needed for this app.
- Follow [Streamlit's deployment guide](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app).
  A repository administrator connects the repository and chooses public access.
- Test incognito without login: every workspace, common/empty/small selections,
  credit groups, downloads, performance and concurrent users.
- Repeat `evidence/number-checks.json` selections against the hosted app; resolve
  local/live differences and record screenshots with selections visible.
- Add the actual URL to the README. Keep the app working through December 16;
  check/wake it before deadlines/reviews.

## Complete validation and cases

- Each member claims a distinct specific person AND decision, with at least two
  freely accessible sources about context and alternatives.
- Capture screenshots from the PUBLIC app, stored in `screenshots/`. Local preview
  images are not submission evidence.
- Interpret each result: does the metric fit, who is missing, outside factors,
  misreadings, alternatives and a justified prove-or-break verdict. Include hard cases.
- Include every member's case in Section 2 of `validation.md`; team members must
  understand and defend all choices, claims and numbers.
- Finish intro and exactly four sections in order: `1. Design`, `2. Cases`,
  `3. Numbers`, `4. Tests`. Export root `validation.pdf` and check readability at
  normal zoom. No page limit. Markdown alone does not meet the PDF requirement.
- Each member separately uploads their own case PDF to Brightspace before Quiz 11.

## Record the demo

- Follow `demo-script.md`: approximately five minutes of screen plus narration,
  showing a real user's decision answered on the LIVE app with readable numbers.
- Make it useful and compelling for the intended user; explain selections.
- Upload to YouTube as Unlisted; test without login; put the actual URL in README.

## Package

- Root `README.md`: vision/users/decision, public app/video links, data coverage and
  reduction effects, laptop run instructions. Root `validation.pdf`: completed evidence.
- Remove draft placeholders and review what peer reviewers will receive.
- Everyone commits/pushes final work. Ensure runtime data and all required files
  are committed, then pull and verify the final combined version.
- Each file must fit GitHub limits. Exclude credentials, `.venv`, caches and unused raw data.

```sh
git pull
git archive --format=zip -o team-repo.zip HEAD
```

- Inspect the ZIP contents; git archive omits uncommitted/untracked work. Keep ZIP
  at or below 2 GB. One teammate uploads to Brightspace -> Hand In Work before Quiz 11.
- Confirm the uploaded file opens with required files and functioning public links.
- Only the submitted code/app/video state at the deadline counts; later changes do not.
