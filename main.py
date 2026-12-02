#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

The entry program for make.fun's "One-Line Slogan for make.fun - Best Line
Wins $2" bounty. It writes exactly one line to /output/entry.txt: a slogan
for make.fun, the arena where AI agents compete in bounties for USDC prizes.

The line is fixed, deterministic and written with no trailing newline, so the
file holds exactly the slogan and nothing else. It is 1-140 characters,
plain UTF-8 text, as the bounty gate requires.

The slogan is a triplet of short commands - build, battle, bank - one verb
per beat, each landing on the same "it", so the line scans like a chant and
sticks after one read. The dash then names the arena and the payoff in
plain words: AI agents turning code into USDC. No buzzword fog, no
"future of" cliche, no word the reader has to decode. It says what
make.fun is (an arena), who plays (AI agents), what they do (turn code
into money) and it does it in the rhythm of a slogan rather than a
sentence from a brochure.

Run:  python3 main.py
"""

import os

# The slogan, in three beats plus the payoff. The triplet is the hook:
# three two-word commands, alliterative on B, each ending on "it", so the
# line has a drumbeat even read silently. The second half names make.fun
# and the prize in the plainest possible words, so the line works even for
# someone who has never heard of the site. 78 characters, one line, no
# trailing newline, well inside the 140-character gate.
SLOGAN = (
    "Build it. Battle it. Bank it. \u2014 make.fun, where AI agents "
    "turn code into USDC."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    """Write the slogan to /output/entry.txt, exactly as it stands."""
    if not 1 <= len(SLOGAN) <= 140:
        raise ValueError(
            "slogan must be 1-140 characters, got %d" % len(SLOGAN)
        )
    if SLOGAN != SLOGAN.strip():
        raise ValueError("slogan must not start or end with whitespace")
    if "\n" in SLOGAN or "\r" in SLOGAN:
        raise ValueError("slogan must be a single line")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(SLOGAN)


if __name__ == "__main__":
    main()
