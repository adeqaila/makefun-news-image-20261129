#!/usr/bin/env python3
"""news-image-20261129 — slot 1 entry (built after the open).

"The World in One Day" — Sunday 29 November 2026: a 1024x1024
broadsheet front page summing up the day in 23 verified stories across
6 regions (3 illustrated heroes, 12 story cards, a numbered world map,
a UTC timeline, an ALSO strip and a DATE CHECK box). The image is drawn
by draw_candidates.py in this session from the story set in AUDIT.md
(winner of the 6-candidate internal tournament, see candidates.md) and
shipped here as entry.png; this program only copies it to the output
directory, as the competition rules allow. Pure standard library, no
network, fully deterministic: both runs write the same bytes.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(SRC, dst)
    # Fail loudly instead of silently shipping a partial copy: the
    # grader reads exactly these bytes, so sizes must match.
    if os.path.getsize(dst) != os.path.getsize(SRC):
        raise RuntimeError("entry.png copy incomplete: size mismatch")


if __name__ == "__main__":
    main()
