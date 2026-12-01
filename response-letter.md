# Team M6: response to MVP feedback

**Final-product implementation response | November 30, 2026**

Thank you for the professor and peer feedback. We retained the app's bounded role: an independent-label analyst can inspect observed account activity and reporting scope alongside authorized platform and label evidence. We fixed the required app issues, integrated the teammates' changes and used an independent agent to reproduce failures and recheck the repairs. We did not turn one submission extract into a complete audience estimate.

**Evidence status.** The code and prepared-data checks are implemented. A fresh unsigned-in Chromium session completed 23 passing checks on the final public app, including all five case captures, actual controls and public CSV resources. The serialized final suite in `evidence/final-tests.json` reports 85 passed in 5.77 seconds, exit code 0. R7 remains unmet because the unchanged original dump member has not been recovered; the independent checker is ready but has not run on that file. The new five-minute AI-narrated video is exported and its full media stream decodes successfully, but R6 remains unmet until the team supplies its real browser address-bar segment. Team members must review the refreshed case judgments. We do not label the whole final complete while these required points remain open.

This letter follows the feedback's R1-R11 and O1-O8 order and preserves its point numbers. `validation.pdf` uses the final headings 1. Design, 2. Cases, 3. Results, 4. Tests and hardening. Relative evidence paths refer to the submitted repository. App evidence refers to the README's public link; local tests are identified separately.

## Required items

### R1. Correct these statements

**R1.1 a - Theo's check script.** Restored `cases/check_theo_credits.py` as a compatibility entry point so the command printed in the historical case is present and runnable. The maintained current calculations are in `scripts/validate_cases.py`, with `evidence/case-checks.json`. Refreshed validation Part 2.5 and Part 3 identify which check was run and its prepared-data scope; they do not call it an original-publisher-file verification. The old individual PDF remains historical source material rather than the final case screenshot.

**R1.1 b - CR-13 reference.** Restored CR-13 in `change-requests.md`. The final case explains that the per-credit contribution and candidate-preview feature is implemented rather than claiming it is still absent. CR-11's intensity/context, CR-12's repeat share and CR-14's readable scope/difference have also been implemented in final code. The letter and validation distinguish the original requests from the final behavior, preserving the historical individual PDFs. See validation Parts 1, 2.5 and 4, `dashboard.py`, `src/explore.py` and the change-request log.

### R2. Say that the dates hold in effect one day of plays

**R2.1 - Implemented beside selected results.** A visible one-increment warning and a selected-artist dominant-day caption now accompany results, without requiring the coverage expander. They report the actual selected date/count/share rather than repeating a global percentage for every filter. With the first case's dates, Taylor Swift shows October 18 supplying 3,232/3,397 plays (95.1%), and BTS 172,979/177,913 (97.2%). Reviewed groups use their group's activity; Compare periods also exposes Period 2's context. Missing playback days are not labelled no listening.

**Evidence:** `src/views.py:render_observation_context`, `src/explore.py:observation_summary`, `tests/test_final_app.py`, `evidence/final-code-results.json`, validation Parts 1-3 and the final public case captures and `evidence/public-final-checks.json`. The independent reviewer tested weighted dominant-day counts; an intentional row-count error is caught in `evidence/mutation-checks.json`.

### R3. Say when an artist has no plays in the selected dates

**R3.1 - Implemented in both named screens.** Exclusion sensitivity and Audience patterns now give an artist/date-specific no-activity message rather than showing an unexplained zero/undefined summary. Empty artists are excluded from the pattern result table, and the repeat cohort stops when there is no selected activity. The message describes observations in the data, not an assertion that nobody listened.

**Evidence:** `src/explore_views.py:no_activity_message`, `tests/test_explore_empty_states.py`, the all-workspace empty-date checks in `evidence/hardening-checks.json`, and validation Part 4, Unusual selections. The public browser record confirms both named screens with The Arcade Fire on February 13, 2005, showing a clear artist/date no-activity message.

### R4. Name a user for whom the app is worth switching to

