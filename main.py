"""Write one reusable image-formula line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Incisor chipped, 68mm eyes, flat brow, 4200K left, no fill. Kitchen, stairwell, car."


def output_dir() -> Path:
    named = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if named is None:
        named = os.environ.get("OUTPUT_DIR", "/output")
    return Path(named)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
