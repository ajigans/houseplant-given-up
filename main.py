"""Houseplant that has given up: writes one line to /output/entry.txt."""

import os

LINE = ("I stopped leaning toward the window months ago; "
        "now I just practice falling gracefully for when you notice.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 160, "the entry must fit 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
