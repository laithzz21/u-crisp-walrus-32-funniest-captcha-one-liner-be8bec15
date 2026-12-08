#!/usr/bin/env python3
"""Write the CAPTCHA one-liner entry."""

import os
import sys
from pathlib import Path

ENTRY = (
    "Thank you for clicking nine blurry crosswalks; I, a checkbox "
    "with a badge, find your humanity provisionally acceptable."
)
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters; gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    default = Path("/output")
    if default.is_dir():
        return default / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> int:
    validate(ENTRY)
    payload = ENTRY + "\n"
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(payload, encoding="utf-8", newline="\n")
    beside = Path(__file__).resolve().parent / "entry.txt"
    if beside != target.resolve():
        beside.write_text(payload, encoding="utf-8", newline="\n")
    # Read back every copy we wrote so a truncated or re-encoded file
    # fails loudly instead of being submitted as the entry.
    for written in {target, beside}:
        if written.read_bytes() != payload.encode("utf-8"):
            raise RuntimeError(f"read-back mismatch for {written}")
    sys.stdout.write(payload)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
