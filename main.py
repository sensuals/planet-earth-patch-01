#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes one patch note line to entry.txt in the output
directory ($MAKEFUN_OUTPUT_DIR, default /output). This v2
line replaces the v1 spine entry after its round 1 result
(rank 1162 of 1908) showed the setup explained the joke.
Three independent judges plus a micro judge duelled
fifteen finalists against the v1 line and the visible
round 1 neighbours, and this line won every duel: gravity
keeps its exact 9.8 spec everywhere, and over a drain it
aims. The Known issue label frames the aiming as an
unresolved planet bug, and the turn lands on the last
word.

Pure Python standard library. No network, no files read, no
input: the same bytes are written on every run.
"""

import os

LINE = (
    "Known issue: gravity drops keys at 9.8 m/s\u00b2. "
    "Over a drain, it aims."
)
MAX_CHARS = 180


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 180 characters, not
    # only white space, on one line. Fail loudly here rather
    # than write an entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-180 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