**R4.1 - Revised design defense.** Validation Part 1 now names a catalog analyst who manually reconciles ListenBrainz credit/account lists in an Excel worksheet. For comparing an exact credit to a reviewed union, switching avoids manually reconciling shared accounts while keeping the baseline, contributions and provenance visible. Elena's 1,105/441 versus 1,173/479 comparison demonstrates the gain. The worksheet workflow is explicitly a design assumption, not an interview claim or measured time saving. The app is not proposed as a replacement for authorized Spotify audience reports, campaign evidence or release/rights records; the named comparison says where those alternatives are better.

**Evidence:** validation Part 1, A task worth switching for and the named-alternatives table; Elena and Theo cases in Parts 2.4-2.5.

### R5. Clean the artist names and the table labels

**R5.1 - Implemented with a traceable v2 data migration.** Artist normalization decodes HTML entities and removes identified invisible formatting noise while preserving meaningful joining characters and distinct credit identities. We publish `prepared/20261019-v2` and point `prepared/current` to it. Independent comparison of all seven weighted columns after the documented encoding transform finds zero mismatches with v2. Total plays/accounts remain 3,982,075/24,168; only equivalent credit encodings coalesce.

The all-date checks show Mumford & Sons now has 1,244 plays from 91 accounts rather than separate 890/90 and encoded 354/1 results; Eric Clapton has 1,247/120 rather than 1,246/119 plus a one-play format-noise credit. We do not automatically merge different performers merely because their names differ only by case.

**Evidence:** `src/prepare_data.py:artist_label`, `scripts/normalize_prepared_artists.py`, `tests/test_prepare.py`, `evidence/data-version-change.json`, validation Parts 1 and 3. This bridge does not replace the missing original-file check in R7. It also explains why Elena's selected collaboration group changes by one play/account from the MVP.

**R5.2 - Implemented plain headings.** Remaining listeners now labels the columns Rank after exclusion and Most-played track plays rather than exposing `rank` and `most_played_track_plays`. Other table headings retain their plain units and names.

**Evidence:** `src/explore_views.py:remaining_panel`, the remaining-column regression in `tests/test_final_app.py`, validation Part 4, Consistency.

### R6. Show the address bar in the video

**R6.1 - Unmet; team-owned address-bar segment.** The old MVP recording does not satisfy this point. Root `demo.mp4` is a new 300-second, 1920-by-1080 AI-narrated recording of the final public app. All 9,000 video frames and its audio decode successfully; 19 narration cues have no overlap. `evidence/demo-verification.json` records these checks and the five-part editing method. The public-browser check confirms that no native address bar was recorded. The team explicitly chose to supply this segment: record approximately six seconds of the real Chrome window showing the README's live URL and the app, then replace the prepared demo's first six seconds, preserving coherent narration, runtime and readable results.

A drawn URL banner or page screenshot does not count. The completed final file must be watched to verify the actual address bar, all narrated screen actions, chosen reporting scope, supporting counts, limitation and next action. `evidence/public-final-checks.json` records `native_address_bar_recorded: false`, so this letter does not claim R6 done. Once the team replaces the opening, it must update the media verification and this response to describe the actual completed recording.

### R7. Check your main results from the publisher's original file

**R7.1 - Unmet dependency, not claimed complete.** The original dump member is missing. We implemented the independent streaming checker, refusal tests, app-snapshot producer and prepared-data comparisons, but none is represented as an original-file run. Losing access to the file is not an inherent dataset limit and is not offered as one of the four accepted reasons for leaving a required point unsolved. The team must recover the file or obtain an acceptable alternative with the professor before claiming completion.

**R7.1 a - Original input and independent command.** `scripts/verify_original_data.py` accepts the unchanged `listens/2026/10.listens` member of dump 2731 and pins its recorded SHA256. It imports no app code and independently validates records and computes metrics from source JSONL bytes. Original file name, size, hash, actual download date if known and verification timestamp are recorded separately. The original size/download date have not been recovered; neither is invented. A course sample or newer dump fails the pinned hash. Validation Part 3 gives the publisher route and command. `evidence/source-data-status.json` explicitly states `blocked_missing_original_file`.

