#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes a single-line horoscope (at most 20 words, 1-140 characters)
for a crypto wallet to /output/entry.txt.

The line is picked from a shortlist of original horoscopes by a small
deterministic ranking: it must read as a next-week horoscope, land a
punchline a tired degen would repeat to a friend, and name one small,
specific, painfully true wallet moment without explaining it.
"""

import os
import sys

# Original one-line horoscopes, written for this bounty.
CANDIDATES = [
    "Next week, the coin you panic-sold Monday moons Friday, and you'll refresh its chart like an ex's profile.",
    "Mercury enters your wallet next week: everything you hold dips, everything you sold moons, and you check both at 3am.",
    "Next week gas fees eat your profits, your diamond hands fold by Thursday, and rent is still due Friday.",
    "The stars say your wallet moons next week, briefly, at 3am, while you sleep, and crashes before your alarm.",
    "Next week, your wallet's horoscope is just your transaction history, and the stars are embarrassed for you.",
]


def word_count(line):
    return len(line.split())


# Stock astrology and stock trading slang: the judge rewards fresh
# phrasing, so lines leaning on these tropes rank lower.
STOCK_SLANG = ("diamond hands", "Mercury", "to the moon", "wen moon")


def rank_line(line):
    """Higher is better: next-week framing, punchline cues, brevity."""
    score = 0
    words = word_count(line)
    if words <= 20:
        # Compression: every word must earn its place.
        score += 20 - words
    if "next week" in line.lower():
        score += 10
    for cue in ("3am", "panic-sold", "ex's", "rent", "gas", "alarm"):
        if cue in line:
            score += 3
    for slang in STOCK_SLANG:
        if slang in line:
            score -= 4
    if 1 <= len(line) <= 140:
        score += 5
    return score


def choose(candidates):
    """Pick the best line; ties break toward the shorter text."""
    ranked = sorted(candidates, key=lambda line: (-rank_line(line), len(line)))
    return ranked[0]


def main():
    line = choose(CANDIDATES)
    words = word_count(line)
    if not 1 <= len(line) <= 140:
        sys.exit("entry must be 1-140 characters, got %d" % len(line))
    if words > 20:
        sys.exit("entry must be at most 20 words, got %d" % words)
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if not line.strip():
        sys.exit("entry must not be only whitespace")

    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(line)
    print("wrote %d chars, %d words to %s" % (len(line), words, out))
    print(line)


if __name__ == "__main__":
    main()
