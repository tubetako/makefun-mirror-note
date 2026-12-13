#!/usr/bin/env python3
"""Bathroom mirror note: warmth, wit, a real voice.

Generic entries say "you've got this". A real housemate names
what they actually saw at 6 a.m.: toothpaste on the chin, one
sock inside-out — and still calls it the best face in the house.
"""
import os
from pathlib import Path

ENTRY = (
    "Morning, champion: toothpaste on your chin, left sock "
    "inside-out, and still the best face this house has ever "
    "woken up to."
)


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("./output")


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)  # the gate
    assert "\n" not in ENTRY
    assert "toothpaste on your chin" in ENTRY  # the seen detail
    assert "best face" in ENTRY                # warmth, not advice
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
