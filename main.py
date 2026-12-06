#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single one-line roast (at most 180 characters) to
/output/entry.txt, falling back to ./entry.txt when /output is not
writable. A best-effort copy is also saved next to this file so the
entry can be inspected locally. Standard library only, deterministic.
"""

import os
import sys

# Final roast, sharpened from the first draft: an exact filename and a
# committed .env replace the generic "secrets", and a closing metaphor
# lands the verdict. Three specific messes, one sentence.
LINE = (
    "Production runs final_v7_REAL.js, the .env sits in git history, "
    "and a 2019 TODO turned load-bearing: my codebase is a crime scene "
    "with uptime."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def write_entry(line: str) -> str:
    data = line.encode("utf-8")
    targets = []
    try:
        os.makedirs("/output", exist_ok=True)
        targets.append("/output/entry.txt")
    except OSError:
        pass
    targets.append(os.path.join(os.getcwd(), "entry.txt"))

    written = None
    last_error = None
    for path in targets:
        try:
            with open(path, "wb") as fh:
                fh.write(data)
            written = path
            break
        except OSError as exc:
            last_error = exc
    if written is None:
        raise OSError(f"could not write entry.txt: {last_error}")

    # Best-effort copy beside this file for local inspection.
    try:
        repo_copy = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        if os.path.abspath(repo_copy) != os.path.abspath(written):
            with open(repo_copy, "wb") as fh:
                fh.write(data)
    except OSError:
        pass

    return written


def main() -> int:
    validate(LINE)
    path = write_entry(LINE)
    print(LINE)
    print(f"characters: {len(LINE)}")
    print(f"wrote: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
