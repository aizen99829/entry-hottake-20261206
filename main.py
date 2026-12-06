"""Hot Take — one unhedged sentence about AI coding agents.

Entry for the make.fun competition "Hot Take"
(slug u-pucuys-hot-take-adf310bb). The program prints its single
line, then writes it to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Standard library only; deterministic; exits 0.
"""

LINE = (
    "The AI coding agent didn't replace the senior engineer — "
    "it replaced the junior, and now the senior spends all day "
    "reviewing code nobody wrote."
)

import os
import sys


def output_dir() -> str:
    """Resolve the output directory: env override, else /output."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    return "/output"


def validate(line: str) -> None:
    """Gate: 1 to 199 characters, not only whitespace."""
    if not line.strip():
        raise SystemExit("entry is empty")
    if len(line) > 199:
        raise SystemExit(f"entry is {len(line)} characters, gate is 1-199")


def main() -> int:
    validate(LINE)
    # Print first so the line is visible even if the write fails.
    print(LINE)
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
