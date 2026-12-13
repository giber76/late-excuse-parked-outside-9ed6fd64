"""One Line: The Funniest Excuse for Being Late.

Writes the single entry line from entry.txt (beside this file) verbatim
to /output/entry.txt, or to $MAKEFUN_OUTPUT_DIR/entry.txt for local runs.

The excuse nobody would dare say out loud: he was not stuck anywhere —
he was parked outside for 20 minutes, rehearsing how to walk in like
he had not been parked outside. The last three words repeat the setup
and convict him. 114 characters, one line, no trailing newline.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def validate(line: str) -> str:
    """Enforce the gate locally: 1-200 characters, exactly one line."""
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry is {len(line)} characters, outside 1-200")
    if "\n" in line or "\r" in line or line != line.strip():
        raise SystemExit("entry must be one unpadded line, no trailing newline")
    return line


def main() -> int:
    line = validate((HERE / "entry.txt").read_text(encoding="utf-8"))
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line, encoding="utf-8")
    if target.read_text(encoding="utf-8") != line:
        raise SystemExit("written entry does not match entry.txt")
    print(f"wrote {target} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
