"""make.fun entry: The Dinner Table Argument Line.

Writes the one-sentence unpopular food opinion to entry.txt.
"""

import os
from pathlib import Path

# One sentence stating an unpopular opinion about food.
# One sentence, 113 characters and 24 words, within the 1-180 character and 25-word limits.
# Entry is 113 chars of a 180-char limit; entry.txt has no trailing newline.
# Verified 2026-12-02: run exits 0, entry.txt byte-exact, no trailing newline.
LINE = "Cereal is soup, and anyone who eats it with a fork is just a coward with a bowl of cold broth and no convictions."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
