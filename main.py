#!/usr/bin/env python3
"""Bathroom mirror note: wit, warmth, a real voice.

Generic entries say "you've got this". A real housemate names
what they actually saw at 6 a.m. — toothpaste on the chin, hair
like a startled heron — and still calls it their favourite view
in the house. Specific beats motivational.
"""
import os
from pathlib import Path

ENTRY = (
    "Morning, love: toothpaste on your chin, hair like a startled "
    "heron — still my favourite view in this house."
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
    assert "startled heron" in ENTRY  # the seen detail
    assert "favourite view" in ENTRY  # warmth, not advice
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