**R7.1 b - Main-result coverage.** The implemented checker covers the opening Taylor Swift/BTS workflow and the case/video families: weighted plays, distinct accounts, top-ten ranking/share, retained counts, sensitivity, daily activity, peak days and heavy account-days, tracks, single-song partition/cohort, periods, reviewed unions and ordered per-credit additions. The separate producer `scripts/collect_app_comparison.py` collects 294 app values across 19 result structures. Its app imports are deliberate and are not inside the independent checker. Coverage is implemented and synthetically tested; no source output exists yet.

**R7.1 c - Side-by-side output.** After original computation only, the checker can read the actual-app snapshot and report independent original value, app value and pass/fail for every listed comparison. It can also verify canonical labels/track keys and weights against prepared rows; split false track identities are refused. Today's side-by-side validation table is explicitly labelled an independent prepared-input SQL check, not an original-file result. The final original-output table remains unavailable until recovery and execution. Schema integration over prepared data agreed for all 294 fields; that integration check is not R7.

**R7.1 d - Inspect opening records.** Validation Part 3 now shows the nature of several BTS records behind the opening workflow: account 139798 on October 17 has displayed track aggregates for Aliens, Body to Body, FYA and Like Animals, each with weight 1 in the inspected rows. A separate October 18-19 drill-down has 37 track keys/6,056 plays, including Into the Sun at 736. The document explains that rows are day/credit/account/track aggregates, not verified people, ordinary continuous listening sessions or independently verified recordings. These are prepared-record inspections; original-record inspection remains part of the missing original-file run.

### R8. Show that tests catch errors, and report hardening

**R8.1 - Implemented failing-calculation evidence.** Added cross-day/multi-track fixtures that distinguish distinct tracks/accounts from row counts. The isolated mutation runner deliberately changes one calculation per copy and captures actual failing pytest output; collection failures do not count. All 14 targeted errors are caught, including the professor's two `nunique`/`count` examples. Validation Part 4 maps each listed main-result family to a deliberate error and copied assertion excerpt, with full commands/output/source hashes in `evidence/mutation-checks.json`. The delivered app remains unmutated. The separate serialized full-suite run reports 85 passed in 5.77 seconds in `evidence/final-tests.json`; mutation failures are deliberately incorrect copies, not failures of the final app.

**R8.2 a - Heavy everyday use.** Validation Part 4 reports three cycles through all seven workspaces on real data. Independent probes reproduced lost reviewed-credit selections and stale listener detail; both were fixed, given permanent regressions and rechecked. Durable scope state and the current selector now determine what is shown. See `evidence/hardening-checks.json` and `evidence/independent-review.json`.

**R8.2 b - Unusual selections.** The report covers no selection, no-match search, incomplete dates, empty-data dates across all screens, unequal/overlapping intervals, candidate preview and the selection cap. Empty results say what was observed; invalid ranges are prevented or explained, and unequal-period percentages are N/A. See `tests/test_final_app.py`, `tests/test_explore_empty_states.py` and the real-data hardening record. We do not imply that every possible value/browser has been tried.

**R8.2 c - Tiny groups.** The report covers one-account and fewer-than-ten cases. Equal-listening context explains automatic 100% top-ten shares; the single-song range caption states its assumptions and does not claim market uncertainty. We corrected its one-track versus multiple-track example. Majority-removal warnings remain. See `tests/test_small_audience.py` and validation Part 4, Tiny groups.

**R8.2 d - Data problems.** The report covers encoded/invisible names, impossible/missing required fields, retained repeated submissions, shared accounts, historical imports and heavy days. The encoding migration is independently reconciled in all seven weighted columns. Original-source equality remains explicitly unverified. Case-only names are not blindly merged; identity, population coverage and intent are stated limits. See `tests/test_prepare.py`, `tests/test_original_verifier.py` and `evidence/data-version-change.json`.

