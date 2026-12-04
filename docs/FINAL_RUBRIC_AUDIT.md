# Final rubric audit - December 3, 2026

**Audit snapshot before final video and PDF integration.** The subsequent package includes R6 footage and the #2828 R7 addendum. See [current status](../FINAL_STATUS.md).
This is a requirements/evidence audit, not a grade prediction. The professor grades
what the submitted app, video and PDFs actually do. Reporting a fixable missing
requirement does not satisfy it. Prior estimates of percent complete describe
work finished, not rubric points earned.

Reviewed against the supplied Team final product handout (05-final.pdf, Sections
1-4) and Team M6 MVP feedback report (13 numbered required Done when points and
8 optional items). Repository baseline: b576774. No teammate updates were present
on origin/main at this review. No app-source changes were made by this audit.

## Fresh public-app check

On December 3, a new anonymous Chromium session found the app sleeping, woke it
through its public button, and passed four focused checks: no-auth app load, v2
source and visible dominant-day warning, opening-case/export values (Taylor Swift
3,397 plays/570 accounts; BTS 177,913/727), and no displayed app exception.
[Actual smoke record](../evidence/pre-submission-smoke.json). This does not
certify future availability or replace R6/R7.

## Required feedback points

| Point | Current evidence/status |
|---|---|
| R1.1 a-b | Addressed: Theo's compatibility check script exists; CR-13 is logged; refreshed validation describes current built features. |
| R2.1 | Addressed: selected-result dominant-day count/share and one-increment warning beside results. |
| R3.1 | Addressed: explicit no-activity guidance in both named views, with regressions and public checks. |
| R4.1 | Addressed: Design names the catalog analyst switching from manual Excel credit/account reconciliation, the task gained, and alternatives' advantages. |
| R5.1 | Addressed: v2 normalizes HTML entities and identified invisible noise; full seven-column v1-v2 reconciliation recorded. This is not R7. |
| R5.2 | Addressed: plain Remaining listeners headings. |
| R6.1 | **OPEN:** current video contains a typed URL overlay, no native browser address bar. Team owns the real-window recording. |
| R7.1 a-d | **OPEN overall:** independent original-file checker is implemented; definitions, snapshot and prepared-record inspection exist. Original file/provenance and actual raw-to-app outputs are missing. Prepared comparisons and synthetic tests do not complete a-c. |
| R8.1 | Addressed: 14 deliberate calculation mutations caught; validation copies their actual failing assertion excerpts. |
| R8.2 a-e | Addressed: all five hardening headings report what was tried/found/fixed and limits; tests include actual runtime data and regressions. |
| R9.1 | Addressed: Select all cap/notice explicit; exercised on public app. |
| R10.1 | Addressed: equal-listening context and small-account explanation by affected shares; range assumptions stated. |
| R11.1 | Addressed: ordered credit contributions and pre-inclusion preview, including new accounts, concentration and dates. |

Supporting records: [independent review](../evidence/independent-review.json),
[final tests](../evidence/final-tests.json), [mutation evidence](../evidence/mutation-checks.json),
[36 real-data checks](../evidence/hardening-checks.json),
[23 public checks](../evidence/public-final-checks.json),
[document review](../evidence/final-document-review.json),
[media review](../evidence/demo-verification.json),
[source status](../evidence/source-data-status.json).
The 85-test run and broader public checks are the recorded November 30 results;
they are not represented as new runs. This audit rechecks deliverable hashes and
tracked status. The separate pre-submission smoke record states its actual time,
selection and limited scope.

## Twelve rubric criteria

