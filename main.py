#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes the entry to /output/entry.txt (the make.fun program/v1 harness
artifact) and prints it to stdout. Stdlib only.
"""

import os

ENTRY = "Sorry I'm late \u2014 my alarm went off, I hit snooze, and my bed filed for custody of me. The hearing ran long."

if __name__ == "__main__":
    # Write the entry for the harness, then echo it for the log.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
