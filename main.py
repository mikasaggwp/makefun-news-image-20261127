"""MakeFun news-image entry for 27 November 2026.

The repository holds the finished image as entry.png. This program copies
it into the destination folder as entry.png. It uses no network access and
writes the same bytes on every run, so two runs are byte-identical.

Usage:
    python3 main.py [output-dir]

The output directory defaults to /output when no argument is given.
"""

import shutil
import sys
from pathlib import Path


def script_folder():
    return Path(__file__).resolve().parent


def load_image():
    return script_folder() / "entry.png"


def destination_folder():
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path("/output")


def save_copy():
    source = load_image()
    target_dir = destination_folder()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(source, target)
    return target


if __name__ == "__main__":
    print(save_copy())