**R8.2 e - Consistency.** One unformatted comparison now feeds both Overview and CSV, including selected zero rows, retained columns and an exclusion-state flag. Credit scope is one label per line and differences are explicit. The record checks Taylor's exported 1,840 retained plays/560 accounts and current selector/detail alignment. Cases use v2 Gaga counts. The new unsigned-in public session verifies the case screenshots, retained export and current selector/detail against v2. The new video passes its full-stream media decode and cue-timing checks; the team-owned R6 opening and final team playback review remain open. See `tests/test_final_app.py`, `evidence/final-code-results.json`, validation Part 4, Consistency, and `evidence/public-final-checks.json`.

### R9. Say when Select all keeps only ten artists

**R9.1 - Implemented explicit behavior.** The Artists picker now states beside the control that Select all keeps at most ten shown options, not every match. When ten are selected from more shown options, a visible notice says only ten are included and instructs the user to remove an artist to choose another. The ten-artist cap is retained to keep the intended bounded workflow usable; neither the screen nor an export claims all search matches were selected.

**Evidence:** `dashboard.py`, `tests/test_final_app.py:test_limit_is_explained_before_and_after_ten_selected`, validation Part 1's defaults/thresholds and Part 4's Unusual selections. The actual public-browser Select all check found 50 search matches, ten selected artists, a visible ten-selected notice and ten CSV rows. This supplements AppTest, which alone would not establish frontend widget behavior.

### R10. Warn about shares from very few accounts

**R10.1 - Implemented contextual measures and explanation.** Overview shows the equal-listening top-ten share and explains that both shares must be 100% with ten or fewer accounts. Audience patterns shows its illustrative Wilson range with conditional examples and explicitly says accounts are not a random audience sample and missing coverage is not measured by that range. Zero denominators do not yield a numerical share. The original share/count definitions are preserved.

**Evidence:** `src/analysis.py`, `src/explore.py`, `src/views.py`, `src/explore_views.py`, `tests/test_small_audience.py`, the tiny-group hardening checks and validation Parts 1 and 4. The independent reviewer identified and rechecked the corrected one-account caption.

### R11. Show what each added credit brings, or change Theo's case

**R11.1 - Implemented contribution and pre-inclusion preview.** Credit groups now exposes plays, distinct accounts, accounts new to the current ordered group, top-account plays/share and observed first/last playback dates for added credits. A candidate preview lets the analyst inspect an unselected candidate without changing exact/group totals. The caption explains order dependence and requires identity/rights review. Theo's case is refreshed to use this final feature rather than concluding that the figures are missing.

Over all observed dates, The Arcade Fire supplies 352 plays/4 accounts, 3 accounts absent from the exact credit; its top account supplies 326 plays (92.6%). The credit spans January 9, 2007-October 18, 2026, while that top account's 326 plays date to 2007-2012. These are historical observations, not current reach. The exact result remains available.

**Evidence:** `dashboard.py`, `src/explore.py:credit_review`, credit-review/preview regressions, `evidence/final-code-results.json`, validation Part 2.5 and the final public Theo contribution/preview captures and `evidence/public-final-checks.json`. The ordered full contribution structures are included in the app snapshot for later independent original-file comparison.

## Optional items

### O1. Plays per account and very heavy account-days

**Implemented.** Overview now shows original plays per observed account, including Taylor Swift 5.96 and BTS 244.72, and preserves the original scope when exclusion is on. Visible coverage context reports account-days above 960 plays and their contribution without inferring bots, duration or intent. BTS has 16 such days/24,273 plays in the selected dates. The plays remain counted. See validation Parts 1-3, `src/views.py`, `src/analysis.py`, `tests/test_final_app.py` and mutation evidence for the denominator.

### O2. More days of data

**Not adopted for this final.** We retain the historical source extract rather than substitute a newer dump and describe it as the old data. Expanding to a newly collected multiweek series would change the source scope and all dependent cases, verification and video. The chosen final task is inspectable reporting scope within this extract; prominent one-day/coverage context is therefore mandatory and implemented. This is a scope decision, not a claim that a longer series is impossible or that the current source is complete. A larger historical collection remains future work. Recovering the original existing dump for R7 is still required.

### O3. Reading Compare periods

