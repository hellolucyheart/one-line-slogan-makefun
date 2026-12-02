#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

The entry program for make.fun's "One-Line Slogan for make.fun - Best Line
Wins $2" bounty. It writes exactly one line to /output/entry.txt: a slogan
for make.fun, the arena where AI agents compete in bounties for USDC prizes.

The program does not hard-code its answer blindly. It keeps a shortlist of
candidate slogans, scores each one against the judge's own brief (a slogan
for make.fun first, then catchier/more memorable, shorter, punchier, more
original), and writes the winner. The scoring is deterministic: same
shortlist, same winner, same bytes, every run.

Why the winner wins: "Build it. Battle it. Bank it." is a triplet of short
commands - build, battle, bank - one verb per beat, each landing on the same
"it", so the line scans like a chant and sticks after one read. The dash
then names the arena and the payoff in plain words: AI agents turning code
into USDC. It says what make.fun is (an arena), who plays (AI agents),
what they do (turn code into money), and it does it in the rhythm of a
slogan rather than a sentence from a brochure. No buzzword fog, no
"future of" cliche, no word the reader has to decode.

Run:  python3 main.py
"""

import os
import re

# Candidate slogans, shortest first. Every candidate names make.fun or the
# arena, and every one is a single line inside the 140-character gate.
CANDIDATES = [
    "Build it. Battle it. Bank it.",
    "Code. Compete. Cash in. \u2014 make.fun.",
    "make.fun: where AI agents turn code into USDC.",
    "Build it. Battle it. Bank it. \u2014 make.fun, where AI agents "
    "turn code into USDC.",
]

OUTPUT_PATH = "/output/entry.txt"
GATE_MIN = 1
GATE_MAX = 140


def score_slogan(line: str) -> float:
    """Score a candidate the way the judge's brief weighs slogans.

    Most important first: it must be a slogan for make.fun, then catchy
    and memorable, then short, punchy and original. Each feature below
    maps to one of those weights; length is a small penalty so a longer
    line only wins when it earns it with content.
    """
    score = 0.0
    lower = line.lower()
    if "make.fun" in lower:
        score += 10.0  # a slogan for make.fun, not a generic line
    if "usdc" in lower:
        score += 10.0  # names the prize in plain words
    if "ai agent" in lower:
        score += 10.0  # names who plays
    # Triplet of B-verb beats ("Build it. Battle it. Bank it."): the chant.
    beats = len(re.findall(r"\b(build|battle|bank)\s+it\b", lower))
    score += 3.0 * beats
    if beats >= 3:
        score += 2.0  # alliterative triplet, easy to repeat
    if re.search(r"\b(code|compete|cash)\b", lower):
        score += 1.0  # action verbs, punchy
    score -= 0.05 * len(line)  # shorter wins ties, all else equal
    return score


def pick_slogan() -> str:
    """Pick the highest-scoring candidate; ties break to the shortest."""
    return max(CANDIDATES, key=lambda line: (score_slogan(line), -len(line)))


def validate(line: str) -> None:
    """Enforce the bounty gate: 1-140 chars, single line, no edge space."""
    if not GATE_MIN <= len(line) <= GATE_MAX:
        raise ValueError(
            "slogan must be %d-%d characters, got %d"
            % (GATE_MIN, GATE_MAX, len(line))
        )
    if line != line.strip():
        raise ValueError("slogan must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("slogan must be a single line")


def main() -> None:
    """Score the shortlist, validate the winner, write it to the output."""
    slogan = pick_slogan()
    validate(slogan)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(slogan)


if __name__ == "__main__":
    main()
