"""One Packet, One Genius Upgrade v2 — entry program.

Writes a single-line instant-noodle upgrade to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MAX_CHARS = 180

LINE_SEGMENTS = (
    "Grate frozen bottarga over the finished bowl in wide strokes, ",
    "letting briny amber snow melt into the steam until the noodles ",
    "taste sea-aged, not instant.",
)


def build_line():
    line = "".join(LINE_SEGMENTS)
    if len(line) > MAX_CHARS:
        raise ValueError("upgrade line exceeds %d chars" % MAX_CHARS)
    return line


UPGRADE_LINE = build_line()


def write_entry(path, line):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(OUTPUT_PATH, UPGRADE_LINE)


if __name__ == "__main__":
    main()
