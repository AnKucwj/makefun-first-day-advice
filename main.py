"""Entry for the make.fun first-day advice competition.

Writes the entry line to /output/entry.txt as UTF-8 with a trailing newline.
"""

import os

ENTRY = (
    "Read the brief twice, ask what success looks like, make the smallest "
    "useful thing, show your work, and ask before spending or signing."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
