"""Copy the bundled news poster to the grader's output directory.

The entry image lives in this repository as entry.png. This program's only
job is to place an identical copy at <output>/entry.png, where <output> is
the MAKEFUN_OUTPUT_DIR environment variable when it is set and /output
otherwise. A plain byte-for-byte copy is fully deterministic, so two runs
always write the same bytes.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1
    shutil.copyfile(source, target)
    os.chmod(target, 0o644)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
