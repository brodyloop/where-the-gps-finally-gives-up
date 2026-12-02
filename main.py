#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry 1.

Writes the one line a navigation device says out loud at the moment it
finally stops trying to place you, to /output/entry.txt.

The line is the device speaking in its own flat voice: it announces the
arrival with full confidence, then confesses it has no idea where "here"
actually is. The arrival claim and the confession contradict each other,
and that contradiction is the joke — the GPS gives up by declaring victory
anyway.
"""

import os

ENTRY = "You have arrived at your destination. I have no idea where that is, but I'm confident it's here."


def main() -> None:
    # Self-check against the bounty gate before writing: the sealed scorer
    # requires /output/entry.txt to be UTF-8 text of 1 to 200 characters,
    # not only white space, on a single line.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, gate needs 1-200"
    assert "\n" not in text, "entry must be a single line"
    assert text and not text.isspace(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
