"""Funniest CAPTCHA One-Liner — make.fun bounty entry.

Writes a single CAPTCHA one-liner (max 200 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).

Python 3.13, standard library only. Deterministic, no network, no secrets.
"""

import os
from pathlib import Path

LINE = (
    "You have three tries left. "
    "The traffic lights haven't moved. "
    "I have noticed everything."
)


def main() -> None:
    # Self-check the gate before writing: 1-200 chars, not only whitespace,
    # exactly one line. Fail loudly instead of shipping an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8", newline="")
    print(f"Wrote {len(LINE)} characters to {entry_path}")


if __name__ == "__main__":
    main()
