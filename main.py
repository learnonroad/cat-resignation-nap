"""Entry for make.fun bounty: The Cat's One-Line Resignation Letter.

Writes one line of at most 25 words in which a house cat formally resigns
from living with its human, to entry.txt in the output directory.
"""

import os
from pathlib import Path

FORMAL_RESIGNATION = "I resign as your unpaid alarm clock; effective immediately, "
PROFESSIONAL_NAPPING = "I shall nap professionally and judge you recreationally."

PARTS = (FORMAL_RESIGNATION, PROFESSIONAL_NAPPING)


def build_entry_text() -> str:
    """Assemble the cat's resignation from notice and new life plan."""
    return "".join(PARTS)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(build_entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
