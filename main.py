"""Writes the one-line cookie excuse that this make.fun bounty judges."""

import os
from pathlib import Path

# The judged line: 1..120 characters, family-friendly plain English, no brands or links.
EXCUSE = "I ate it because Santa double-dips, and I'm not exposing this family to that."


def write_entry(line: str, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(line, encoding="utf-8")
    read_back = entry.read_text(encoding="utf-8")
    if read_back != line:
        raise RuntimeError("entry.txt did not round-trip")


def main() -> None:
    line = EXCUSE.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError(f"the judged line must be 1..120 characters, got {len(line)}")
    write_entry(line, Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")))


if __name__ == "__main__":
    main()
