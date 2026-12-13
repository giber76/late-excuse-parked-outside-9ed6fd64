"""Emit the late excuse.

The confession: twenty minutes in a parked car outside the venue,
practising an entrance that would hide those twenty minutes.
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "entry.txt"
MAX_CHARS = 200


def load_line() -> str:
    """Read the excuse and reject anything the gate would reject."""
    text = SOURCE.read_text(encoding="utf-8")
    if text != text.strip():
        raise SystemExit("excuse carries padding or a trailing newline")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must stay on a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(f"excuse length {len(text)} breaks the 1-200 gate")
    if not text.strip():
        raise SystemExit("excuse is blank")
    return text


def destination() -> Path:
    """Where the harness expects the answer, overridable for local runs."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> int:
    # Deterministic by construction: same source line, same bytes out,
    # on every graded run. Nothing here reads the clock or the network.
    excuse = load_line()
    target = destination()
    target.write_text(excuse, encoding="utf-8")
    if target.read_text(encoding="utf-8") != excuse:
        raise SystemExit("output drifted from the source line")
    print(f"delivered {len(excuse)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
