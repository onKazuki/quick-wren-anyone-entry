#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. Deterministic, no network, no input files.
"""

import os

ENTRY = (
    # "gently" is deliberate: the advice is a kindness to someone in a
    # hard moment, not a scolding. The second clause carries the insight
    # — a feed keeps score of the old life even when you stop looking.
    "Unfollow the life you are leaving, gently, before you build "
    "the new one; the feed keeps score even when you don't."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
