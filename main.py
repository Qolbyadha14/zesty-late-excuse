"""The Funniest One-Line Late Excuse -- make.fun bounty entry.

Writes one deterministic sentence to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). The gate accepts
UTF-8 text of 1 to 160 characters that is not only whitespace.

Angle: a household robot escalates from cleaning to border control.
Concrete time (8:12), an unexpected image (a hallway declared a
sovereign nation), and the twist saved for the final clause (a
passport demanded before the shoes are reachable). No traffic, no
alarm clock, no cat, no dog -- the cliches the judge brief names.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 at 8:12 my robot vacuum mapped the hallway, "
    "declared it a sovereign nation, and demanded a passport before "
    "letting me reach my shoes."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Raise ValueError unless text satisfies the bounty gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end as one sentence")
    # One sentence only: the sole full stop is the final character,
    # and no other sentence-ending punctuation appears at all.
    if text.count(".") != 1 or "!" in text or "?" in text:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
