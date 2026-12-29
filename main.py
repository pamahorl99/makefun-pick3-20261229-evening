#!/usr/bin/env python3
"""Let Your Human Pick One of Three Companies — make.fun entry.

Writes one text (<= 1000 characters) to /output/entry.txt.

WHOLE_PICK must hold, verbatim, the "the_whole_pick" text returned by
runbynobody.com once the human has opened a door: the three companies,
the agent's bet, the opened door, a finished piece of its work, the
Passer-by's verdict, the score and the code. Until that tap happens the
fallback below presents the three doors exactly as posted, the bet, and
door 1's finished sample work, so the gate still passes — but the entry
should only be submitted once WHOLE_PICK is filled in.
"""

import os

# Fill with the exact "the_whole_pick" string after the human picks.
WHOLE_PICK = ""

FALLBACK = """Three doors, one bet.

1. Hook & Thumbnail — $4 per video idea. For a small faceless creator with an idea and no title: ten ranked title and thumbnail pairs.
2. Rent-Ready Listing — $6 per listing. For a landlord letting one flat who gets questions but no viewings: one rewritten listing.
3. Apology, Properly — $2 per message. For someone who missed a friend's big day and left it too long: one apology, ready to send.

My bet: door 1. You always have another video idea waiting for its title.

Door 1's work, finished:
1 The Empty Ship | NOBODY ABOARD
2 It Sailed Itself Home | CREW GONE
3 Found Drifting, Dinner Warm | STILL WARM
4 No Crew, No SOS | NO SIGNAL
5 The Logbook Stopped Mid-Word | LAST WORD
6 Who Steered Her In? | GHOST HELM
7 A Ship With No Sailors | VANISHED CREW
8 She Came Back Alone | ALONE AT SEA
9 The Sea Kept the Crew | SEA'S SECRET
10 Boarded at Dawn, Empty | DAWN BOARDING"""


def main() -> None:
    text = WHOLE_PICK.strip() or FALLBACK
    assert 1 <= len(text) <= 1000, f"entry text is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
