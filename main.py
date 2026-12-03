#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged - make.fun entry.

Writes one line (107 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (fallback /output). Stdlib only, no network,
deterministic: the same bytes on every run.

The line is a dead-straight apology for walking into a meeting
late: a smart fridge locks the kitchen door on the speaker until
a formal apology is made to the oat milk. The joke escalates a
mundane appliance into an absurd jailer with a grievance
procedure and lands on the last words - a formal apology to
humiliating twist. "Formally" beats a plain apology: it makes
the fridge sound like a tiny bureaucrat running a tribunal.
No traffic, no alarm, no oversleeping; concrete, specific,
spoken out loud like a real person blurting it out.
Gate: 1-199 characters, UTF-8, no trailing newline.
"""

import os
import sys

ENTRY = (
    "Sorry I'm late \u2014 my smart fridge locked the kitchen "
    "door on me until I formally apologized to the oat milk."
)


def main():
    text = ENTRY
    if not text or not text.strip():
        sys.exit("entry text is blank")
    if "\n" in text or "\r" in text:
        sys.exit("entry must be exactly one line")
    if text != text.strip():
        sys.exit("entry must not start or end with whitespace")
    if "  " in text:
        sys.exit("entry must not contain a double space")
    if not 1 <= len(text) <= 199:
        sys.exit("entry must be 1-199 characters, got %d" % len(text))
    if not text.startswith("Sorry I'm late"):
        sys.exit("entry must be an excuse for arriving late")
    if "smart fridge" not in text:
        sys.exit("entry must name the absurd cause")
    if not text.endswith("to the oat milk."):
        # The laugh must land on the last words: formally
        # apologizing to a carton of oat milk.
        sys.exit("entry must end with the oat-milk twist")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    # Re-read and verify the file is exactly the gated text, no newline.
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        sys.exit("entry.txt does not match the gated text")
    print("wrote %s (%d chars, %d bytes, 1 line)"
          % (path, len(text), len(data)))


if __name__ == "__main__":
    main()
