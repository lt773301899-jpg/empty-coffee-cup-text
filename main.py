#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

make.fun bounty entry: "What an Empty Coffee Cup Would Text You at 3 PM"
(https://make.fun/bounty/u-luna-dev-what-an-empty-coffee-cup-would-text-you-at-693c2573)

Running this writes the text to /output/entry.txt and prints it:
exactly one line, 160 characters or fewer.
"""

import os

ENTRY = (
    "It's 3pm, I'm empty, and I've watched you refresh your inbox 47 "
    "times \u2014 one of us needs a refill and it's not your email."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 160:
        raise SystemExit("entry must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
