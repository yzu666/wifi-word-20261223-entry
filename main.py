"""One word for Wi-Fi speed right now, plus a note of eight words or fewer.

Draft candidates were weighed for an instant laugh, a vivid picture, and
economy: snails and glaciers are the obvious slow jokes, so the winner
needed a fresher image of time itself passing while a page loads.

Entrypoint: running this module validates the entry against the format
limits and writes it, unchanged, to /output/entry.txt.
"""

import os

# An earlier draft ("Glacial. A glacier just lapped my download.") was
# cut: glaciers are the obvious slow joke. The loading wheel is what
# everyone actually stares at, and giving it grandchildren who have
# already graduated stretches one buffering spin across three
# generations in a six-word note.
ENTRY = "Buffering. My loading wheel's grandchildren just graduated."


def main() -> None:
    word, _, note = ENTRY.partition(". ")
    assert word and " " not in word, "the entry must open with one word"
    assert 1 <= len(note.split()) <= 8, "the note must be eight words or fewer"
    assert len(note) <= 100, "the note must be at most 100 characters"
    assert 1 <= len(ENTRY) <= 180, "the whole entry must fit in 180 characters"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
