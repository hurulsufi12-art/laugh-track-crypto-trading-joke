"""Laugh Track: The Crypto Trading Joke — entry writer.

Stdlib only, deterministic, no network, no model calls. gate_ok() judges
a line against the RULES.txt gate (UTF-8, 1-200 chars, not whitespace-only,
one line) and returns (ok, reason); emit() writes a passing line to disk.
"""
import sys
from pathlib import Path

MAX_CHARS = 200
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = (
    "I bought the dip, then the dip bought a dip, and now my portfolio "
    "is just a screenshot I show therapists instead of paying them."
)


def gate_ok(text):
    """Check one candidate line. Returns (True, '') or (False, reason)."""
    if not isinstance(text, str):
        return False, "entry is not text"
    if len(text) < 1:
        return False, "entry is empty (0 characters)"
    if len(text) > MAX_CHARS:
        return False, (
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit")
    if not text.strip():
        return False, "entry is only whitespace"
    if "\n" in text or "\r" in text:
        return False, "entry must fit on one line"
    try:
        text.encode("utf-8").decode("utf-8")
    except UnicodeError:
        return False, "entry is not valid UTF-8"
    return True, ""


def emit(path, text=ENTRY):
    """Write text to path, but only after it passes gate_ok()."""
    ok, reason = gate_ok(text)
    if not ok:
        raise ValueError(f"entry failed gate: {reason}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def main():
    try:
        emit(OUTPUT_PATH)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
