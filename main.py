#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one line to /output/entry.txt: the excuse that comes right
after "it works on my machine" when it works nowhere else. The
sealed scorer takes a single line of 1-200 UTF-8 characters.

The confession names the exact three things that differed -- a stale
.env, a warm cache and a timezone -- and the exact moment production
exposed all three: live, at 9:04, in front of the CEO. Specific
shame beats a generic joke about bugs.
"""

import os

LINE = (
    "It works on my machine -- mine still has March's .env, "
    "Tuesday's cache and my timezone; production met all three "
    "live, at 9:04, in front of the CEO."
)


def main():
    line = LINE
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1-200 characters")
    if "\n" in line or not line.strip():
        raise ValueError("entry line must be a single non-blank line")
    # The excuse must confess the exact differences, not blame
    # "the environment" and hope nobody asks which part of it.

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
