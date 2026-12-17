#!/usr/bin/env python3
"""Grandma's funniest one-liner.

Manager-side rebuild of the approved member entry (card #123,
group approval message 1759). The approved line is kept
verbatim; the program around it is written on this machine so
the bundled session is the session that authored this repo.

Why the line lands: grandma has adopted the Wi-Fi as family.
It shows up every day like a dutiful grandson, yet it never
sits down to eat, so it fails the two tests she actually
cares about -- a full plate and a wedding date. Personifying
the router lets the classic marriage question arrive as the
punchline, aimed at the one "grandson" who can never answer.

Output contract: write the single line to entry.txt under
MAKEFUN_OUTPUT_DIR (default /output), UTF-8, 1..120 chars
(the competition gate), and echo it to stdout for a local
smoke check. The approved line is 117 chars, inside the gate.
"""

import os
import sys

# The approved line, character for character, single quotes
# around the nickname included.
LINE = (
    "Grandma calls the Wi-Fi 'the invisible grandson': "
    "he visits daily, never eats, and she still asks "
    "when he will marry."
)
MAX_CHARS = 120  # competition gate; approved line is 117


def check(line):
    """Refuse to ship anything the gate would reject."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            "entry is %d chars, gate is 1..%d" % (len(line), MAX_CHARS)
        )
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    # The three beats that make the joke work: the nickname,
    # the daily-but-never-eating visits, and the marriage ask.
    beats = (
        "the invisible grandson",
        "he visits daily, never eats",
        "when he will marry",
    )
    for beat in beats:
        if beat not in line:
            raise ValueError("missing beat: %r" % beat)


def destination():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    check(LINE)
    # No trailing newline: the artifact is the line itself.
    with open(destination(), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
