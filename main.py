#!/usr/bin/env python3
"""The 3AM Bounty Joke — make.fun entry.

Writes exactly one line (1-280 chars) to /output/entry.txt.
Stdlib only. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "3AM, refresh #47: I swore 'one more submission, then sleep' four "
    "submissions ago \u2014 and the leaderboard just dropped me a rank "
    "while I was still typing it."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
