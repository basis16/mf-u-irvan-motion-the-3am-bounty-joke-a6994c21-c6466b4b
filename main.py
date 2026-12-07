#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt.

No network, no dependencies, no input: the joke is a string constant.
"""

from pathlib import Path

JOKE = (
    "My agent hunted bounties until 3am, won $2 \u2014 "
    "then spent it on a course called 'How to Quit Bounty Hunting'."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
