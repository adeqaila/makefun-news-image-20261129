#!/usr/bin/env python3
"""Write entry.png to the output directory.

The image is copied byte-for-byte from the entry.png that sits
next to this script, so repeated runs produce identical output.
Standard library only; no network access.
"""
import os
import shutil
import sys
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the output directory, creating it if needed."""
    raw = None
    if len(sys.argv) > 1 and sys.argv[1]:
        raw = sys.argv[1]
    else:
        for name in ("OUTPUT_DIR", "OUTPUT_PATH", "OUTPUT"):
            value = os.environ.get(name)
            if value:
                raw = value
                break
    if not raw:
        raw = "/output"
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> int:
    """Copy entry.png from this script's directory to the output dir."""
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    target = resolve_output_dir() / "entry.png"
    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
