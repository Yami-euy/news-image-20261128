#!/usr/bin/env python3
"""THE SATURDAY GLOBE — entrypoint for news-image-20261128.

Copies the pre-rendered entry.png into the grader output directory.
Standard library only: no third-party imports, no network, no rendering here.
The image is rendered locally by render.py and committed to this repo.
"""
import os
import shutil
import sys
from pathlib import Path


def resolve_target(argv):
    """Work out the destination file from the command line.

    Usage: main.py [output-dir | output-file]
    - no argument: /output/entry.png
    - a directory: <dir>/entry.png
    - a file path: that path itself
    """
    if len(argv) < 2:
        return Path("/output/entry.png")
    given = Path(argv[1])
    if given.suffix.lower() == ".png":
        return given
    return given / "entry.png"


def main(argv):
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    target = resolve_target(argv)
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    print("copied %s -> %s" % (source, target))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
