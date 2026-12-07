#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original office-life joke, exactly one sentence, to
/output/entry.txt. Standard library only; deterministic.
"""

import os

JOKE = (
    "My manager said my work speaks for itself, which explains why "
    "my promotion has been stuck on mute since 2023."
)

OUTPUT_PATH = "/output/entry.txt"

# Gate limits from the competition kit: /output/entry.txt must be UTF-8
# text of 1 to 199 characters, not only white space, and the brief asks
# for exactly one sentence under 200 characters.
MAX_CHARS = 199


def validate(text: str) -> None:
    """Fail loudly if the joke breaks the kit gate or the brief."""
    if not text.strip():
        raise SystemExit("entry rejected: text is empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry rejected: {len(text)} chars exceeds the 199-char cap"
        )
    # Exactly one sentence: a single terminal period, no other
    # sentence terminators anywhere in the line.
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry rejected: text is not exactly one sentence")
    if any(mark in text for mark in ("!", "?")):
        raise SystemExit("entry rejected: text contains extra sentence marks")


def main() -> None:
    validate(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exact UTF-8 bytes (no newline added, no locale dependence).
    with open(OUTPUT_PATH, "wb") as f:
        f.write(JOKE.encode("utf-8"))


if __name__ == "__main__":
    main()