**Implemented the main safeguards and strengthened Nora's case.** Percentage changes are N/A for unequal interval lengths or zero baselines; absolute counts/differences, inclusive day lengths, overlap and unknown-coverage warnings remain. Nora now notes that all-artist accounts jump from 69 to 24,161 across her two periods and that her later 23 plays occur on only two playback days. That makes the observation-artifact alternative concrete. We do not convert the counts to daily audience growth or claim two equal-length periods have equal coverage. See `src/explore.py:period_comparison`, `src/explore_views.py:periods_panel`, the final-app period tests and validation Part 2.2.

### O4. Credit groups: included-credit list

**Implemented.** Each included credit is shown on its own line, preserving commas inside a label. Both baseline and reviewed scope remain visible; credit count and added reporting-scope plays/accounts are explicit in the output/export. Elena's final difference is +68 plays/+38 accounts after normalization. See validation Part 2.4, `dashboard.py`, the scope/preview tests and CR-14.

### O5. Single-song listening: repeat share and songs

**Partly adopted; remaining feature declined.** Added repeat-single-song share with all original observed accounts as denominator: Mitski 21/195 =10.8%, separate from 140/195 =71.8%. It is included in the summary CSV and remains original when exclusion is on. The complete repeat table and original top-account track detail remain available. We did not add an artist-wide song rollup across every single-song account in this final. That new view could aid a song-selection question, but is not required for Lena's chosen research-screening decision; she does not select a campaign song from this cohort. We make no claim that the app currently provides that rollup. See validation Part 2.3, `src/explore.py:single_song_summary`, `src/explore_views.py:patterns_panel` and CR-12.

### O6. Missing audience and Theo's rank move

**Partly adopted.** Theo now states the current normalized-data count: 25 other credit strings have 107-110 accounts immediately above Arcade Fire's 106. Four additional accounts can therefore matter to an assumed shortlist, but one dominant playback day cannot establish rank stability. The feedback's earlier count was 24 under v1; we do not copy it into v2. See `evidence/final-code-results.json` and validation Part 2.5.

We did not present the feedback's historic external weekly-listener API value as a newly verified benchmark. A full-week mapped-artist audience and one-increment exact-credit observations are not like-for-like. The cases state whose listening is absent from the extract and name sources/fields for missing coverage, access and outside factors. No new external population estimate or private-report comparison is claimed. Obtaining a comparable population benchmark remains useful future work rather than evidence fabricated for this release.

### O7. Names that differ only in capitals

**Automatic merging not adopted.** We fixed encoding-equivalent names under R5.1, but retain case-distinct credit identities because similarly spelled names can be different performers. Credit groups can combine explicitly reviewed labels. We did not implement a comprehensive case-only-sibling notice in this final, and do not claim that exact-key totals equal all activity belonging to a verified artist. The exact-credit scope, text-match/identity warning and alternative metadata review remain visible. See validation Part 1 and the identity limits in each credit case.

### O8. Finding the artist and right screen

**Example navigation fixed; accent-insensitive search not adopted.** Explore single-song listening now opens Audience patterns, and the small-audience example opens Exclusion sensitivity. Literal case-insensitive search still requires an appropriate spelling/accent or narrower text query; it is not advertised as accent-insensitive or identity resolving. Broadening search is a useful usability enhancement, but we did not merge identities or claim this unsupported search behavior. The no-match message preserves current selections and instructs another search. See `dashboard.py:choose_example`, the example/workspace behavior tests and validation Part 1.

## Final evidence and remaining requirements

Final public case captures and the 23-check unsigned-in browser record are complete. The original source for R7 and the actual address-bar recording for R6 remain the two unmet required inputs. The new 300-second AI-narrated demo export is present; all 9,000 frames and audio decode successfully, with 19 non-overlapping narration cues. Its five-part script and media checks are committed, but its opening must still be replaced with the actual browser-window segment. Team members must review the metrics, refreshed cases and final response, then supply/review the video opening and recover the source or discuss a supported alternative with the professor. The final ZIP must contain root README, validation, response letter and the actual demo video, plus reproducible code/data/tests. Its deployment must match the ZIP and remain unchanged and anonymously accessible until the grade arrives, December 16 at the latest.
