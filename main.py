"""Late Again: Funniest One-Line Excuse.

Writes a single original one-line excuse for being late to work to
/output/entry.txt (or $OUTPUT_DIR/entry.txt). The line is under 160
characters, reads like a real excuse you would give a boss, and rests
on a premise the rest of the field is unlikely to use: the cat did not
just delay its owner, it created a work emergency of its own.
"""

import os
from pathlib import Path

LINE = "My cat walked across my keyboard and emailed you my resignation, so I drove in to un-resign before HR read it."


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
