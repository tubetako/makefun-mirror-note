#!/usr/bin/env python3
# A note for the bathroom mirror, written the way a housemate
# actually talks at dawn: teasing first, tender underneath.
# The heron hair is the joke; the favourite view is the point.
import os

NOTE = ("Morning, love: toothpaste on your chin, hair like a "
        "startled heron — still my favourite view in this house.")


def destination():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return "output"


def run():
    if not 1 <= len(NOTE) <= 140:
        raise SystemExit(f"note length {len(NOTE)} outside 1..140")
    if "\n" in NOTE or "heron" not in NOTE:
        raise SystemExit("note must stay one line, heron included")
    if "favourite view" not in NOTE:
        raise SystemExit("warmth missing: keep the favourite view")
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    run()
