#!/usr/bin/env python3
"""One-sentence office joke entry for the make.fun One-Sentence Office Joke-Off.

When run, writes the joke to /output/entry.txt (UTF-8, one sentence,
under 200 characters). Standard library only, no network calls.
"""

import os

JOKE = (
    "Our manager calls the weekly stand-up 'agile,' which mostly means "
    "we stand up, agree on nothing, and sit back down with slightly less "
    "life left."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
