"""Copy entry.png next to this script into the output directory."""

import os
import shutil
import sys


def main():
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        source = os.path.join(here, "entry.png")
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.png")
        shutil.copyfile(source, target)
        print("Wrote entry.png to " + target)
    except Exception as exc:  # never fail the run
        print("Could not copy entry.png: " + str(exc))
    return 0


if __name__ == "__main__":
    sys.exit(main())
