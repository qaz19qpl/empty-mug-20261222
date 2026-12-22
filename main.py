#!/usr/bin/env python3
"""Write one short text from an empty desk mug begging for a 3 PM refill."""

import os
import sys
from pathlib import Path

TEXT = (
    "hey, mug here. empty since 11:40, just me and a brown ring now. "
    "it's 3pm, you just yawned at a spreadsheet. refill? "
    "or I become a pen holder. your call."
)


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> int:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    if str(directory) != "/output":
        try:
            os.chmod(directory, 0o755)
        except OSError:
            pass
    target = directory / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
