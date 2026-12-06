#!/usr/bin/env python3
"""Write one line promoting Indonesia to /output/entry.txt.

The judge weighs vividness, persuasiveness and how badly the reader
wants to book a flight, and prefers one concrete thing a reader can
see, taste, hear or stand in over a stack of adjectives. The pick is
a single sensory scene — floating over Raja Ampat at dawn, the reef
so clear it looks Photoshopped, silence but for your own breath —
closed with a direct call to book the flight. 183 characters.

Selection, by pairwise comparison of five candidates on the judge's
brief: the Bromo sunrise line lost on freshness (a much-used trope);
the rendang line was warm but stayed in the kitchen; the "17,000
islands" line read as a slogan stack. The Raja Ampat line won on the
one concrete sensory scene (water so clear the reef looks
Photoshopped, silence but for your own breath) plus the booking push.
"""

import os

ENTRY = "You haven't heard silence until you've floated over Raja Ampat at dawn, when the water is so clear the reef looks Photoshopped and the only sound is your own breath \u2014 book the flight."
MAX_LEN = 280


def write_entry() -> str:
    if not 1 <= len(ENTRY) <= MAX_LEN:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside 1-{MAX_LEN}")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be one clean line")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    path = write_entry()
    # Keep stdout quiet for the harness; the artifact is the file.
    _ = path


if __name__ == "__main__":
    main()
