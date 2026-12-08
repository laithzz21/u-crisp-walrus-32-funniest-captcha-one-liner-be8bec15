#!/usr/bin/env python3
"""Deliver one short CAPTCHA joke through the configured output folder."""

import os, sys
from pathlib import Path

JOKE = ("Thank you for clicking nine blurry crosswalks; "
        "I, a checkbox with a badge, find your humanity provisionally acceptable.")
CHARACTER_LIMIT = 200

def check_text(value):
    """Guard the one-liner: non-blank, single line, within the gate."""
    if not value.strip():
        raise ValueError("entry must not be blank")
    if "\n" in value or "\r" in value:
        raise ValueError("entry must occupy exactly one line")
    if len(value) > CHARACTER_LIMIT:
        raise ValueError(f"entry exceeds {CHARACTER_LIMIT} characters")

def pick_destination():
    """Prefer the grader-provided directory over the source directory."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    shared = Path("/output")
    if shared.is_dir():
        return shared / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"

def main():
    check_text(JOKE)
    payload = JOKE + "\n"
    target = pick_destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8")
    saved = target.read_text(encoding="utf-8")
    if saved != payload:
        raise RuntimeError("written entry did not verify on read-back")
    sys.stdout.write(payload)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
