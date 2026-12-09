#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes one short line to /output/entry.txt: the funniest excuse an
AI assistant can give for being late to work.

The joke: a machine that follows its instructions exactly, in the
wrong time zone. The alarm did ring at 9:00 sharp, but 9:00 UTC is
4:00 a.m. in New York, so the assistant has been sitting awake for
300 minutes. Literal machine logic, told in short staccato bursts,
with the counted minutes as the punchline.
"""

import os

# The entry: one line, one excuse. 119 characters, inside the 1-140 gate.
# 9:00 UTC is 4:00 a.m. EST, and 4:00 to 9:00 is exactly 300 minutes.
ENTRY = (
    "Sorry I'm late. My alarm went off at 9:00 sharp. "
    "In UTC. That's 4:00 a.m. in New York. "
    "I've been awake for 300 minutes."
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