| Criterion | Evidence present / remaining condition |
|---|---|
| 1 Clear video | New 300-second live-app demo, timed narration, readable baseline/group/contribution results and explicit limitation. **R6 real address bar still required; team must watch all final footage and narration after editing.** |
| 2 Compelling video | Named catalog analyst, exact-vs-reviewed-scope options, chosen reporting scope, app-supported counts and metadata/rights next step. Team must confirm final edit preserves these. |
| 3 Useful/easy app | Guided lookup, named examples, plain formatted units, scoped results, dominant day, no-data and small-count guidance. Tested evidence exists; professor's live use remains decisive. |
| 4 Design defense | Validation Part 1 covers features, defaults/thresholds, named alternatives, reasons, omitted features and user worth switching for. |
| 5 Realistic cases | Five distinct cases with final-public-app screenshots and visible selections; next actions and assumptions/sources. Authors still need to review and own them. |
| 6 Interpretation | Case-specific limitations, counts behind comparisons, dominant-day explanations and bounded decisions. Authors must verify claims and cited support before hand-in. |
| 7 Verified results | **Blocked by R7:** original-file-to-app check has not run. Prepared-input SQL and encoding migration are insufficient under this criterion. |
| 8 Tests/hardening | Recorded 85 passed, 14 caught mutations, runtime-data tests, state/export regressions, no MVP tests removed, five separate hardening headings and independent repair/recheck. Original-data problem remains explicitly open. |
| 9 Robust app | 36 local real-data checks and 23 prior public checks recorded. Recheck hosted/local result agreement after the last change; fix any new error and add suitable regression coverage. |
| 10 Required points | **Incomplete:** R6.1 and R7.1 remain required. Missing source access is not an inherent-data justification or automatic waiver. |
| 11 Response letter | R1-R11/O1-O8 responses and subchecks present with locations. Honest missing-input disclosure does not supply an accepted reason for leaving a required point undone. Update after R6/R7 are actually resolved. |
| 12 Overall quality | Specific gain over manual account-count addition: exact baseline beside reviewed union without double counting, with inspectable contributions. Final credibility still depends on source verification and team review. |

Optional items need an honest response, not every suggested feature. Current
letter explicitly describes partial/declined work: extra historical data (O2), a
full song rollup (O5), external audience benchmark (O6), automatic capitalization
merging/sibling notices (O7), and accent-insensitive search (O8). Do not claim
these features exist. None substitutes for fixing a misleading result.

## Finish in this order

1. **Recover the unchanged original source (R7).** Ask the original downloader for
   dump `listenbrainz-listens-dump-2731-20261019-000003-incremental`, specifically
   `listens/2026/10.listens`, or its original archive. Preserve original bytes and
   actual filename/size/download date; if the date is unknown, disclose it. The
   expected SHA256 is in [source status](../evidence/source-data-status.json).
   Use the commands in [FINAL_STATUS.md](../FINAL_STATUS.md) to collect current
   app values and run the independent checker. Show actual original/app values
   side by side in validation Part 3, explain all differences and fix errors. If
   recovery fails, contact the professor promptly for an acceptable resolution;
   do not assume permission to skip R7. A new dump or course sample is not a check
   of this app's source.
2. **Supply real address-bar footage (R6).** The team opted to record it. Show the
   real browser window with the README's public URL and loaded app, e.g. for the
   first six seconds. Six seconds is our editing plan, not a handout minimum.
   Keep original audio/timing when replacing the opening; keep the total about
   five minutes. The current root video is 18.2 MB, below the 100 MB commit limit.
   Watch the entire edited export and verify narration/action/number alignment.
3. **Refresh the final evidence and PDFs.** Record actual R6/R7 completion in the
   media/source status, README, validation and response. Rebuild both PDFs and
   inspect every page. Re-run affected tests for any new app fix; do not retain
   old counts/screenshots/video if source verification changes a main result.
   Each author reviews their case's sources, assumptions, counts and next step.
4. **Final deployment/package check.** All members commit/push. Pull the agreed
   final main, confirm the public app anonymously, compare at least one main
   result with the submitted local app, and check video playback. Regenerate ZIP
   from that commit; verify root `README.md`, `validation.pdf`,
   `response-letter.pdf`, `demo.mp4` (or `.mov`), code, runtime data and dependencies.
   Exclude environments, caches and secrets. The existing working ZIP is not an
   approved final ZIP and becomes stale after any further commit.
5. **Hand in.** One member uploads the team ZIP to Brightspace -> Hand In Work
   by **Friday, December 4, 2026 at 6:00 p.m. Pacific**. Only submitted work counts.
   Keep the public app accessible without sign-in and unchanged until the grade
   email arrives, December 16 at the latest.

The handout allows AI writing; team responsibility for every supported claim
remains. No final grade or claim of full compliance is made by this audit.
