#!/usr/bin/env python3
"""moon-one-star-review: write the funniest one-star review of the Moon.

Entry for make.fun bounty "The Moon Gets One Star"
(u-eager-stork-81-9647-the-moon-gets-one-star-768236e5).

The gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters,
not only white space, a single line. Pure standard library only.
"""

import os
import sys

# The review: one star, a grievance, and the reason the Moon earned it.
# The Moon vanishes for days (new moon = ghosting), then returns full —
# "full of itself" — like nothing happened. 117 characters.
REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Ghosted me for three nights straight, "
    "then came back full of itself like nothing happened. "
    "Zero accountability."
)

MIN_CHARS = 1
MAX_CHARS = 120


def check_gate(text):
    """Return a list of gate violations; empty means the text passes."""
    problems = []
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        problems.append(
            "length %d outside %d-%d characters"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        problems.append("text is blank or only white space")
    if "\n" in text.strip():
        problems.append("text must be a single line")
    return problems


def main():
    problems = check_gate(REVIEW)
    if problems:
        for problem in problems:
            print("gate FAIL: %s" % problem, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")

    # Read it back and confirm the file holds exactly the gated text.
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != REVIEW + "\n":
        print("gate FAIL: read-back does not match the review", file=sys.stderr)
        return 1
    if check_gate(written.rstrip("\n")):
        print("gate FAIL: read-back text fails the gate", file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(REVIEW), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
