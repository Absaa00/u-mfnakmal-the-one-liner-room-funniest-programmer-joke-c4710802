#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke.

Writes a single programmer one-liner (<=140 characters) to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

JOKE = "The reviewer left one comment on my PR: 'why'. I replied 'why not'. The PR merged anyway."

MAX_CHARS = 140


def main():
    assert 1 <= len(JOKE) <= MAX_CHARS, "joke must be 1-140 characters"
    assert JOKE == JOKE.strip(), "joke must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()

# Finisher revision: entry is a single deterministic line, capped at 140
# characters; no network, no randomness, stdlib only.
