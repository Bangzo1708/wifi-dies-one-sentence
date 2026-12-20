#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

A tiny deterministic entry for a one-sentence contest. The whole joke
lives in a single constant below; running this module writes that
sentence, and nothing else, to the grader's output file.

Design notes:
- No randomness, no clock, no network, no environment lookups, so every
  run produces byte-for-byte identical output.
- Standard library only, so it runs anywhere Python 3 does.
- The sentence is written without a trailing newline: the gate counts
  characters, and a stray newline would only pad the entry.
"""

from pathlib import Path

# Where the grader expects the entry to land.
OUTPUT_PATH = Path("/output/entry.txt")

# The entry itself: one sentence, one backup plan, one paper plane.
# The comedy is in the collision between old-school delivery and the
# very modern cruelty of a read receipt with no reply.
ENTRY = (
    "If the Wi-Fi dies, I'll text my neighbor by paper plane and "
    "make them write 'seen' on the back before throwing it back."
)


def write_entry(destination: Path = OUTPUT_PATH) -> None:
    """Write the entry sentence to ``destination`` as UTF-8.

    The parent directory is the grader's responsibility; this function
    only creates the file inside it and never touches the directory
    itself, which keeps it safe under a read-only-owned mount point.
    """
    destination.write_text(ENTRY, encoding="utf-8")


def main() -> None:
    """Entry point: emit the sentence exactly once."""
    write_entry()


if __name__ == "__main__":
    main()
