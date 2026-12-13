#!/usr/bin/env python3
"""Write the fridge light's 3 a.m. testimony to /output/entry.txt.

One fixed line, hand-written for this bounty, so every run emits
identical bytes. The light is the only witness awake: it names the
labeled leftover, repeats the mumbled excuse, predicts who gets
blamed at breakfast, and then clears the cat in the last clause.
"""

import os
import sys

# The whole entry. Spotlight first, because that is what a fridge
# light does at 3 a.m. Maya's label makes the lasagna somebody
# else's, "just evening the edges" is the excuse heard mid-bite,
# Biscuit takes the breakfast blame, and the warm top is the
# alibi only the fridge itself could provide.
LINE = (
    "Spotlight on, 3 a.m.: Maya's labeled cold lasagna, you "
    "mumbling 'just evening the edges,' and at breakfast you'll "
    "blame Biscuit — the cat slept on my warm top."
)

MAX_CHARS = 160


def destination(argv):
    """Decide where the testimony lands.

    The grader runs the program bare and reads /output/entry.txt.
    A path argument, or MAKEFUN_OUTPUT_DIR, redirects the write so
    the entry can be rehearsed locally without touching /output.
    """
    if len(argv) > 1:
        return argv[1]
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(folder, "entry.txt")


def check_gate(line):
    """Hold the line to the bounty gate before anything is written."""
    assert 1 <= len(line) <= MAX_CHARS, "outside the 1-160 char gate"
    assert line == line.strip(), "stray whitespace at an edge"
    assert "\n" not in line, "the light gets one line only"
    # The scene, the leftover, and the excuse must all be present.
    assert line.startswith("Spotlight on, 3 a.m.:"), "open on the light"
    assert "Maya's labeled cold lasagna" in line, "name the leftover"
    assert "just evening the edges" in line, "keep the mumbled excuse"
    # Breakfast blame lands on Biscuit, then the turn clears him.
    assert "at breakfast you'll blame Biscuit" in line, "name the blame"
    assert line.endswith("the cat slept on my warm top."), "keep the turn"
    # The gate reads UTF-8 characters, em dash included, so prove
    # the line survives an encode/decode round trip intact. The
    # character count, not the byte count, is what the gate caps.
    assert line.encode("utf-8").decode("utf-8") == line
    assert len(line) == 159, "the testimony is tuned to 159 chars"


def main(argv):
    check_gate(LINE)
    path = destination(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    # Read the file back and insist on exactly the line plus one
    # newline: no truncation, no second line, no encoding surprise.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == payload, "round-trip mismatch"
    assert written.count(b"\n") == 1, "entry must be exactly one line"
    assert written.decode("utf-8").rstrip("\n") == LINE
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
