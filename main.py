"""Alarm clock excuse note, written to /output/entry.txt."""

import os

# 185 characters, within the 200-character gate.
ENTRY = (
    "Please excuse my owner's lateness: they set me for 6:00 PM and "
    "double-checked it with a proud little nod, so I kept quiet; "
    "please don't spoil it—I'm saving my smuggest chime for dinner."
)

OUTPUT_FILE = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
