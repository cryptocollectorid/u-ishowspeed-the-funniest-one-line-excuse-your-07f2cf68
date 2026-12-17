#!/usr/bin/env python3
"""Write one funny one-line excuse, in the umbrella's own voice, to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "I didn't vanish, I finally opened up to someone else — the wind, "
    "who actually takes me places instead of leaving me dripping in your "
    "hallway until your next emergency."
)


def validate(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError(f"entry must be at most 280 characters, got {len(text)}")
    return text


def main() -> None:
    text = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    out = output_dir / "entry.txt"
    out.write_text(text + "\n", encoding="utf-8")
    print(f"Wrote {len(text)} characters to {out}")
    print(text)


if __name__ == "__main__":
    main()
