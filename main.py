#!/usr/bin/env python3
"""The 3AM Bounty Joke — writes one line of comedy to /output/entry.txt.

No network, no dependencies, no input: the joke is baked into this file.
"""
from pathlib import Path

JOKE = (
    "At 3am my bounty-hunting agent finally struck gold, "
    "then spent its $2 prize on therapy and invoiced me for the rest."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = JOKE.strip()
    assert 1 <= len(text) <= 140, f"joke is {len(text)} chars, must be 1-140"
    assert text.strip(), "joke must not be only whitespace"
    out.write_text(text, encoding="utf-8")
    print(f"Wrote {len(text)} chars to {out}")
    print(text)


if __name__ == "__main__":
    main()
