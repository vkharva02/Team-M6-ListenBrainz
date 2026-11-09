# Theo Marsh: should Arcade Fire's credit variants be combined before ranking it?

**To:** Theo Marsh, catalog analyst  
**From:** Derek Wu  
**Date:** November 8, 2026

**Bottom line.** Rank Arcade Fire on its exact credit, and note that the reviewed variants add
only 6 plays and 4 accounts over the selected 30-day window, September 20–October 19, 2026. Use the app's Credit groups view as a check,
not as a merge: do not combine credits over long date ranges without seeing who the extra plays
come from, do not treat a matching name as the same artist, and do not count co-credited releases
your label may not own. I logged a change request (CR-13) so the app shows what each credit would
add before it is added.

## 1. The person and the decision

Theo Marsh is an illustrative catalog analyst at an independent record label. Before each
quarterly catalog-campaign meeting, he ranks catalog artists by how many accounts listened to
them over the selected 30-day window, September 20–October 19, 2026. This quarter he must decide whether to report Arcade Fire under its
exact credit alone, or first combine credit variants he has reviewed, such as "The Arcade Fire"
and "Arcade Fire & Owen Pallett". Counting too narrowly could understate the artist's reach and
drop it from the shortlist; merging too loosely could add another artist's listeners and
overstate it.

## 2. His real situation and alternatives

Label analysts work from recurring catalog reports. Secretly Group, which describes itself as
"a leading independently-owned music company", advertised a Data Analyst role that sends regular
streaming, playlisting and video reports to staff and artist managers and monitors the catalogue
for spikes (source 1; undated posting, probably 2023). For an independent label such as Merge
Records, whose roster includes Arcade Fire (source 6), platform reports are organised by artist:
LabelGrid, a distributor writing about its own product, notes that Spotify for Artists shows a
roster artist by artist and cannot give a whole-catalog overview (source 3).

The same artist is legitimately credited in more than one way. MusicBrainz's official style
guideline says a credit follows the release "including the join phrases" and keeps a "The" when
the release uses one (source 4), so "The Arcade Fire" and "Arcade Fire & Owen Pallett" are real
credits, not typos, and text alone cannot prove two strings are the same act. ListenBrainz users
have reported one artist listed twice in their statistics, which a developer said spreads data
"across multiple artists" (source 5, 2021). Platforms treat identity as a profile: Spotify
explains how to fix a catalog "split across multiple profiles" (source 2).

**What our data do not contain:** which recordings his label owns, the MusicBrainz artist IDs
behind each credit (our data key artists by the submitted text), and the label's own platform
reports. **His alternatives:** the artist's platform reports, which count by profile but cover one
platform and one artist at a time (sources 2, 3); a catalog analytics service such as LabelGrid
(source 3, vendor claim); MusicBrainz itself (source 4); and the label's metadata or royalty
team, who know which releases are the label's.

## 3. The app in use

**Live link:** <https://team-m6-listenbrainz.streamlit.app/>

Theo searches `arcade fire`, picks **Arcade Fire**, keeps the default playback dates
**2026-09-20 to 2026-10-19** (UTC, inclusive), leaves top-10 exclusion off and opens **Credit
groups**. The app suggests three other credits; he adds **The Arcade Fire**, **Arcade Fire, Owen
Pallett** and **Arcade Fire & Owen Pallett**. The exact credit has **237 plays from 106
accounts**; the group of four has **243 plays from 110 accounts** (Figure 1).

<img src="screenshots/01-credit-group-30-days.png" width="78%">

*Figure 1. Credit groups, Arcade Fire, 30 days. Selections in the sidebar; the three added
credits at top right.*

Widening the dates to every observed playback date, **2005-02-13 to 2026-10-19**, the exact
credit has **1,657 plays from 121 accounts** and the group **2,014 plays from 127 accounts**
(Figure 2).

<img src="screenshots/02-credit-group-all-dates.png" width="78%">

*Figure 2. The same group over all observed playback dates.*

Searching the variants for `regine` (for band member Régine Chassagne), the app offers
**Regine Velasquez**, a different singer, as a credit to add, with only its general warning that
suggestions are text matches (Figure 3; nothing was added).

<img src="screenshots/03-regine-suggestion.png" width="70%">

*Figure 3. A text-match suggestion for a different artist.*

## 4. Reading the result for his decision

**Does the number measure what he cares about? Partly.** He cares about the artist's reach; the
app counts one credit *text* at a time (kind 1, *one row per what*). Over 30 days the gap is
small: the group adds 6 plays (+2.5%) and 4 accounts (+3.8%), 3 of them from the Owen Pallett
co-credit. The exact credit already captures nearly all observed reach for his ranking.

**Who is in the rows, and who is not?** Over all dates, "The Arcade Fire" adds 352 plays (+21.2%)
but only 3 new accounts. 326 of those plays come from one account, played January 2007 to May
2012; just 1 is from 2026. This looks like imported listening history, a *which dates belong*
problem (kind 5): one person's past habit, not today's audience. Listeners on platforms that do
not submit to ListenBrainz are missing entirely. The app uses one incremental submission dump,
not complete ListenBrainz history. These counts describe observed activity in that dump; they
do not establish the artist's complete audience during the selected dates.

