# ListenBrainz audience analysis: final validation

**Team M6 | November 30, 2026.** The final app changes are implemented and verified with both recorded local checks and 23 passing checks on the public deployment in a new unsigned-in Chromium session. All five case screenshots below are direct captures of the final public app using `20261019-v2`. Two final requirements remain unmet: R7's independent run against the missing original publisher file, and R6's real browser address-bar segment in the new video. The team has taken responsibility for that video segment. Team members must review the refreshed case judgments before submission; this report does not claim the whole final is ready while those required points remain open.

**Live app:** [team-m6-listenbrainz.streamlit.app](https://team-m6-listenbrainz.streamlit.app/). The public case checks exercised the frozen app code and v2 data; [public-final-checks.json](evidence/public-final-checks.json) records the actual selections and results. The new root `demo.mp4` is a 300-second AI-narrated recording of the final live app. Its complete media stream decodes successfully; [media checks](evidence/demo-verification.json) describe the five parts and editing. The real address-bar opening remains a team action. The earlier MVP YouTube recording is historical evidence, not the final video.

A catalog analyst has limited time to decide what to put in a report and what to investigate before planning a campaign. A large number of reported plays can come from many accounts, a few heavy accounts, a historical import, or a change in which artist credits were counted. This app makes those alternatives inspectable: compare observed account breadth and activity, keep an exact-credit baseline, review collaboration scope, and inspect the accounts, tracks and playback days behind a result. It supports a reporting or research decision; it does not forecast a campaign's return.

The source is one incremental submission extract, `listenbrainz-listens-dump-2731-20261019-000003-incremental`, with a submission window from October 18 to October 19, 2026 UTC. Its prepared manifest reports 3,982,075 accepted submitted listens and 24,168 observed account identifiers. The live runtime uses 2,967,569 weighted rows in version `20261019-v2`, about 56.7 MB of Parquet. Each row aggregates a UTC playback day, canonicalized artist-credit text, account and track; a row is not one play or one person. The encoding correction retained all accepted plays and accounts. Raw files and unused attributes are absent from the runtime. Preparation is designed to retain all accepted events from the selected extract rather than sample them; the manifest reports zero rejected events, but the original-to-prepared reconciliation still awaits R7. This is not all ListenBrainz history or a representative music-market sample.

Our primary user is an independent-label analyst who already reviews observed listening evidence. Four cases cover reporting scope, screening a period difference, catalog-exploration research and credit-sensitive artist ranking. Maya's campus-radio case deliberately tests a secondary user whose real audience and editorial decision are outside these data. All personas are illustrative. No interview, private platform-report access, actual campaign response or adoption study is claimed.

## 1. Design

### A task worth switching for

For a catalog analyst currently reconciling ListenBrainz credit counts in an Excel worksheet, this app is worth switching to for one bounded task: **compare an exact credit with a reviewed group while counting each observed account once**. Elena's six-credit example adds 68 plays and 38 accounts, while Theo's four-credit example adds 6 plays and 4 accounts in the selected 30 days. Adding per-credit account totals by hand would overcount shared accounts. The app keeps the baseline, union, per-credit contribution, scope and export together. This is a design judgment supported by the worked cases, not a measured adoption or time-saving claim. The assumed spreadsheet workflow must not be mistaken for an interview finding.

The broader analyst role is supported by [Sony Music's Data & Insights Analyst description](https://careers.sonymusic.com/jobs/8918545002/), which describes evaluating streaming, sales, audience and campaign evidence and reconciling conflicting narratives. A major-label job description does not establish a specific independent label's process. [Merlin's Insights Reports](https://merlinnetwork.org/insights-reports/) provides an independent-sector alternative: access depends on the deals a member participates in. We assume our analyst can ask their team what internal evidence is available; we do not assume access to any artist's private dashboard.

| Named alternative | What it supplies for the same decision | What this app adds, and where the alternative is better |
|---|---|---|
| Excel worksheet/manual reconciliation | An analyst can record the chosen credits and counts and reconcile account-ID overlap. This proposed current practice is an assumption, not an observed employee workflow. | Exact and reviewed counts, overlap-sensitive contributions and provenance are immediately inspectable in one workflow. Excel is better for joining a label's private costs, approvals or release list, which are not in this app. |
| DuckDB SQL over listening records | The repository's SQL checks reproduce weighted plays, account unions, period counts and cohort membership. | The app exposes selections and supporting rows without rewriting a query. SQL is better for new bespoke questions and independent verification, particularly original-file checks. |
| Spotify for Artists | Its [audience segments](https://support.spotify.com/us/artists/article/audience-segments-on-spotify/) distinguish active and programmed listening; its [data guide](https://artists.spotify.com/en/blog/how-to-read-your-spotify-for-artists-data) describes song performance and discovery sources. | This app compares the chosen ListenBrainz exact-credit and group scope. Spotify's authorized reports are better evidence about Spotify-specific audiences and campaigns. ListenBrainz accounts are not Spotify listeners, and no private report comparison was performed. |
| MusicBrainz artist credits plus release/rights records | [MusicBrainz's guideline](https://musicbrainz.org/doc/Style/Artist_Credits) describes release/track wording and joining phrases; the label's rights records determine which recordings it can promote. | The app measures the consequence of an explicitly reviewed credit choice. Metadata and rights records are better for identity and ownership: a text match or listening count proves neither. |

### Why each feature serves that task

| Feature | Decision it supports | Important definition or guard |
|---|---|---|
| Overview: plays, accounts, intensity and original top-ten share | Separate account breadth from repeated activity before comparing candidates. | Sum weighted plays; accounts are identifiers, not verified people. Plays per account remains original when exclusion is on. |
| Visible playback-day and heavy-account-day context | Prevent a nominal month-long filter being read as a complete month of activity. | Every result shows its selected dominant playback day. Account-days above 960 reported plays remain counted and are flagged without classifying bots or intent. |
| Original and remaining-account detail | Inspect what remains after a concentration sensitivity check. | Remove each artist's original ten once; never rerank and remove another ten. Preserve original concentration and access to the original detail. |
| Cutoffs 1, 3, 5 and 10 | Show whether one fixed exclusion determines a small audience's apparent result. | Keep original ranking, expose removed fractions, and warn when a majority is removed. A sensitivity cutoff is not a bot filter. |
| Reviewed credit groups and candidate preview | Decide whether a collaboration/variant belongs in the report. | Keep exact and union totals, list one credit per line, preview additional accounts, top-account share and observed dates before inclusion. Credit order affects each row's new-to-group count and is labelled. |
| Daily activity and Compare periods | Inspect whether an observed difference rests on one day or unequal observation. | Inclusive UTC endpoints; unknown completeness; zero-baseline or unequal-length percentage changes are N/A. Raw differences are not audience growth. |
| Audience patterns and full repeat cohort | Distinguish a one-play encounter from repeated single-song activity and inspect supporting accounts. | Original audience denominator; split 140 single-song accounts into 119 one-play and 21 repeat accounts for Mitski. The repeat share is separate. |
| Track detail for an original top account | Check whether an account's plays are spread across tracks or concentrated on one. | Aggregate across selected days, divide by that account's artist plays, preserve track titles and export the full distribution. |
| Bounded search, persistent choices, empty messages and CSV exports | Reach a specific result reliably and share what was actually displayed. | No silent partial result: loading guards refuse oversized requests. Export dates, source, version, selected scope, zero rows and post-exclusion columns explicitly. |

### Defaults, thresholds and deliberate limits

The opening view has no preselected artists. It says what to search for and offers labelled examples. Choosing an example opens the workspace it names. The first case's Taylor Swift/BTS comparison defines the opening workflow's main results for the final rubric. We do not claim that an empty landing view itself measures an audience.

The default playback window is the last 30 observed playback dates, September 20 through October 19, 2026. Thirty days is a recognizable comparison window, not a claim that the extract observed every day completely. The app now puts dominant-day counts and the one-increment warning beside results rather than relying on a closed coverage panel. Dates can be changed within the observed bounds, February 13, 2005 through October 19, 2026. Imported histories explain why playback bounds can be much older than submissions; they are not current-audience measurements.

Ten original top accounts preserves the initial concentration definition and makes its sensitivity inspectable. It is not an empirically selected fraud or reliability cutoff. A group with at most ten accounts necessarily has a 100% top-ten share. The equal-listening share, at most 10 divided by the number of accounts, makes that arithmetic visible. The illustrative 95% Wilson range in Audience patterns assumes independent accounts; it is a small-count illustration, not a population confidence interval and not an estimate of missing coverage. One account can yield 0% or 100% while the extract remains highly incomplete. These choices do not turn convenience observations into a representative sample.

The threshold of 960 reported plays per account-day is an attention flag drawn from the feedback's heavy-day example. It does not establish listening duration because track lengths and submission behavior vary. The app retains those plays, explains their contribution and does not infer automation. The exclusion cutoffs 1/3/5/10 are alternative sensitivity choices rather than a ranking recommendation.

The picker allows up to ten artists and shows at most 50 ranked search matches plus current selections to prevent an all-name browser failure. The cap and the behavior of Select all are now stated beside the control, with a notice at the cap. Literal case-insensitive search can still require an accent or a more exact name; we do not claim accent-insensitive identity matching. Exact credits differing only by case are retained because LiSA/LISA-style names can identify different acts. Suggestions need human review.

Each request is preflighted against 500,000 prepared rows; two-period loading also checks its combined bound. This prevents an incomplete subset from looking like a full result. A user must narrow artists or dates when refused. Caches have four entries and a 900-second lifetime, balancing repeat selections against memory use. Remaining accounts use 50-row pages with a complete export; the page size affects presentation, not the total. These bounds support narrow catalog research rather than all-catalog analysis or a promise about simultaneous hosted users.

We considered but did not build market-reach estimates, automatic credit merging, campaign-return forecasts, budget/airtime allocation, bot labels, contact lists or a broad recommendation engine. The extract cannot establish the population, identity, causality, permissions or preferences those outputs require. We retain the historical extract rather than silently switching to a new dump whose records would change every case. A larger time series is a possible future data project, not a way to make this extract complete.

## 2. Cases

### Case coverage and evidence status

The five authors' original decisions and judgments are retained, with refreshed final-code selections, counts, next actions and implemented improvements. Their individual MVP PDFs in `cases/` are historical source material; they are not appended here because their screenshots and open-request statements describe the earlier app. Authors must review these refreshed cases. All screenshots below are original browser pixels captured from the final public app, with artist/date selections retained in the sidebar. The new unsigned-in Playwright Chromium session completed 23 recorded checks in [public-final-checks.json](evidence/public-final-checks.json), including all five cases, named empty states, tiny groups, actual Select all behavior, pre-inclusion preview, persistent credits, selector/detail agreement and public CSV resources. Resources were fetched without credentials; no native file-save or real browser address-bar recording is claimed.

All dates below are inclusive UTC playback dates and use `20261019-v2`. A play is a retained submitted listen; an account is a unique observed identifier for the selected scope. Neither is the full population or a verified person. The numbers are recorded in [final-code-results.json](evidence/final-code-results.json), with independent prepared-data SQL in [number-checks.json](evidence/number-checks.json) and [case-checks.json](evidence/case-checks.json). The original-file R7 gap is stated in Part 3.

### 2.1 Maya Chen - Vishnu Kharva: radio research, not campus demand

**Person and options.** Maya is an illustrative campus-radio host choosing which artists to research for next week's featured-artist segment. The weekly meeting, limited preparation time and Taylor Swift/BTS candidate list are scenario assumptions, not interview findings. Her options are to treat play totals as the selection rule, or keep both candidates for editorial research using station evidence. [WXYC's programming description](https://wxyc.org/programming) documents DJ-selected music, artist features and attention to music receiving less local airplay; it supports editorial fit and prior exposure as relevant considerations, not a rule for Maya's fictional station. Its playlist/airplay resources offer an alternative closer to her programming context.

**Selections and evidence.** Select Taylor Swift and BTS; September 20-October 19; Overview. Start with exclusion off as shown, then turn exclusion on to inspect retained counts; original values remain visible. Taylor Swift has 3,397 plays from 570 accounts; BTS has 177,913 from 727. Their original top-ten shares are 45.8% and 10.8%; ten accounts contribute 1,557 and 19,204 plays respectively. Exclusion leaves 1,840 plays/560 accounts and 158,709 plays/717 accounts. The new original plays-per-account values are 5.96 and 244.72.

![Maya: final public Overview, Taylor Swift and BTS, September 20-October 19, 2026, exclusion off. The original counts, intensity and dominant-day context are visible. Retained values after enabling exclusion were checked separately through the public CSV and recorded in the hosted check record.](screenshots/final-maya-overview.png)

**Interpretation.** BTS has 52.37 times the plays but only 1.28 times the accounts. The difference is chiefly activity per account in this extract, not 52 times the campus audience. Taylor Swift's peak day supplies 3,232 of 3,397 plays (95.1%); BTS's supplies 172,979 of 177,913 (97.2%), both October 18. Sixteen BTS account-days above 960 reported plays contribute 24,273 plays. Those retained submissions cannot establish continuous listening, preference, bots or campus affiliation. The [ListenBrainz dump documentation](https://listenbrainz.readthedocs.io/en/latest/users/listenbrainz-dumps.html) explains submission-based increments and imported histories. Missing campus affiliation and station-specific evidence are not fixable from these fields.

**Verdict and next action.** Break the claim that the ranking can choose a feature or allocate airtime. Maya is better off seeing account breadth and intensity than using a plays-only list, but she should keep both artists as research candidates, review station playlists, listen to the releases and consult the music director. The sequence is a proposed workflow based on the programming source, not evidence that Maya performed it. If her goal is underexposed music, two superstar examples do not establish the best candidates. CR-11's intensity column and nearby coverage context now make this limit visible; the app still does not measure campus demand.

### 2.2 Nora - Zimeng Yang: do not commission a study from an apparent jump

**Person and options.** Nora is an illustrative independent-label analyst deciding whether a Waxahatchee difference is sufficient to commission a paid audience study now, or whether to check existing evidence first. Her meeting and budget constraint are assumptions. [Sony Music's analyst role](https://careers.sonymusic.com/jobs/8918545002/) supports reconciling streaming/audience evidence with commercial questions. [Merlin's reports](https://merlinnetwork.org/insights-reports/) are an independent-sector alternative, subject to membership/deal access. Nora's access and the study's price are unknown; no cost-benefit estimate is invented. [Spotify's segments](https://support.spotify.com/us/artists/article/audience-segments-on-spotify/) and [Bandcamp's Artist Guide](https://bandcamp.com/guide) illustrate different platform-specific audience/sales evidence, not data this case has accessed.

**Selections and evidence.** Select Waxahatchee, exclusion off, Compare periods. Period 1 is September 20-October 4; Period 2 is October 5-19, both 15 days. The counts are 0 plays/0 accounts versus 23 plays/14 accounts. The absolute differences are +23 plays and +14 accounts; percentage changes are N/A because the baseline is zero.

![Nora: final public Compare periods for Waxahatchee, September 20-October 4 against October 5-19, 2026. The zero baseline, both selected 15-day periods and observed-only context are visible.](screenshots/final-nora-periods.png)

**Interpretation.** Only two playback days support the later count: October 17 has 1 play from 1 account; October 18 has 22 plays from 14 accounts. The daily accounts overlap; they do not sum to 15 period-unique accounts. Across all artist credits, the same periods contain 69 versus 24,161 observed accounts. That broader imbalance makes a Waxahatchee-specific growth story especially weak. Zero means no selected events observed in this extract, not nobody listening. A single unusual submission period can explain the contrast without demonstrating a change in the full audience. Dump coverage and absent private reports limit what can be concluded; neither adding a percentage nor paying for a study cures that premise.

**Verdict and next action.** Nora chooses **check available reports first; do not commission the paid study from this difference alone**. She should ask the authorized team what comparable reports and earlier campaign evidence exist, then decide whether a study would change a concrete campaign choice. This next-step sequence and spending rule are scenario assumptions consistent with the analyst-role source. The app helps her identify a weak premise; it does not replace the commercial or platform evidence.

### 2.3 Lena Ortiz - Amyle Duong: a repeat cohort is a research question

**Person and options.** Lena is an illustrative music-marketing analyst deciding whether Mitski's observed single-song listening warrants catalog-discovery research, rather than launching a campaign from that pattern. Her planning deadline and limited research time are assumptions. [Spotify's audience-segment guide](https://support.spotify.com/us/artists/article/audience-segments-on-spotify/) distinguishes intentional and programmed listening; [Showcase documentation](https://artists.spotify.com/blog/getting-started-with-showcase-a-campaign-tool-to-give-your-music-its-moment-across-spotify) describes catalog promotion and campaign reporting. They support checking an artist team's available evidence and eligibility before spending, not an assumption that Lena has access or that this cohort would respond.

**Selections and evidence.** Select Mitski; September 20-October 19; exclusion off; Audience patterns. There are 517 plays and 195 accounts. Of these, 140 have exactly one observed track: 119 played once and 21 played repeatedly. The existing single-song share is 140/195 = 71.8%; the new repeat-single-song share is 21/195 = 10.8%, using all original observed accounts as denominator. The complete repeat table/export contains 21 accounts, including account 15816 with 43 plays of A Pearl. Account 121130 has 28 plays across 28 tracks, showing why totals alone do not establish repetition.

![Lena: final public Audience patterns for Mitski, September 20-October 19, 2026. Both single-song and repeated-single-song measures use all 195 original accounts, including when exclusion is on elsewhere.](screenshots/final-lena-patterns.png)

**Interpretation.** One observed track is not proof that an account knows only one song or prefers it over unobserved alternatives. The 71.8% mixes single encounters with repetition; the 10.8% isolates repeated single-song observations without implying campaign interest. October 18 supplies 487 of 517 plays (94.2%); only three playback days have observations. People whose listening was not submitted to this increment, activity under other credits and other dates are absent from this selection. Accounts are not verified people or contact lists. The Wilson range shown in the app illustrates sensitivity to few independent accounts; it does not quantify missing population coverage. Private audience segments, relevant campaign history, goals, access, eligibility and budget remain outside this data.

**Verdict and next action.** Lena chooses to formulate a catalog-discovery question and ask the authorized team to check whether its existing reports show a similar pattern; **she does not authorize a campaign from this cohort**. The proposed next action is an assumption, not a completed private-report comparison. The app is useful alongside those reports because the original denominator and complete repeat cohort are inspectable. CR-12's repeat share is now implemented, preserving the original counts and limits.

### 2.4 Elena - Tara Afshari: label an expanded reporting scope

**Person and options.** Elena is an illustrative music-marketing coordinator preparing a Lady Gaga catalog report. The meeting and report brief are assumptions. Her options are to report the exact Lady Gaga credit alone, or include five explicitly selected collaboration labels while keeping the exact baseline beside them. [Apple Music credits Lady Gaga and Bruno Mars on Die With a Smile](https://music.apple.com/us/album/die-with-a-smile-main-instrumental-video-single/1776932975). [Universal Music Canada's A Star Is Born credits](https://www.universalmusic.ca/2018/10/15/a-star-is-born-soundtrack-debuts-at-1-on-billboard-200/) distinguish joint Gaga/Cooper performances from solo performances on the same soundtrack. [MusicBrainz's credit guideline](https://musicbrainz.org/doc/Style/Artist_Credits) supports reviewing release/track credit wording instead of equating a text match with ownership.

**Selections and evidence.** Select Lady Gaga; September 20-October 19; exclusion off; Credit groups. Keep the exact credit and add these five strings, in this order: Lady Gaga, Bruno Mars; Lady Gaga / Bradley Cooper; Lady Gaga & Bruno Mars; Lady Gaga & Bradley Cooper; Lady Gaga, Bradley Cooper. Commas inside a label do not separate credits; the app lists each credit on its own line.

The exact credit has 1,105 plays from 441 accounts. The reviewed six-credit group has **1,173 plays from 479 accounts**, adding 68 plays and 38 accounts to the reporting scope. In the listed order the added labels contribute 19, 0, 11, 7 and 1 accounts not already in the preceding group. These sum to 38; an account appearing under multiple included labels is counted once.

![Elena: final public Credit groups for Lady Gaga, September 20-October 19, 2026. The five selected labels plus the exact credit produce the v2 scope comparison, not the older MVP counts.](screenshots/final-elena-credits.png)

**Interpretation and changed number.** The MVP's reviewed total was 1,172/478. Version v2 decodes the formerly separate `Lady Gaga &amp; Bradley Cooper` label, adding one play from one otherwise absent account to this selected group. [data-version-change.json](evidence/data-version-change.json) records a full seven-column weighted-row audit of the encoding migration with zero mismatches. It confirms the migration, not the missing original JSONL-to-prepared step. The 38 accounts are newly included by a wider report scope, not newly acquired Gaga fans. An album-level co-credit does not prove the performer on each track, release eligibility or the label's rights. For the exact credit, October 18 accounts for 1,040/1,105 plays (94.1%); the extract does not measure full catalog reach.

**Verdict and next action.** For the assumed report brief that includes the reviewed collaborations, Elena chooses to present **the grouped result beside the exact-credit baseline, with both scopes labelled**. Before selecting music for a campaign she should confirm the approved recording list and rights with the label team; this is a proposed next action, not an already completed approval. Spotify for Artists is an alternative for authorized song/platform performance, not an interchangeable count. The app is better than adding credit account totals manually because it exposes the union and contributions. CR-14 now supplies one-credit-per-line scope and the +68/+38 difference; the historical individual PDF's proposed duplicate CR-11 is recorded as CR-14.

### 2.5 Theo Marsh - Derek Wu: check how much variants can move a shortlist

**Person and options.** Theo is an illustrative catalog analyst deciding whether Arcade Fire should be ranked using its exact credit or a reviewed group. The quarterly planning meeting, shortlist and staff workflow are assumptions. MusicBrainz's [artist-credit guideline](https://musicbrainz.org/doc/Style/Artist_Credits) explains legitimate credit wording; [Spotify's profile-mismatch guidance](https://support.spotify.com/us/artists/article/music-mixed-up-with-another-artist/) documents a different identity problem, including catalogs split across profiles. These sources support reviewing identities and alternatives. They do not prove that every similar-looking credit in this dump belongs to one artist. His label's metadata/rights team remains the alternative for ownership; the app has no ownership field.

**Selections and evidence.** Select Arcade Fire; September 20-October 19; exclusion off; Credit groups. Add The Arcade Fire, Arcade Fire, Owen Pallett, and Arcade Fire & Owen Pallett. Exact counts are 237 plays/106 accounts; the reviewed four-credit group is 243/110. Inspect the per-credit table or candidate preview. With dates widened to February 13, 2005-October 19, 2026, the exact result is 1,657/121 and the reviewed group is 2,014/127. The Arcade Fire alone supplies 352 plays from 4 accounts, adding 3 accounts beyond the exact credit; its top account contributes 326 plays (92.6%). Its observed credit dates span January 9, 2007-October 18, 2026; account 217698's 326 plays span January 2007-May 2012.

![Theo: final public Credit groups for Arcade Fire, February 13, 2005-October 19, 2026, with the three selected variants and contribution/preview context visible. The Arcade Fire contributes 352 plays from 4 accounts, 3 new beyond the exact credit; its top account supplies 92.6%.](screenshots/final-theo-credits.png)

![Theo: final public pre-inclusion preview, Arcade Fire, February 13, 2005-October 19, 2026. The Arcade Fire is inspected without inclusion: exact and group totals both remain 1,657 plays/121 accounts, while the candidate shows 352 plays/4 accounts, 3 new accounts and a 92.6% top-account share.](screenshots/final-theo-preview.png)

**Interpretation.** In the selected 30 days, adding 4 accounts increases the exact-credit count by 3.8%, while adding 6 plays increases plays by 2.5%. That is small in absolute units but can matter to a shortlist: the final v2 calculation finds **25 other credit strings with 107-110 accounts**, immediately above Arcade Fire's 106. The feedback's earlier v1 count was 24; the current number is taken from the normalized v2 data, not copied forward. These are credit strings, not a verified all-artist ranking. October 18 contributes 201/237 exact-credit plays (84.8%). One unusual observed day and only four additional accounts cannot establish a stable rank or campaign opportunity.

Over all observed dates the group's 21.5% play increase contrasts with a 5.0% account increase. Most additional historical plays come from one account's 2007-2012 activity, so they are not evidence of today's audience size. A suggestion such as Regine Velasquez must not be added merely because a name search finds it. Co-credited recordings may be outside the label's catalog; the data cannot settle that. The app now displays the supporting contribution, dates and concentration instead of forcing Theo to rely on a separate script.

**Verdict and next action.** Theo keeps the exact 30-day baseline for the provisional report and records the reviewed +4-account sensitivity. Before deciding a shortlist he should inspect nearby candidates and check release/rights metadata. This is an assumed decision process, not a claim that a stable rank was proved. Break unrestricted name merging and long-date play-count ranking; retain the app as a transparent scope check. CR-13 is now logged and its contribution/preview feature implemented. The referenced `cases/check_theo_credits.py` is restored as a compatibility entry point; the maintained final checks are in `scripts/validate_cases.py`.

## 3. Results

### Main results and precise definitions

The opening workflow is Maya's Taylor Swift/BTS comparison because the app starts as a lookup. The following list also includes the numbers and supporting lists used to reach the five case decisions and the final demo's reporting decision. Secondary provenance totals do not substitute for these main results. All values below refer to the selected source extract and v2 normalized credits; they do not estimate a complete month, the music market or campaign effects.

| Main result family | Unit, records and definition | Main selections and expected final-code values |
|---|---|---|
| Original plays and account breadth | Sum positive submitted-play weights; count distinct positive account IDs after exact credit and inclusive UTC playback-date filtering. Zero selected observations is labelled; it is not proof of no listening. | Taylor Swift 3,397/570; BTS 177,913/727; Mitski 517/195; Waxahatchee 23/14; Lady Gaga 1,105/441; Arcade Fire 237/106, September 20-October 19. |
| Original intensity | Original plays divided by original observed accounts; N/A with no accounts. Exclusion does not change this measure. | Taylor Swift 5.96; BTS 244.72 plays per observed account. |
| Original top-ten concentration and list | Aggregate per account, rank by plays descending then numeric account ID ascending, take up to ten. Numerator is those plays; denominator is all original selected plays. | Taylor 1,557/3,397 = 45.8%; BTS 19,204/177,913 = 10.8%; Mitski 177/517 = 34.2%. The contributing ID/plays lists are in the app snapshot. |
| Fixed remaining activity and sensitivity | Remove the original ranked top ten once; do not rerank the retained set. Sensitivity repeats from the same original ordering at cutoffs 1/3/5/10. | Taylor 1,840 plays/560 accounts; BTS 158,709/717. Waxahatchee remaining accounts 13/11/9/4 and plays 17/13/9/4. |
| Track breadth, shares and complete distributions | Count distinct prepared track keys after cross-day aggregation. A track's plays divided by that selected account's original artist plays; ties use the track key. Titles are client-supplied, not verified recordings. | BTS account 139798, October 18-19: 37 tracks, 6,056 plays; Into the Sun 736 (12.2%). Mitski account 15816: A Pearl, 43 plays; account 121130: 28 plays/28 tracks. |
| Single-song partition and repeat cohort | All original accounts with one distinct observed track; split exactly one play from at least two. Both shares divide by all original accounts. Repeat list is complete and ordered by plays descending, numeric account ID ascending. | Mitski 140/195 = 71.8%, split 119 one-play +21 repeat; repeat share 21/195 = 10.8%; complete 21-account ID/track/plays list. |
| Daily and selected-date context | Sum weights and count distinct accounts per UTC day. Period-unique accounts are not the sum of daily accounts. Dominant day maximizes weighted plays, earliest day breaks ties. Heavy account-days exceed 960 reported plays. | Taylor peak October 18: 3,232/3,397 (95.1%); BTS 172,979/177,913 (97.2%), 16 heavy days/24,273 plays; Mitski 487/517; Waxahatchee 22/23. |
| Period comparison | Filter each inclusive interval separately; differences are period 2 minus period 1. Percent change divides by period 1 only when nonzero and interval lengths match; otherwise N/A. Equal lengths do not establish equal coverage. | Waxahatchee: September 20-October 4 gives 0/0; October 5-19 gives 23/14; +23 plays/+14 accounts, percentages N/A. |
| Reviewed groups and additional-credit rows | Sum plays across selected canonical credit texts; count the union of account IDs once. Candidate/new-account counts exclude accounts already in the exact credit and preceding selected credits. Top-account shares use only that credit's plays; dates are that credit's observed playback dates. | Gaga six-credit group 1,173/479 versus exact 1,105/441; +68/+38 scope. Arcade Fire four-credit group 243/110 versus 237/106; all-date group 2,014/127 versus 1,657/121. |

The complete Gaga and Arcade credit orders are listed in the cases and recorded in [app-result-snapshot.json](evidence/app-result-snapshot.json). Ordering may change a credit's new-to-group count but cannot change the final union. The snapshot collects 294 actual app values across 19 selection/result structures, including complete ordered lists. It is an app-value record, not independent source verification.

### Checks performed and their limits

The app uses pandas; `scripts/validate_mvp.py` and `scripts/validate_cases.py` recompute important selections with DuckDB SQL over committed prepared Parquet, then compare to app results. The final-code result record and the independent prepared-data checks agree on the selections below. A second calculation over the app's prepared input can detect calculation errors, but cannot by itself verify the preparation from the original publisher file.

| Same selection | App result | Independent prepared-data result | Difference or status |
|---|---|---|---|
| Taylor Swift, default dates | 3,397 plays/570 accounts; original top ten 1,557; retained 1,840/560 | SQL gives the same counts and original top IDs | No difference; prepared-input check. |
| BTS, default dates and October 18-19 | 177,913 total; recent interval 172,979; account 139798 has 37 tracks/6,056 plays, top 736 | SQL sums, count-distinct and track groups agree | No difference; completeness/interpretation remain limited. |
| Mitski, default dates | 517/195; singles 140 =119+21; all 21 repeat IDs and play counts | Independent grouped SQL matches counts and complete cohort order | No difference. |
| Waxahatchee, Nora's two periods | 0/0 versus 23/14; +23/+14 | SQL matches; only October 17 and 18 are nonempty | Zero baseline is undefined, not an infinite growth rate. |
| Lady Gaga, six specified credits | Exact 1,105/441; group 1,173/479 | SQL and full v1-to-v2 identity-migration audit agree | +1 play/+1 account versus MVP group is explained by decoded Bradley Cooper credit. |
| Arcade Fire, default and all-date selections | 237/106 versus group 243/110; all-date exact 1,657/121 versus group 2,014/127 | SQL agrees, including The Arcade Fire 352/4 and top 326 | No difference; historical dates limit the current-audience interpretation. |

Reproduce the prepared-input checks and actual app snapshot from the repository root:

```sh
uv run python -m scripts.validate_mvp
uv run python -m scripts.validate_cases
uv run python -m scripts.collect_app_comparison
uv run python -m scripts.verify_original_data --audit-prepared
```

The two independent numerical scripts report 15 and 14 checks. The encoding audit independently transforms v1 artist text with standard-library HTML/Unicode rules, then compares every weighted row in all seven columns against v2 using a two-way `EXCEPT ALL`. It finds zero mismatches. The totals remain 3,982,075 plays and 24,168 accounts, while weighted rows change from 2,967,629 to 2,967,569 when equivalent text identities coalesce. This is an encoding-migration check, explicitly **not** original-source verification.

### R7 original-file verification: implemented checker, missing required input

The final requirement is not met by the prepared-data checks above. The unchanged original `listens/2026/10.listens` member of dump 2731 has not been located. Its download date and original file size have not been recovered, and no original-file output is claimed. The course dataset repository contains scripts and samples; its downloader chooses the newest available dump. A course sample, a newer dump or our prepared Parquet would not verify the source behind this app.

The publisher source route is the [ListenBrainz incremental dump listing](https://data.metabrainz.org/pub/musicbrainz/listenbrainz/incremental/). The original October 19 folder/archive returned 404 during recovery checks; a cached historical listing is not evidence that the archive can still be downloaded. The team must recover an unchanged saved archive/member from the original downloader or backup. Its expected member SHA256 is `6013599005137266cea9ddbfc92eb1d24106298c4a7744f1f695a983735a0085`.

The ready-to-run `scripts/verify_original_data.py` imports no app module. It streams original JSONL bytes, pins that SHA256, independently normalizes the documented v2 credit encoding, validates records and computes its own weights, account unions, ranks, tracks, periods, dominant days and cohorts. Only afterwards may it read prepared rows or an app snapshot for comparison. A synthetic test file cannot be labelled as the publisher run. The separate producer `scripts/collect_app_comparison.py` intentionally imports the app and writes actual app values, so it is labelled as a snapshot rather than an independent checker.

Once the original has been recovered, first collect current app values, then run:

```sh
uv run python -m scripts.collect_app_comparison
uv run python -m scripts.verify_original_data \
  --raw /path/to/listens/2026/10.listens \
  --downloaded-on YYYY-MM-DD \
  --compare-prepared prepared/20261019-v2 \
  --compare-app evidence/app-result-snapshot.json
```

`YYYY-MM-DD` must be the actual known download date. If unknown, omit the option and retain the explicit provenance gap; the verification date is not the download date. The script writes `evidence/original-data-checks.json` only after the source hash and calculations succeed. Its side-by-side comparisons then contain each independent original value, actual app value and pass/fail status. Present status is recorded in [source-data-status.json](evidence/source-data-status.json): **blocked_missing_original_file; is_R7_original_run = false**. This is an unmet, potentially recoverable dependency, not an inherent property of the dataset and not a reason to claim R7 done.

### Inspection of the opening results' records

The record inspection in [final-code-results.json](evidence/final-code-results.json) shows BTS account 139798 on October 17 with track titles Aliens, Body to Body, FYA and Like Animals, each with `play_count` 1 in the shown rows. These are weighted day/credit/account/track aggregates, not verified people, real-time sessions or one independently verified recording each. The October 18-19 drill-down instead totals 6,056 plays over 37 track keys, including 736 for Into the Sun. That unusual volume is retained and exposed with the heavy-day note; it does not prove why it was submitted. This inspection prevents a displayed weighted row or a high count from being presented as an ordinary continuous listening session. It inspects prepared records behind the opening workflow; inspecting the unchanged original records remains part of the missing R7 run.

## 4. Tests and hardening

### Test coverage and final-run status

The MVP had 37 tests, including additions beyond the 22-test starting build. The final adds targeted regression, distinct-account, identity-normalization, empty-state, small-audience, state-transition, export, preview and source-verifier tests. No MVP test has been removed in this final work. A fixture that uses repeated account/track rows across days now distinguishes `nunique` from `count`, closing the specific gap the professor found. The original-source verifier's synthetic tests validate checker behavior and refusal paths; they are not an R7 run.

**Final test status:** the serialized final-code run recorded in [final-tests.json](evidence/final-tests.json) completed with **85 passed in 5.77 seconds**, exit code 0. Earlier concurrent AppTest invocations had transient controller timeouts; they are not represented as a clean first-pass result or hidden by increasing timeouts. The final serialized run is the passing evidence. Prepared-data SQL and real-data AppTest hardening supplement it. The commands are:

```sh
uv run pytest -q
uv run python -m scripts.run_mutation_checks
uv run python -m scripts.harden_final_app
```

The maintained hardening command above writes [hardening-checks.json](evidence/hardening-checks.json). It reports 36 real-data checks, all passing, using Streamlit AppTest and captured export bytes. This is an in-process app check, not evidence of a hosted browser, concurrent traffic capacity or a native save dialog. A separate [final public browser record](evidence/public-final-checks.json) now reports 23 passing actual-browser checks, including all five cases. Those checks supplement the in-process record; they do not establish simultaneous-user capacity or future uptime.

| Test family | What it protects | Decision protected |
|---|---|---|
| Preparation, loading and actual Parquet | Positive weights/IDs, schema, encoding normalization, source-version changes, UTC bounds, startup/index reconciliation, bounded requests and real runtime account counts. | Avoid a wrong slice, dropped input or an encoded duplicate being read as an audience difference. |
| Weighted metrics, ranks and fixed exclusion | Sum weights rather than rows; numeric ID ties; preserve original ranking/denominator; retained accounts reconcile with removed accounts. | Avoid a false volume/concentration comparison or a second silent exclusion. |
| Tracks, daily counts and audience patterns | Cross-day track aggregation, distinct accounts across multiple tracks, partitions, complete ordered cohorts and original denominators. | Avoid reading prepared rows as people or treating a top-ten sample as the full audience. |
| Credit unions and previews | Shared accounts counted once, ordered additional-account contribution, exact baseline unchanged by preview, dates and top-account concentration. | Avoid inflated collaboration reach or changing report scope without noticing. |
| UI state, exports and empty inputs | Reviewed credits survive workspace changes; listener detail follows its selector; empty selections explain what to change; CSV includes visible retained values and zero rows. | Prevent a stale scope or table from being copied into a report. |
| Source verifier refusal and comparison | Wrong source hashes/samples rejected; decoded-blank names rejected; canonical identity/positive weights checked; altered prepared weights or split track keys fail; app snapshot compared only after independent calculation. | Prevent a synthetic, derived or corrupted file from being called original-source evidence. |

### Tests demonstrably reject wrong calculations

The mutation runner copies source files to disposable directories, introduces one specific error in each copy, and runs the focused hand-worked test. Working app files are not altered. Exit 1 with an assertion failure counts as detection; a collection/import error does not. The unmutated baseline passes. [mutation-checks.json](evidence/mutation-checks.json) preserves source hashes, exact substitutions, command, stdout/stderr and return code for all **14 of 14 caught mutations**.

The following are copied assertion-output excerpts from those actual failing runs. Each row belongs to the indicated main result family; complete output and test names remain in the record. The deliberately wrong copies are not the delivered app.

| Main result protected | Deliberate error | Observed failing output excerpt |
|---|---|---|
| Weighted plays | Count prepared rows instead of summing weights | `assert np.int64(10) == 34` |
| Distinct accounts | Count rows instead of account identities | `assert np.int64(10) == 6` |
| Original top-ten share | Add one to its denominator | `assert np.float64(0.5428571428571428) == 0.5588235294117647` |
| Remaining plays | Return original total without subtracting top ten | `assert np.int64(78) == 3` |
| Single-song count/cohort | Replace distinct-track count with row count | `assert np.int64(3) == 4` |
| Daily accounts | Count rows rather than distinct accounts | `assert [5, 5] == [4, 5]` |
| Track shares/distribution | Add one to the account-play denominator | `assert [0.5, 0.4] == approx([0.555...44 ± 4.4e-07])` |
| Reviewed group | Drop the added credits | `assert np.int64(34) == 39` |
| Period difference | Reverse the subtraction | `At index 2 diff: np.float64(2.0) != -2` |
| Exclusion sensitivity | Return all accounts at every cutoff | `assert [12, 12, 12, 12] == [11, 9, 7, 2]` |
| Additional-credit accounts | Ignore overlap with the current group | `assert np.int64(2) == 1` |
| Dominant playback day | Use the smallest weighted daily count instead of largest | `assert np.int64(16) == 18` |
| Plays per observed account | Add one to the account denominator | `assert np.float64(4.857142857142857) == 5.666666666666667` |
| Repeated-single-song share | Use all single-song accounts as the repeat numerator | `assert np.float64(0.6666666666666666) == 0.5` |

### Heavy everyday use

**Tried:** the real-data opening example, then all seven workspaces in three cycles, plus state-focused tests and an independent agent's adversarial review. **Found:** reviewed credit choices disappeared after leaving Credit groups; an open listener table could remain on its old artist after the selector changed. **Fixed:** durable per-artist reviewed-group state outside disposable widget keys, and a listener table that follows the current selector. Candidate preview is separate from group inclusion; it cannot silently alter group totals. Regression tests cover the original failures, and the independent reviewer reran its probes after repair. The 21 workspace-cycle checks in the real-data record pass. The separate public session also confirmed credit persistence and selector/detail agreement in the real browser. Cold-response performance, ongoing uptime and simultaneous-user capacity are not guaranteed by either focused run.

### Unusual selections

**Tried:** no artists, a literal no-match name, a half-chosen date range, dates with no observations, all seven workspaces on an empty-data date, a ten-artist selection with more shown matches, unequal/overlapping periods and a candidate with no plays. **Found:** empty sensitivity/pattern tables previously resembled meaningful zero results; Select all could keep ten silently; unequal-length raw-total percentages could invite a false comparison. **Fixed:** explicit artist/date no-activity messages; nearby cap instructions and cap notice; N/A percentage changes for unequal lengths; overlap and coverage notices. Date controls and loader validation prevent incomplete/out-of-bounds/contradictory ranges from becoming a result. The no-match state preserves existing selections. The real-data record's empty-workspace checks and the targeted cap/preview/period tests pass; this does not claim every conceivable typed input or every browser has been exercised.

### Tiny groups

**Tried:** a one-account credit, empty dates, fewer-than-ten exclusions and single-song distributions with one or few accounts. **Found:** a correct 100% top-ten share could look like evidence of heavy-listener dependence; one-account single-song values are always 0% or 100%. An early illustrative-range caption incorrectly generalized the one-track example to the multi-track case. **Fixed:** equal-listening context beside original top-ten share; explicit small-count and conditional Wilson explanation; corrected one-track 21%-100% versus multi-track 0%-79% example; majority-removal warning; N/A with no denominator. The range does not cover missing submission data or validate population inference. A small audience remains a limited observation rather than a corrected estimate of the market.

### Data problems

**Tried:** encoded/invisible artist-name equivalents, missing/impossible required values, repeated weighted rows, shared accounts, mixed date coverage, heavy reported account-days and the original-source verification refusal paths. **Found:** HTML-encoded names split the same credit; a few format characters hid otherwise identical names; a few repeated-row fixtures could not catch a row-count substitution. The source file itself is currently missing. **Fixed:** v2 encoding normalization, positive identity/count validation, complete v1-to-v2 weighted-row reconciliation, and cross-day/multi-track fixtures plus source-hash guards. Artist credits that differ only by case or genuinely different performers are not automatically merged. Repeated submitted listens remain events, not duplicates to delete merely because their content repeats. The original publisher-to-prepared equality is still unverified; this missing recoverable input is an open task, not an inherent limit. Missing population coverage, who actually listened, intent and ownership cannot be reconstructed from these fields and remain explicitly stated limits.

### Consistency

**Tried:** selector/table alignment, exact and grouped counts, exclusion on/off, original versus remaining scope, CSV bytes, current source version and case/demo selections. **Found:** the Overview CSV omitted displayed retained columns and selected zero rows; comma-separated group labels were ambiguous; the final encoding correction changed Gaga's group by one play/account. **Fixed:** one common unformatted comparison feeds screen and CSV, with exclusion state and retained columns; scope lists use one credit per line and explicit differences; refreshed cases use v2 counts. The real-data record confirms Taylor's exported 1,840 retained plays/560 accounts and selector alignment. The full v1-to-v2 audit explains the Gaga difference. The final public screenshots and 23-check browser record confirm deployed v2 case counts, canonical Mumford & Sons activity, durable scope, current listener detail, retained CSV values and the native Select all cap/notice. The new 300-second AI-narrated video was recorded from the same public app. All 9,000 video frames and audio decode successfully; its 19 narration cues do not overlap. [Media verification](evidence/demo-verification.json) records the editing method and checks. A real address-bar segment is still required from the team.

### Remaining limits and release actions

The implementation makes source scope, contribution and small-count uncertainty inspectable; it does not turn one submission extract into a complete audience survey. The final public checks and five case captures are complete. The new five-minute final-video export is present at root `demo.mp4`, with a [timed script](demo-final-script.md) and media checks. R6 is not met by these page captures: the real browser address bar has not been recorded. At the team's request, the team will record a short real-Chrome segment showing the README's public URL and app, then replace the first six seconds of the prepared demo while retaining a coherent approximately five-minute recording. A URL banner or a drawn address bar does not satisfy the requirement. The completed replacement must be watched and checked before hand-in.

R7 remains unmet until the unchanged original source file is recovered and its independent output is recorded and compared. Do not rename a prepared-data check or synthetic fixture as that output. The team must also review and own the refreshed case interpretations, verify the submitted live/ZIP state, submit root README, validation, response letter and video by Friday, December 4 at 6:00 p.m. Pacific, and leave the deployed code/data unchanged and accessible until the grade arrives, December 16 at the latest.
