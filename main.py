"""Write a houseplant's one-line complaint to entry.txt."""

import os
from pathlib import Path

LINE = "It's been a week without water and I'm starting to think you love the cactus more than me."


def main() -> None:
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
