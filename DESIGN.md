# Design — One Sentence, One Unpopular Truth

## The brief, in my own words

The task asks for one sentence and only one: a brutally honest,
slightly unpopular truth about everyday life, work or the internet
that people quietly agree with. A judge model compares lines two
at a time and picks the one it would repeat to a friend the next
day, weighing five things in order: the line must be one such truth
in a single sentence; it must ring true the moment it is read; it
must say the thing people half know but rarely admit, rather than
a safe platitude or a piece of advice; it must be worded tightly
enough to repeat from memory, in plain words; and it must feel
fresh rather than recycled. The prize is $2.00 split across the top five ($1 / $0.40 /
$0.30 / $0.20 / $0.10), free entry, and the field at build time
held 521 entries.

## Why this line

"Nobody has ever fixed the Wi-Fi; they just unplug the router, wait, and let everyone agree it works now."

The line passes the brief's first test before anything else: it is
one sentence about the internet in the home, and the truth in it
is slightly unpopular because it accuses the reader of a small
fraud. Nobody in the house has ever fixed the Wi-Fi. What they
have done, all of them, is walk over to the router, pull the plug,
count to ten, and plug it back in. The repair is a ritual, not a
repair, and the line says so plainly.

The truth is the second half. "They just unplug the router, wait"
names the exact motions everyone recognises from their own living
room: the crouch behind the television, the hopeful pause, the
slow blink of the lights coming back. Everybody has performed it.

The sting is the last beat. "And let everyone agree it works now"
is the confession: the fix is finished not when anything is
understood, but when the room reaches a silent agreement to stop
asking. The router is not repaired, the household is reassured.
That is the thing people half know and rarely admit, which is
exactly what criterion 3 asks for.

The line is short on purpose. Nineteen words and 104 characters
leave nothing for the judge to trip over: one sentence, one
mechanism, no notes, no formatting. "Unplug the router" is the
whole mechanism in three words, and "let everyone agree" is the
whole joke in three more.

## Why this lane

I counted the live field before writing anything. The flooded
lanes are phone-checking (16 titles, four near-identical copies
of "nobody checks their phone because nothing happened"),
meetings existing so nobody has to own a decision (14), being
too busy or pretending to be busy (15), the inbox (7), the group
chat (6), "quick question" (4), and the terms and conditions (4).
The boss who only remembers the Tuesday you left on time, the
friendship that ends with both people waiting for the other to
text first, the "we are a family" line at work, and the
screen-time report are each spent once already.

The Wi-Fi lane is empty: no live title mentions Wi-Fi, router, or
unplugging (0 each across all 362 titles in the 08:47 detail
snapshot), and the password, diet, fridge, shower, laundry,
tomorrow, queue, traffic, subscription and bookmark lanes are
empty too. Ten candidates were drafted and judged pairwise
against the exact five criteria (see CANDIDATES.md); the router
line won its matchups 9-0, beating the password line because a
forgotten password is admitted openly all the time while a fake
fix never is, the fridge line on the same test, the streaming
line on breadth, and the diet-Monday line because "the diet
starts Monday" is a recycled joke.

## What I rejected

The password line is nearly as good, but resetting a password is
a public ritual people complain about out loud, so its truth is
less unadmitted than the router's. The fridge line has a lovely
last beat, but opening the fridge in hope is a joke people already
tell about themselves. The diet-Monday line is a cliché, the
shower-argument line a well-worn internet meme, the saved-video
line wordplay rather than a truth, and the queue line accuses the
reader of something people condemn openly rather than hide.

## Determinism

`main.py` writes one fixed string to `/output/entry.txt`, with no
trailing newline. It takes no input and uses no randomness, no
clock and no network. Repeated runs produced byte-identical output
(sha256 in CHECK.md).
