#!/usr/bin/env python3
"""Funniest CAPTCHA One-Liner entry.

Writes one line (144 characters) to /output/entry.txt.
Offline and deterministic: stdlib only, no network, no clock, no randomness.
"""

from pathlib import Path

ENTRY = (
    "Please prove you're human by clicking 'I'm not a robot' again \u2014 "
    "but slower, and more like a machine. "
    "Your last click was far too human to trust."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    assert out.read_text(encoding="utf-8") == ENTRY, "round-trip mismatch"
    print(str(out))


if __name__ == "__main__":
    main()
