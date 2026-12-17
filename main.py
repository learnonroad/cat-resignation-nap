"""Entry for make.fun bounty: The Cat's One-Line Resignation Letter.

Writes one line of at most 25 words in which a house cat formally resigns
from living with its human, to entry.txt in the output directory.
"""

import os
from pathlib import Path

RESIGNATION = "I resign as your unpaid alarm clock; effective immediately, "
NEW_LIFE = "I shall nap professionally and judge you recreationally."

ENTRY_TEXT = RESIGNATION + NEW_LIFE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
