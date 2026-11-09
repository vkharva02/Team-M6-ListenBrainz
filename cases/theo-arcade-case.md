# Case: Theo Marsh, deciding whether to combine Arcade Fire's credit variants before ranking it for a catalog campaign

> **Individual. Hand in one PDF file**, not this Markdown file: one case for **your team's
> app**, one specific person using it for one real decision, with screenshots of your team's
> **live app**. Upload the PDF to **Brightspace → Hand In Work** before Quiz 11. Your team also
> puts it in Section 2 (*Cases*) of its MVP `validation.pdf`, graded by MVP criteria 6 and 7 in
> `mvp.md` (in your section's repo). Full instructions: Module 11 handout, 11.7 and *What to hand in*. The four
> questions are in 11.1, and how to make the PDF is in 11.4.
>
> **Where to write.** Copy this file into your team's private repo, in any folder your team
> chooses, and rename it for your person, such as `ana-orders.md`. Save screenshots in a folder
> `screenshots/` next to it. Push as you go, so teammates can see your case.
>
> **In class, for Mei,** use `mei-case.md` in your section's repo instead: it is set up for
> copying in your `/class` answers.
>
> **Claim your person first.** Agree as a team who takes which person and decision, or fill in
> part 1, push this file and tell your teammates: the earlier claim keeps it. A case for the same
> person and decision as a teammate's earlier claim does not count. Together, the team's cases
> should cover your main kinds of users and at least one difficult case.
>
> Five parts: **1** the person and the decision; **2** their real situation and their
> alternatives, from at least two sources; **3** the app in use, with live-app screenshots; **4**
> reading the result for their decision; **5** the verdict: prove the app is as good as it gets
> for this person, or break it with a change request. Codex can find sources, take screenshots
> and make the PDF. What the result means for this person, and the verdict, are yours.

<!--
  How to fill it in:
  - All five parts are required. Replace every placeholder that says "Write" or "Paste",
    including the title. Keep the headings. The boxed lines,
    which start with >, may stay in the PDF; these comments do not show in it.
  - Show what you did and what you saw, not only a conclusion: the selections, the numbers on
    the screen, the source and what it says, the check you ran and its result.
  - Make the PDF as in handout 11.4, with the Markdown Preview Enhanced extension installed in
    VS Code: right-click in the file, "Markdown Preview Enhanced: Open Preview to the Side",
    then right-click in the preview, "Export -> Chrome (Puppeteer) -> PDF". Name it for your
    person, such as case-ana-orders.pdf. Open it and check that every screenshot is readable.
    If the export fails, ask Codex to fix it.
-->

## 1. The person and the decision

> **Enough:** a specific person and one decision your app is for, so that a reader who has never
> seen your project can picture it.

<!-- Who they are, with a name you make up and their job or situation; the decision; when it comes up;
     and what they lose if they decide badly. "A store manager" is too general; "Ana, who
     manages a grocery store and decides each Thursday how much fresh produce to order for the
     next week" is a person. A difficult case is welcome: a user the app serves badly, or one at
     the edge of what it is for. Two to four sentences. -->

Theo Marsh is a catalog analyst at an independent record label (an illustrative persona). Before each quarterly catalog-campaign meeting, he ranks catalog artists by how many accounts listened to them over the last 30 days. This quarter he must decide whether to report Arcade Fire under its exact credit alone, or to first combine credit variants he has reviewed, such as "The Arcade Fire" and "Arcade Fire & Owen Pallett". Counting too narrowly could understate the artist's reach and drop it from the shortlist; merging too loosely could add listeners of a different artist and overstate it.

## 2. Their real situation and alternatives

> **Enough:** how this kind of person makes this decision today, what they are trying to
> achieve and what matters to them, and the alternatives they have to your app, from at least
> two sources you read.

<!-- Sources you can open free online: an official rule or government page, job postings, a news
     or trade article, the alternatives' own websites, or a forum where people in that role
     discuss the decision. Say which source each claim comes from.
     Say what matters to this decision that your app's data do not contain, such as a rule, a
     cost, the person's own circumstances or a recent change. Then name their alternatives: other tools or
     websites, other public data, people they can ask, or how they decide now. Part 5 compares
     your app with these. One or two paragraphs. -->

**How analysts like Theo decide today.** Label analysts work from recurring catalog reports.
Secretly Group, which describes itself as "a leading independently-owned music company",
advertised a Data Analyst role that sends regular streaming, playlisting and video reports to
staff and artist managers and monitors the catalogue for spikes, using Google Sheets, Data Studio
and Excel (source 1; the posting is undated and probably from 2023). For an independent label such as Merge
Records, which lists Arcade Fire on its roster (source 6), the platform reports are organised
by artist: LabelGrid, a distributor writing about its own product, notes that Spotify for
Artists shows a roster artist by artist and cannot give an overview of a whole catalog (source 3).

**Why credit strings matter, and what our data lack.** The same artist really is credited in
more than one way. MusicBrainz's official style guideline says a credit should follow the
credit printed on the release or track, "including the join phrases", and should include a
definite article when the release uses one (source 4). So "The Arcade Fire" and "Arcade Fire &
Owen Pallett" are legitimate credits, not typos, and text alone cannot say whether two strings
are the same act. ListenBrainz users have reported the resulting problem in their own
statistics: the same artist listed twice, which a ListenBrainz developer said spreads data
"across multiple artists" (source 5, 2021; the mapping has changed since). Platforms treat
identity as a profile, not a string: Spotify's support page explains how to fix music on the
wrong profile or a catalog "split across multiple profiles" (source 2). What matters to Theo
that our data do not contain: which recordings his label actually owns (a collaboration may
belong to another label), the MusicBrainz artist IDs behind each credit (our prepared data key
artists by the submitted text), and the label's own platform reports.

**His alternatives.** (a) The artist's platform reports, such as Spotify for Artists, which
count by artist profile and so already combine credit spellings on that platform, but cover
only that platform and are viewed one artist at a time (sources 2, 3). (b) A catalog analytics
service such as LabelGrid, which totals the label's own catalog across stores (source 3;
vendor claim). (c) MusicBrainz itself, where he can look up which credits contain Arcade Fire's
artist ID (source 4). (d) Asking the label's metadata or royalty team which releases are the
label's.

