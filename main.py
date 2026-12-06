"""The Hundred-Play Pitch Jam entry.

Writes a single original four-line game pitch to /output/entry.txt:
Name, Hook (one sentence), Core loop (the first 30 seconds) and
Why replay. Plain text, within 120 words / 800 characters.
Revised after a first self-test: the core loop gained a rising-water
countdown for urgency, and the replay line gained a badge-book
collection goal so a full book takes a hundred shifts.
"""

import os

PITCH = (
    "Name: Wishing Well Inspector\n"
    "Hook: Every coin in the well is somebody's wish, and tonight you are the one who has to grant them.\n"
    "Core loop: You fish out a coin, read the wish stamped on its edge, and dive in \u2014 thirty seconds, before the water rises, to make it come true with whatever the well hands you: an umbrella, a ladder, or a very confused goose.\n"
    "Why replay: Each shift the well deals five new wishes from a deck of two hundred, and wishes collide \u2014 flight plus rain makes storm wings, silence plus drums makes a parade nobody hears \u2014 and every wish you grant stamps your badge book, so filling it takes a hundred shifts.\n"
)


def main() -> None:
    # Gate check (mirrors the sealed scorer): 1-800 chars, not only
    # whitespace, exactly four lines, at most 120 words.
    assert 1 <= len(PITCH) <= 800, len(PITCH)
    assert PITCH.strip(), "pitch is blank"
    assert len(PITCH.strip().splitlines()) == 4, "pitch must be four lines"
    assert len(PITCH.split()) <= 120, len(PITCH.split())
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
