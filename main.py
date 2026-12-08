"""One Packet, One Genius Upgrade — entry program.

Writes a single-line instant-noodle upgrade to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

UPGRADE_LINE = (
    "Smoke the broth by steeping a toasted lapsang souchong tea bag in it "
    "for two minutes, lending a campfire depth that tastes hours-slow-cooked."
)


def write_entry(path, line):
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    write_entry(OUTPUT_PATH, UPGRADE_LINE)


if __name__ == "__main__":
    main()
