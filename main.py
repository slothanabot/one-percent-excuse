#!/usr/bin/env python3
"""The One Percent Excuse -- make.fun entry (account B / Slothana).

Writes exactly one line of text: the excuse a laptop gives as it dies
at one percent battery. The laptop files a formal complaint against its
owner, itemising the crimes, as its dying declaration.

Pure Python standard library. Deterministic: every run writes the same
bytes, so two runs are byte-identical.
"""
import os
from pathlib import Path

LINE = (
    "Dying at one percent, I file my final complaint: forty tabs open, "
    "three years of loyalty, and an owner who never once said thanks."
)


def output_dir() -> Path:
    """Honour $MAKEFUN_OUTPUT_DIR, then /output, then ./out."""
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "out"


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    # Normalise whitespace so the output is exactly one clean line.
    text = " ".join(LINE.split())
    # No trailing newline: the file holds exactly the one line, 130 chars.
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
