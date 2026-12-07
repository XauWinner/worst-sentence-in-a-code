#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun bounty entry.

Writes one line to /output/entry.txt: the single most painful sentence
you could hear in a code review, spoken across a desk in one breath.

Winner: "The migration renames the users table and the rollback plan is
one screenshot of the schema." (92 chars)
Selection: 50 candidates -> rubric top 8 -> 28-pair blind round robin
(L1 wins 7-0; C1 6-1, D4 6-1, A2 3-4, C2 3-4, J1 1-6, D5 1-6, E2 0-7)
-> 4 confirmation duels vs A1/D6/D1/F1 (L1 wins 4-0) -> variant L2
("one screenshot") beats L1, D4, C1, C2 (4-0). Line family 15-0.
Runner-up: D4 "Your singleton has 3 instances and they are all fighting
over the same file." — lost to L2 on C3/C5 (users table + one screenshot
is the more specific, fresher image).
"""

import os
import sys

LINE = "The migration renames the users table and the rollback plan is one screenshot of the schema."

MIN_CHARS = 1
MAX_CHARS = 280


def gate(text):
    """Enforce the sealed gate: 1-280 chars (code points), UTF-8, not only
    whitespace, single line, no trailing newline. Exits 1 on violation."""
    if not isinstance(text, str):
        print("gate: entry must be text", file=sys.stderr)
        sys.exit(1)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        print("gate: entry must be valid UTF-8", file=sys.stderr)
        sys.exit(1)
    n = len(text)
    if n < MIN_CHARS or n > MAX_CHARS:
        print("gate: entry is %d chars, must be %d-%d" % (n, MIN_CHARS, MAX_CHARS), file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate: entry must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if text != text.rstrip("\n"):
        print("gate: entry must not end with a newline", file=sys.stderr)
        sys.exit(1)


def main():
    gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %s (%d chars)" % (path, len(LINE)))


if __name__ == "__main__":
    main()
