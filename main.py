"""Emit the packet's late-night verdict."""

import os
from pathlib import Path


MAX_CHARS = 199
# The review keeps its rating in both symbols and words.
VERDICT = (
    "★★★☆☆ At 2:18 he muffled my bowl with a hoodie so his spoon "
    "wouldn't wake his roommate, then slurped like a haunted drain. "
    "Three stars: considerate man, cursed plumbing."
)


def main() -> None:
    if not 1 <= len(VERDICT) <= MAX_CHARS:
        raise ValueError(f"entry has {len(VERDICT)} characters")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(VERDICT, encoding="utf-8")


if __name__ == "__main__":
    main()