**Sources** (free online, checked November 8, 2026):

1. Secretly Group, via Artist & Fan: [Secretly Group now hiring Data Analyst](https://artistandfan.com/publications/article/read/index/secretly-group-now-hiring-data-analyst) (job posting, undated)
2. Spotify for Artists Support: [Music mixed up with another artist](https://support.spotify.com/us/artists/article/music-mixed-up-with-another-artist/)
3. LabelGrid (vendor blog, September 2026): [Streaming analytics for record labels](https://labelgrid.com/blog/guides/streaming-analytics-for-record-labels/)
4. MusicBrainz: [Style / Artist Credits (official style guideline)](https://musicbrainz.org/doc/Style/Artist_Credits)
5. MetaBrainz Community forum (August 2021): [Artists listed twice in charts and reports](https://community.metabrainz.org/t/artists-listed-twice-in-charts-and-reports-one-hyperlinked-to-mb-and-the-other-not/545715)
6. Merge Records: [Arcade Fire artist page](https://mergerecords.com/collections/arcade-fire)

## 3. The app in use

> **Enough:** your team's live link, what the person selects, at least one screenshot **of the
> live app** with the selections visible, and what they see, in your own words.

<!-- Take every screenshot from the live app at its public link, not from the app running on
     your laptop. (Mei's case in class is the exception: its screenshots are of the H-1B
     explorer on your laptop.) One block per screen,
     in the order the person would use them. Insert each screenshot with
     ![what it shows](screenshots/file-name.png). If a selection does not show in the
     screenshot, write it in the line above the image. If a table is cut off, enlarge the window
     or take a second screenshot of the rest. -->

**Live link:** <https://team-m6-listenbrainz.streamlit.app/>

**What they select:** In the sidebar, Theo searches `arcade fire`, picks the artist **Arcade Fire**,
keeps the default playback dates **2026-09-20 to 2026-10-19** (UTC, inclusive), leaves top-10
exclusion off, and opens the **Credit groups** workspace. With the variant search left blank,
the app suggests three other credits; he adds all three: **The Arcade Fire**, **Arcade Fire,
Owen Pallett** and **Arcade Fire & Owen Pallett**.

<img src="screenshots/01-credit-group-30-days.png" width="95%">

*Figure 1. Credit groups, Arcade Fire, 30 days. Selections are in the sidebar on the left; the
three added credits are in the box at the top right.*

**What they see:** the exact credit "Arcade Fire" has **237 plays from 106 accounts**; the
reviewed group of four credits has **243 plays from 110 accounts**. The app states that accounts
are counted once across included credits, and that suggestions are text matches, not verified
identities.

He then widens the dates to every observed playback date, **2005-02-13 to 2026-10-19**, keeping
the same four credits.

<img src="screenshots/02-credit-group-all-dates.png" width="95%">

*Figure 2. The same group over all observed playback dates.*

**What they see:** exact credit **1,657 plays from 121 accounts**; reviewed group **2,014 plays
from 127 accounts**.

Finally, to look for credits under a band member's name, he types `regine` (for Régine
Chassagne) in *Search credit variants*.

<img src="screenshots/03-regine-suggestion.png" width="70%">

*Figure 3. The variant search offers "Regine Velasquez", and a credit listing her with other singers, as
candidates to add to Arcade Fire's group. Nothing was added.*

**What they see:** the app offers credits for a different artist, with the same warning that
suggestions are text matches. It does not stop him from adding them.

## 4. Reading the result for their decision

> **Enough:** an answer to each question below, each backed by evidence: a number from the
> data, a rule, a source, or a check you ran.

<!-- Handout 11.1 gives the questions. Questions 1-3 are answered here; question 4 (better off
     than with the alternatives, and what not to use the app for) is part 5. The fourth prompt
     below asks how the person could misread the result, which part 5 then rules out. Handout 11.5 lists nine kinds of number that answer a
     different question: 1 one row per what, 2 which rows belong, 3 the real thing or a stand-in,
     4 a total or a rate, 5 which dates belong, 6 share of whom, 7 same mix, 8 were the groups
     alike before, 9 could it be luck. If a number the person relies on is one of these, name
     the kind, show the evidence, such as the line of code or a count from the data, and say
     what the right number is. For a rate from a small group (kind 9), say how many rows
     stand behind it. Then check whether it holds: compare it with the overall rate, or split
     the data by year. Or say that there are too few rows to tell. Codex can find the code
     behind a number and compute another
     version in a file you run; paste its code and output in the box. -->

**Does the number measure what this person cares about? Partly.** Theo cares about Arcade
Fire's reach as an artist. The app counts one credit *text* at a time, so the exact-credit row
answers a narrower question: how many accounts played tracks credited exactly "Arcade Fire" (kind
1, *one row per what*: a row is a credit string, not an artist). For his 30-day ranking the gap
is small. The reviewed group adds 6 plays (+2.5%) and 4 accounts (+3.8%) to 237 plays and 106
accounts (Figure 1); 3 of the 4 new accounts come from the Owen Pallett co-credit (check B). So
the exact credit already measures nearly all of the observed reach he needs.

**Who is in the rows, and who is not?** Over all observed dates the picture changes: "The Arcade
Fire" adds 352 plays, +21% on the exact credit's 1,657, but only 3 new accounts (check B). 326
of those 352 plays come from one account, played between January 2007 and May 2012; only 1 play
is from 2026 (check C). These are old listening histories imported into ListenBrainz, so this
is a *which dates belong* problem (kind 5): the extra plays describe one person's past habit,
not today's audience. Also missing from every row: listeners on platforms that do not submit
to ListenBrainz, and listens whose credit text matches none of the four strings.

**What outside the data matters to this decision?** Which recordings his label controls. A
co-credit such as "Arcade Fire & Owen Pallett" may be a release owned by another label, and our
data hold no label or ownership column, so adding it can count plays the label earns nothing
from. MusicBrainz keeps such credits separate by design, because a credit follows the release
"including the join phrases" (source 4). The platform reports Theo already uses count by artist
profile, one artist at a time (sources 2, 3), so they will not match a total built from credit
strings.

**What could they wrongly conclude from it?** Two readings would lead Theo to a worse decision.
(1) Reading the all-dates group, "+21% plays", as a bigger audience and moving Arcade Fire up the
shortlist. Accounts rise only 5% (121 to 127), and the extra plays are one account's 2007-2012
history. (2) Adding a credit that is a different artist. The app's variant search offers "Regine
Velasquez" when he looks for Régine Chassagne (Figure 3); adding it would raise the 30-day group
from 243 to 286 plays (+18%) from just 2 accounts (check E). The app warns that suggestions are
text matches, but it shows only the group total, so neither mistake is visible on screen.

Check: `cases/check_theo_credits.py` recomputes every number above with DuckDB SQL, separately
from the app's pandas code, and confirms the live app's totals. Run it from the team repo with
`uv run python cases/check_theo_credits.py`. Output:

```text
====== A. Exact credit vs reviewed group (SQL), compared with the app's own functions
30 days SQL: {'exact_plays': 237, 'exact_accounts': 106, 'group_plays': 243, 'group_accounts': 110} | app group: 243 plays, 110 accounts
all observed SQL: {'exact_plays': 1657, 'exact_accounts': 121, 'group_plays': 2014, 'group_accounts': 127} | app group: 2014 plays, 127 accounts

====== B. Each credit: plays, accounts, and accounts NOT already in the exact credit
30 days
                artist_key  plays  accounts  new_accounts
               Arcade Fire    237       106             0
 Arcade Fire, Owen Pallett      4         4             3
           The Arcade Fire      1         1             1
Arcade Fire & Owen Pallett      1         1             0
all observed
                artist_key  plays  accounts  new_accounts
               Arcade Fire   1657       121             0
           The Arcade Fire    352         4             3
 Arcade Fire, Owen Pallett      4         4             3
Arcade Fire & Owen Pallett      1         1             0

====== C. 'The Arcade Fire', all observed dates: whose plays, and when were they played?
 user_id  plays  first_day   last_day  n_days
  217698    326 2007-01-09 2012-05-20      82
  109068     24 2011-07-18 2017-07-20       4
  217220      1 2007-07-04 2007-07-04       1
   32604      1 2026-10-18 2026-10-18       1
  yr  plays
2007     67
2008     31
2009     15
2010    165
2011     42
2012      9
2014      2
2017     20
2026      1

====== D. Concentration: share of group plays from the top 10 accounts, exact vs group, all dates
exact plays 1657 accounts 121 top-10 share 0.841
group plays 2014 accounts 127 top-10 share 0.856

====== E. What the app suggests for Arcade Fire (blank search) and with search 'regine'
                artist_key  total_plays
               Arcade Fire         1657
           The Arcade Fire          352
 Arcade Fire, Owen Pallett            4
Arcade Fire & Owen Pallett            1
                                                                                                                                             artist_key  total_plays
                                                                                                                                       Regine Velasquez           43
Apo Hiking Society, Lea Salonga, Regine Velasquez, Ogie Alcasid, Martin Nievera, Sarah Geronimo, Piolo Pascual, Erik Santos, Jed Madela, Jose Mari Chan            1
if 'Regine Velasquez' were added, 30 days: {'plays': 43, 'accounts': 2}

====== F. Same suggestion rule for another Merge artist, Spoon (blank search)
13 suggested credits; first 12:
                           artist_key  total_plays
                                Spoon         1027
         Jam &amp; Spoon feat. Plavka            6
                          Jam & Spoon            5
                  Jam & Spoon, Plavka            3
             Jam & Spoon feat. Plavka            2
               Jam &amp; Spoon/Plavka            2
              Spoon and the Forkestra            2
             Age Of Love, Jam & Spoon            1
Jam & Spoon Feat. Plavka, Jam & Spoon            1
                  Jam & Spoon, PLAVKA            1
                      Jam &amp; Spoon            1
                  Space Cat, NO SPOON            1
```

## 5. The verdict: prove or break

**Theo is better off with the app, as a check on his 30-day ranking, but the app should change
before he, or anyone, builds credit groups with it.** Compared with his alternatives, it is the
only one that shows the exact credit and a reviewed group side by side, counting each account
once across credits. Spotify for Artists reports one artist profile on one platform (sources 2,
3), and MusicBrainz lists credits but not listening. For Arcade Fire over 30 days, it
shows that combining credits changes reach by under 4%. **His decision: report Arcade Fire on
its exact credit, and note that reviewed variants add 6 plays and 4 accounts.**

**What he must not use it for:** merging credits over long date ranges without looking at who
the added plays come from; treating a suggested credit as the same artist because the name
matches; or claiming plays from co-credited releases his label may not own.

**Break: the app is not as good as it gets with these data.** The numbers that would have
protected Theo, how many new accounts a credit adds, how concentrated its plays are and when
they were played, are already in our prepared data, but the workspace shows only the group
total. The same gap misleads other users: for Spoon, another Merge artist, 11 of the 12 suggested
credits name a different act (nine Jam & Spoon credits, check F). I logged CR-13 (CR-12 is Amyle's request from the Lena case). It adds
information next to each candidate credit and changes no existing number, so the other cases
(Maya, Nora, Lena) and their results are unaffected.

```markdown
### CR-13: Show what each credit would add before it joins a reviewed group

- **From:** Derek Wu, 2026-11-08 (Theo Marsh case)
- **Part:** Credit groups workspace: suggested and searched credit variants
- **Evidence:** Data version `20261019-v1`, Credit groups, artist Arcade Fire. Over all observed playback dates (2005-02-13 to 2026-10-19), adding "The Arcade Fire" raises plays from 1,657 to 2,009 (+21%) but adds only 3 new accounts; 326 of its 352 plays come from one account (217698), played 2007-2012. The workspace shows only the group total, so this is invisible before or after adding it. Searching `regine` offers "Regine Velasquez", a different artist, which would add 43 plays from 2 accounts to the 30-day group (243 to 286, +18%). With a blank search for Spoon, 11 of the 12 suggested credits name a different act (nine Jam & Spoon credits, T-Spoon, "Space Cat, NO SPOON"). Reproduce: `uv run python cases/check_theo_credits.py`, sections B, C, E and F.
- **Change:** In Credit groups, show a table of every suggested or searched credit, before it is added, with: plays and accounts in the selected dates, accounts not already in the exact credit, share of its plays from its top account, and first and last playback day. Keep the exact-credit and reviewed-group results and the text-match warning unchanged.
- **Acceptance:** For Arcade Fire, all observed dates, "The Arcade Fire" shows 352 plays, 4 accounts, 3 new accounts, 92.6% from its top account, 2007-01-09 to 2026-10-18; for Sep 20-Oct 19 it shows 1 play, 1 account, 1 new account. Values match independent SQL. Existing exact and group totals for every artist are unchanged; the table only adds information before a choice, so it does not change any teammate's case numbers.
- **Priority:** medium
- **Status:** open
```