**What outside the data matters?** Ownership. A co-credit like "Arcade Fire & Owen Pallett" may
be another label's release, and the data have no ownership column. His platform reports count by
artist profile (sources 2, 3), so they will not match a total built from credit strings.

**What could he wrongly conclude?** (1) That the all-dates group shows a bigger audience. Over all observed
dates, the reviewed group adds 21.5% more plays but only 5.0% more accounts. Most added plays
come from one account's historical listening.
(2) That a suggested credit is the same artist: adding Regine Velasquez would raise the 30-day
group from 243 to 286 plays (+18%) from 2 accounts. The app shows only the group total, so
neither mistake is visible on screen.

**Check.** `cases/check_theo_credits.py` recomputes these numbers with DuckDB SQL, separately
from the app's pandas code. Run `uv run python cases/check_theo_credits.py` in the team repo.
Key output:

```text
A. Exact credit vs reviewed group: SQL vs the live app's own numbers
   30 days:      SQL exact 237 / 106, group 243 / 110   app group 243 / 110
   all observed: SQL exact 1657 / 121, group 2014 / 127 app group 2014 / 127
B. Accounts each credit adds that are not already in the exact credit
   30 days:      Arcade Fire, Owen Pallett 3 | The Arcade Fire 1
                 Arcade Fire & Owen Pallett 0
   all observed: The Arcade Fire 3 (352 plays) | Arcade Fire, Owen Pallett 3
                 Arcade Fire & Owen Pallett 0
C. "The Arcade Fire", all dates: account 217698 = 326 of 352 plays,
   2007-01-09 to 2012-05-20 (82 days)
   plays by year: 2007 67 | 2008 31 | 2009 15 | 2010 165 | 2011 42
                  2012 9  | 2014 2  | 2017 20 | 2026 1
E. If "Regine Velasquez" were added, 30 days: +43 plays, 2 accounts
F. Spoon, blank search: 13 suggestions = Spoon + 12 others;
   11 name a different act (9 Jam & Spoon credits, T-Spoon,
   "Space Cat, NO SPOON")
```

## 5. The verdict: break

**Theo is better off with the app, as a check on his 30-day ranking.** Of his alternatives, it is
the only one that shows the exact credit and a reviewed group side by side with each account
counted once; Spotify for Artists covers one profile on one platform, and MusicBrainz lists
credits but not listening. For Arcade Fire it shows that combining credits changes 30-day reach
by under 4%. The exact credit is a reasonable starting point, but Theo should check nearby
artists before deciding whether four additional accounts would change the shortlist.

**What he must not use it for:** merging credits over long date ranges without checking who the
added plays come from; treating a suggested credit as the same artist because the name matches;
or claiming plays from co-credited releases his label may not own.

**But the app is not as good as it gets with these data.** The numbers that would have protected
him, how many new accounts a credit adds, how concentrated its plays are and when they were
played, are already in our prepared data; the workspace shows only the group total. The same gap
misleads other users: for Spoon, another Merge artist, 11 of 12 suggested credits name a different
act. CR-13 adds that information next to each candidate credit and changes no existing number,
so Maya's, Nora's and Lena's results are unaffected.

> **CR-13: Show what each credit would add before it joins a reviewed group** (in the team's
> `change-requests.md`). In Credit groups, list every suggested or searched credit, before it is
> added, with its plays and accounts in the selected dates, accounts not already in the exact
> credit, share of its plays from its top account, and first and last playback day. Acceptance:
> for Arcade Fire over all observed dates, "The Arcade Fire" shows 352 plays, 4 accounts, 3 new,
> 92.6% from its top account, 2007-01-09 to 2026-10-18, matching independent SQL. Existing exact
> and group totals are unchanged for every artist.

**Sources** (free online, checked November 8, 2026)

1. Secretly Group, via Artist & Fan: [Secretly Group now hiring Data Analyst](https://artistandfan.com/publications/article/read/index/secretly-group-now-hiring-data-analyst) (job posting, undated)
2. Spotify for Artists Support: [Music mixed up with another artist](https://support.spotify.com/us/artists/article/music-mixed-up-with-another-artist/)
3. LabelGrid (vendor blog, September 2026): [Streaming analytics for record labels](https://labelgrid.com/blog/guides/streaming-analytics-for-record-labels/)
4. MusicBrainz: [Style / Artist Credits](https://musicbrainz.org/doc/Style/Artist_Credits) (official style guideline)
5. MetaBrainz Community forum (August 2021): [Artists listed twice in charts and reports](https://community.metabrainz.org/t/artists-listed-twice-in-charts-and-reports-one-hyperlinked-to-mb-and-the-other-not/545715)
6. Merge Records: [Arcade Fire artist page](https://mergerecords.com/collections/arcade-fire)
