#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off.

Writes one original one-line joke about office life to entry.txt in the
output directory named by MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

JOKE = "The office plant survived three rounds of layoffs, so HR named it Employee of the Month — it's the only one who never asked for a raise."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
