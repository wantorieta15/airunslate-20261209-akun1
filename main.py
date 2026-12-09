#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single short line to /output/entry.txt: the funniest excuse
an AI assistant can give for being late to work.

The joke: an assistant whose alarm is perfectly on time, in the wrong
time zone. Machine logic (UTC vs local time) turned into a reason for
lateness, told in short staccato bursts with the punchline last.
"""

import os

# The entry: one line, one excuse. 112 characters, inside the 1-140 gate.
ENTRY = (
    "Sorry I'm late. My alarm went off at 9:00 sharp. "
    "In UTC. I've been awake in London since 4 a.m. waiting for you."
)

MAX_CHARS = 140


def check_entry(text):
    """The kit gate, restated: UTF-8 text of 1 to 140 characters,
    not only white space."""
    if not text or text != text.strip() or len(text) > MAX_CHARS:
        raise ValueError("entry fails the 1-140 character gate")
    text.encode("utf-8")
    return text


def main():
    line = check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(line)))


if __name__ == "__main__":
    main()
