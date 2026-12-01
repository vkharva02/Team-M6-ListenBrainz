# Change requests

Our team's log of what we found and what should change, kept in the top folder of our team repo
from Module 9 to Module 13. Pull before you edit it and push soon after.

- For each finding, copy the request template below to the end of this file, give it the next
  number and fill in every field.
- Never delete a request. When it is built, set its status to `built` with the commit; when the
  team decides against it, `declined` with the reason.
- When this file gets long, ask Codex to move the built and declined requests into a dated file
  in `change-requests-archive/` (for example `change-requests-archive/2026-11-02.md`) and leave
  only the open ones here. Numbers continue; never reuse one.

Request template:

```markdown
### CR-NN: short title

- **From:** name, YYYY-MM-DD
- **Part:** the feature, number or function
- **Evidence:** what you did and saw: the input, what you expected, what the tool gave
- **Change:** what should change, in a sentence or two
- **Priority:** high, medium or low
- **Status:** open
```

A filled request (from the class lottery app):

```markdown
### CR-01: chance above 100% with two slots

- **From:** Ana, 2026-10-21
- **Part:** `odds` (the chance of selection by wage level)
- **Evidence:** one person at Level I and one at Level IV, two slots. Both must be selected,
  so each chance is 1. `odds` gave 0.4 and 1.6.
- **Change:** select each person at most once (without replacement), so no chance passes 1.
- **Priority:** high
- **Status:** open
```

## Requests

<!-- Add new requests below this comment, at the end of the file, newest last. -->

### CR-01: Inspect the listeners remaining after exclusion

- **From:** Vishnu Kharva, 2026-10-25
- **Part:** Top-account exclusion and listener detail
- **Evidence:** In prepared version `20261019-v1`, select Taylor Swift and BTS, playback dates `2026-09-20` through `2026-10-19` inclusive, and enable top-account exclusion. The original dashboard/controller and views, executed in a headless harness, show Taylor Swift with 1,840 remaining plays and 560 remaining accounts. Opening Taylor Swift's Top 10 listeners still shows only the original ten accounts, including account 27558 with 458 plays; there is no way to inspect the retained 560 accounts. Original detail is intentionally preserved, but it does not answer whether the remaining audience explores the catalog or replays one track. Normal Streamlit launch was blocked by dependency downloads; browser interaction and the live loader were not tested.
- **Change:** Add a separate remaining-listener detail mode with ranked retained accounts, plays, distinct tracks, most-played track, and track share, with pagination or a bounded export if needed. Keep the original detail available and keep the original excluded ten fixed; opening this view must not change the excluded set or the original concentration percentage. Acceptance: Taylor Swift's remaining view excludes all ten original top IDs and reconciles to 1,840 plays and 560 accounts.
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: Remaining listeners workspace, original-ten removal, 50-account pages and complete export. Taylor Swift reconciliation passes independent SQL checks. Public deployment verification remains pending.

### CR-02: Expose the supporting counts behind concentration

- **From:** Vishnu Kharva, 2026-10-25
- **Part:** Original top-10 share in Audience comparison
- **Evidence:** For Taylor Swift, exact artist key `Taylor Swift`, inclusive playback dates `2026-09-20` through `2026-10-19`, version `20261019-v1`, the independent CSV-loop check and original app calculation both return 1,557 / 3,397 = 45.8%, using ten of 570 accounts. The displayed comparison includes 3,397 total plays, 570 distinct accounts, and 45.8%, but omits the 1,557 contributing plays and the actual number of accounts used. `src/analysis.py` lines 34-40 already return `top_account_plays` and `top_account_count`; `src/views.py` lines 25-34 leave those fields out. A user must manually sum listener-detail rows to verify the share. The percentage is numerically correct in this check.
- **Change:** Show original top-account plays and the actual top-account count alongside concentration, and provide an expandable calculation or downloadable contributing-account table. This must add supporting data, not just rename the percentage. Acceptance: the selected Taylor Swift result exposes 1,557 of 3,397 plays from 10 of 570 accounts; a 12-account equal-play fixture exposes 10 of 12 plays and 83.3%, and a fewer-than-ten case reports the actual contributing count.
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: contributing play/account counts and expandable concentration arithmetic, with original top-account CSV. Numerator and denominator checked independently. Public deployment verification remains pending.

### CR-03: Artist picker crashes; make it a working search

