#!/usr/bin/env python3
"""Your Mom's Most Repeated Line.

Writes the one sentence Mom has said ten thousand times — the light
switch lecture, word for word the way she says it — to
/output/entry.txt.

Gate (competition.yaml, verbatim): /output/entry.txt must be UTF-8
text of 1 to 200 characters, not only white space.
"""

import os

# The line: a named prop (the light, the meter), a named place
# (PLN, the power company), an escalation beat (Dad works at PLN?
# the meter spinning since 6 a.m.), and the kicker in the last
# clause — nobody else in the house hears it but her.
LINE = (
    "Turn that light off when you leave the room \u2014 do you think "
    "your father works at PLN? The meter has been spinning since "
    "6 a.m. and nobody else in this house hears it."
)


def main() -> None:
    # Gate, asserted here so a bad entry can never be written:
    # 1 to 200 characters, not only white space.
    assert LINE.strip(), "entry must not be only white space"
    assert 1 <= len(LINE) <= 200, f"entry is {len(LINE)} chars, gate is 1-200"

    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"wrote {path}: {len(LINE)} chars")
    print(LINE)


if __name__ == "__main__":
    main()
