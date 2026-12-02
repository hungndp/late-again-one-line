#!/usr/bin/env python3
"""Entry program for 'Late Again: Funniest One-Line Excuse'.

The whole submission is one late-for-work line: the speaker is stopped
by building security at 8:47 at the turnstile, because he is carrying
his boss Mr. Chen's stapler and security thinks it is stolen. One
mechanism, one incident: a named boss, a precise time, an escalating
consequence (detained at the turnstile), and a concrete incriminating
object — the boss's own stapler — as the last word. No coda after the
punchline; the line stops on "stapler".

The program writes that line to entry.txt inside the directory named
by MAKEFUN_OUTPUT_DIR (falling back to /output when unset), which is
where the make.fun harness looks for the artifact it scores.
"""

import os
from pathlib import Path

SETUP = "Sorry I'm late, Mr. Chen — at 8:47 security wouldn't let me past "
PUNCH = "the turnstile with your stolen stapler."
TEXT = SETUP + PUNCH

OUTPUT_NAME = "entry.txt"
CHAR_LIMIT = 159


def validate_line(line: str) -> None:
    """Refuse anything the gate would refuse: multi-line, padded, or
    outside the 1-to-CHAR_LIMIT character band."""
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    if line != line.strip():
        raise ValueError("excuse must not start or end with whitespace")
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise ValueError(f"excuse must be 1-{CHAR_LIMIT} characters, got {len(line)}")


def write_line(target_dir: Path, line: str) -> Path:
    """Place `line` into target_dir/entry.txt and return the file path.

    The gate wants exactly one line of 1 to CHAR_LIMIT characters, so
    anything longer, or holding a newline, is refused here instead of
    being written.
    """
    validate_line(line)
    target_dir.mkdir(parents=True, exist_ok=True)
    artifact = target_dir / OUTPUT_NAME
    artifact.write_text(line, encoding="utf-8")
    return artifact


def run() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    written = write_line(destination, TEXT)
    # Read back what landed on disk: the graded artifact must be the
    # line above, byte for byte, not a truncated or re-encoded copy.
    if written.read_text(encoding="utf-8") != TEXT:
        raise ValueError("entry.txt on disk does not match the line")
    print(f"wrote {written}: {TEXT}")


if __name__ == "__main__":
    run()