- **From:** Derek Wu, 2026-10-25
- **Part:** Artists multiselect in the "Compare activity" sidebar (`dashboard.py`, `st.multiselect(... options=list(artists) ...)`)
- **Evidence:** Prepared version `20261019-v1`, `uv run streamlit run dashboard.py`, opened `localhost:8501` in Chrome. The sidebar shows `RangeError: Maximum call stack size exceeded` where the Artists box should be, on first load and after a reload, and the page stays at "Choose at least one artist to compare". The picker is given all 226,711 artist keys from `artist_index.parquet`. Expected: the analyst types "arcade" and picks Arcade Fire. Got: no way to pick any artist, so no table, concentration or listener detail can be reached in a browser. The headless `AppTest` path still works, which is why tests pass.
- **Change:** Replace the all-names multiselect with a search-first selector: a text input that queries the artist index (prefix or case-insensitive substring, capped at e.g. 50 matches, ranked by total plays), whose results feed a small multiselect of chosen artists. Acceptance: in Chrome, typing "arcade fire" lists the 4 matching entries and selecting `Arcade Fire` with default dates shows 237 plays and 106 accounts; no browser console error.
- **Priority:** high
- **Status:** built in `49757c0` (CR-03: adopt professor build and bound artist search). Verified: 23 tests pass; a clean clone installs with `uv sync --locked` and loads bounded search, comparison, and listener detail in Streamlit AppTest. Real-data search for `arcade fire` returns four matches; `Arcade Fire` shows 237 plays and 106 accounts. Browser verification on 2026-10-25 confirmed that the artist picker works after the fix.

### CR-04: Combine an artist's credit variants into one de-duplicated row

- **From:** Derek Wu, 2026-10-25
- **Part:** "Distinct accounts" and "Total plays" in Audience comparison; artist key = exact client-supplied name (`prepare_data.py` `normalize`, mapping `identity-v1`)
- **Evidence:** Dates 2026-09-20 to 2026-10-19, version `20261019-v1`. App and my independent loop (`09-audit/check_distinct_accounts.py`) both give `Arcade Fire` 106 accounts / 237 plays, so the exact-key number is correct. But the picker also lists `Arcade Fire, Owen Pallett` (4 accounts), `Arcade Fire & Owen Pallett` (1) and `The Arcade Fire` (1), shown as separate rows. Summing the rows gives 112 accounts; the true union of accounts across all four is 110. Other Merge artists, exact key vs any credit naming them: Spoon 38 vs 46 accounts (8 strings), Waxahatchee 14 vs 19 (8 strings), The Mountain Goats 51 vs 53. 8,155 names in the picker have a case-only duplicate. An analyst comparing reach sees the exact-string count with no hint that it is understated.
- **Change:** When an artist is selected, show its other credit strings (case-insensitive, optional leading "The", "feat."/"&"/"," co-credits) and let the analyst add them to that artist; compute distinct accounts and plays over the union of user_ids, not by summing rows, and list the strings included. Keep the exact-key result available. Acceptance: Arcade Fire with all 4 strings shows 110 accounts and 243 plays; Spoon with its 8 strings shows 46 accounts and 70 plays.
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: reviewed credit suggestions and exact-versus-union comparison. Four Arcade Fire credits independently reconcile to 243 plays / 110 accounts. Other names require analyst review; Spoon text matches include unrelated artists such as Jam & Spoon, so the requested eight strings must not be treated as verified identities. Public deployment verification remains pending.

### CR-05: Compare activity across two date periods

- **From:** Tara Afshari, 2026-10-25
- **Part:** Playback-date filter and Audience comparison
- **Evidence:** In prepared version `20261019-v1`, Codex tested the original dashboard through Streamlit AppTest with exact artist key `Waxahatchee`. September 20–October 4, 2026 inclusive shows 0 plays and 0 accounts. Changing to October 5–19 inclusive shows 23 plays and 14 accounts, replacing the earlier result. There is no way to keep both periods visible, so an analyst must record the results elsewhere to compare them. The dump does not establish complete coverage of either period.
- **Change:** Add an optional second date range and display both periods side by side with plays, distinct accounts, interval lengths and absolute differences. Show percentage change as undefined when the baseline is zero. Preserve the coverage warning so differences are not presented as proof of audience growth. Acceptance: these periods simultaneously show 0 versus 23 plays and 0 versus 14 accounts, with differences of +23 and +14.
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: two-period counts, inclusive interval lengths, differences, undefined zero-baseline changes, overlap and coverage notices. Waxahatchee acceptance values pass independent SQL. Public deployment verification remains pending.

### CR-06: Show exclusion sensitivity for small audiences

