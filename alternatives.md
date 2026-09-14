# 3.2.2 Role 2 – Alternatives (alternatives.md)
# Dataset: ListenBrainz

# Selected Audience A
A - A reporter at Billboard must decide whether a claim that one artist's fanbase is inflating play 
counts is worth checking. The listens table gives both plays and distinct accounts per artist, and 
part 5.10.5 shows how far the two can diverge: 221,975 plays from 790 accounts for one artist, 
18,409 plays from three accounts for another

Trigger [Hypothesis]: A public accusation circulates on social media claiming Artist X's play counts
are being manufactured. 

Information [Hypothesis]: Public platform counters, artist follower data, and social-listening
evidence of an organized campaign. [Verify] Billboard charts are compiled with Luminate data

People [Hypothesis]: An editor, who authorizes the story, working with whoever had the data, plus 
the artist's label for comment.

Steps [HYPOTHESIS]: Judge whether the accuser has a stake. Check whether the artist's public numbers 
are internally consistent against followers, playlist placement, and ticket demand.
Look for the organizing post that would prove coordination. Then pitch to the editor. 

Difficulty [FACT]: Plays and people are different measures and only one is public. It's hard to tell
who owns the account, whether a devoted fan or bot activity.

What our data could and could not do [FACT]: The listens table gives plays and distinct accounts per
artist. [FACT] the population is 22,516 self-selected ListenBrainz accounts with no weighting and no
benchmark.

Three Questions:
1. Billboard charts methodology on streaming fraud filtering
2. "Streaming manipulation" investigation, how music journalists verify claims
3. Billboard chart rule change on fan streaming campaigns

# Selected Audience B
B - A catalog analyst at Merge Records, an independent label in Durham, North Carolina, must decide 
whether an artist's streaming numbers reflect a broad audience or a handful of very heavy listeners.
Play counts and distinct-account counts per artist can be computed from the listens table, and the 
lifetime popularity tables give plays and listeners per recording.

Trigger [HYPOTHESIS]: A release cycle or budget cycle forces an budget allocation call. The artist's 
streaming numbers look strong and someone has to decide whether they justify marketing spend, a 
re-signing, or a tour investment.

Information [HYPOTHESIS]: Spotify for Artists and Apple Music for Artists, which report listeners 
alongside streams, the monthly distributor report, royalty statements, and direct-to-consumer signals
such as Bandcamp sales, merch orders, and mailing-list size.

People [HYPOTHESIS]: A label manager or head of marketing who has the budget, the distributor's 
analytics contact, and the artist's manager. At a label of Merge's size these may be two or three 
people doing to same tasks.

Steps [HYPOTHESIS]: Pull streams and listeners for a defined window, divide them in a spreadsheet, 
eyeball the ratio against other artists on the roster, check whether the number depends on a single 
editorial playlist, then cross-check against something a person had to do individually and make a 
judgment call.

Difficulty [HYPOTHESIS]: Each platform is a walled garden, so Spotify and Apple listener counts 
cannot be added without double-counting the same person; "monthly listeners" is a rolling 
platform-defined metric, not a clean distinct count over a chosen window; and a ratio like 
6.2 streams per listener means nothing without a benchmark, which the analyst can only supply 
from roster memory. The work is also manual and redone every cycle.

What our data could and could not do. [FACT] pop_top_recording and pop_release_group give lifetime 
plays and distinct listeners per recording and albums. But [FACT] they are a cumulative snapshot as 
of 10 June, 2025 with no time dimension, so growth is unanswerable; pop_mlhd_* counts a different 
Last.fm-derived population and must not be added to it; pop_recording, pop_mlhd_recording, and 
pop_mlhd_release_group are header-only with 0 rows; and only 3.22% of listens carry a recording 
identifier, over half of those from one client. [HYPOTHESIS] The plausible value is comparative not 
a replacement for the distributor report.

Three Questions:
1. "Spotify for Artists", streams per listener and independent label marketing decision
2. Merge Records distribution on artist data reporting
3. Independent record label superfans versus broad audience streaming data

