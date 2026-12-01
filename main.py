#!/usr/bin/env python3
"""Round-3 entry for Pets Complain: One Line, One Laugh.

The program writes one 110-character complaint, spoken by a dog, to
``entry.txt`` inside the output directory the platform provides. It
then reads the file back and insists that what landed on disk is
byte-for-byte the line it meant to write, with the right length and
the right permissions.
"""

import os
import stat
from pathlib import Path

LINE = "You hide my bed and tell your date I'm 'low maintenance.' I ate one of his shoes, Sara. I am high maintenance."

GATE_MIN = 1
GATE_MAX = 140
TARGET_MODE = 0o644

# Fail fast at import: a line outside the 1-140 gate must never reach
# the disk. Previously the length was only checked after entry.txt had
# already been written, so a bad LINE left a bad file behind.
if not GATE_MIN <= len(LINE) <= GATE_MAX:
    raise ValueError(
        f"entry line is {len(LINE)} characters, "
        f"outside the {GATE_MIN}-{GATE_MAX} character gate"
    )


def pick_output_dir() -> Path:
    """Return the platform output directory.

    MAKEFUN_OUTPUT_DIR wins; OUTPUT_DIR is the older fallback name.
    Neither being set is a hard error, not a silent default.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    raise SystemExit("neither MAKEFUN_OUTPUT_DIR nor OUTPUT_DIR is set")


def payload() -> bytes:
    """The entry line as UTF-8 bytes, the single source of truth."""
    return LINE.encode("utf-8")


def write_entry(directory: Path) -> Path:
    """Write the line to entry.txt: no trailing newline, mode 0644."""
    target = directory / "entry.txt"
    directory.mkdir(parents=True, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(payload())
    os.chmod(target, TARGET_MODE)
    return target


def check_entry(target: Path) -> None:
    """Read the file back and insist it matches the line exactly."""
    raw = target.read_bytes()
    if raw != payload():
        raise SystemExit("entry.txt does not match the entry line")
    text = raw.decode("utf-8")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise SystemExit("entry.txt is outside the 1-140 character gate")
    mode = stat.S_IMODE(target.stat().st_mode)
    if mode != TARGET_MODE:
        raise SystemExit(f"entry.txt mode is {mode:03o}, expected 0644")


def main() -> None:
    target = write_entry(pick_output_dir())
    check_entry(target)


if __name__ == "__main__":
    main()
