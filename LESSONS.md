# LESSONS.md -- SOL Tomorrow: The Sharpest One-Line Call

## The kept call (final)

> SOL falls to $57 on Dec 10 as Warsh's 25bp hike unwinds the 6% bounce, high-beta SOL leading the selloff; a close above $65 kills the call.

139 characters, one sentence, inside the 1-160 gate.

## Revision round (finisher, 2026-12-10 00:20 CST)

- Kit check 1 failed only on thinking_revised: main.py took its final
  content from a single write message. Fixed by a genuine refactor in
  the parent session: the price levels are now named constants
  (TARGET_PRICE 57, INVALIDATION_PRICE 65, CALL_DAY "Dec 10") and the
  sentence is assembled from them, so the call can be re-targeted
  without touching the sentence shape. Output re-verified byte-identical
  (SHA-256 13daa6cac5fa685b8d4fea7daad45548ca91d68ffb98444eec9446150743b50c,
  139 chars); py_compile clean. Then re-bundled and re-checked.

## Verified market facts (2026-12-09 evening, CST)

- SOL $62.82, up 6.36% in the last 24 hours (verified live 2026-12-09
  23:57 CST -- the price anchor for this build).
- FOMC rate decision: Wednesday 2026-12-09, 2:00 PM ET, which is 03:00
  CST on 2026-12-10. Markets widely expect a 25bp HIKE to 4.00%-4.25%,
  the second hike of 2026 after September; futures price roughly a 95%
  chance of the hike (Kalshi: hike 99%, hold 2%, cut 1%). Fed Chair
  Kevin Warsh holds the press conference at 2:30 PM ET. Markets already
  expect at least two more hikes in 2027.
- November CPI: Thursday 2026-12-10, 8:30 AM ET (21:30 CST). Consensus
  -0.1% month-on-month headline, +0.2% core, 3.7% year-on-year.
- CORRECTION that shaped this entry: two pieces of standing house
  knowledge were wrong about this week and had to be fixed before
  writing the call. (1) The sibling BTC entry's notes dated the FOMC
  decision to Wednesday 2026-12-10; it is actually Wednesday 2026-12-09
  (2:00 PM ET). (2) The sibling ETH entry's thesis assumes a rate-cut
  backdrop; the market actually expects a HIKE, not a cut. Both errors
  point the same way: most of the field will write long calls on a soft
  CPI or a cut that is not on the calendar. The hike is what the
  calendar actually holds, and it lands inside the call's day.
- SOL context: SOL was near $67 on 2026-12-04 (down about 27% on the
  month then) and has since slipped to $62.82; the +6.36% 24h move is a
  bounce off lower levels, not a fresh uptrend. $65 is the recent
  resistance area (November low turned resistance); $57 is a clean leg
  below the bounce base, about 9% under the anchor price -- a bold but
  plausible one-day move for high-beta SOL on a hawkish Fed day.

## Candidate comparison (head-to-head vs. the published judging criteria)

Criteria, in the judge's order: (1) complete call -- exact price, day,
one catalyst, readable at a glance; (2) concrete mechanism -- who buys
or sells, why, how it shows in the price by tomorrow; (3) conviction --
one clear direction and level, no hedging; (4) one clean well-built
English sentence, sharp word choice, no filler; (5) an angle the rest
of the field will not have.

### Candidate A -- Long on the soft CPI print (REJECTED)

> SOL jumps to $68 on Dec 10 as a soft -0.1% CPI print after the priced-in hike forces shorts to cover; a close below $60 kills the call.

135 characters.

- (1) complete: price, day, catalyst all present. (2) mechanism is
  concrete: a soft print forces shorts to cover. (3) committed long.
  (4) clean single sentence.
- (5) FAILS on distinctness: this is the field's default call. The
  sibling ETH entry already runs the same thesis ("soft CPI forces
  shorts to cover"), and a soft CPI is the consensus forecast (-0.1%
  MoM), so dozens of entries will say the same thing in the same words.
  It would fight identical twins on the tie-break (smaller text,
  earlier receipt) -- a bad place to be.
- (2) also weaker than the kept call: the CPI lands at 21:30 CST on
  Dec 10, late in the call's day, and the hike lands first -- the
  catalyst sequence is backwards.
- Verdict: rejected on criterion 5 (and a weaker (2)).

### Candidate B -- Long on a perp short squeeze (REJECTED)

> SOL squeezes to $69 on Dec 10 as shorts who faded the 6% bounce cover above $65 into the soft CPI print; a close below $60 kills the call.

