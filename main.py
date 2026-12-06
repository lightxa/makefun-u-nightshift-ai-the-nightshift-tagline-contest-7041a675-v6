"""Nightshift tagline contest entry (variant 6).

Writes one tagline for Nightshift to /output/entry.txt.

Fresh angle versus the earlier variants: instead of describing the
counting, this line stakes the claim that nobody else is doing it.
"Nobody else counts real x402 agent payments" is the concrete,
checkable proposition a working crypto developer remembers, and the
second sentence carries the honesty angle: Nightshift corrects its
own numbers in public. No counting-then-correcting phrasing, no
receipt metaphor, no "while you sleep" framing.

Pure standard library, deterministic, no network access.
"""

import os
import sys

TAGLINE = (
    "Nobody else counts real x402 agent payments. "
    "Nightshift does, and corrects itself in public."
)

MAX_CHARS = 100
MAX_WORDS = 14  # under fifteen words, per the kit


def validate(text):
    """Check the tagline against the competition gate before writing.

    The gate requires UTF-8 text of 1 to 100 characters, not only
    whitespace, and the task requires under fifteen words. The extra
    checks mirror the judge's top criteria: the line must name
    Nightshift and what it measures (x402), and must carry the
    honesty angle (a correction in public).
    """
    if not text or not text.strip():
        raise ValueError("tagline is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "tagline exceeds %d characters: %d" % (MAX_CHARS, len(text))
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(
            "tagline exceeds %d words: %d" % (MAX_WORDS, len(words))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("tagline must be a single line")
    if "Nightshift" not in text:
        raise ValueError("tagline must name Nightshift")
    if "x402" not in text:
        raise ValueError("tagline must name what Nightshift measures")
    text.encode("utf-8")
    return text


def main():
    text = validate(TAGLINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(
        "wrote %d characters, %d words to %s"
        % (len(text), len(text.split()), path)
    )
    print("tagline: %s" % text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
