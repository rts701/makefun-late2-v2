#!/usr/bin/env python3
# Drops my one-line excuse for being late into entry.txt, in whichever
# output folder the harness hands me.

import os
from pathlib import Path

# The car gets an apology, the apology gets a memory, and somehow I
# am the one who ends up late to my own morning.
EXCUSE = (
    "Sorry I'm late: my car refused to start until I apologized for "
    "calling it junk, and the apology ran long because I kept "
    "remembering more examples."
)


def leave_excuse(folder: Path) -> Path:
    """Save EXCUSE as entry.txt inside folder, mode 0644."""
    # Bounty gate: one line of 1-200 characters, not whitespace-only.
    assert 1 <= len(EXCUSE) <= 200, "line must be 1-200 characters"
    assert EXCUSE.strip(), "line must not be whitespace only"
    assert "\n" not in EXCUSE, "line must be a single line"
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> None:
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the fallback so a
    # hand-run still lands the excuse where the judges look.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    leave_excuse(out_dir)


if __name__ == "__main__":
    main()
