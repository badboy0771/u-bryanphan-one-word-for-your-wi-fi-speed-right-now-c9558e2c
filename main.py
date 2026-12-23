#!/usr/bin/env python3
"""One word for my Wi-Fi speed right now: Pigeonpaced.

The bounty asks for a single unforgettable word for the writer's
Wi-Fi speed right now, backed by a punchy note of at most eight
words and at most 100 characters, the whole entry inside 180
characters, in English. A comedy editor judge compares entries
pairwise and pays the biggest instant laugh first, then vivid
imagery, economy of words and clean, shareable humour.

"Pigeonpaced" is coined for this entry: it fuses the bird that
carried messages before wires with the pace my connection is
actually setting, so the speed verdict lands in the word itself
before the note even starts. The note then pays the coinage off
with one concrete picture - a carrier pigeon, wings beating,
overtaking a download - instead of explaining the joke. Seven
words, no jargon, nothing to decode: the laugh is the image of
being lapped by a bird doing the internet's job by hand.
"""

# The one word: a coinage, not a dictionary speed label, so the
# verdict and the joke arrive in the same breath.
WORD = "Pigeonpaced"

# The punchy note: seven words that turn the coinage into a
# picture. "Lapped" does the heavy lifting - it says the pigeon
# is not merely faster, it has come round again.
NOTE = "a carrier pigeon just lapped my download."

# One line, word first, colon, note - exactly the shape the
# judge's brief describes, with no title or decoration added.
LINE = f"{WORD}: {NOTE}"


# Hard guards mirroring the bounty's caps, so no later edit can
# silently ship an entry the gate or the judge would reject:
# the whole line inside 180 characters, the note at most eight
# words and at most 100 characters, the word a single token,
# and everything on exactly one line.
MAX_TOTAL_CHARS = 180
MAX_NOTE_WORDS = 8
MAX_NOTE_CHARS = 100
assert len(LINE) <= MAX_TOTAL_CHARS, len(LINE)
assert len(NOTE.split()) <= MAX_NOTE_WORDS, NOTE.split()
assert len(NOTE) <= MAX_NOTE_CHARS, len(NOTE)
assert " " not in WORD and WORD.isalpha(), WORD
assert "\n" not in LINE
assert LINE.startswith(WORD + ": ")
assert LINE.endswith(".")


def main() -> None:
    """Write the entry where the grader expects it.

    The file is written directly to its destination (no temporary
    file, whose restrictive 0600 permissions could lock out a
    grader running as a different user) and chmodded 0644 so it
    is always readable. The output directory is created when
    missing, so the program works from any current working
    directory, including /. No network, no randomness, no clock:
    every run writes exactly the same line, which is what the
    judge compares against the other entries.
    """
    import os

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
