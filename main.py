#!/usr/bin/env python3
"""Write a one-line deadline excuse from a human."""

import os

# Final wording: concrete detail, spoken rhythm, punchline last.
LINE = (
    "Sorry, my dad had me spot him backing out. I said "
    "'you're good' three times. I was right twice."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
