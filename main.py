#!/usr/bin/env python3
"""Copy the entry image to the make.fun output directory.

The entry image lives next to this script as ``entry.png``. The script
places a byte-for-byte copy at ``$MAKEFUN_OUTPUT_DIR/entry.png`` (creating
the destination directory first); when the variable is unset it falls
back to ``./out/entry.png``.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "out")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.png")

    shutil.copyfile(source, destination)
    print(f"copied {source} -> {destination}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
