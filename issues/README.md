# Local browser test issues

Tested November 23, 2026 in the local browser at `http://127.0.0.1:8501/`, repository commit `9323d31`, data version `20261019-v1`. Unless stated otherwise, playback dates were September 20–October 19, 2026 UTC. Findings below are UI observations, not independent checks of the original ListenBrainz data. The hosted app was not tested. Screenshots can contain public ListenBrainz account labels; avoid sharing without checking them.

## 1. Reviewed credits disappear when changing workspace

**Status:** Newly reproduced locally; not found in the M6 feedback report or change-request log reviewed for this session. The original separate peer-review attachment was not available.

**Steps:** Choose the Taylor Swift/BTS comparison, open Credit groups, and add `Taylor Swift, Bon Iver`. The group shows 3,411 plays and 574 accounts versus the exact credit’s 3,397 and 570. Open Overview, then return to Credit groups.

**Observed:** The collaboration is no longer selected and the group silently resets to 3,397 plays and 570 accounts. An analyst can return expecting the earlier scope and report a different result.

**Expected:** Preserve the reviewed selection across workspace changes, or clearly notify the user that it was cleared.

**Evidence:** [Before](credit-scope.jpg) and [after](credit-reset-after.jpg).

## 2. Listener detail does not follow its artist selector

**Status:** Previously found in our browser session; not found in the M6 feedback report or change-request log reviewed here.

**Steps:** Select Taylor Swift and BTS. In Overview choose Taylor Swift in Listener detail artist and click Top 10 listeners. Change the selector to BTS without clicking the button again.

**Observed:** The selector says BTS while the open table is still labeled Taylor Swift. Clicking Top 10 listeners again updates the table. The table is labeled correctly, but a reader can miss the mismatch.

**Expected:** Update or close the old detail when the selection changes, or clearly indicate that the button must be pressed to load the newly selected artist.

**Evidence:** [Selector and table](listener-selector-mismatch.jpg); [detail table](listener-detail-table.jpg).

## 3. A 100% top-10 share from one account lacks an explanation

**Status:** Known feedback R10.1.

**Steps:** Search and select the exact credit `The Arcade Fire` for the default dates and open Overview.

**Observed:** The result has one play and one account, with an original top-10 share of 100%. The arithmetic is correct, but no nearby explanation says the share is automatic when every account fits in the top ten.

**Expected:** Warn, hide or explain that a top-10 share for a very small group is not useful evidence of concentration.

**Evidence:** [Counts](small-audience-counts.jpg) and [share](small-audience-share.jpg); the narrow table required horizontal scrolling.

## 4. Overview does not show the degree of one-day dominance beside the result

**Status:** Known feedback R2.1.

**Steps:** Choose the Taylor Swift/BTS example. Read Overview, then choose Daily activity and Taylor Swift.

**Observed:** Overview shows 3,397 Taylor Swift plays and warns that completeness is unknown, but does not say almost all plays are from one day. The daily chart shows 3,232 on October 18, about 95% of the total. The daily view also warns that a spike may reflect submitted histories.

**Expected:** Make the relevant one-day concentration or coverage limitation visible where users interpret plays and shares.

**Evidence:** [Overview](overview-coverage.jpg) and [daily chart](daily-spike.jpg).

## 5. Reviewed-credit list is ambiguous

**Status:** Known feedback O4 and CR-14.

**Steps:** In Credit groups for Taylor Swift, add `Taylor Swift, Bon Iver`.

**Observed:** The included-credit line reads `Taylor Swift, Taylor Swift, Bon Iver`; commas serve both as separators and as part of a credit name. A reader copying the scope may not know where a credit ends.

**Expected:** Display each included credit separately or use an unambiguous representation.

**Evidence:** [Credit results](credit-scope.jpg).

## 6. Raw column names in Remaining listeners

**Status:** Known feedback R5.2.

**Steps:** Choose Taylor Swift and open Remaining listeners; scroll the table horizontally.

**Observed:** The table exposes `rank` and `most_played_track_plays` as headings rather than plain labels.

**Expected:** Give all displayed columns plain, understandable names.

**Evidence:** [Track-plays heading](remaining-column-label.jpg); `rank` was also visible during the session.

## 7. Overview CSV omits displayed post-exclusion values

**Status:** Already described in the M6 feedback report’s hardening details.

**Steps:** Select Taylor Swift and BTS in Overview, turn on top-10 exclusion, and download the audience comparison CSV.

**Observed:** The app displays remaining plays and remaining accounts (Taylor Swift 1,840/560; BTS 158,709/717). The downloaded CSV includes original totals and `scope` = `Original exact credit`, but no remaining-play or remaining-account columns or exclusion-toggle field. The scope label reduces ambiguity, but a user expecting the displayed comparison cannot retrieve those values from this download.

**Expected:** Make export scope unmistakable and provide the displayed remaining values, or clearly explain that the export contains original figures only.

**Evidence:** [Remaining columns on screen](export-remaining-columns.jpg) and [downloaded CSV](audience-comparison-export.csv).

## Checks that behaved as expected

- Mitski Audience patterns showed 195 accounts: 140 with one observed track, including 119 one-play accounts and 21 repeat single-song accounts.
- Taylor Swift’s Remaining listeners showed 1,840 plays and 560 accounts; pagination advanced from page 1 to page 2.
- Identical date periods produced identical play totals, zero differences and an overlap warning.
- Searching a nonexistent artist showed a no-match message and retained the previously selected artists.

## Scope and remaining work

This was a focused interactive pass through comparison, exclusions, listener details, credit grouping, daily coverage, identical periods, unknown search and an Overview export. It did not exercise every one of the 36 planned checks: invalid and unequal date ranges, all empty states, stress/load recovery, most exports and all ten analyst scenarios remain to be tested. No source-code fixes were made.