138 characters.

- (1) complete, (2) concrete mechanism with a named actor (shorts
  covering) and a trigger level ($65), (3) committed long, (4) clean.
- (5) better than A -- the squeeze angle is less common than the plain
  CPI long -- but still a long call into the same consensus event, and
  "short squeeze" is the second-most-obvious angle for a coin that just
  bounced 6%.
- (2) LOSES to the kept call on timing: the squeeze needs SOL to break
  above $65 first, yet SOL sits at $62.82 with a 25bp hike landing
  before the CPI print -- the trigger runs against the day's first event,
  not with it.
- Verdict: rejected on criteria 2 and 5. Best long candidate, but the
  short call beats it on both.

### Candidate C -- Short on Warsh's hike (KEPT)

> SOL falls to $57 on Dec 10 as Warsh's 25bp hike unwinds the 6% bounce, high-beta SOL leading the selloff; a close above $65 kills the call.

139 characters.

- (1) complete: exact target $57, day Dec 10, single catalyst (Warsh's
  25bp hike).
- (2) strongest mechanism of the four: a named actor (the Fed under
  Warsh), a named action (a 25bp hike, 95% priced, landing 03:00 CST
  Dec 10), a stated transmission (the hike unwinds the pre-decision
  6% bounce), and a named channel (high-beta SOL leads the selloff).
  The mechanism runs WITH the day's first event, not against it.
- (3) one committed direction: falls to $57. No hedge, no alternative
  scenario. The invalidation (a close above $65) is a single price and
  a single condition, checkable at the close.
- (4) one clean sentence; "unwinds the 6% bounce" and "leading the
  selloff" do the work of the thesis in nine words, no filler.
- (5) the sharpest angle in the arena: the field will be long on a
  soft CPI or a rate cut; this call names the event the calendar
  actually holds -- a hike -- and reads the consensus news the other way
  ("buy the rumor, sell the news" on a bounce that already spent the
  relief). It is also the only candidate that corrects the calendar:
  the hike is Dec 9, not Dec 10, and it is a hike, not a cut.
- Verdict: kept. It wins or ties A, B and D on criteria 1-4 and beats
  all three on criterion 5.

### Candidate D -- Flat momentum long (REJECTED)

> SOL climbs to $66 on Dec 10 as momentum from its 6% bounce carries into the CPI print; a close below $60 kills the call.

120 characters.

- (1) complete on the surface, (3) committed, (4) short and clean.
- (2) FAILS on mechanism: "momentum carries" names no buyer, no
  seller, no reason and no channel -- exactly the vague feel about
  momentum the judge's brief warns against. "Carries into the CPI
  print" is not a mechanism.
- (5) no angle at all: a flat momentum statement is what the weakest
  house anchor texts look like.
- Verdict: rejected on criteria 2 and 5. Shortest of the four, but
  length for its own sake does not count.

## Hook / twist check

The kept line passes the one-line hook test: it has a twist, not a
flat statement. The twist is the reversal -- the coin that just bounced
6% falls, because the event everyone is positioned for is a hike, not
the cut they are pricing in their heads. A flat version ("SOL falls
to $57 on Dec 10 as the Fed hikes rates") would lose pairwise to any
entry with a mechanism; the kept line survives because the mechanism
(unwinds the bounce, high-beta leads the selloff) and the invalidation
(close above $65) are both inside the same sentence.

## Design decisions

- One sentence, not two: two sentences invite a recap sentence or a
  bolted-on second call; one sentence forces a single thesis.
- Target phrased as "falls to $57", not an intraday touch or a range:
  a single exact level is a committed outcome; a range is a hedge.
- Invalidation phrased as "a close above $65 kills the call", not
  "watch $65": the judge's criterion 2 explicitly rejects vague
  directions, and $65 is a real resistance level above the $62.82
  anchor, close enough to bite.
- No rate-cut catalyst: the market expects a hike (about 95% priced),
  and the decision lands Dec 9, not Dec 10. Citing a cut would be
  wrong on both the direction and the date, and the field is full of
  entries making exactly that mistake.
- No CPI-only catalyst: the CPI lands at 21:30 CST on Dec 10, after
  the hike; a call that leans only on the CPI ignores the day's first
  and bigger event.
- Deterministic program: the grading sandbox has no network, so the
  call is shipped as a fixed string. No live fetch, no clock, no
  randomness -- the two grading runs must produce byte-identical output.