- **From:** Tara Afshari, 2026-10-25
- **Part:** Remaining accounts after top-account exclusion
- **Evidence:** For exact artist key `Waxahatchee`, September 20–October 19, 2026 inclusive, version `20261019-v1`, Codex's AppTest run and independent Python loop both found 14 original accounts and 23 plays. Excluding the top ten leaves 4 accounts and 4 plays. The calculation is correct, but the fixed cutoff removes 71.4% of accounts and 82.6% of plays. The app provides no alternative cutoff to assess how strongly the exclusion determines the result.
- **Change:** Keep the existing top-10 result and add a sensitivity table showing remaining accounts and plays after excluding the top 1, 3, 5 and 10 accounts. Include the percentage of accounts removed and flag when exclusion removes a majority of observed accounts. Acceptance: Waxahatchee shows 13, 11, 9 and 4 remaining accounts respectively; the top-10 case shows 71.4% of accounts removed and 4 remaining plays. Keep original top-10 concentration unchanged.
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: original rank cutoffs 1/3/5/10 with removed account shares and majority warning. Waxahatchee counts pass independent SQL. Public deployment verification remains pending.

### CR-07: Show daily activity and make unknown date coverage explicit

- **From:** Zimeng Yang, 2026-10-25
- **Part:** Source and coverage note above Audience comparison and Original Top 10 listeners
- **Evidence:** In prepared version `20261019-v1`, I selected exact artist key `BTS` with exclusion off. September 20–October 19, 2026 inclusive showed 177,913 plays and 727 accounts; October 18–19 showed 172,979 plays and 712 accounts. Thus the two-day range contains 97.2% of the 30-day plays. The note identifies one incremental submission dump, whose submission window is October 18–19, and says playback bounds do not imply complete coverage. Neither the note nor the result shows observed activity by playback day or which selected days have comparable submission coverage, so I cannot tell whether this is a listening spike or an observation artifact.
- **Change:** Add a per-playback-day view of observed plays and distinct accounts for the selected artist, adjacent to the source and coverage note. Explicitly mark date coverage as unknown where the dump cannot establish completeness; do not present a zero or a period comparison as proof of no listening or audience growth. Acceptance: the BTS daily play counts sum to 177,913 for the 30-day selection and 172,979 for October 18–19, and the screen explains that coverage comparability is unknown. This adds day-level evidence rather than a second date-range comparison (CR-05).
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: daily observed plays/accounts, zero-observation days and explicit unknown completeness. BTS totals pass independent SQL. Public deployment verification remains pending.

### CR-08: Let analysts inspect the track distribution of an original top listener

- **From:** Zimeng Yang, 2026-10-25
- **Part:** Original Top 10 listeners detail and Track share
- **Evidence:** For exact artist key `BTS`, account 139798, inclusive playback dates October 18–19, 2026, version `20261019-v1`, the app shows 6,056 plays, 37 distinct tracks, `Into the Sun` as most played, and 12.2% Track share. My independent row-by-row count over prepared Parquet found 736 / 6,056 = 12.2%, so the displayed number is correct. The other 5,320 plays are spread across 36 tracks, but the table does not show their distribution. An analyst cannot tell whether those plays are broadly spread or concentrated on a few other tracks when planning a catalog-exploration campaign.
- **Change:** Add an expandable per-track breakdown for a selected account in the **original** Top 10 listener table, sorted by plays, with each track's play count and share of that account's artist plays. Keep the current summary and original account ranking. Acceptance: account 139798 shows 37 tracks whose counts sum to 6,056, with `Into the Sun` first at 736 plays and 12.2%; the other tracks are inspectable. This concerns the existing original-listener view, not the remaining-listener mode proposed in CR-01.
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: select an original top account and inspect/export every track and share. BTS account 139798 independently confirms 37 tracks / 6,056 plays / 736 top-track plays. Public deployment verification remains pending.

### CR-09: Summarize single-song listening across the observed audience

