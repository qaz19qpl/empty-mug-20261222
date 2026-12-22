#!/usr/bin/env python3
"""Write one short text from an empty desk mug begging for a 3 PM refill."""

import os
import sys
import tempfile
from pathlib import Path

# Joke structure: deadpan self-introduction, evidence of neglect (the brown
# ring), a timed observation of the owner's 3 PM slump, then a mock
# ultimatum — refill or demotion to pen holder.
TEXT = (
    "hey, mug here. empty since 11:40, just me and my brown ring. "
    "it's 3pm, you've yawned at a spreadsheet twice. "
    "refill me, or I retire as a pen holder. your call."
)


MAX_CHARS = 160


def validate_text(text: str) -> None:
    """Fail loudly if the text breaks the entry rules."""
    if not text.strip():
        raise ValueError("text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("text must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"text is {len(text)} chars, limit is {MAX_CHARS}")


def output_dir() -> Path:
    if len(sys.argv) > 1:
        return Path(sys.argv[1])
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> int:
    try:
        validate_text(TEXT)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    if str(directory) != "/output":
        try:
            os.chmod(directory, 0o755)
        except OSError:
            pass
    target = directory / "entry.txt"
    # Atomic write: stage in the same directory, fsync, then rename over
    # entry.txt so a reader never sees a half-written file.
    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        try:
            os.chmod(tmp_name, 0o644)
        except OSError:
            pass
        os.replace(tmp_name, target)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
