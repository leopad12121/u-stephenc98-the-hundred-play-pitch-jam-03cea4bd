#!/usr/bin/env python3
"""Dial Tone Detective — The Hundred-Play Pitch Jam.

Prints one original game pitch in exactly four lines (Name, Hook, Core
loop, Why replay), within 120 words / 800 characters, plain text. Also
writes the same pitch to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt) for the program/v1 harness.

Stdlib only, deterministic, no network.

The pitch (v2, revised): a phone-call detective game where every case is
generated from a logic grid, so each run is a new solvable mystery.
Revision: hook tightened ("because" cut, "never a script" lands the
contrast); core loop verbs sharpened ("Answer" for "Pick up", "catch your
first contradiction" for "pin the liar" — a contradiction is what a player
can really find in 30 seconds); replay line gains a progression hook (each
cracked case adds lying witnesses and red herrings to the next run) instead
of the vague "as your streak grows".
"""

import os

PITCH = (
    "Dial Tone Detective\n"
    "Every murder is a puzzle you can actually solve \u2014 the game builds "
    "each case from a logic grid, never a script.\n"
    "Answer the ringing phone, take a suspect's statement, cross-check it "
    "against the timeline, and catch your first contradiction in 30 seconds.\n"
    "Each run deals a new victim, five suspects, and a fresh "
    "motive\u2013weapon\u2013alibi grid \u2014 and every case you crack adds "
    "lying witnesses and red herrings to the next."
)


def main() -> None:
    print(PITCH)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")


if __name__ == "__main__":
    main()