- **From:** Amyle Duong, 2026-10-25
- **Part:** Distinct tracks in Original Top 10 listeners and audience-wide catalog exploration
- **Evidence:** Professor's original build, prepared version `20261019-v1`, exact artist key `Mitski`, inclusive playback dates `2026-09-20` through `2026-10-19`, exclusion off. Codex ran the original dashboard with Streamlit AppTest: Audience comparison shows 517 plays and 195 accounts; Original Top 10 listeners shows only ten accounts, including account 15816 with 43 plays and 1 distinct track. The independent row-loop file `09-audit/check_single_song_audience.py` finds 140 of the 195 accounts played exactly one track: 119 played once and 21 played repeatedly. The current screen has no audience-wide single-song count. A catalog analyst cannot tell how common this pattern is from the ten heaviest accounts alone. These are automated UI and prepared-data checks, not a manual browser test.
- **Change:** Add a summary over all observed accounts for each selected artist and date range, showing accounts with exactly one distinct track, all observed accounts as the denominator, and separate counts for one-play accounts and repeated single-song accounts. Keep this summary based on original activity and make that scope explicit when exclusion is enabled. Acceptance: these Mitski settings show 140 of 195 single-song accounts, split into 119 one-play and 21 repeat accounts. Do not imply these observations establish audience preferences outside the selected data. This adds an audience-wide distribution, distinct from remaining-listener detail (CR-01) or one account's track breakdown (CR-08).
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: original-audience single-song counts, denominator, one-play/repeat partition and export. Mitski 140 / 195, split 119 + 21, passes independent SQL. Public deployment verification remains pending.

### CR-10: Export the repeated single-song listener cohort

- **From:** Amyle Duong, 2026-10-25
- **Part:** Account-level output for catalog-exploration campaign planning
- **Evidence:** Same original build, version `20261019-v1`, exact artist key `Mitski`, inclusive dates `2026-09-20` through `2026-10-19`, exclusion off. The independent `09-audit/check_single_song_audience.py` finds 21 accounts with exactly one distinct track and at least two plays. A separate check in `09-audit/check_distinct_tracks.py` and the original dashboard both find account 15816 played only `A Pearl`, 43 times. The dashboard exposes only the original top ten accounts, with no way to select or export the repeated single-song cohort across all 195 accounts. Downloading the displayed top-ten table would omit qualifying accounts outside that ranking. A summary count alone would not let the analyst inspect which observed accounts and songs contribute to the campaign-planning group.
- **Change:** Add an inspectable and downloadable table of all original accounts with exactly one observed track and at least two plays for the selected artist and dates. Include account ID, track label, plays, artist, inclusive dates, and prepared version; use stable ordering by plays descending then account ID ascending. Support the existing loading bounds without silently truncating or exporting a partial cohort. Acceptance: these settings produce exactly 21 unique account rows, including account 15816 with `A Pearl` and 43 plays, and exclude the 119 one-play accounts. This is a filtered campaign-planning cohort, rather than the post-exclusion audience requested in CR-01 or the per-track breakdown requested in CR-08; it does not claim that these accounts are contactable or representative of the whole market.
- **Priority:** medium
- **Status:** built in `28ebb98` (Build ListenBrainz MVP and add team review guide, 2026-11-06); ready for team review. Implementation: complete repeated single-song cohort inspection/export with dates, artist, version and stable order. All 21 Mitski IDs/counts match independent SQL. Public deployment verification remains pending.

### CR-11: Separate audience breadth from listening intensity in Overview

- **From:** Vishnu Kharva, 2026-11-07 (Maya Chen case)
- **Part:** ListenBrainz audience app, Overview comparison and coverage context
- **Evidence:** With exact credits Taylor Swift and BTS, inclusive playback dates 2026-09-20 through 2026-10-19 UTC, version `20261019-v1`, the live screenshots show 3,397 versus 177,913 plays and 570 versus 727 accounts. BTS has 52.37 times the plays but only 1.28 times the observed accounts. Original plays per account are 5.96 and 244.72. The source submission window spans roughly one day; selecting 30 playback days does not establish complete coverage. These numbers do not identify campus listeners or editorial fit for Maya's radio show.
- **Change:** Add an original "plays per observed account" column beside plays and accounts. Immediately above the table, show: "Activity in one submission extract; playback-date completeness is unknown. Accounts are not verified people or your target audience." Keep existing totals, original concentration and exclusion results unchanged.
- **Acceptance:** Define the ratio as original total plays / original distinct accounts. The selection above shows Taylor Swift 5.96 and BTS 244.72; it remains explicitly original when exclusion is enabled. Zero accounts gives N/A. Keep the coverage statement visible without an expander. The addition helps catalog planners and other comparison users without changing their existing answers; it does not claim to estimate campus demand.
- **Priority:** medium
- **Status:** built in `a996ae4` (2026-11-30): original plays per observed account and visible selected-day concentration; tests/test_final_app.py. See final response letter for hosted evidence and remaining source-verification dependency.

### CR-12: Show repeated single-song share separately from single-song share

