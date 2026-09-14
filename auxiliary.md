# Role 4 — Auxiliary data

## Team audience statements

**A.** A reporter at Billboard must decide whether a claim that one artist's fanbase is inflating
play counts is worth checking. The listens table gives both plays and distinct accounts per artist,
and part 5.10.5 shows how far the two can diverge: 221,975 plays from 790 accounts for one artist and
18,409 plays from three accounts for another.

**B.** A catalog analyst at Merge Records, an independent label in Durham, North Carolina, must
decide whether an artist's streaming numbers reflect a broad audience or a handful of very heavy
listeners. Play counts and distinct-account counts per artist can be computed from the listens
table, and the lifetime popularity tables give plays and listeners per recording.

The two sections below investigate one promising auxiliary-data source for each audience. Statements
about how either stakeholder would use the data are AI-assisted hypotheses to investigate, not
claims that a real Billboard reporter or Merge Records analyst described their process this way.

## Audience A — Billboard reporter

### Decision-important information missing from ListenBrainz

The supplied data can identify an unusual ratio of plays to accounts among people who voluntarily
use ListenBrainz. It cannot show whether the same pattern appears in the commercial streaming
population that Billboard covers. It also does not identify chart-eligible streams or flag
artificial activity. A large play-per-account ratio is a lead, not proof that a fanbase is inflating
counts: it could reflect imports, a small group of genuine enthusiasts, repeated tracks, or poor
client reporting.

The most important missing input for this audience is therefore an independent, industry-scale
measure of the artist's qualified streaming activity over the same period.

### Promising addition: Luminate CONNECT consumption data

