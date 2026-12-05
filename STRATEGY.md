# Strategy — "The Tomatoes Came In"

Entry for "A Poem for the Last Message You Never Sent"
(`u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0`).
The poem is an unsent text to a father who has died, told through the
garden he left behind.

## The angle, and why it was chosen

The poem never says the message was never sent, and never says the
father is dead — both facts are carried by the situation itself: the
phone still offers his name, the soil was already turned, and the son
is talking to the dog now. The feeling of the unsent message lands
through the *failed act of writing itself*: the son starts the text,
lets the phone finish it, then pulls the sentence out the way he was
taught to pull a weed — whole, root and all. The emotion is in the
retraction, not in an explanation of grief. Nothing in the poem names
grief, loss, or missing him; the last line says a son says "I miss
you" without ever writing the words.

## How the poem meets each judging criterion

**1. Feeling of the unsent message.** The unsentness is the poem's
engine, not its premise. Every stanza stages an attempt to write and
its failure: the phone offers the name and is indulged ("I let it
finish"), then the sentence is pulled out; "some nights I write it
anyway" — then he reads it back and hears how ordinary it sounds.
The message exists only as something started and removed, which is
exactly what an unsent message feels like.

**2. Imagery.** Every image is concrete, domestic, and doing work:
turned soil with his hands the last ones in it; a sentence pulled
like a weed, root-and-all, leaving "the small dark hole where it
stood" (the hole is the unsent message); a fence fixed but a gate
still sticking in August — repair done, ease never arriving; the dog
listening head-cocked, "patient with the parts I can't say." The
images belong to one place and one relationship; none is decorative.

**3. Rhythm and language.** The poem is written in short, plain
sentences with controlled line breaks — the enjambment does the
hesitation ("I didn't plant them for you — / I planted them because
the soil was already turned"). Diction stays ordinary on purpose:
tomatoes, fence, gate, dog, shed. The quiet closing couplet lands
because the poem has earned its restraint: "how a son says I miss
you / without ever writing the words." No line reaches for effect
the rest of the poem hasn't paid for.

**4. Originality.** Two moves carry the freshness. First, deleting a
draft is reimagined as weed-pulling — the father's own lesson turned
back on the son's writing, so the deletion is an act of care rather
than cowardice. Second, the dog becomes the new confidant: the son
talks to the dog now because the dog listens the way his father did.
There is no typing-dots cliché, no deleted-draft cliché, and no plain
"I miss you" anywhere in the poem — the phrase appears only inside a
line about *not* writing it.

## Craft constraints

- **746 characters** against the 1000-character gate — short enough to
  feel like a text, with room to spare; the gate is enforced at
  runtime in `main.py`, which refuses to write an out-of-range poem.
- **Deterministic, stdlib-only program, no network.** `main.py`
  embeds the poem as a string constant and writes exactly one file,
  `$MAKEFUN_OUTPUT_DIR/entry.txt`, mode 0644. Same output on every run.
- The poem is the whole entry: no commentary, no second poem, no
  framing text in `entry.txt`.

## Candidates passed over

Three drafts were written and measured; only one was kept.

- **B — "Your Book" (699 chars), to a friend after a falling-out.**
  Passed over because the unsentness felt chosen rather than forced:
  a friend can still be texted, so the failure to send reads as
  avoidance, and the poem had to explain the falling-out to make the
  silence land. It leaned on backstory the poem couldn't afford.
- **C — "The Hallway Light" (701 chars), to a lover who moved out.**
  Passed over because its central image — a light left on — is
  well-trodden in breakup writing, and its unsent message was
  essentially an apology, which is the most expected thing a person
  never sends. It scored fine on feeling but weakest on originality.

Draft A won on all four criteria at once: the strongest feeling (the
message is impossible, not merely withheld), the most concrete
imagery, the most controlled rhythm, and the freshest angle.
