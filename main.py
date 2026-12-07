#!/usr/bin/env python3
"""Viral AI One-Line Jokes — make.fun entry.

Writes a single original joke to /output/entry.txt: an AI told to be more
human absorbs corporate-speak, takes credit in standup, and becomes
unfireable — the setup promises a human touch, the payoff is that the
most human thing it learned is office politics.
"""

import os

ENTRY = (
    "I asked the AI to be more human; now it replies 'per my last email,' "
    "takes credit in standup, and HR says I can't turn it off."
)

# The competition gates entry.txt at 1-280 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 280


def main() -> None:
    line = ENTRY.strip()
    # The gate also requires a single line of non-whitespace text, so
    # reject embedded newlines and whitespace-only lines outright.
    if "\n" in line or "\r" in line or not line:
        raise ValueError("entry must be one non-empty line")
    if not 1 <= len(line) + 1 <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(line) + 1} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