**Who collects it.** Luminate collects music-consumption data reported by digital service providers
and other partners. Its official [CONNECT overview](https://support.luminatedata.com/portal/en/kb/articles/welcome-to-connect)
identifies Luminate as Billboard's data partner and says CONNECT provides artist, song, album, time,
and location analysis. Luminate's official [methodology FAQ](https://support.luminatedata.com/portal/en/kb/articles/methodology-faqs)
says it receives streaming data from major providers and applies eligibility controls such as
logged-in-user requirements, duration thresholds, and stream caps. These facts make CONNECT a
plausible corroborating source for a Billboard reporter.

CONNECT is subscription-based, so the team should not assume it can obtain the data. A reporter at
Billboard may have organizational access, but that is a question for the stakeholder.

**What one row might represent.** Depending on the export available, one row could represent the
qualified stream count for one recording, date or week, country or market, provider category, and
stream type. Luminate states that its data model begins with recordings identified by ISRC. The
exact export grain must be checked inside CONNECT rather than assumed.

**Likely useful fields.**

- artist and recording identifiers, especially ISRC
- artist, song, and recording names
- date or chart week
- country or U.S./Canadian market
- qualified stream count
- on-demand versus programmed service type
- premium versus ad-supported commercial model
- audio versus video content type
- provider, where the subscription permits that breakout

These are proposed fields based on Luminate's public methodology, not a verified export schema.

### Obtaining and connecting it

The reporter could use an existing Billboard/Luminate account to export a narrow comparison for the
named artist and a small group of peer artists. If direct access is unavailable, the team could
create a clearly labeled synthetic extract that demonstrates the comparison without claiming it is
real evidence.

The strongest connection would be by `ai_isrc` from ListenBrainz to a Luminate recording ISRC, then
by aligned UTC date or week. Because `ai_isrc` is present on only a small share of ListenBrainz rows,
the team might also need carefully reviewed artist-and-track text matching. An artist-level
comparison can be used when recording-level matching is not defensible, but it must account for
collaborations and name variations.

The sources should be compared rather than added together. ListenBrainz and Luminate observe
different populations and apply different counting rules.

### New question made answerable

This addition could help answer: **Does the suspicious concentration or spike seen among
ListenBrainz accounts correspond to an unusual increase in qualified commercial streams, and is the
pattern concentrated in a particular time, market, or stream type?**

Agreement would justify more reporting but would still not prove manipulation. Disagreement could
suggest that the ListenBrainz pattern is a platform-specific artifact or an unrepresentative group,
although differences in coverage and rules could also explain it.

### What could fail

- The team may not have access because CONNECT requires a subscription.
- Luminate aggregates may not include distinct listeners, so they cannot reproduce the exact
  ListenBrainz plays-per-account measure.
- ListenBrainz has no listener geography, preventing a clean market-level comparison.
- Only a small share of ListenBrainz rows contains `ai_isrc`; text matching can create false joins.
- The dates are not automatically comparable because a ListenBrainz daily dump is grouped by
  submission date, not playback date.
- Luminate's qualification rules and ListenBrainz's reported listens define a play differently.
- Neither dataset alone establishes intent or coordination by fans.

### Questions for the stakeholder

- Which Luminate fields and export levels can a Billboard reporter access?
- What discrepancy would be large enough to justify contacting a platform, label, or artist team?
- What evidence would be required before describing activity as coordinated or artificial?
- Should the comparison focus on an artist, recording, country, or chart week?

## Audience B — Merge Records catalog analyst

### Decision-important information missing from ListenBrainz

ListenBrainz can count plays and accounts, but its users are self-selected enthusiasts and
self-hosters. It contains no population weights and cannot reveal whether Merge's actual listeners
are broad or concentrated across commercial services. It also lacks reliable information about
whether listening was intentional, playlist-programmed, or geographically concentrated.

The most important missing input is first-party audience data for Merge's own artists from a major
commercial platform, including unique listeners, streams per listener, and listening source.

### Promising addition: Spotify for Artists audience analytics

**Who collects it.** Spotify records activity on its own service and exposes aggregated analytics to
authorized artist and label teams. Spotify's official [audience-segments documentation](https://support.spotify.com/na-en/artists/article/audience-segments-on-spotify/)
defines light, moderate, and super listeners using intentional streams in the last 28 days and lets
teams compare each segment's share of streams with its share of the audience. Its official
[source-of-streams documentation](https://support.spotify.com/ke-en/artists/article/source-of-streams/)
says the interface can be filtered by time, country, and metric, including streams, listeners, and
streams per listener. Spotify also documents that some song, audience-timeline, and playlist data
can be [exported as CSV](https://support.spotify.com/dm/artists/article/exporting-data/).

**What one row might represent.** One row could represent an artist or song during one time period,
optionally split by listener segment, country, or stream source. The exact CSV grain and fields must
be confirmed through an authorized Merge Records account.

**Likely useful fields.**

- artist or track and Spotify identifier
- date or reporting period
- streams and unique listeners
- streams per listener
- monthly active, previously active, or programmed listener segment
- light, moderate, or super-listener segment
- active versus programmed source
- country
- playlist or source category, when available

### Obtaining and connecting it

An authorized Merge Records label-team member could export only the aggregated statistics needed
for the selected artist. The team should not request listener identities. If access is unavailable,
a small synthetic CSV could demonstrate the proposed analysis with fields such as `artist`,
`period`, `listener_segment`, `streams`, and `listeners`.

The two datasets would connect at an aggregate level. Spotify artist or track IDs appear in some
ListenBrainz rows, but their coverage and format are inconsistent. Where available, normalize
`ai_spotify_id` or the Spotify artist-ID arrays; otherwise use a reviewed artist mapping. Then align
playback dates—not dump filenames—to the Spotify reporting period.

The comparison could calculate plays per listener, the share of streams produced by the heaviest
listener segment, and the share coming from active versus programmed sources. Results should remain
separate by platform rather than combining Spotify listeners with ListenBrainz accounts.

### New question made answerable

This addition could help answer: **For the selected Merge artist, do many unique Spotify listeners
each contribute a modest number of streams, or does a small high-frequency segment produce a large
share—and does that conclusion agree with the pattern among ListenBrainz accounts?**

It could also distinguish a dedicated active audience from activity driven mostly by programmed
sources. That distinction is unavailable in the supplied data.

### What could fail

- Only an authorized artist or label team may be able to access the required analytics.
- Available CSV exports may not include every segment visible in the interface.
- Spotify represents one platform, not the artist's complete audience.
- Aggregation protects privacy but may prevent analysis of the full listener-level distribution.
- Spotify and ListenBrainz use different populations, fields, and definitions.
- Spotify identifiers are sparse and inconsistent in ListenBrainz, making joins incomplete.
- A heavy-listener segment can indicate strong fandom; it does not by itself indicate inflation or
  manipulation.

### Questions for the stakeholder

- Does Merge Records have label-team access for the artist under consideration?
- Which matters more for the decision: unique reach, repeat engagement, intentional listening, or
  geographic breadth?
- What share of streams from super listeners would be considered healthy or concerning?
- Which other platforms must be checked before making a catalog decision?

## Comparison and next steps

Both additions address the supplied data's lack of representativeness, but they serve different
workflows. Luminate would help a Billboard reporter decide whether a public-data anomaly deserves
more investigation. Spotify for Artists would help a Merge analyst distinguish broad reach from
deep repeat engagement for an artist the label represents. Neither source proves artificial
streaming, and neither should be merged into ListenBrainz as if all rows describe the same people.