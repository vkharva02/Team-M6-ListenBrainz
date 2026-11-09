# ListenBrainz audience analysis: MVP validation

**Team M6 - November 8, 2026.** This validation combines the five submitted member cases with the design rationale, independent calculations and test evidence. Personas are illustrative; no interviews, private audience-report access or real campaign outcomes are claimed.

**Public app:** [team-m6-listenbrainz.streamlit.app](https://team-m6-listenbrainz.streamlit.app/)

**Demo:** [ListenBrainz MVP - Team M6, five minutes](https://youtu.be/GcXLDQwKaX4). The unlisted video uses AI narration over the public app. Signed-out access and initial playback were verified on November 8; see [video verification](evidence/video-verification.md).

An independent label's catalog analyst needs to decide which audience patterns deserve investigation before planning a campaign. A large play count could reflect many accounts, a few very active accounts, or repeated listening to one track. Confusing these patterns could misdirect limited research and campaign resources. This app brings plays, account breadth, concentration and track exploration into one inspectable workflow. It supports investigation alongside the label's own reports; it does not predict the best campaign.

The app uses the complete selected incremental dump `listenbrainz-listens-dump-2731-20261019-000003-incremental`, condensed without event sampling into 2,967,629 weighted rows representing 3,982,075 accepted listens and 24,168 accounts. A row counts reported plays for one UTC day, exact artist credit, account and track. All play totals sum `play_count`. These accounts are not verified people or a representative sample of the whole music market.

The source's submission window is October 18-19, 2026 UTC. Observed playback dates reach from February 13, 2005 to October 19, 2026 because submitted histories can contain older listens. Selecting a month of playback dates does not establish a month of complete observation. Raw JSON, unused attributes and the separate reference archive are omitted from runtime files; no accepted events from the chosen listen dump were sampled out. Runtime files total approximately 56.7 MB. The manifest records the exact source and checksums.

## 1. Design

### Users, decisions and supporting research

The primary intended user is a catalog analyst preparing a campaign discussion. The team's vision proposes three related questions: is observed activity spread across accounts, does it depend on a few heavy accounts, and do those accounts explore tracks or repeat one? This meeting scenario is a design hypothesis, not a claim that Merge Records employees were interviewed. The five cases in Section 2 ground their specific situations and alternatives in public sources.

Spotify's [Audience segments documentation](https://support.spotify.com/us/artists/article/audience-segments-on-spotify/) distinguishes engagement levels and lets users compare audience and stream shares. That supports examining breadth and intensity together. It does not establish that our account counts equal Spotify's audience or that one observed track proves a preference. The app has no active-versus-programmed listening information and does not recreate those segments.

ListenBrainz's [Data Dumps documentation](https://listenbrainz.readthedocs.io/en/latest/users/listenbrainz-dumps.html) describes individual listen records and explains that increments follow submission time. This supports separating submission coverage from playback dates. One increment cannot be treated as a complete historical snapshot. These sources support the design; they do not replace the two context-specific sources required for each member's case.

A [Sony Music Data & Insights Analyst posting](https://careers.sonymusic.com/jobs/8918545002/) describes combining streaming, sales and audience evidence for campaign and spending discussions, including reconciling conflicting data. This supports designing an inspectable research tool for an analyst, but a major-label job description does not establish the exact workflow of an independent label. [Merlin's Insights Reports](https://merlinnetwork.org/insights-reports/) provides a closer independent-sector alternative: members receive reports tied to the deals they participate in. We therefore put our observed patterns alongside, rather than in place of, the label's available platform reports. These are research-based design inferences, not evidence of adoption. Both sources were checked November 8.

The member cases also show why identity and reporting scope require review. [MusicBrainz's artist-credit guideline](https://musicbrainz.org/doc/Style/Artist_Credits) follows release/track credits, including joining phrases; strings cannot be automatically equated to one campaign catalog. [Universal Music Canada's soundtrack credits](https://www.universalmusic.ca/2018/10/15/a-star-is-born-soundtrack-debuts-at-1-on-billboard-200/) distinguish Gaga/Cooper duets from solo performances on the same album. This supports keeping an exact-credit baseline, reviewing each group and checking recording ownership outside the app.

### Live evidence and design limits

The public deployment was checked without viewer sign-in on November 7. The team's [public verification record](evidence/public-verification.md) documents selections and nine screenshots; a separate [public check record](evidence/public-checks.json) verifies Mitski's counts and CSV resource. Those checks establish functionality for the exercised selections, not user adoption or future uptime. Initial hosted interactions were slow in one session. The cases provide a reasoned design evaluation; they do not demonstrate adoption, improved campaign outcomes or acceptable response times under concurrent use.

### Why these features were built

| Feature | What it lets the analyst investigate | Guard against a misleading reading |
|---|---|---|
| Plays, accounts and original top-ten share | Distinguish activity volume from account breadth; expose contributing plays and actual top-account count. | Accounts are not people. A high concentration does not establish bots. |
| Remaining-listener detail | Inspect every account after removing each artist's original top ten once. Pagination and a complete export preserve the supporting rows. | Original concentration remains visible; the excluded set is fixed, not repeatedly reranked. |
| Exclusion sensitivity | Compare top 1, 3, 5 and 10 removals rather than trusting one cutoff, especially for a small audience. | Show the fraction of accounts removed and flag majority removal. |
| Reviewed credit groups | Compare exact-credit results with a union of explicitly selected variants. | Text matches are suggestions, not verified identities. Keep the exact result; never sum per-credit account counts. |
| Daily activity and two periods | Inspect observed date patterns and keep both periods' counts, day lengths and differences visible. | Coverage comparability is unknown. Zero-baseline percentage change is undefined. Differences do not prove growth. |
| Original-account track distribution | Inspect all tracks behind a most-played-track summary. | Track shares use that account's artist plays; client-supplied titles are not verified recordings. |
| Whole-audience single-song summary and repeat cohort | Check whether a pattern found among top accounts also occurs across the original audience. Inspect and export every qualifying account. | Split one-play from repeat accounts; do not imply contactability or campus/market preferences. |
| Bounded search, labelled empty states and CSV provenance | Make 226,711 credit strings usable and preserve dates, scope and version when evidence is shared. | Refuse oversized requests rather than silently returning partial data. |

### Alternatives and deliberate limits

Platform audience reports are closer to a label's own platform-specific audience. SQL and spreadsheets allow independent calculations but require repeated selection, ranking and reconciliation. The app's proposed value is making those checks visible and repeatable in a meeting, alongside those alternatives. It has not been validated as a replacement for internal campaign evidence.

We deliberately omit campaign-return forecasts, automatic budget or airtime allocation, bot classifications, contact lists, automatic artist merging and market-growth estimates. Neither this sample of accounts nor one submission increment supports those conclusions. Reviewed grouping is local to its workspace. Identical titles within a reviewed group share a track key and may conflate recordings; different titles may still describe the same recording. No permanent identity resolution is claimed.

The original all-name picker could fail in a browser. The shared search fix sends at most 50 ranked matches plus current selections. App requests are capped at 500,000 prepared rows before loading; two-period analysis bounds their combined rows. Caches have entry and time limits. These choices support the intended narrow artist/date workflow, not an unrestricted all-catalog analysis or a guarantee about concurrent hosted users.

## 2. Cases

### Coverage of users and decisions

All five member case PDFs supplied in `cases/` are included below. Four concern catalog research or reporting; Maya is a difficult edge case where a campus editorial decision exceeds the data's population and scope. The two credit-group cases test different decisions: Elena defines collaboration reporting scope; Theo assesses whether variants should affect artist ranking and whether an old history or a false match could distort it. They use the same feature but different evidence and failure modes.

| Member and case | Decision tested | Author's conclusion and limits |
|---|---|---|
| Vishnu Kharva - Maya Chen | Which artists merit research for a campus-radio feature? | Useful preliminary comparison; breaks the claim that counts can select a feature or estimate campus demand. Log CR-11 to distinguish breadth and intensity. |
| Zimeng Yang - Nora | Does an apparent Waxahatchee difference warrant a paid study? | The side-by-side view supports screening; check other reports before commissioning. Zero-to-23 observed plays is not audience growth. |
| Amyle Duong - Lena Ortiz | Does Mitski's single-song activity warrant catalog-discovery research? | Form a research question, then seek authorized reports. Request the repeated-single-song share separately from the broader single-song share (CR-12). |
| Tara Afshari - Elena | Should a Lady Gaga report include selected collaboration credits? | Report exact and reviewed scope side by side; the 37 extra accounts are a scope difference, not newly acquired fans. Log clearer group labels as CR-14. |
| Derek Wu - Theo Marsh | Should Arcade Fire's variants be combined before ranking it? | Use the exact 30-day baseline with a variant check and compare nearby artists before shortlisting; breaks unrestricted merging. Request per-credit contributions, dates and concentration before adding credits (CR-13). |

### How to read the included cases

Each case retains its author's context, screenshots, interpretation and verdict. The authors describe public-app captures; the repository's separate browser records and independent calculations support the relevant results. Sources are linked within the cases. The case sequence is Maya, Nora, Lena, Elena, then Theo; PDF bookmarks jump to each one. These are evidence-based scenarios, not interviews or claims that the personas actually ran campaigns.

Compilation notes: Vishnu confirmed Zimeng's authorship on November 8. The combined copy reflows Lena's clipped arithmetic code and repairs Nora's local-file link; original individual PDFs remain unchanged. Written selections/results supplement small screenshot text.

Nora and Lena refer to scripts absent from the supplied repository. Their counts and arithmetic are reproducible in [validate_cases.py](scripts/validate_cases.py) and [case-checks.json](evidence/case-checks.json); this does not verify the authors' original command histories. Separate SQL checks verify the data counts.

Elena's proposed CR-11 duplicates Maya's number; it is logged as CR-14. Lena's missing CR-12 entry is now logged too. CR-11 through CR-14 remain open and unimplemented. Original case wording is retained for provenance.

<!-- INCLUDE_PDF: cases/vishnu-maya-case.pdf -->

<!-- INCLUDE_PDF: cases/nora-waxahatchee-study-case-final.pdf -->

<!-- INCLUDE_PDF: cases/lena-mitski-study-case-final.pdf -->

<!-- INCLUDE_PDF: cases/elena-lady-gaga-case.pdf -->

<!-- INCLUDE_PDF: cases/derek-theo-case-final.pdf -->

## 3. Numbers

### Definitions and what counts as correct

Filters use exact selected artist credits and inclusive UTC playback dates unless a reviewed credit group is explicitly labelled. Required identifiers and counts must be valid; no-data shares are N/A rather than zero. Percentages are rounded only for display. The following definitions apply before exclusion unless stated otherwise.

| Measure | Definition | Correctness evidence |
|---|---|---|
| Plays | Sum of positive `play_count` for the selection. Prepared rows are weighted aggregates, not individual plays. | Independent SQL sum; raw/accepted/grouped reconciliation. |
| Distinct accounts | Unique positive `user_id` with observed plays. Credit-group accounts use a union. | Independent SQL count-distinct; overlapping-account fixture. |
| Original top-ten share | Sum plays per account; sort by plays descending, numeric ID ascending; take up to ten. Divide their plays by all original plays. | Independent SQL ranking and totals; numeric tie fixture. |
| Remaining activity | Remove the original ten once per artist, preserving the original concentration. | Removed plus retained plays/accounts reconcile; original IDs do not appear in retained detail. |
| Track breadth and top-track share | Distinct track keys per account/artist; most-played track plays divided by that account's artist plays. Track ties use ascending key. | Cross-day hand example, full distribution reconciliation and independent BTS SQL. |
| Single-song accounts | Exactly one distinct observed track across the original period; partition into exactly one play and at least two plays. Denominator is all original accounts. | Independent grouped SQL, full cohort ID comparison and partition fixture. |
| Daily activity | Sum plays and count distinct accounts per playback day. Include selected days with no observed events. | Daily plays reconcile to the period total. Daily account counts are not added as period-unique accounts. |
| Period differences | Period 2 minus period 1, with inclusive day lengths. Percent change divides by period 1, undefined if it is zero. | Independent date-filtered SQL and a zero-baseline hand example. |
| Exclusion sensitivity | Repeat original rank/remove at cutoffs 1, 3, 5 and 10, capped at available accounts. | Independent SQL-ranked counts, monotone remaining counts and majority-removal example. |

### Independent local checks

On November 8, the locked repository environment reran `python -m scripts.validate_mvp` and passed 15 checks (normal laptop command: `uv run python -m scripts.validate_mvp`). The [script](scripts/validate_mvp.py) queries committed Parquet with DuckDB SQL separately from the app's pandas implementation; it stops on a mismatch. [number-checks.json](evidence/number-checks.json) records app and independent results. It is a cross-check over the prepared data, not proof that the source submissions are complete or truthful. No external published market total is used as a benchmark.

| Selection in version 20261019-v1 | App result and independent result | Outcome |
|---|---|---|
| Taylor Swift, Sep 20-Oct 19 | 3,397 plays; 570 accounts; top ten 1,557 plays; retained 1,840 plays / 560 accounts. | Agree. 1,557 / 3,397 = 45.83%, displayed as 45.8%. |
| Arcade Fire, same period, four specified credits | Reviewed union: 243 plays / 110 accounts. Exact credit: 237 / 106. | Agree. An account appearing in two credits is counted once. |
| Waxahatchee, same period | 23 plays / 14 accounts; remaining accounts at 1/3/5/10: 13/11/9/4. | Agree; top-ten removal leaves 4 plays. |
| Waxahatchee, Sep 20-Oct 4 versus Oct 5-19 | 0 versus 23 plays; 0 versus 14 accounts. | Agree. Differences are +23 / +14; percent change is undefined. |
| BTS, Sep 20-Oct 19 | Daily totals sum to 177,913; October 18-19 contributes 172,979. | Agree. Unknown completeness prevents a growth claim. |
| BTS account 139798, October 18-19 | 37 tracks; 6,056 plays; top track 736 plays, or 12.2%. | Agree; full track distribution reconciles. |
| Lady Gaga, Sep 20-Oct 19, six exact strings listed below | Exact: 1,105 plays / 441 accounts. Reviewed group: 1,172 / 478; added scope: 67 plays / 37 accounts. | Independent SQL agrees with the app group; the extra accounts are not a growth measure. |
| Arcade Fire, all observed playback dates | Exact: 1,657 plays / 121 accounts; four-credit union: 2,014 / 127. | SQL agrees. The broader dates include imported history; this is not a current-audience estimate. |
| Mitski, Sep 20-Oct 19 | 517 plays / 195 accounts; 140 single-song = 119 one-play + 21 repeat accounts. | Agree, including every repeated-account ID and count. |

The supplementary command `uv run python -m scripts.validate_cases` passed 14 checks on November 8. [case-checks.json](evidence/case-checks.json) records the Lady Gaga SQL/app comparison, Nora's daily counts, Theo's historical-credit evidence and labelled arithmetic. Lady Gaga's six strings are `Lady Gaga`; `Lady Gaga, Bruno Mars`; `Lady Gaga / Bradley Cooper`; `Lady Gaga & Bruno Mars`; `Lady Gaga & Bradley Cooper`; and `Lady Gaga, Bradley Cooper`.

Nora's only observed days are October 17 (1 play / 1 account) and October 18 (22 plays / 14 accounts); daily account counts overlap. For Theo, `The Arcade Fire` adds 352 all-date plays from 4 accounts, only 3 new to the exact-credit account set. Account 217698 supplies 326 plays (92.6%) from 2007-2012. Rerunning [Theo's script](cases/check_theo_credits.py) reproduced his SQL/app results. These observations support the authors' coverage and scope cautions, not audience-growth claims.

The full-data gap test also confirms 2,967,629 grouped rows, 3,982,075 summed plays and 24,168 accounts against the manifest, and independently reconciles every artist's indexed play total. These checks found no discrepancies. They do not establish that all client-supplied artist names are correct or that the source represents the target population.

### Limits on the numerical conclusions

Accounts may not map one-to-one to people; missing activity and incomplete submission coverage remain unresolved. High concentration does not diagnose manipulation. Grouping needs human identity review and does not identify recordings reliably. Repeated single-song accounts are observed patterns, not contact lists or inferred preferences. Public screenshots show exercised settings, not all possible inputs. Keep the data version and scope with each result and repeat checks when those change.

### Public app agreement

The team's signed-out Safari Private and Chrome Guest checks in [public-verification.md](evidence/public-verification.md) confirm the hosted version's Taylor Swift, Arcade Fire, Waxahatchee, BTS and Mitski examples, empty states and CSV contents. These are reported observations from the team's record. A separate fresh-profile check confirms all seven workspace screens, original listener/track detail, Mitski's original counts and the complete 21-account repeat-cohort resource. Its CSV retrieval did not use viewer credentials. That headless check did not confirm native file saving; the team's separate browser record reports inspecting saved CSVs.

A fresh signed-out Chrome session on November 8 also selected Elena's five added Lady Gaga credits. The real public CSV resource, fetched without credentials, returned exact 1,105 plays / 441 accounts and reviewed 1,172 / 478, with the same dates, six credit strings and version. These agree with the supplementary SQL/app check; see [final hosted case check](evidence/final-public-case-check.json). This verifies the resource contents, not a native save dialog or every possible selection.

The next two details are cropped from genuine public screenshots. Crops remove unrelated browser/interface areas and arrange the original pixels for readability; no displayed values are redrawn. Captions identify the selections.

![Figure N1. Arcade Fire, September 20-October 19, 2026 inclusive, Credit groups. The selected variants are The Arcade Fire; Arcade Fire, Owen Pallett; and Arcade Fire & Owen Pallett. The exact result is 237 plays / 106 accounts and the reviewed union is 243 / 110. Source: evidence/public-screenshots/arcade-fire-credit-group.jpg, signed-out public session, November 7. Original selected-credit and table crops are arranged together.](evidence/validation-assets/credit-group-detail.png)

![Figure N2. Mitski, September 20-October 19, 2026 inclusive, original Audience patterns. 140 of 195 accounts have one observed track, partitioned into 119 one-play and 21 repeat accounts. Source: screenshots/public-mitski-patterns.png, fresh signed-out public session, November 7. This is an original-pixel crop.](evidence/validation-assets/mitski-summary-detail.png)

## 4. Tests

### Current result and additions beyond the starting build

On November 8, `python -m pytest -q` in the locked repository environment completed with **37 passed** (normal laptop command: `uv run pytest -q`). The professor baseline had 22 tests. The shared artist-search fix brought the suite to 23; this MVP adds nine exploration tests, two additional dashboard workflows, and Vishnu's three existing gap tests. The additions are in [test_explore.py](tests/test_explore.py), [test_dashboard.py](tests/test_dashboard.py) and [test_vishnu_gaps.py](tests/test_vishnu_gaps.py). The independent 15-check MVP script and 14 supplementary case checks are separate commands, not included in that count. Both were rerun successfully on November 8.

| Test family | What it protects | Why that matters to a decision |
|---|---|---|
| Preparation and loading | Reconciliation, immutable publication, schema/identity checks, inclusive dates, parameterized queries and preflight refusal. | Avoids dropped events, wrong date slices and silently partial results. |
| Original weighted metrics | Sum weights, deterministic numeric ties, original top ten, preserved concentration, input immutability. | Avoids mistaking prepared row counts for plays or changing an excluded set invisibly. |
| Remaining profiles and sensitivity | Fixed excluded IDs; removed plus retained reconciliation; cutoffs; empty and small audiences. | Makes the retained-audience question and cutoff dependence inspectable. |
| Tracks and audience patterns | Cross-day aggregation, track ties, breadth/shares, single-song partition and the complete repeat cohort. | Prevents a summary or top-ten sample from being treated as the whole audience. |
| Groups, dates and period comparisons | Account unions, literal/token-bounded suggestions, daily totals/unknown coverage, zero baselines and day lengths. | Avoids double-counting reach and presenting undefined changes as growth. |
| Dashboard workflows | Bounded search, retained selections, errors/no partial table, all workspaces, focus after artist changes and account changes after date filters. | Keeps visible controls aligned with the result and avoids stale detail. |

### Expected values from outside the implementation

**Fixed exclusion.** A hand-worked fixture has 12 accounts contributing 12, 11, ... , 1 plays: 78 total. The original top ten contribute 75, leaving accounts 11 and 12 with 3 plays. The test checks those exact IDs, rank order and conservation; shuffled input must give the same retained detail. The test would fail if the app reranked and excluded a second set.

**Cutoff ties.** Nine accounts contribute five plays each, and IDs 2 and 10 contribute four each: 53 plays. The ten-account cutoff must include ID 2 before ID 10, contribute 49 plays, and leave four plays from one account. This checks the actual numeric tie rule rather than a convenient display order.

**Cross-day replay.** Account 1 has three plays of track a on each of two days and five of track b: 11 total, two distinct tracks, top track a with six plays and share 6/11. Account 2 has eight plays of a. The test catches ranking by individual prepared rows instead of aggregated track activity.

**Credit union.** Two plays under credit A and three under A & B belong to the same account; one further play belongs to another. A reviewed group must contain six plays and two accounts, not three summed accounts. The exact-credit input must remain unchanged.

**Zero and missing activity.** An empty baseline followed by 78 plays and 12 accounts has absolute differences of 78 and 12, but undefined percentage changes. Empty audiences have N/A shares, and excluding up to ten from three accounts leaves zero. A reindexed zero-observation day retains an unknown-completeness label.

### What the suite does not guarantee

Local unit and headless app tests cannot guarantee every browser, concurrent hosted-user capacity, identity accuracy, representativeness, source-data completeness or future uptime. The genuine public verification record supplements them with exercised browser selections and downloads. One session observed slow initial responses; no latency target or load-test result is claimed. The team must recheck the anonymous link through December 16 and review any findings before final submission.

### Evaluation and follow-up

The five cases support a bounded conclusion: the app makes account breadth, weighted activity, exclusion and reporting scope inspectable, and helps users decide what to investigate next. It does not validate market reach, causality, bot identification, campaign response, ownership or campus demand. The authors' change requests expose remaining interpretation risks even when calculations are correct. CR-11 to CR-14 remain open in [change-requests.md](change-requests.md); the team should prioritize them through its review process, without describing them as implemented.

Before hand-in, members should read their reproduced case and the shared definitions/results, confirm that they can defend the reasoning, and watch the uploaded demo. One member submits a ZIP of the committed repository containing root `README.md` and this `validation.pdf`; each member separately uploads their individual Module 11 PDF. The public app and video must remain accessible without login, and the app must stay available through December 16. Final upload, deadline confirmation and ongoing hosting checks are team actions, not tests this PDF can certify.
