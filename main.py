"""Write the one-line entry for the make.fun bounty.

The entry is a single confessional line (135 characters): the worst
advice actually followed, the concrete damage it caused, and the
punchline in the final words.
"""

import os
from pathlib import Path

ENTRY = (
    "Dad said, 'Measure once, cut twice; it builds character.' "
    "My bookshelf has character, three legs, and a restraining "
    "order from gravity."
)


def main() -> None:
    # Gate: one line of 1-140 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140
    assert "\n" not in ENTRY and ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
