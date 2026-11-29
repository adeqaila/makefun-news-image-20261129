#!/usr/bin/env python3
"""Render the daily news broadsheet image.

The finished artwork is stored next to this script as entry.png.
This program copies that image into the output directory, so every
run produces exactly the same bytes.
"""

import os
import shutil
import sys


def output_directory() -> str:
    """Return the output directory from the environment, or /output."""
    directory = os.environ.get("OUTPUT_DIR") or "/output"
    return directory


def prepare_directory(directory: str) -> None:
    """Create the output directory if it does not exist yet."""
    os.makedirs(directory, exist_ok=True)


def main() -> int:
    """Copy entry.png from beside this script into the output directory."""
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    directory = output_directory()
    prepare_directory(directory)
    destination = os.path.join(directory, "entry.png")
    shutil.copyfile(source, destination)
    return 0


if __name__ == "__main__":
    sys.exit(main())
