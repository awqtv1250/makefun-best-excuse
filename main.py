#!/usr/bin/env python3
"""Write the one-line excuse to /output/entry.txt for make.fun.

Bounty: Best Excuse Wins
Slug: u-cukimbekk-best-excuse-wins-ff0b70e9
"""
import os

ENTRY = "I left home early, but the lift stopped at every floor to collect people who were also pretending they'd left on time."

def validate(text):
    """Check the entry meets the gate: 1-140 chars, one line, not blank."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= 140):
        raise ValueError(f"entry must be 1-140 chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(text.splitlines()) != 1:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    text.encode("utf-8")  # gate requires UTF-8 text
    return True

def main():
    validate(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to {path}")

if __name__ == "__main__":
    main()