- **From:** Amyle Duong, 2026-11-07 (Lena Ortiz case; entered in the shared log during compilation on 2026-11-08)
- **Part:** Audience patterns summary and summary CSV
- **Evidence:** Mitski, inclusive UTC playback dates 2026-09-20 through 2026-10-19, version `20261019-v1`: 140 of 195 accounts have one observed track, but 119 played once and only 21 played repeatedly. The existing single-song share is 71.8%; the repeated-single-song share must be calculated separately as 21 / 195 = 10.8%. The final case references this request, but the log entry was missing when the validation was compiled.
- **Change:** Add "Repeat single-song share of all observed accounts", with numerator and denominator, to the summary and summary CSV. Define it as original accounts with exactly one observed track and at least two plays divided by all original observed accounts for the artist/date selection.
- **Acceptance:** Mitski shows 21 / 195 = 10.8% alongside the unchanged 140 / 195 = 71.8%, counts and warnings. Zero accounts gives N/A; exclusion does not change this original-audience measure. Apply the definition consistently to every artist.
- **Priority:** medium
- **Status:** built in `a996ae4` (2026-11-30): separate repeated-single-song share of all original accounts, included in CSV; tests/test_final_app.py. See final response letter for hosted evidence and remaining source-verification dependency.

### CR-14: Make reviewed-credit scope clear when sharing grouped results

- **From:** Tara Afshari, 2026-11-08 (Elena case)
- **Part:** Credit groups results summary
- **Evidence:** Lady Gaga, inclusive UTC playback dates 2026-09-20 through 2026-10-19, version `20261019-v1`: the exact credit has 1,105 plays / 441 accounts; the reviewed six-credit group has 1,172 / 478. Both rows retain "Lady Gaga" in the artist column, and the included-credit text uses commas even inside labels. Copying the result may obscure the scope. The individual PDF calls this proposed CR-11; that number is already assigned to Maya's breadth/intensity request, so this separate request is recorded as CR-14 without altering the author's PDF.
- **Change:** Show one credit per line and explicit scope labels ("1 exact credit" and "6 selected credits" for this case). Show the difference as "+67 plays and +37 distinct accounts from the added credits". Use the same display for other artists while preserving exact/group results and the account-union method.
- **Acceptance:** Elena's six specified credits produce the unchanged exact and group counts, visibly distinct scope labels, separately listed credits and the +67/+37 scope difference. Do not describe the difference as audience growth or newly acquired fans.
- **Priority:** medium
- **Status:** built in `a996ae4` (2026-11-30): one credit per line, explicit selected-credit count and scope differences, preserved exact/group totals; tests/test_final_app.py. See final response letter for hosted evidence and remaining source-verification dependency.


### CR-13: Show what each credit would add before it joins a reviewed group

- **From:** Derek Wu, 2026-11-08 (Theo Marsh case)
- **Part:** Credit groups workspace: suggested and searched credit variants
- **Evidence:** Data version `20261019-v1`, Credit groups, artist Arcade Fire. Over all observed playback dates (2005-02-13 to 2026-10-19), adding "The Arcade Fire" raises plays from 1,657 to 2,009 (+21%) but adds only 3 new accounts; 326 of its 352 plays come from one account (217698), played 2007-2012. The workspace shows only the group total, so this is invisible before or after adding it. Searching `regine` offers "Regine Velasquez", a different artist, which would add 43 plays from 2 accounts to the 30-day group (243 to 286, +18%). With a blank search for Spoon, 11 of the 12 suggested credits name a different act (nine Jam & Spoon credits, T-Spoon, "Space Cat, NO SPOON"). Reproduce: `uv run python cases/check_theo_credits.py`, sections B, C, E and F.
- **Change:** In Credit groups, show a table of every suggested or searched credit, before it is added, with: plays and accounts in the selected dates, accounts not already in the exact credit, share of its plays from its top account, and first and last playback day. Keep the exact-credit and reviewed-group results and the text-match warning unchanged.
- **Acceptance:** For Arcade Fire, all observed dates, "The Arcade Fire" shows 352 plays, 4 accounts, 3 new accounts, 92.6% from its top account, 2007-01-09 to 2026-10-18; for Sep 20-Oct 19 it shows 1 play, 1 account, 1 new account. Values match independent SQL. Existing exact and group totals for every artist are unchanged; the table only adds information before a choice, so it does not change any teammate's case numbers.
- **Priority:** medium
- **Status:** built in `a996ae4` (2026-11-30): ordered credit contributions plus candidate preview before inclusion; tests/test_dashboard.py and tests/test_adversarial_review.py. See final response letter for hosted evidence and remaining source-verification dependency.
