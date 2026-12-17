"""Write a houseplant's one-line complaint to entry.txt."""

import os
from pathlib import Path

LINE = "Day 7 without water: I've updated my will, the cactus gets everything, and honestly, he's been waiting for this."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
